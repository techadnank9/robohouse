"""Write an hbench suite pointing at a native BC/PPO run (no scripted fallback)."""
import argparse
from pathlib import Path
import yaml
from bc_common import ROOT, SPEC


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--run-dir', required=True)
    p.add_argument('--out', required=True)
    a = p.parse_args()
    run = Path(a.run_dir).resolve()
    if not (run/'args.json').is_file() or not (run/'ckpt/final.pt').is_file():
        p.error('run must contain args.json and ckpt/final.pt')
    suite = yaml.safe_load((ROOT/'suites/g1_cup_handover.yaml').read_text())
    suite['suite'] = 'g1_cup_handover_learned'
    suite['controller'] = 'rlkit_bc_ppo'
    suite['tasks'][0]['params'] = dict(task_spec=str(SPEC), run_dir=str(run), threshold_source='provisional (hbench)')
    out = Path(a.out); out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(yaml.safe_dump(suite, sort_keys=False))

if __name__ == '__main__': main()
