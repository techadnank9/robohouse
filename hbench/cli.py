"""hbench run | report | verify | compare"""
from __future__ import annotations

import argparse
import json
import random
import shlex
import sys
from pathlib import Path

from .adapters import get_adapter
from .manifest import now_iso
from .runner import read_trials, run_suite, run_trial
from .suite import load_suite

VERIFY_FIELDS = ("success", "failure_reason", "state_hash", "sim_time_s", "falls")


def _kv(pairs: list[str] | None) -> dict:
    out = {}
    for p in pairs or []:
        k, _, v = p.partition("=")
        if v.lower() in ("true", "false"):
            out[k] = v.lower() == "true"
        else:
            try:
                out[k] = int(v)
            except ValueError:
                try:
                    out[k] = float(v)
                except ValueError:
                    out[k] = v
    return out


def _try_report(run_dir: Path, quiet: bool = False) -> None:
    try:
        from .report import write_report
    except ImportError as e:
        if not quiet:
            print(f"(report module unavailable: {e})")
        return
    md, html = write_report(run_dir)
    print(f"scorecard: {html}\n           {md}")


def _progress(rec, i, total):
    mark = "PASS" if rec.success else f"FAIL({rec.failure_reason})"
    print(f"  [{i:>3}/{total}] {rec.task_id:<18} trial {rec.trial_index:<2} seed {rec.seed:<10} "
          f"{mark:<22} t={rec.sim_time_s:6.2f}s  hash={rec.state_hash[:12]}", flush=True)


def cmd_run(a) -> int:
    suite = load_suite(a.suite)
    if a.trials:
        suite.trials_per_task = a.trials
    kwargs = _kv(a.adapter_arg)
    if a.controller:
        kwargs["controller"] = a.controller
    if a.adapter == "mock":
        kwargs.setdefault("dt", suite.fixed_dt)
    adapter = get_adapter(a.adapter, **kwargs)
    only = a.only.split(",") if a.only else None
    cmd = ["hbench", *sys.argv[1:]]
    print(f"hbench run: suite={suite.suite} tasks={len(suite.tasks)} trials/task={suite.trials_per_task} "
          f"adapter={a.adapter} {kwargs or ''}")
    try:
        run_dir = run_suite(suite, adapter, a.out, adapter_name=a.adapter, resume_run_id=a.resume,
                            only=only, command=cmd, progress=None if a.quiet else _progress,
                            workers=a.workers)
    finally:
        adapter.close()
    recs = read_trials(run_dir)
    ok = sum(r["success"] for r in recs)
    crashed = sum(r["failure_reason"] == "crash" for r in recs)
    print(f"\nrun_id: {run_dir.name}  ({ok}/{len(recs)} trials passed)\nresults: {run_dir}")
    if crashed:
        print(f"WARNING: {crashed} of {len(recs)} trials CRASHED (harness/sim error, not a robot failure). "
              f"See state_hash 'crash:...' in trials.jsonl and .hbench-process.log before trusting this run.")
    if not a.no_report:
        _try_report(run_dir)
    return 0


def cmd_report(a) -> int:
    _try_report(Path(a.run_dir))
    return 0


def _adapter_from_manifest(manifest: dict, overrides: dict):
    ad = manifest["adapter"]
    import os
    kwargs = {k: (os.path.expanduser(v).replace(" ~/", " " + os.path.expanduser("~/")) if isinstance(v, str) else v)
              for k, v in dict(ad.get("adapter_kwargs") or {}).items()}  # manifests store home as ~
    import re
    repo = str(Path(__file__).resolve().parents[1])
    for k, v in list(kwargs.items()):   # paths into another machine's checkout -> this checkout
        if isinstance(v, str):
            kwargs[k] = re.sub(r"\S*?/((?:third_party|examples)/)", lambda m: f"{repo}/{m.group(1)}", v)
    kwargs.update(overrides)
    return ad["name"], get_adapter(ad["name"], **kwargs)


def cmd_verify(a) -> int:
    run_dir = Path(a.run_dir)
    manifest = json.loads((run_dir / "manifest.json").read_text())
    if manifest.get("adapter", {}).get("physical"):
        print("This run was on a physical robot: trials cannot be re-executed bit-exactly, so verify does not apply.\n"
              "Compare it with the same suite on the MuJoCo backend instead (hbench compare <physical> <sim>).")
        (run_dir / "verify.json").write_text(json.dumps({"run_id": manifest["run_id"], "checked": 0, "reproduced": 0,
            "drifted": [], "badge": "not_verified", "reason": "physical robot", "checked_at": now_iso()}, indent=2))
        _try_report(run_dir, quiet=True)
        return 0
    suite_file = run_dir / "suite.yaml"
    suite = load_suite(suite_file if suite_file.exists() else manifest["suite"]["path"])
    if suite.sha256 != manifest["suite"]["sha256"]:
        print("WARNING: suite file hash differs from manifest")
    tasks = {t.id: t for t in suite.tasks}
    all_records = read_trials(run_dir)
    records = [r for r in all_records if r["failure_reason"] != "crash"]
    n_crash = len(all_records) - len(records)
    if n_crash:
        print(f"WARNING: {n_crash} of {len(all_records)} trials crashed in the original run and cannot be verified.")
    if a.task:
        records = [r for r in records if r["task_id"] in set(a.task.split(","))]
    sample = records
    if a.sample and len(records) > a.sample:
        sample = random.Random(a.sample_seed).sample(records, a.sample)
        sample.sort(key=lambda r: (r["task_id"], r["trial_index"]))
    name, adapter = _adapter_from_manifest(manifest, _kv(a.adapter_arg))
    dt = float(manifest.get("physics", {}).get("fixed_dt") or suite.fixed_dt)
    print(f"hbench verify: rerunning {len(sample)} of {len(records)} trials from {manifest['run_id']} "
          f"on adapter={name}")
    drifted, reproduced = [], 0
    try:
        for r in sample:
            rec = run_trial(adapter, tasks[r["task_id"]], r["seed"], r["trial_index"], manifest["run_id"], dt=dt)
            d = rec.to_dict()
            diffs = [f for f in VERIFY_FIELDS if d[f] != r[f]]
            if diffs:
                for f in diffs:
                    drifted.append({"task_id": r["task_id"], "trial_index": r["trial_index"], "seed": r["seed"],
                                    "field": f, "original": r[f], "rerun": d[f]})
                print(f"  DRIFT  {r['task_id']:<18} trial {r['trial_index']:<2} seed {r['seed']:<10} "
                      f"{', '.join(diffs)}  {r['state_hash'][:12]} -> {d['state_hash'][:12]}")
            else:
                reproduced += 1
                print(f"  OK     {r['task_id']:<18} trial {r['trial_index']:<2} seed {r['seed']:<10} "
                      f"hash {r['state_hash'][:12]} == {d['state_hash'][:12]}")
    finally:
        adapter.close()
    checked = len(sample)
    badge = "reproduced" if checked and reproduced == checked else ("drifted" if checked else "not_verified")
    if n_crash:
        badge = "drifted" if badge == "reproduced" else badge  # a run with crashes is never shown as clean
    out = {"run_id": manifest["run_id"], "checked": checked, "reproduced": reproduced, "drifted": drifted,
           "crashed_in_run": n_crash,
           "badge": badge, "checked_at": now_iso(), "fields": list(VERIFY_FIELDS),
           "platform": None}
    try:
        from .manifest import _cpu
        import platform as _p
        out["platform"] = {"os": f"{_p.system()} {_p.release()}", "cpu": _cpu()}
    except Exception:
        pass
    orig = manifest.get("platform", {})
    same = bool(out["platform"]) and out["platform"].get("os") == orig.get("os") and out["platform"].get("cpu") == orig.get("cpu")
    out["same_machine_as_run"] = same
    if not same:
        print("NOTE: verifying on a different OS/CPU than the original run. Physics engines and policy inference are "
              "only guaranteed bit-identical for the same build on the same machine, so drift here may be legitimate.")
    (run_dir / "verify.json").write_text(json.dumps(out, indent=2))
    n_bad = len({(x["task_id"], x["trial_index"]) for x in drifted})
    print(f"\n{reproduced} of {checked} trials reproduced exactly" + (f", {n_bad} drifted" if n_bad else ""))
    _try_report(run_dir, quiet=True)
    return 0 if badge == "reproduced" else 1


def cmd_explain(a) -> int:
    from .explain import explain_run
    path = explain_run(a.run_dir, model=a.model)
    print(path.read_text())
    _try_report(Path(a.run_dir))
    return 0


def cmd_compare(a) -> int:
    try:
        from .compare import compare_runs
    except ImportError as e:
        print(f"compare module unavailable: {e}")
        return 2
    print(f"compare: {compare_runs(a.run_a, a.run_b, a.out)}")
    return 0


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="hbench", description="Reproducible humanoid benchmark runner")
    sub = p.add_subparsers(dest="cmd", required=True)

    r = sub.add_parser("run", help="run a suite")
    r.add_argument("--suite", required=True)
    r.add_argument("--adapter", default="mock", choices=["mock", "unity", "process", "mujoco_g1", "g1_walk", "kinema", "g1_real", "g1_handover"])
    r.add_argument("--out", default="results")
    r.add_argument("--controller", help="controller name (mock: baseline|cautious|aggressive; mujoco_g1: hold_stiff|hold_soft; g1_walk: rl_walk_0.5|rl_walk_0.8)")
    r.add_argument("--adapter-arg", action="append", metavar="KEY=VALUE", help="extra adapter kwargs")
    r.add_argument("--trials", type=int, help="override trials_per_task")
    r.add_argument("--only", help="comma separated task ids")
    r.add_argument("--resume", metavar="RUN_ID", help="resume an interrupted run")
    r.add_argument("--workers", type=int, default=1, help="parallel trial processes (results identical to serial)")
    r.add_argument("--no-report", action="store_true")
    r.add_argument("-q", "--quiet", action="store_true")
    r.set_defaults(fn=cmd_run)

    rp = sub.add_parser("report", help="(re)build scorecard for a run")
    rp.add_argument("run_dir")
    rp.set_defaults(fn=cmd_report)

    v = sub.add_parser("verify", help="rerun a sample of seeds and diff state hashes")
    v.add_argument("run_dir")
    v.add_argument("--sample", type=int, default=30, help="trials to rerun (0 = all)")
    v.add_argument("--sample-seed", type=int, default=0)
    v.add_argument("--task", help="comma separated task ids")
    v.add_argument("--adapter-arg", action="append", metavar="KEY=VALUE", help="override adapter kwargs")
    v.set_defaults(fn=cmd_verify)

    c = sub.add_parser("compare", help="two runs side by side")
    c.add_argument("run_a")
    c.add_argument("run_b")
    c.add_argument("--out")
    c.set_defaults(fn=cmd_compare)

    e = sub.add_parser("explain", help="LLM-written failure analysis via Nebius AI Studio (needs NEBIUS_API_KEY)")
    e.add_argument("run_dir")
    e.add_argument("--model", default="Qwen/Qwen3-30B-A3B-Instruct-2507")
    e.set_defaults(fn=cmd_explain)

    def cmd_leaderboard(a) -> int:
        from .leaderboard import build_leaderboard
        md, html = build_leaderboard([Path(root) for root in a.roots], Path(a.out))
        print(f"leaderboard: {html}\n             {md}")
        return 0

    def cmd_power(a) -> int:
        from .power import compare_run_power, trials_needed, trials_to_distinguish
        from .report import _table
        precision = a.p is not None or a.half_width is not None
        difference = a.p1 is not None or a.p2 is not None
        if sum((precision, difference, a.runs is not None)) != 1:
            p.error('power: choose --p/--half-width, --p1/--p2, or --runs A B')
        try:
            if precision:
                if a.p is None or a.half_width is None:
                    p.error('power: --p and --half-width are required together')
                headers = ['p', 'Wilson 95% half-width', 'n trials']
                rows = [[a.p, a.half_width, trials_needed(a.p, a.half_width)]]
            elif difference:
                if a.p1 is None or a.p2 is None:
                    p.error('power: --p1 and --p2 are required together')
                headers = ['p1', 'p2', 'alpha', 'power', 'n per arm']
                rows = [[a.p1, a.p2, .05, .8, trials_to_distinguish(a.p1, a.p2)]]
            else:
                headers = ['Task', 'A successes/n', 'B successes/n', 'Fisher exact p (unpaired)', 'McNemar exact p (paired by seed)', 'n per arm']
                rows = compare_run_power(*a.runs)
            print(_table(headers, rows)[0])
            if not precision:
                print('Planning: two-sided alpha=0.05, power=0.8; independent equal-sized arms; '
                      'pooled null / unpooled alternative variance, no continuity correction. '
                      'inf means no difference to detect.')
            if a.runs:
                print('Observed differences are exploratory planning inputs, not achieved power. '
                      'Fisher p-values are unadjusted for multiple tasks. Shared-seed paired '
                      'outcomes require a paired analysis.')
        except (ValueError, OSError) as exc:
            p.error(str(exc))
        return 0

    lb = sub.add_parser('leaderboard', help='rank run scorecards by suite')
    lb.add_argument('roots', nargs='+')
    lb.add_argument('--out', required=True)
    lb.set_defaults(fn=cmd_leaderboard)

    pw = sub.add_parser('power', help='precision and two-proportion sample-size planning')
    pw.add_argument('--p', type=float)
    pw.add_argument('--half-width', type=float)
    pw.add_argument('--p1', type=float)
    pw.add_argument('--p2', type=float)
    pw.add_argument('--runs', nargs=2, metavar=('A', 'B'))
    pw.set_defaults(fn=cmd_power)

    a = p.parse_args(argv)
    return a.fn(a)


if __name__ == "__main__":
    raise SystemExit(main())
