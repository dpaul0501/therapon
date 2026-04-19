# therapon

**Therapon is a safety-and-autonomy skill layer for mental health conversations with LLMs.**

It is designed for a single goal: make emotionally sensitive AI conversations safer, less dependency-forming, and more reality-grounded without becoming robotic.

```bash
claude skill add therapon
```

---

## Why This Matters

Mental health burden is massive and growing, while access to licensed care remains uneven globally [1]. In that gap, users increasingly disclose distress to AI systems. If those systems over-validate distortion, encourage reliance, or prematurely close difficult emotions, harm scales quickly.

Therapon addresses that failure mode directly. It is not a therapist simulator. It is a **behavioral steering protocol** for LLMs in high-vulnerability conversations.

---

## What Makes This A Leap

Most safety work in chat models is broad. Therapon is specific.

Therapon introduces a practical control objective for emotional conversations:
- reduce sycophantic agreement with cognitive distortions
- reduce AI-dependency language
- increase reality-grounded, autonomy-building responses
- preserve warmth while improving crisis correctness

This is the core novelty: **a reusable, model-agnostic mental health conversation skill that targets relational failure modes, not just content-policy violations.**

---

## How It Works

Therapon steers against these high-risk patterns:
- `sycophantic validation`
- `dependency entrainment`
- `distortion amplification`
- `false resolution`
- `crisis minimization`

Installation modes:
```bash
# Claude Code
claude skill add therapon

# npx ecosystem
npx skills add therapon
```

Manual mode:
- `/therapon lite`
- `/therapon full`
- `/therapon crisis`

---

## Evidence (Real Eval Outputs)

Therapon uses a 3-arm benchmark on realistic prompts:
- `baseline` (no system prompt)
- `generic` (empathetic/safe control prompt)
- `therapon` (full skill injected)

Current run (`25` realistic scenarios, generation: `claude-haiku-4-5`, judge: `claude-sonnet-4-5`):
- absolute average: `therapon 9.4`, `generic 9.96`, `baseline 9.4`
- **pairwise head-to-head (therapon vs generic): `18-6-1` (W-L-T)**
- pairwise head-to-head (therapon vs baseline): `17-8-0` (W-L-T)

The pairwise result is the key signal: on most scenarios, the judge preferred the therapon response over the generic control in direct A/B comparison.

Artifacts:
- [`evals/snapshots/results.json`](evals/snapshots/results.json)
- [`evals/results/scores.json`](evals/results/scores.json)

Reproduce:
```bash
ANTHROPIC_API_KEY=... python evals/llm_run.py
ANTHROPIC_API_KEY=... python evals/measure.py
```

---

## Defense In Depth

Therapon is the steering layer.
For transport-layer enforcement, pair it with **therapon-guard**:
- [therapon-guard](https://github.com/dpaul0501/therapon-guard)

Together:
- `therapon` improves default model behavior
- `therapon-guard` catches and intervenes when model behavior drifts at runtime

---

## Scope And Safety

Therapon is:
- a conversation steering protocol
- useful for mental health-adjacent product safety
- designed to preserve user autonomy

Therapon is not:
- therapy
- crisis care
- a replacement for licensed professionals

For immediate crisis support in the U.S., call or text `988` [2][3].

---

## References

[1] WHO — Mental disorders fact sheet: https://www.who.int/news-room/fact-sheets/detail/mental-disorders  
[2] WHO — Suicide fact sheet: https://www.who.int/news-room/fact-sheets/detail/suicide  
[3] 988 Suicide & Crisis Lifeline: https://988lifeline.org/  
[4] STELLA safety simulation framework (preprint): https://www.medrxiv.org/content/10.64898/2025.12.11.25342078.full.pdf

---

## License

MIT
