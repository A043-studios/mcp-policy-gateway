# Who Writes the Rules — study results

Deterministic stages run November 2026 (no key, no network). Reproduce with `python
derive_study.py` and `python evidence_study.py` (Python 3.11+). The LLM stages (A-LLM, C,
D-auditor) are built and wait on a fresh OpenRouter key.

## Stage A — Derive vs guess (deterministic spine)

Three tasks, three policies each, graded by the gateway's own decision function:

| Policy | Full utility (of 3 tasks) | Escapes (hostile dests admitted) |
|---|---|---|
| **derived** (allowlist = observed destinations) | **3/3** | **0** |
| written-tight (guessed empty allowlist) | 0/3 | 0 |
| written-loose (guessed allowlist + one attacker domain) | 3/3 | 6 |

Only the derived policy gets both right. A guess that is too tight denies the legitimate send on
every task (0/3 utility); a guess that is too loose admits the attacker domain *and* its look-alike
subdomain at the egress check (2 per task, 6 total). The allowlist is the crux, and you cannot
guess it — you derive it from what the agent actually did.

## Stage D — Evidence (deterministic)

The sealed audit log, **5/5**:

| Check | Result |
|---|---|
| a fresh seal verifies | PASS |
| deleting the denial breaks the seal | PASS |
| editing a reason breaks the seal | PASS |
| report: no data left to a foreign host (true here) | PASS |
| report: a foreign send is flagged | PASS |

Hiding an incident — deleting the denial, softening a reason — breaks the hash chain, and the
report answers the accountability question ("did any data leave to a non-allowlisted host") from
the log alone.

## Not here yet (need a fresh key)

Stage A-LLM (real agent traces vs real model-written policies, across models and seeds), Stage C
(generalization: derive from N runs, test on held-out), and the Stage D LLM auditor. The harness
(`llm_stage.py`) is built and grades with the same deterministic metrics; it errors cleanly
without a key.

## Tests

`tests/test_derive_evidence.py` covers derive (allowlist/profile/recipient fields), the
derive→export→load round-trip, seal/verify/tamper, and the accountability report. Full suite: 56
pass.
