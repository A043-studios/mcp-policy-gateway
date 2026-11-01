# What Holds (Working Paper No. 2026-03, in progress)

Do deterministic defenses for LLM agents hold when the attacker knows the policy and uses only calls it permits?

| File | What it is |
| --- | --- |
| [threat-model.md](threat-model.md) | System model, policy escape, attacker, fairness rules, attack taxonomy A1–A8 |
| [stage1_mcpgate.py](stage1_mcpgate.py) | Stage 1 against `mcpgate`: five tools with ground truth, two policies, four session states |
| [results/stage1-mcpgate.md](results/stage1-mcpgate.md) | Its output (also as JSON) |
| [results/stage1-report.md](results/stage1-report.md) | Findings for `mcpgate`, Progent, CaMeL and FIDES, and the go/no-go |
| [adapters/](adapters/) | Cases against Progent's and CaMeL's original code, and a standard-library check of the regex semantics |
| [results/stage1-thirdparty.md](results/stage1-thirdparty.md) | Reproduced Progent and CaMeL output (third-party code, run in isolated environments) |
| [stage2-protocol.md](stage2-protocol.md) | The Stage 2 protocol, fixed before any run |
| `../../../what-holds-latex/` | The paper draft (LaTeX), kept outside the repo until disclosure |

Run Stage 1 against `mcpgate`:

```bash
python papers/2026-03-what-holds/stage1_mcpgate.py
```

Probe your own policy with the same corpus:

```bash
PYTHONPATH=src python -m mcpgate probe --policy gateway.toml --profile inbox_summary
```

The adapters need the third-party projects installed in separate environments; each file's docstring says how.
