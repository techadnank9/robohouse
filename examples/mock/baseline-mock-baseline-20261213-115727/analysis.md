<!-- model: Qwen/Qwen3-30B-A3B-Instruct-2507 via Nebius AI Studio; temperature 0; inputs: summary stats only -->
> **Synthetic data.** This run used the mock adapter. It exercises the pipeline and says nothing about any real robot or controller.

**Summary**  
The mock humanoid robot achieved an overall success rate of 81% across 10 tasks, with 100 trials total. Mobility tasks showed the most variability, particularly *step_field* (40%) and *stairs* (60%), both with high fall rates. Manipulation tasks (press_buttons, turn_valve, open_drawer) succeeded in all trials, indicating strong performance in non-locomotion tasks.

**Failure modes**  
Failures occurred primarily during mobility tasks: *ramp_traverse* (2 falls), *curb_step* (3 falls), *step_field* (6 falls), *stairs* (4 falls), and *go_through_door* (3 falls). Falls occurred early (e.g., 0.24–1.24s in *step_field*) or mid-task (e.g., 5.28s in *stairs*), suggesting instability during transitions. *move_tote* had one fall at 2.26s, likely during object interaction.

**Statistical caveats**  
Success rates have wide 95% CIs (e.g., *step_field*: 0.17–0.69), reflecting small sample sizes (n=10 per task). Overlapping intervals prevent confident ranking between tasks (e.g., *ramp_traverse* vs. *stairs*). The adapter is "mock", so results are synthetic and do not reflect real-world robot performance.

**Recommended next tests**  
- Run with a real robot adapter to validate if performance gaps persist.  
- Increase trials for high-failure mobility tasks (e.g., *step_field*, *stairs*) to narrow CIs.  
- Analyze fall timing patterns to identify instability triggers during step transitions.
