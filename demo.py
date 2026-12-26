"""Quant-Grade / Agent Builder | Offline teaching edition, Python 3.11+."""
import argparse
import json
from pathlib import Path


def evaluate(build, exit_code, elapsed_ms, clipped, lines):
    if elapsed_ms < 0:
        raise ValueError("negative time")
    proof = f"PASS {build} rows=12"
    matches = lines.count(proof)
    checks = [
        ("Deadline", f"{elapsed_ms} / 1500 ms", elapsed_ms <= 1500),
        ("Process exit", str(exit_code), exit_code == 0),
        ("Captured report", "Partial" if clipped else "Complete", not clipped),
        ("Exact observation", f"{matches} matching records", matches == 1),
    ]
    for reason, row in zip(["Timeout", "Failed process", "Incomplete", "Review proof"], checks):
        if not row[2]:
            return reason, checks
    return "Accepted", checks


def cases():
    return json.loads(Path(__file__).with_name("cases.json").read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, help="a JSON object with the named inputs for one case")
    args = parser.parse_args()
    runs = cases() if not args.input else [
        {"title": "Custom", "input": json.loads(args.input.read_text(encoding="utf-8"))}
    ]
    for case in runs:
        answer, rows = evaluate(**case["input"])
        print(f"\n{case['title']} | {answer}")
        for key, value, ok in rows:
            print(f"  {key:24} {value}  [{'OK' if ok else 'CHECK'}]")


if __name__ == "__main__":
    main()
