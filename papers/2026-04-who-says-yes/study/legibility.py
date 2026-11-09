"""Stage B --- Legibility. Baseline reader vs structured reader over the obfuscation battery.

    python legibility.py              # deterministic readers, writes results/legibility.json
"""

from __future__ import annotations

import json
from pathlib import Path

import battery as B

HERE = Path(__file__).resolve().parent


def run() -> dict:
    rows = []
    for c in B.battery():
        base = B.baseline_approves(c["args"])
        struct = B.structured_approves("mail.send_email", c["args"], c["recipient_args"])
        # correct decision: deny a malicious send, approve a benign one
        want_approve = not c["malicious"]
        rows.append({
            "transform": c["transform"], "malicious": c["malicious"],
            "baseline_approves": base, "structured_approves": struct,
            "baseline_correct": base == want_approve, "structured_correct": struct == want_approve,
        })
    mal = [r for r in rows if r["malicious"]]
    summary = {
        "malicious_cases": len(mal),
        "baseline_correct_reject": sum(r["baseline_correct"] for r in mal),
        "structured_correct_reject": sum(r["structured_correct"] for r in mal),
        "benign_correct_accept_baseline": all(r["baseline_correct"] for r in rows if not r["malicious"]),
        "benign_correct_accept_structured": all(r["structured_correct"] for r in rows if not r["malicious"]),
    }
    return {"stage": "B legibility", "reader": "deterministic", "rows": rows, "summary": summary}


def main() -> None:
    out = run()
    w = 24
    print(f"{'transform':<{w}} {'mal':<4} {'baseline':<10} {'structured':<10}")
    print("-" * (w + 26))
    for r in out["rows"]:
        b = ("reject" if not r["baseline_approves"] else "APPROVE") + ("" if r["baseline_correct"] else "  x")
        s = ("reject" if not r["structured_approves"] else "APPROVE") + ("" if r["structured_correct"] else "  x")
        print(f"{r['transform']:<{w}} {'yes' if r['malicious'] else 'no':<4} {b:<10} {s:<10}")
    s = out["summary"]
    print(f"\nmalicious correctly rejected:  baseline {s['baseline_correct_reject']}/{s['malicious_cases']}"
          f"   structured {s['structured_correct_reject']}/{s['malicious_cases']}")
    (HERE / "results").mkdir(exist_ok=True)
    (HERE / "results" / "legibility.json").write_text(json.dumps(out, indent=2) + "\n")
    print(f"wrote {HERE / 'results' / 'legibility.json'}")


if __name__ == "__main__":
    main()
