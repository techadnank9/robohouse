<!-- model: Qwen/Qwen3-30B-A3B-Instruct-2507 via Nebius AI Studio; temperature 0; inputs: summary stats only -->
**Summary**  
The unitree_g1 12-dof robot achieved an overall success rate of 79% across five mobility tasks using the `rl_walk_0.5` controller, with 95% confidence bounds of [0.657, 0.872]. The robot succeeded on flat walking (100% success) and ramp traversal (87.5%), but struggled with curb stepping (47.5%) and step field navigation (82.5%). Failure analysis shows falls dominate in curb step and step field tasks, with most occurring early in execution.

**Failure modes**  
- **Curb step**: 21 falls (52.5% of trials), all occurring between 3.8 and 4.8 seconds into the task.  
- **Step field**: 7 falls, primarily in the first 4 seconds (median: 3.1 s), with 12% of trials failing due to out-of-bounds.  
- **Ramp traverse**: 4 out-of-bounds and 1 timeout, all after ~14–15 seconds.  
- **Walk push**: 8 out-of-bounds and 1 fall, with failures concentrated between 3.5–7 seconds.  

**Statistical caveats**  
Each task has only 40 trials (n=40), resulting in wide 95% CIs (e.g., ±14.6% for curb step). Overlapping intervals prevent confident comparisons between tasks. All thresholds are provisional, not NIST-defined.

**Recommended next tests**  
- Increase trials to n=100 per task to tighten confidence intervals.  
- Test controller robustness under perturbations (e.g., lateral pushes) during curb step and step field.  
- Evaluate controller performance on a physical robot to assess real-world generalization, given the mock adapter.
