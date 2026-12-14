# Cup handover: PPO learning experiment

This is a provisional hbench training variant, not an official NIST task.
`provisional: true`; `threshold_source: "provisional (hbench)"`.

`props.xml` is byte-identical to `../cup_handover_g1/props.xml`. Action semantics,
reset noise, mug spawn, goal, duration, failure termination, and success are
unchanged. Success still requires the mug origin within 4 cm of the handover
goal and both wrist subtrees touching it for 10 consecutive control steps.

The wrist reach points now use the collision-box centre (`@0.02,0,0`) and target
opposite sides of the mug. Broad exponential reach rewards precede individual
contact, bilateral contact, contact-gated lift, and contact-gated goal rewards.
These stages are simultaneous state-dependent rewards, not a scheduled reset
curriculum. The terminal bonus is 50 after Kinema's dt scaling. Smoothness
penalties are reduced tenfold. Contact bits are appended to observations.

No scripted controller executes during PPO training or neural-policy evaluation.
No Kinema vendor changes or special task plugin are required. This variant has
shown improved reaching in short CPU PPO runs; successful learned pickup has
**not** been established. The learned reward can still plateau at reaching or
clamping on the table. Larger GPU runs are experiments, not a guaranteed fix.

See `.codex-logs/policy_report.md` at the repo root for measurements, commands,
limitations, and the evaluation/checkpoint artifacts. The diagnostic runner is
`scripts/cup_policy_experiment.py`; its `trials.jsonl` files are a diagnostic
schema, not hbench scorecards.
