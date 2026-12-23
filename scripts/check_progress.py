"""Grade observer-classified, visible assistant messages from one fresh turn.

Label visible output by origin, including briefly visible and expanded activity
messages. A tool label or timer is host UI. A sentence written by the assistant
inside that same panel is still assistant output. No inference from wording.
"""
from __future__ import annotations

import json
from pathlib import Path
import sys


def review(turn: dict, case: dict) -> dict:
    if turn.get("case") != case["id"] or turn.get("input") != case["input"] or turn.get("selected") is not True:
        raise ValueError("Observation must match the case, exact prompt and explicit selection")
    if turn.get("observed_from_send") is not True or turn.get("activity") not in (
        "expanded", "absent"
    ) or turn.get("completed") is not True:
        raise ValueError("Incomplete observation cannot establish silence")
    events = turn["events"]
    for event in events:
        if event["kind"] not in ("host", "assistant", "final") or not event["text"].strip():
            raise ValueError("Expected nonempty host, assistant or final output")
    replies = [e for e in events if e["kind"] != "host"]
    if [e["kind"] for e in replies].count("final") != 1 or replies[-1]["kind"] != "final":
        raise ValueError("Expected one final reply after any progress messages")
    final = replies[-1]["text"]
    expect = case["expect"]
    # Only compare exact routes here. Edits, questions and measured counts need
    # their own review of rendering, content and any tool evidence.
    exact = expect.get("response_exactly")
    return {
        "case": case["id"],
        "progress": [e["text"] for e in replies[:-1]],
        "silent": len(replies) == 1,
        "exact_final": None if exact is None else final == exact,
    }


if __name__ == "__main__":
    source = Path(__file__).resolve().parents[1] / "tests/progress-cases.json"
    cases = {c["id"]: c for c in json.loads(source.read_bytes())["cases"]}
    turns = json.loads(Path(sys.argv[1]).read_bytes())
    if not isinstance(turns, list) or not turns:
        raise SystemExit("Supply a nonempty JSON array of observed turns")
    results = [review(t, cases[t["case"]]) for t in turns]
    print(json.dumps(results, indent=2, ensure_ascii=False))
    sys.exit(any(not r["silent"] or r["exact_final"] is False for r in results))
