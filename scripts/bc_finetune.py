"""Native rlkit PPO initialized from BC, with fixed normalization and optional BC anchoring."""
import argparse
import json
from pathlib import Path
import numpy as np
from bc_common import SPEC, environment, torch, write_args
from rlkit.ppo import PPOConfig, PPOTrainer


class Anchor:
    def __init__(self, trainer, paths, weight):
        self.tr, self.weight = trainer, weight
        ds = [np.load(p, allow_pickle=False) for p in paths]
        self.x = torch.from_numpy(np.concatenate([d['state'] for d in ds])).to(trainer.dev)
        self.y = torch.from_numpy(np.concatenate([d['action'] for d in ds])).to(trainer.dev)

    def strength(self):
        return self.weight

    def loss(self):
        idx = torch.randint(len(self.x), (1024,), device=self.tr.dev)
        return self.weight * (self.tr.net.actor(self.tr.norm(self.x[idx]))-self.y[idx]).square().mean()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--init', required=True)
    p.add_argument('--run-dir', required=True)
    p.add_argument('--data', nargs='+')
    p.add_argument('--bc-strength', type=float, default=10.)
    p.add_argument('--iters', type=int, default=20)
    p.add_argument('--envs', type=int, default=8)
    p.add_argument('--rollout', type=int, default=64)
    p.add_argument('--lr', type=float, default=1e-5)
    p.add_argument('--log-std', type=float, default=-3.)
    p.add_argument('--device', default='cpu')
    p.add_argument('--backend', choices=['mujoco_cpu','mjwarp'], default='mujoco_cpu')
    p.add_argument('--seed', type=int, default=20000)
    p.add_argument('--task-spec', default=str(SPEC))
    a = p.parse_args(); torch.manual_seed(a.seed)
    ck = torch.load(a.init, map_location='cpu', weights_only=False)
    cfg = PPOConfig(hidden=tuple(ck['cfg']['hidden']), std_type=ck['cfg']['std_type'], iterations=a.iters,
        rollout=a.rollout, lr=a.lr, lr_max=a.lr, desired_kl=0., entropy_coef=0., obs_noise=False,
        epochs=2, save_every=10, keep_every=10, log_every=1)
    env = environment(a.seed, a.task_spec, a.envs, a.backend, a.device, single=False)
    tr = PPOTrainer(env, cfg, Path(a.run_dir), device=a.device, stats=())
    tr.init_from(Path(a.init))
    with torch.no_grad():
        tr.net.std_param.fill_(a.log_std if cfg.std_type == 'log' else float(np.exp(a.log_std)))
    # Fix input scaling: updating it with early rollout states shifts a pretrained policy's actions.
    tr.norm.update = lambda x: None
    tr.critic_norm.update = lambda x: None
    if a.data: tr.bc = Anchor(tr, a.data, a.bc_strength)
    before = {k:v.clone() for k,v in tr.net.actor.state_dict().items()}
    write_args(a.run_dir, a.task_spec, finetune=vars(a), frozen_normalization=True)
    try:
        ts = tr.train()
        delta = max(float((v-before[k]).abs().max()) for k,v in tr.net.actor.state_dict().items())
        summary = dict(iterations=ts.iteration, env_steps=ts.env_steps, actor_max_parameter_change=delta)
        Path(a.run_dir, 'finetune_summary.json').write_text(json.dumps(summary, indent=2))
        print(json.dumps(summary))
    finally: env.backend.close()

if __name__ == '__main__': main()
