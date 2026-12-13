<!-- model: Qwen/Qwen3-30B-A3B-Instruct-2507 via Nebius AI Studio; temperature 0; inputs: summary stats only -->
**Summary**  
The robot achieved an overall success rate of 95% (95% CI: 86.1%–97.5%) across 4 manipulation tasks, with 200 total trials. All tasks except *drawer* and *door* succeeded in 100% of trials, while *drawer* had a success rate of 82% (95% CI: 69.2%–90.2%) due to 9 timeouts. No falls were recorded across any trials. The results are reproducible on the same machine and build.

**Failure modes**  
- *Drawer*: Failed in 9 trials due to timeouts (all at 5.0 seconds), indicating the policy struggled with prolonged manipulation.  
- *Door*: Failed in 1 trial due to timeout at 5.0 seconds, suggesting marginal difficulty in completing the motion within the time limit.  
No failures were due to falls or instability.

**Statistical caveats**  
The success rate for *drawer* has a wide 95% CI (69.2%–90.2%) due to a small sample size of 50 trials. The intervals for *lever_latch* and *cabinet* are tight (92.9%–100%), but the provisional nature of all tasks means thresholds were not set by NIST. Overlap in intervals between tasks limits strong comparative claims.

**Recommended next tests**  
- Test *drawer* with a longer timeout (e.g., 10s) to assess if success improves.  
- Run the same controller on a different machine/build to evaluate determinism under hardware/OS variation.  
- Evaluate the policy on a real robot using the same adapter to validate transferability.
