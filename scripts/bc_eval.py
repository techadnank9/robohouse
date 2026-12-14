"""Closed-loop deterministic neural-policy evaluation; one record per seeded trial."""
import argparse
import json
from pathlib import Path
from bc_common import SPEC, environment, reset, success, torch
from rlkit.runs import load_run


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--run-dir', required=True)
    p.add_argument('--out', required=True)
    p.add_argument('--episodes', type=int, default=50)
    p.add_argument('--seed', type=int, default=10000)
    p.add_argument('--task-spec', default=str(SPEC))
    a = p.parse_args()
    _, _, net, norm = load_run(a.run_dir, cfg=['spec='+json.dumps(str(Path(a.task_spec).resolve()))])
    env = environment(spec=a.task_spec)
    records = []; out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    try:
        with torch.inference_mode(), (out/'trials.jsonl').open('w') as f:
            for i in range(a.episodes):
                obs = reset(env, a.seed+i)
                ret = 0.
                for step in range(env.max_steps):
                    action = net.actor(norm(obs['state']))
                    obs, r, term, trunc, _ = env.step(action)
                    ret += float(r[0])
                    if bool(term[0] | trunc[0]): break
                rec = dict(seed=a.seed+i, success=success(env), steps=step+1, reward=ret)
                records.append(rec); f.write(json.dumps(rec)+'\n'); f.flush()
                if (i+1)%10 == 0: print(json.dumps(dict(trials=i+1, successes=sum(r['success'] for r in records))), flush=True)
        summary = dict(trials=len(records), successes=sum(r['success'] for r in records), args=vars(a))
        (out/'summary.json').write_text(json.dumps(summary, indent=2))
    finally: env.backend.close()

if __name__ == '__main__': main()
