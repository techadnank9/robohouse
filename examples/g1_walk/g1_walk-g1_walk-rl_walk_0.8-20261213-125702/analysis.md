<!-- model: Qwen/Qwen3-30B-A3B-Instruct-2507 via Nebius AI Studio; temperature 0; inputs: summary stats only -->
**Summary**  
The unitree_g1 12-dof robot achieved an overall success rate of 86.5% across 5 mobility tasks, with 200 trials. It succeeded on flat walking and ramp traversal (100% success), but struggled with curb stepping (70%) and step field navigation (72.5%), with falls occurring primarily during these tasks. The controller demonstrated robustness under push perturbations (90% success), though minor out-of-bounds failures were observed.

**Failure modes**  
Curb stepping failed in 12 trials (30% failure rate), with falls occurring between 2.6 and 3.3 seconds into the task. Step field navigation failed in 11 trials (27.5%), with falls at 2.96–6.42 seconds and one out-of-bounds. Walk push had 4 failures (10%), including 1 fall and 3 out-of-bounds, all occurring after ~3.5–4.4 seconds. No falls occurred during flat walking or ramp traversal.

**Statistical caveats**  
All success rates are based on *n* = 40 trials per task, with 95% confidence intervals that are wide (e.g., curb step: 54.6%–81.9%). Overlapping intervals between curb step and step field suggest no statistically significant difference. The adapter is "g1_walk", a synthetic environment; results do not reflect real-world performance.

**Recommended next tests**  
- Test on a physical unitree_g1 to validate transfer from simulation.  
- Increase trial count for curb step and step field to narrow confidence intervals.  
- Evaluate controller robustness under higher push magnitudes or uneven terrain.
