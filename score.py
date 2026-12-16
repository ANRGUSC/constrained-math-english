"""Descriptive within-reader comparisons. Never upload raw participant data."""
from pathlib import Path
import json
import statistics as st
import sys
from study import items, mode_for

def score(files):
    results = {}
    for path in files:
        rows = [json.loads(line) for line in Path(path).read_text().splitlines()]
        codes = {r["code"] for r in rows}
        if len(codes) != 1 or sorted(r["item"] for r in rows) != list(range(len(items))):
            raise ValueError("Expected a complete session per file")
        code = codes.pop()
        if code in results:
            raise ValueError("Duplicate session")
        for r in rows:
            i = r["item"]
            if r["controlled"] != mode_for(i,code) or r["answer"] not in ("y","n","?"):
                raise ValueError("Unexpected format or answer")
            r["correct"] = r["answer"] == ("y" if items[i][4] else "n")
        results[code] = rows
    for k, fn in [("correct",st.mean), ("seconds",st.median), ("ease",st.median)]:
        pairs = [[fn([r[k] for r in rows if r["controlled"] == b]) for b in (False, True)]
                 for rows in results.values()]
        print(k, "readers", len(pairs), "mean of reader summaries",
              "ordinary", st.mean(x for x,y in pairs), "compact", st.mean(y for x,y in pairs),
              "paired difference", st.mean(y-x for x,y in pairs))

if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit("python score.py SESSION.jsonl ...")
    score(sys.argv[1:])
