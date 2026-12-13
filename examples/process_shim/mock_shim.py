#!/usr/bin/env python3
"""Runnable stdio bridge. Stdout is reserved exclusively for JSON protocol replies."""
import argparse
import json
import sys
from dataclasses import asdict
from pathlib import Path

# Also works from a source checkout without installing hbench.
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from hbench.adapters.mock import MockAdapter
from hbench.types import TaskConfig


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--controller', default='baseline')
    parser.add_argument('--dt', type=float, default=0.02)
    args = parser.parse_args()
    sim = MockAdapter(controller=args.controller, dt=args.dt)

    def emit(message):
        print(json.dumps(message, allow_nan=False), flush=True)

    try:
        for line in sys.stdin:
            try:
                req = json.loads(line)
                cmd = req['cmd']
                if cmd == 'hello':
                    emit(dict(sim.info(), type='hello'))
                elif cmd == 'close':
                    break
                elif cmd in ('reset', 'run_trial'):
                    sim.reset(TaskConfig(**req['task']), int(req['seed']))
                    if cmd == 'reset':
                        emit(dict(type='step', t=0.0, done=False, torso_h=0.95))
                    else:
                        while not sim.done():
                            sim.step()
                        emit(dict(asdict(sim.result()), type='result'))
                elif cmd == 'step':
                    n = int(req['n'])
                    if n < 1:
                        raise ValueError('n must be positive')
                    if sim.done():
                        emit(dict(asdict(sim.result()), type='result'))
                        continue
                    for _ in range(n):
                        step = sim.step()
                        if sim.done():
                            break
                    emit(dict(type='step', t=step.sim_time_s, torso_h=step.torso_height_m,
                              done=sim.done(), events=step.events))
                    if sim.done():
                        emit(dict(asdict(sim.result()), type='result'))
                else:
                    raise ValueError(f'unknown command: {cmd}')
            except Exception as exc:
                emit(dict(type='error', message=str(exc)))
    finally:
        sim.close()


if __name__ == '__main__':
    main()
