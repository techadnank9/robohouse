<!-- model: Qwen/Qwen3-30B-A3B-Instruct-2507 via Nebius AI Studio; temperature 0; inputs: summary stats only -->
**Summary**  
The unitree_g1 12-dof robot achieved an overall success rate of 79% across five mobility tasks, with a 95% confidence interval of [0.657, 0.872]. The controller succeeded on flat walking (100%) and ramp traversal (87.5%), but struggled with curb stepping (47.5%) and step field navigation (82.5%). Failure analysis shows falls dominate in curb stepping and step field tasks, with most occurring early in execution.

**Failure modes**  
- *curb_step*: Failed in 21 trials, all due to falls; 19 of 21 occurred between 3.8 and 4.8 seconds into the task.  
- *step_field*: 7 falls occurred, primarily in the first 4 seconds (median failure time: 3.1 s).  
- *ramp_traverse*: 4 out-of-bounds and 1 timeout; failures occurred near task completion (median: 14.9 s).  
- *walk_push*: 8 out-of-bounds and 1 fall; failures occurred between 3.5 and 6.9 s.  

**Statistical caveats**  
All success rates are based on *n* = 40 trials per task, with wide confidence intervals (e.g., curb_step: [0.329, 0.625]). Overlapping intervals prevent definitive comparisons between tasks. All thresholds are provisional and not NIST-defined.

**Recommended next tests**  
- Repeat curb_step with modified step height or foothold policy to reduce fall rate.  
- Test controller robustness under perturbations (e.g., lateral pushes) in walk_push.  
- Evaluate performance on a different hardware build or OS to assess determinism limits.
