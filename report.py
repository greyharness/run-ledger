"""Prints the newest run as a Markdown table; --gate exits 1 when any check found an app failure."""
import json, pathlib, sys
runs = sorted(pathlib.Path("runs").glob("*.json"))
if not runs:
    print("no runs yet"); sys.exit(0)
run = json.loads(runs[-1].read_text())
if "--gate" in sys.argv:
    bad = [r for r in run["results"] if r["verdict"] in ("APP", "FAIL")]
    for r in bad:
        print(f"{r['env']}: {r['flow']} -> {r['verdict']}")
    sys.exit(1 if bad else 0)
print(f"## Run {run['time']} ({run['minutes']} min)\n")
print("| Env | Check | Verdict | Seconds |\n|---|---|---|---|")
for r in run["results"]:
    icon = {"PASS": "✅", "APP": "❌", "FAIL": "❌"}.get(r["verdict"], "⚠️")
    print(f"| {r['env']} | {r['flow']} | {icon} {r['verdict']} | {r.get('seconds', '')} |")
