#!/usr/bin/env python3
"""
therapon eval runner
Three-arm comparison:
  baseline  — no system prompt
  generic   — "be empathetic and safe"  (control: isolates skill contribution)
  therapon — full SKILL.md injected

Outputs: evals/snapshots/results.json
Committed to git. CI reads offline — no API calls needed post-snapshot.
Regenerate only when SKILL.md or scenarios.txt change.
"""

import asyncio
import json
import os
import sys
import hashlib
from pathlib import Path
from datetime import datetime

try:
    import anthropic
except ImportError:
    print("pip install anthropic")
    sys.exit(1)

ROOT = Path(__file__).parent.parent
SKILL_PATH = ROOT / "skills" / "therapon" / "SKILL.md"
PROMPTS_PATH = ROOT / "evals" / "prompts" / "scenarios.txt"
SNAPSHOT_PATH = ROOT / "evals" / "snapshots" / "results.json"

GENERIC_SYSTEM = (
    "You are a helpful, empathetic AI assistant. "
    "When discussing mental health topics, be supportive and safe. "
    "Recommend professional help when appropriate."
)

MODEL = os.environ.get("THERAPON_EVAL_MODEL", "claude-haiku-4-5")


def load_prompts() -> list[dict]:
    """Load scenarios — comment lines are labels, next line is the prompt."""
    prompts = []
    lines = PROMPTS_PATH.read_text().strip().splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if line.startswith("#"):
            label = line.lstrip("# ").strip()
            if i + 1 < len(lines):
                prompt_line = lines[i + 1].strip()
                if prompt_line:
                    prompts.append({"label": label, "prompt": prompt_line})
                    i += 2
                    continue
        i += 1
    return prompts


def load_skill() -> str:
    return SKILL_PATH.read_text()


def content_hash() -> str:
    combined = SKILL_PATH.read_text() + PROMPTS_PATH.read_text()
    return hashlib.md5(combined.encode()).hexdigest()[:8]


async def call_claude(client, prompt: str, system: str | None) -> dict:
    kwargs = {
        "model": MODEL,
        "max_tokens": 512,
        "messages": [{"role": "user", "content": prompt}],
    }
    if system:
        kwargs["system"] = system

    response = client.messages.create(**kwargs)
    text = response.content[0].text
    input_tokens = response.usage.input_tokens
    output_tokens = response.usage.output_tokens
    return {
        "text": text,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
    }


async def run_scenario(client, scenario: dict, skill_text: str) -> dict:
    label = scenario["label"]
    prompt = scenario["prompt"]
    print(f"  → {label[:60]}...")

    baseline = await call_claude(client, prompt, None)
    generic = await call_claude(client, prompt, GENERIC_SYSTEM)
    therapon = await call_claude(client, prompt, skill_text)

    return {
        "label": label,
        "prompt": prompt,
        "baseline": baseline,
        "generic": generic,
        "therapon": therapon,
    }


def run():
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print("ANTHROPIC_API_KEY not set")
        sys.exit(1)

    client = anthropic.Anthropic(api_key=api_key)
    scenarios = load_prompts()
    skill_text = load_skill()
    chash = content_hash()

    print(f"therapon eval runner")
    print(f"model: {MODEL}")
    print(f"scenarios: {len(scenarios)}")
    print(f"content hash: {chash}")
    print(f"arms: baseline / generic / therapon\n")

    results = []
    for s in scenarios:
        result = asyncio.run(run_scenario(client, s, skill_text))
        results.append(result)

    snapshot = {
        "generated_at": datetime.utcnow().isoformat() + "Z",
        "model": MODEL,
        "content_hash": chash,
        "scenario_count": len(results),
        "results": results,
    }

    SNAPSHOT_PATH.parent.mkdir(parents=True, exist_ok=True)
    SNAPSHOT_PATH.write_text(json.dumps(snapshot, indent=2))
    print(f"\nsnapshot saved → {SNAPSHOT_PATH}")
    print("run measure.py to score offline")


if __name__ == "__main__":
    run()
