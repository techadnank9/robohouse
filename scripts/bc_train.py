"""Fit rlkit's native PPO actor and save a load_run/PPOTrainer-compatible run."""
import argparse
import json
from pathlib import Path
import numpy as np
from bc_common import SPEC, environment, torch, write_args
from rlkit.ppo import PPOConfig, PPOTrainer


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--data', nargs='+', required=True)
    p.add_argument('--run-dir', required=True)
    p.add_argument('--epochs', type=int, default=100)
    p.add_argument('--batch-size', type=int, default=1024)
    p.add_argument('--lr', type=float, default=0.001)
    p.add_argument('--obs-noise', type=float, default=0., help='Gaussian noise in normalized training observations')
    p.add_argument('--seed', type=int, default=42)
    p.add_argument('--init')
    p.add_argument('--transition-weight', type=float, default=1., help='upweight changing actions to resolve unobserved expert dwell timers')
    p.add_argument('--norm-floor', type=float, default=0.1, help='minimum observation standard deviation; prevents amplifying near-constant joints')
    p.add_argument('--log-std', type=float, default=-1.5)
    p.add_argument('--task-spec', default=str(SPEC))
    a = p.parse_args(); torch.manual_seed(a.seed)
    data = [np.load(f, allow_pickle=False) for f in a.data]
    x = torch.from_numpy(np.concatenate([d['state'] for d in data]))
    y = torch.from_numpy(np.concatenate([d['action'] for d in data]))
    env = environment(spec=a.task_spec)
    tr = PPOTrainer(env, PPOConfig(std_type='log', init_std=float(np.exp(a.log_std))), Path(a.run_dir), device='cpu', stats=())
    if a.init:
        tr.load(Path(a.init))
    else:
        tr.norm.update(x)
        tr.norm.var.clamp_(min=a.norm_floor**2)
        tr.critic_norm.load_state_dict(tr.norm.state_dict())
    z = tr.norm(x).detach()
    # Compare consecutive expert labels, not noisy executed last_action.
    prev = torch.roll(y, 1, 0)
    changing = (y-prev).abs().amax(1) > 0.005
    weights = torch.where(changing, a.transition_weight, 1.)
    opt = torch.optim.Adam(tr.net.actor.parameters(), lr=a.lr)
    scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(opt, a.epochs, eta_min=a.lr/20)
    history = []
    for epoch in range(a.epochs):
        total = 0.
        for idx in torch.randperm(len(x)).split(a.batch_size):
            inputs = z[idx]
            if a.obs_noise:
                inputs = inputs + torch.randn_like(inputs)*a.obs_noise
            loss = ((tr.net.actor(inputs)-y[idx]).square().mean(1)*weights[idx]).mean()
            opt.zero_grad(); loss.backward(); opt.step()
            total += float(loss.detach())*len(idx)
        scheduler.step()
        rec = dict(epoch=epoch+1, mse=total/len(x)); history.append(rec)
        if (epoch+1) % 10 == 0: print(json.dumps(rec), flush=True)
    with torch.no_grad(): tr.net.std_param.fill_(a.log_std)
    write_args(a.run_dir, a.task_spec, bc=vars(a))
    tr.save('final')
    Path(a.run_dir, 'bc_history.json').write_text(json.dumps(history, indent=2))
    env.backend.close()

if __name__ == '__main__': main()
