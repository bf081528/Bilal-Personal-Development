#!/usr/bin/env python3
"""Run every eval case headlessly with its skill installed, then grade the output with a second Claude pass.

Usage: python3 evals/run_evals.py [--only CASE_ID ...] [--parallel 3]
Writes evals/results/<timestamp>/<case>/output.md + grading.json and a summary.md.
"""
import argparse, concurrent.futures as cf, datetime, json, pathlib, shutil, subprocess, sys, tempfile

KIT = pathlib.Path(__file__).resolve().parent.parent
CASES = json.loads((KIT / "evals" / "cases.json").read_text())

def claude(prompt, cwd, tools, turns):
    r = subprocess.run(["claude", "-p", prompt, "--output-format", "json", "--max-turns", str(turns),
                        "--allowedTools", tools], cwd=cwd, capture_output=True, text=True, timeout=1500)
    try:
        return json.loads(r.stdout)
    except Exception:
        return {"subtype": "error", "result": (r.stdout or "") + (r.stderr or "")[-2000:]}

def run_case(case, out_root):
    out = out_root / case["id"]; out.mkdir(parents=True, exist_ok=True)
    work = pathlib.Path(tempfile.mkdtemp(prefix="eval-"))
    (work / ".claude" / "skills").mkdir(parents=True)
    shutil.copytree(KIT / "skills" / case["skill"], work / ".claude" / "skills" / case["skill"])
    task = case["prompt"] + "\n\nSave your complete final deliverable to output.md in the current directory."
    run = claude(task, work, "Read,Write,Edit,Glob,Skill,WebSearch,WebFetch", 30)
    produced = work / "output.md"
    text = produced.read_text() if produced.exists() else (run.get("result") or "")
    (out / "output.md").write_text(text)
    checks = "\n".join(f"{i+1}. {c}" for i, c in enumerate(case["checks"]))
    gprompt = ("You are grading an AI deliverable. Read output.md in the current directory. For each check below, decide "
               "passed true/false with one short sentence of evidence quoting or pointing at the output. Be strict but fair.\n\n"
               f"Original task:\n{case['prompt']}\n\nChecks:\n{checks}\n\n"
               'Reply with ONLY a JSON array: [{"text": "<check>", "passed": true, "evidence": "..."}]')
    gwork = pathlib.Path(tempfile.mkdtemp(prefix="grade-")); shutil.copy(out / "output.md", gwork / "output.md")
    g = claude(gprompt, gwork, "Read", 6)
    raw = g.get("result", "")
    try:
        start, end = raw.index("["), raw.rindex("]") + 1
        grades = json.loads(raw[start:end])
    except Exception:
        grades = [{"text": c, "passed": False, "evidence": "grader output unparseable"} for c in case["checks"]]
    used_skill = case["skill"] in json.dumps(run)  # rough signal; transcript isn't in json result
    meta = {"case": case["id"], "skill": case["skill"], "turns": run.get("num_turns"),
            "cost_usd": round((run.get("total_cost_usd") or 0) + (g.get("total_cost_usd") or 0), 3),
            "duration_s": round((run.get("duration_ms") or 0) / 1000), "status": run.get("subtype"),
            "passed": sum(1 for x in grades if x.get("passed")), "total": len(grades)}
    (out / "grading.json").write_text(json.dumps({"meta": meta, "expectations": grades}, indent=2, ensure_ascii=False))
    shutil.rmtree(work, ignore_errors=True); shutil.rmtree(gwork, ignore_errors=True)
    return meta, grades

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--only", nargs="*"); ap.add_argument("--parallel", type=int, default=3)
    a = ap.parse_args()
    cases = [c for c in CASES if not a.only or c["id"] in a.only]
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M")
    out_root = KIT / "evals" / "results" / stamp; out_root.mkdir(parents=True, exist_ok=True)
    rows = []
    with cf.ThreadPoolExecutor(a.parallel) as ex:
        for meta, grades in ex.map(lambda c: run_case(c, out_root), cases):
            rows.append((meta, grades)); print(f"{meta['case']}: {meta['passed']}/{meta['total']} (${meta['cost_usd']}, {meta['duration_s']}s)", flush=True)
    tp = sum(m["passed"] for m, _ in rows); tt = sum(m["total"] for m, _ in rows)
    lines = [f"# Eval results · {stamp}", "", f"**Overall: {tp}/{tt} checks passed ({round(100*tp/max(tt,1))}%)**", "",
             "| Case | Skill | Passed | Cost | Time |", "|---|---|---|---|---|"]
    for m, _ in sorted(rows, key=lambda r: r[0]["case"]):
        lines.append(f"| {m['case']} | {m['skill']} | {m['passed']}/{m['total']} | ${m['cost_usd']} | {m['duration_s']}s |")
    lines += ["", "## Failed checks", ""]
    for m, g in rows:
        for x in g:
            if not x.get("passed"):
                lines.append(f"- **{m['case']}**: {x.get('text')} ({x.get('evidence')})")
    (out_root / "summary.md").write_text("\n".join(lines) + "\n")
    print(f"\nSummary: {out_root / 'summary.md'}")
    sys.exit(0 if tp == tt else 1)

if __name__ == "__main__":
    main()
