"""Replay a development seed with contact diagnostics and MuJoCo phase renders.

Run with Kinema Python from the repository root. Output is scratch evidence, not
benchmark data; benchmark rates come exclusively from hbench trials.jsonl.
"""
import argparse
import json
import os
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'examples/kinema_shim'))
os.environ.setdefault('SCENE2MJCF_CACHE', str(ROOT / '.codex-logs/tmp/kinema-cache'))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--seed', type=int, default=7)
    parser.add_argument('--mode', choices=['full', 'no_finger_close'], default='full')
    parser.add_argument('--out', type=Path, default=ROOT / '.codex-logs/dex3/preview')
    parser.add_argument('--render', action='store_true')
    args = parser.parse_args()
    import mujoco
    import numpy as np
    import torch
    from taskdef.tasks.registry import make_task
    from warpsim.backends.mujoco_cpu import MujocoCpuBackend
    from warpsim.vecenv import KinemaVecEnv
    from g1_dex3_handover import G1Dex3Handover
    torch.set_num_threads(1)
    args.out.mkdir(parents=True, exist_ok=True)
    task = make_task('spec', spec=str(ROOT / 'nist_arena/can_hand_g1_dex3/task.yaml'))

    class Episode(KinemaVecEnv):
        preserve = False

        def _reset_ids(self, ids):
            if not self.preserve:
                super()._reset_ids(ids)

    backend = MujocoCpuBackend(nthread=1)
    renderer = None
    try:
        env = Episode(task, backend, 1, seed=args.seed, stagger=False)
        env.reset(); env.preserve = True
        m, d = backend.model, backend.data(0)
        ctl = G1Dex3Handover(mujoco, m, args.mode)
        if args.render:
            from PIL import Image
            m.vis.global_.offwidth, m.vis.global_.offheight = 960, 720
            renderer = mujoco.Renderer(m, height=720, width=960)
            cam = mujoco.MjvCamera()
            cam.lookat[:] = [.25, -.18, .95]
            cam.distance, cam.azimuth, cam.elevation = 1.35, 135, -15
        frames, records = [], []
        previous = -1
        for step in range(task.max_episode_steps):
            phase = ctl.phase
            action = ctl.act(d, task.goals['handover'][0].numpy())
            _, _, term, trunc, info = env.step(torch.from_numpy(action)[None])
            fingers, support = ctl.contacts(d)
            success = bool(task.episode_metrics(torch.tensor([0]))['success'][0])
            rec = dict(step=step, phase=ctl.phases[min(phase, 7)],
                       can=d.xpos[ctl.can].tolist(), upright=float(d.xmat[ctl.can][8]),
                       finger_contacts=sorted(fingers), palm_normal_force=support,
                       success=success)
            records.append(rec); frames.append(d.qpos.copy())
            terminal = bool(term[0]) or bool(trunc[0])
            if phase != previous or step % 50 == 0 or terminal:
                print(json.dumps(rec), flush=True)
                if renderer:
                    renderer.update_scene(d, cam)
                    Image.fromarray(renderer.render()).save(args.out / f'{step:04d}_{rec["phase"]}.png')
            previous = phase
            if terminal:
                break
        np.savez_compressed(args.out / 'trajectory.npz', qpos=frames)
        (args.out / 'diagnostics.json').write_text(json.dumps(dict(seed=args.seed, mode=args.mode, records=records), indent=2))
    finally:
        if renderer:
            renderer.close()
        if hasattr(backend, 'stepper'):
            backend.close()


if __name__ == '__main__':
    main()
