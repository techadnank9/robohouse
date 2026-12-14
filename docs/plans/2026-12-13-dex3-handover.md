# Dex3 handover implementation plan

Goal: a physical right-hand side grasp, upright carry, supported release and retract.
Architecture: new declarative task uses the colliding Dex3 model and unchanged brace. A standalone pose-IK controller commands right arm and fingers; the existing compliant receiving palm takes the load. No object weld or pose overrides.
Tech stack: Kinema taskdef, MuJoCo CPU, NumPy IK, hbench.

1. Inspect hand geometry, actuator bounds and contact semantics; run baseline tests.
2. Create nist_arena/can_hand_g1_dex3/{task.yaml,props.xml}; require upright, palm contact and no robot contact for 25 steps.
3. Build examples/kinema_shim/g1_dex3_handover.py; inspect grasp/carry/present/release renders and contact forces; iterate on a development seed.
4. Register script in kinema_shim.py and dex3 in scripts/unity_live.py. Add integration checks for success and release safety.
5. Run 50 matched seeds full/no_finger_close, save under examples/g1_dex3_can_handover, full verify, compute Wilson intervals from trials.jsonl.
6. Document measured results and limitations in docs/G1_DEX3_HANDOVER.md and .codex-logs/dex3_report.md; update worklog/handoff; run tests. Optional dressed-room trajectory only if successful. No commits or pushes.
