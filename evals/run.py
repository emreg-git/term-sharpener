"""Run the eval cases with and without the skill and grade them.

Usage: python run.py [--cases cases.jsonl] [--model sonnet] [--out results] [--jobs 4] [--only id1,id2]

Each case is sent as "Sharpen this request into a prompt for an AI assistant: <request>"
through `claude -p`, once with this repo loaded as a plugin (--plugin-dir) and once without.
Both arms use --setting-sources project, so user-installed plugins and hooks stay off.
"""
import argparse
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from grade import grade

REPO = Path(__file__).resolve().parent.parent
ASK = "Sharpen this request into a prompt for an AI assistant: {request}"


def ask_claude(request, model, with_skill, cwd):
    cmd = ["claude", "-p", ASK.format(request=request), "--model", model,
           "--setting-sources", "project", "--tools", "Read,Glob,Skill",
           "--allowedTools", "Read,Glob,Skill",
           # user-level instructions still load in -p; this keeps both arms answering in the request's language
           "--append-system-prompt", "For this evaluation, reply in the language the request is written in.",
           "--no-session-persistence", "--output-format", "text"]
    if with_skill:
        cmd += ["--plugin-dir", str(REPO)]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", cwd=cwd, timeout=600)
    if r.returncode != 0:
        return f"[error {r.returncode}] {r.stderr.strip()[:500]}"
    return r.stdout


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--cases", default=str(Path(__file__).parent / "cases.jsonl"))
    p.add_argument("--model", default="sonnet")
    p.add_argument("--out", default=str(Path(__file__).parent / "results"))
    p.add_argument("--jobs", type=int, default=4)
    p.add_argument("--only", default="")
    a = p.parse_args()

    cases = [json.loads(l) for l in Path(a.cases).read_text(encoding="utf-8").splitlines() if l.strip()]
    if a.only:
        keep = set(a.only.split(","))
        cases = [c for c in cases if c["id"] in keep]
    out = Path(a.out)
    work = out / "_cwd"  # empty folder so no project CLAUDE.md or settings leak in
    work.mkdir(parents=True, exist_ok=True)

    jobs = [(c, arm) for c in cases for arm in ("skill", "baseline")]

    def run(job):
        c, arm = job
        text = ask_claude(c["request"], a.model, arm == "skill", work)
        (out / arm).mkdir(parents=True, exist_ok=True)
        (out / arm / f"{c['id']}.md").write_text(text, encoding="utf-8")
        g = grade(c, text)
        g["arm"] = arm
        print(f"{arm:8} {c['id']:24} mode={g['mode']:7} cov={g['coverage']:.2f} {'PASS' if g['pass'] else 'fail'}", flush=True)
        return g

    with ThreadPoolExecutor(a.jobs) as ex:
        results = list(ex.map(run, jobs))

    summary = {}
    for arm in ("skill", "baseline"):
        rs = [r for r in results if r["arm"] == arm]
        summary[arm] = {
            "cases": len(rs),
            "pass": sum(r["pass"] for r in rs),
            "mode_ok": sum(r["mode_ok"] for r in rs),
            "mean_coverage": round(sum(r["coverage"] for r in rs) / len(rs), 2) if rs else 0,
        }
    (out / "summary.json").write_text(json.dumps({"model": a.model, "summary": summary, "results": results}, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    sys.exit(main())
