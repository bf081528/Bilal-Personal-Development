#!/usr/bin/env python3
"""Realistic trigger test: all kit skills installed together in a clean project, one headless
`claude -p` run per query, and we record which skill (if any) Claude loads.

Usage: python3 evals/run_triggers.py [skill ...] [--parallel 6]
Reads evals/triggers/<skill>.json ([{query, should_trigger}]) and writes evals/triggers/results.md.
"""
import argparse, concurrent.futures as cf, json, pathlib, shutil, subprocess, tempfile

KIT = pathlib.Path(__file__).resolve().parent.parent

def skills_loaded(query, project):
    p = subprocess.run(["claude", "-p", query, "--output-format", "stream-json", "--verbose", "--max-turns", "2",
                        "--allowedTools", "Skill"], cwd=project, capture_output=True, text=True, timeout=240)
    used = []
    for line in p.stdout.splitlines():
        try: e = json.loads(line)
        except Exception: continue
        if e.get("type") == "assistant":
            for c in e["message"].get("content", []):
                if c.get("type") == "tool_use" and c.get("name") == "Skill":
                    used.append(str(c["input"].get("skill", "")).split(":")[-1])
    return used

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("skills", nargs="*"); ap.add_argument("--parallel", type=int, default=6)
    a = ap.parse_args()
    files = sorted((KIT / "evals" / "triggers").glob("*.json"))
    files = [f for f in files if not a.skills or f.stem in a.skills]
    project = pathlib.Path(tempfile.mkdtemp(prefix="trig-"))
    shutil.copytree(KIT / "skills", project / ".claude" / "skills")
    jobs = [(f.stem, item) for f in files for item in json.loads(f.read_text())]
    with cf.ThreadPoolExecutor(a.parallel) as ex:
        results = list(ex.map(lambda j: (j[0], j[1], skills_loaded(j[1]["query"], project)), jobs))
    lines = ["# Trigger test results", "", "| Skill | Should-trigger hit | Near-miss correctly skipped |", "|---|---|---|"]
    detail = ["", "## Misses", ""]
    for f in files:
        rs = [r for r in results if r[0] == f.stem]
        pos = [r for r in rs if r[1]["should_trigger"]]; neg = [r for r in rs if not r[1]["should_trigger"]]
        hit = sum(1 for r in pos if f.stem in r[2]); ok = sum(1 for r in neg if f.stem not in r[2])
        lines.append(f"| {f.stem} | {hit}/{len(pos)} | {ok}/{len(neg)} |")
        for r in rs:
            fired = f.stem in r[2]
            if fired != r[1]["should_trigger"]:
                detail.append(f"- **{f.stem}** {'missed' if r[1]['should_trigger'] else 'false trigger'}: \"{r[1]['query']}\" (loaded: {', '.join(r[2]) or 'none'})")
    out = "\n".join(lines + detail) + "\n"
    (KIT / "evals" / "triggers" / "results.md").write_text(out); print(out)
    shutil.rmtree(project, ignore_errors=True)

if __name__ == "__main__":
    main()
