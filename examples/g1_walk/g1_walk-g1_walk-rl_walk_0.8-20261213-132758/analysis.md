<!-- model: Qwen/Qwen3-30B-A3B-Instruct-2507 via Nebius AI Studio; temperature 0; inputs: summary stats only -->
**Summary**  
The RL controller `rl_walk_0.8` achieved an overall success rate of 86.5% across 5 mobility tasks, with 200 trials. It succeeded on flat walking and ramp traversal (100% success), but struggled with curb stepping (70%) and step field navigation (72.5%), primarily due to falls. Walk push showed strong performance (90%) with minimal failures.

**Failure modes**  
- *Curb step*: 12 falls occurred, mostly between 2.6–3.3 seconds into the task.  
- *Step field*: 10 falls and 1 out-of-bounds failure; falls occurred between 2.96–6.42 seconds, with one late failure at 6.42 s.  
- *Walk push*: 1 fall and 3 out-of-bounds failures, all within 3.46–4.36 seconds.  

**Statistical caveats**  
All success rates are based on *n* = 40 trials per task, with wide 95% CIs (e.g., curb step: 54.6%–81.9%). Overlapping intervals prevent confident ranking between tasks. The adapter is "mock" (g1_walk), so results are synthetic and do not reflect real-robot performance.

**Recommended next tests**  
- Test with a real robot using the same controller to validate transferability.  
- Run additional trials (e.g., *n* ≥ 100) to narrow confidence intervals and detect subtle differences.  
- Evaluate controller robustness under perturbations (e.g., variable step heights, uneven terrain) to improve generalization.
