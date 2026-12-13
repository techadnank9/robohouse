# NIST task traceability

Source: [NIST Humanoid Robot Baseline Performance Benchmark](https://www.nist.gov/el/intelligent-systems-division-73500/humanoid-robot-baseline-performance-benchmark), as transcribed in [nist_source.md](nist_source.md) on 2026-12-13, including the task-list and apparatus images in `docs/nist/`.

The page describes a **proposal**, with apparatus design still being developed with industry. It publishes **no numeric pass thresholds, apparatus dimensions, or timing limits**. All numbers below are hbench choices, not NIST requirements or a claim of NIST certification. Every baseline and smoke task has `provisional: true` and `params.threshold_source: "provisional (hbench)"`. The source URL traces the task definition, not the threshold.

| NIST category | NIST listed task | hbench task id | Our provisional criterion | What the page / diagram says |
|---|---|---|---|---|
| Mobility | Stairs | `stairs` | Reach a goal 3 m away without falling within 60 s; 4 steps, 0.15 m rise, 0.30 m run | Task list: Stairs; diagram: Climb Stairs |
| Mobility | Ramps | `ramp_traverse` | Traverse a 10° ramp, 2 m long, to a goal 5 m away within 45 s without falling | Task list: Ramps; diagram: Crossing Ramps and Pitch & Roll Ramps |
| Mobility | Curbs | `curb_step` | Traverse a 0.10 m curb to a goal 3 m away within 40 s without falling | Task list and terrain diagram: Curbs |
| Mobility | Step fields | `step_field` | Traverse 0.08 m steps spaced 0.40 m apart to a goal 4 m away within 60 s without falling | Task list: Step fields; diagram: Step Field |
| Manipulation | Turn knobs | not covered | — | Task list and diagram: Turn Knobs |
| Manipulation | Press buttons | `press_buttons` | Press 3 buttons with 0.01 m travel within 30 s | Task list: Press buttons; diagram: Push Buttons at multiple stations |
| Manipulation | Turn valves | `turn_valve` | Turn 90° with 5° tolerance within 40 s | Task list and diagram: Turn Valves |
| Manipulation | Insert/turn keys | not covered | — | Task list: Insert/turn keys; diagram: Turn Keys, with blue/yellow/red/purple key board |
| Manipulation | Use tool | not covered | — | Task list: Use tool; diagram shows a drill on colored targets |
| Manipulation | Insert peg | not covered | — | Task list: Insert peg; diagram: Insert, with peg and X-shaped board |
| Manipulation | Inspect object | not covered | — | Task list: Inspect object; diagram: Inspect, with X board and cups |
| Manipulation | Open cabinets | not covered | — | Task list: Open cabinets; diagram: Open Cabinets & Drawers |
| Manipulation | Open drawers | `open_drawer` | Open drawer by 0.25 m within 40 s | Task list: Open drawers; diagram: Open Cabinets & Drawers |
| Loco-manipulation | Move tote | `move_tote` | Place tote within 0.30 m of target [0, 0.75, 2] m within 60 s; tote mass 2 kg | Task list: Move tote; diagram shows moving a tote between shelves/cabinet |
| Loco-manipulation | Go through door | `go_through_door` | Pass a 0.90 m clear opening and reach a goal 3 m away within 60 s without falling | Task list: Go through door; diagram: Traverse Door, gantry with door |
| Loco-manipulation | Maneuver in confined-space | not covered | — | Task list names the task; stated aim includes whole-body awareness via confined-space manipulation |
| Cognition | Color recognition | not covered (out of scope for v1) | — | Task list: Color recognition |
| Cognition | Multi-task optimization | not covered (out of scope for v1) | — | Task list: Multi-task optimization |
| Cognition | Multi-step task planning | not covered (out of scope for v1) | — | Task list: Multi-step task planning |

Nine of the 19 named tasks map to baseline tasks. `walk_flat` is a tenth, hbench-authored control task: reach a goal 5 m away within 30 s without falling. It is **not a named NIST task**; its source URL records the suite's inspiration only. The apparatus diagram also labels Slip Discs; that label is not an additional task in the 19-item task list and is not covered here.

All covered tasks use provisional common settings: target-zone radius 0.30 m, fall torso-height ratio 0.50 relative to initial torso height, out-of-bounds box from [-3, -0.5, -2] to [3, 4, 8] m, start-position jitter ±2 cm, start-yaw jitter ±2°, and object-position jitter ±2 cm where objects exist. Coordinates are Unity x/y/z, y up. Suite physics step is 0.02 s. These settings must be wired to the corresponding scene hooks; listing a task does not demonstrate a working robot capability. See the YAML files for the executable configuration.

`workshop.yaml` is a template with organizer scene TODOs. Its source is `workshop scene`; entries remain provisional until organizers supply pass criteria and all remaining hbench thresholds have been resolved. Record the organizer criterion reference in `params.threshold_source` before setting an entry to `provisional: false`. Cognition and training are out of scope for v1.
