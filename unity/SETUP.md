# Drop-in Unity harness

This folder is a harness, not a robot/controller or complete Unity project. No training
is performed. Unity physics reproducibility is scoped to the same build and machine.
The Python adapter can be imported without ML-Agents installed.

## Install and wire

1. Use the organizer's Unity version. In Window > Package Manager install
   `com.unity.ml-agents` (or add its package from the matching ML-Agents release).
   Install the **matching** Python `mlagents-envs` release in a compatible Python
   environment: `pip install mlagents-envs`. Release compatibility matters; some
   releases do not support the project's Python version. Also install Unity's
   `com.unity.nuget.newtonsoft-json` package if it is not already a dependency.
2. Copy `unity/Assets/HBench` into the project's `Assets` folder. These scripts use
   the built-in 3D physics engine, not DOTS physics. Unity 2022.2+ uses
   `Physics.simulationMode = SimulationMode.Script`; older versions use the
   conditional `Physics.autoSimulation = false` fallback. ArticulationBody support
   requires Unity 2020.1 or newer. Compile against the project's actual packages.
3. Create an empty **bootstrap scene**, add an empty root GameObject with
   `HBenchBootstrap`, and put that scene first in Build Settings / Build Profiles.
   Add every task scene to the build scene list. Task `scene` must match a unique
   scene name or build scene path. Do not put the robot in the persistent bootstrap.
   The bootstrap and its dummy ML-Agents transport agent survive scene reloads.
4. On the bootstrap set `fixedDt` to the suite's `fixed_dt` (default 0.02). In
   Project Settings > Time set the same Fixed Timestep. In Project Settings >
   Physics enable **Enhanced Determinism**, choose and retain solver iterations,
   and keep gravity, contact settings, collision matrix and physics configuration
   fixed across runs. Tick `enhancedDeterminismConfirmed` on the bootstrap only
   after checking the project setting. This field is an attestation, not a runtime
   toggle; false logs a warning and is recorded in hello. `hello` also reports the
   actual fixed timestep and default solver iterations.
   The validated timestep is frozen at bootstrap initialization; changing the inspector
   value during a trial has no effect. Restart Play mode to change it.
5. In **each task scene**, add exactly one `HBenchSceneBindings` component. Assign:
   - Robot root, torso transform, goal transform and robot name.
   - A MonoBehaviour implementing `IHumanoidController` and a component implementing
     `ITaskSuccess`. Set `successPredicate` to exactly the suite's `task.success`.
   - `torsoMinHeight` as a workshop-specific world-Y threshold, `groundLayers`, and
     **all** colliders that count as feet. Missing foot colliders count as non-foot
     ground contact. Ground layers must not include the robot itself.
   - Optional allowed-bounds collider (trigger). Bounds tests use the root point;
     use a box/convex collider. Leave absent to disable out-of-bounds detection.
   - Optional `recordedObjectTag` (create it in Tags and Layers and tag relevant
     objects). Their full hierarchy paths, including sibling indices, become stable
     unique keys in `final_state.objects`. Keep scene hierarchy ordering stable.
   - Optional capture camera. Goal/target volumes should be triggers, not solid walls.
6. Implement the controller hook below. Add seeded setup components to configure
   apparatus/object placement from `task.params`. `StepJitterSetup` provides planar
   root/object jitter with `start_jitter_m`, `object_jitter_m`, and
   `yaw_jitter_degrees`; the inspector defaults are **provisional**, not NIST limits.
   Articulation roots use `TeleportRoot`. Scene reload restores the baseline pose.
   For joint pose jitter or articulated object setup, implement a custom setup hook.
7. Use `GoalRegionSuccess` for the robot root inside a goal collider, or
   `CarryBoxSuccess` for containment of an object's world bounding box inside a target
   collider. The runner rejects falls before evaluating success on the same tick.
   Carry-box containment is conservative for rotated objects; replace it if the
   workshop has a different acceptance rule. These examples do not assert any NIST
   standard. More complex tasks must implement their own success/failure component.

## Controller integration hook (required)

```csharp
public sealed class WorkshopController : UnityEngine.MonoBehaviour, HBench.IHumanoidController
{
    public string Name => "workshop-controller-v1";
    public string Checksum => "REPLACE_WITH_MODEL_OR_CONTROLLER_ARTIFACT_SHA256";
    public void Init(int seed) { /* reset policy memory, RNG and joint targets */ }
    public void Tick(float dt) { /* evaluate local controller/inference and apply drives */ }
}
```

`Tick(dt)` runs **before** every manual physics step. It must synchronously evaluate
and apply the real controller, including any local inference, once. Put robot agents
in `HeuristicOnly` or `InferenceOnly`, and adapt their control code into this hook.
A BehaviorType setting alone does not tick a policy inside the fast loop. Do not
recursively call `Academy.EnvironmentStep()` from the hook: the bootstrap owns it.
Do not depend on `Update`, `FixedUpdate`, coroutines, wall clock, `Time.time`, or
DecisionRequester for simulation-time control. Manual `Physics.Simulate` does not
invoke `FixedUpdate`; normal engine callbacks may still run between trials/exchanges,
so disable their duplicate control paths while benchmarking. Use the supplied `dt`
and a controller-local elapsed time. Port animation/root-motion stepping if needed.
Python sends zeros only for any remote behavior needing an action; the dummy
`HBenchTransport` consumes its action without touching the robot.

Setup components execute in stable hierarchy/type order. `UnityEngine.Random` is
seeded before scene loading and again before setup; each setup receives a shared
`System.Random(seed)`. Seed any third-party/native RNGs yourself. Scene scripts that
randomize during Start or async loading need to be moved into the setup hook.
Controller `Checksum` must identify the actual model/controller artifact; the harness
cannot infer it. Robot geometry, model assets and project settings also matter to
reproducibility and are not covered by hashing only the executable.

## Editor connection

Open the bootstrap scene. Start Python waiting for the Editor, then press Play:

```python
from hbench.adapters.unity import UnityAdapter
from hbench.types import TaskConfig

a = UnityAdapter(build_path=None, port=5004, mode="trial", wall_timeout_s=120)
try:
    task = TaskConfig("walk", "mobility", "WorkshopWalk", 30,
                      "reached_goal_without_fall", "workshop scene")
    a.reset(task, seed=123)
    while not a.done():
        a.step()
    print(a.result())
    print(a.info())
finally:
    a.close()
```

Default `mode="trial"` sends reset (scene reload + setup), then one `run_trial`
command on the first `step()`. Unity loops `Tick` + `Physics.Simulate` internally,
queues a result, and returns it through the next communicator exchange. Usually this
is one Python step; initial handshake/package scheduling can require another exchange,
so always use the done loop. Subsequent steps never resend `run_trial`.
`mode="step"` sends one `step` command per Python call; status messages reflect the
latest delivered simulation state. Do not switch modes halfway through a trial.

The JSON side-channel UUID is `9ccfcba2-26b1-4d94-a6ac-97d18095d234` on both
sides. `step` includes numeric `t` and `torso_h`, plus `events` as a list of new
event-name strings. `result.events` instead contains `{t, type}` objects. A reset
emits an initial step; a terminal step precedes its result. Newtonsoft.Json is
required for nested dictionaries/arrays; do not replace it with `JsonUtility`.
Non-finite simulation numbers produce an `error` instead of JSON string values.

Wall timeout covers reset plus trial exchanges (default 120 seconds), including
blocked transport calls, independently of simulated `timeout_s`. Increase it for slow
CPU inference/video. A timeout raises and poisons the adapter; recreate it before
another trial. The benchmark runner can record the exception as `crash`. Editor
shutdown after a timeout may need to be manual. Errors in hooks are sent as `error`
messages and raise in Python, rather than silently reporting a task failure.

## Linux standalone / headless

Install Unity's Linux build support module. In Build Settings / Build Profiles select
Linux x86_64 Standalone, bootstrap scene first, then build e.g.
`Build/HBench.x86_64`. For batch building, the organizer must supply a project-specific
Editor build method; invoke that method with `-batchmode -nographics -quit -buildTarget
Linux64 -executeMethod YourBuildMethod`. There is no universal build-method name.

Use `UnityAdapter(build_path="/absolute/Build/HBench.x86_64", no_graphics=True)`.
ML-Agents launches the executable with `-batchmode -nographics` and communication
arguments. For manual diagnostics the equivalent executable invocation is:

```sh
./Build/HBench.x86_64 -batchmode -nographics -logFile unity.log
```

That diagnostic invocation alone does not establish a Python connection; normally
let `UnityEnvironment` launch the build and supply its port arguments. Hashing requires
the actual executable path, not a build directory or extension-less alias. Preserve
the accompanying `_Data` directory and libraries when moving the executable.

## Video and metrics

Set `capture_video=True, video_dir="..."`; the adapter requests a unique absolute
PNG folder and disables `no_graphics` for that build. A headless Linux graphics capture
may require Xvfb/GPU support; a Dedicated Server build cannot render frames. The
provided capture hook uses built-in-pipeline `Camera.Render`; adapt it to render
requests for URP/HDRP. Set `HBenchFrameCapture.fps` (default 30); if changing it also
pass the same FPS to `stitch_video` or adjust the adapter's encoder call. The loop
captures at simulated times, repeating frames when FPS exceeds physics frequency.

After `result()`, Python invokes local `ffmpeg` if available to create an adjacent MP4.
Otherwise `video_path` points to the retained PNG folder. Both processes must see the
same filesystem. PNGs are intentionally retained even after encoding.

- Events: task_start, task_success, fall, timeout, out_of_bounds, crash, task_failed.
- Trace: root world pose at 10 Hz (nearest physics tick), plus initial/final sample.
- Final state: root xyz/quaternion + articulation joint positions (stable hierarchy
  order), and tagged object poses, rounded to four decimals.
- Falls: trial stops on first fall, so count is 0 or 1. Torso threshold OR non-foot
  ground contact counts; ground sensors attach to owning bodies.
- Distance: 3D root path length. Path deviation: mean per-tick 3D distance to the
  finite start-to-goal segment. Assign goal explicitly; otherwise it is start.
- Energy proxy: sum `abs(jointForce * jointVelocity) * dt` per articulation degree
  of freedom (revolute torque/angular speed or prismatic force/linear speed).
  Without articulations, sum absolute local joint rotation changes in radians.
  This is a proxy, not measured electrical energy; verify API force semantics for
  the controller/Unity version before comparing across robots.

## Questions to answer about the workshop project

- [ ] Unity version, ML-Agents release, Python compatibility, target OS/architecture?
- [ ] Built-in physics vs DOTS; Rigidbody vs ArticulationBody; solver settings?
- [ ] Robot root, torso, feet, ground layers, units, gravity and safe fall threshold?
- [ ] Controller component/model, its checksum, tick API, recurrent state and RNG reset?
- [ ] Does inference depend on Academy ticks, FixedUpdate, animation or async GPU work?
- [ ] Scene names/build indices, initial poses, randomization and task parameter keys?
- [ ] Actual success/failure predicates, goal/target regions and permitted bounds?
- [ ] Which objects must be included in deterministic state hashing?
- [ ] Camera/render pipeline, graphics availability and desired capture FPS?
- [ ] Fixed timestep, simulation timeout and realistic wall timeout?
- [ ] Enhanced Determinism enabled; same machine/build available for reruns?

## Verification and upstream references

Python protocol tests: `.venv/bin/python -m pytest -q tests/test_unity_adapter.py`.
The real-channel test skips when ML-Agents is absent. No Unity project, scenes or
controller are bundled, so C# compilation and full Editor/build trials must be checked
in the organizer's project. Smoke test both modes, two consecutive identical seeds,
a deliberate fall, timeout, missing scene, disconnected process and a captured video.
Check Unity 2022.3 LTS and Unity 6 (6000.x) with the selected ML-Agents 3.x package.
Regression cases for the script review: missing/invalid reset seed returns `error`
and allows another reset; disabled goal/carried colliders cannot succeed; invalid or
overflowing timeout/timestep combinations fail; non-finite metrics return `error`;
terminal step events are strings and result events remain objects. Also check invalid
bootstrap configuration followed by teardown does not overwrite global physics settings.
These C# cases require the Editor/build; the Python tests alone do not validate them.

- [ML-Agents low-level Python API](https://github.com/Unity-Technologies/ml-agents/blob/develop/com.unity.ml-agents/Documentation~/Python-LLAPI-Documentation.md)
- [Unity Physics.Simulate](https://docs.unity.com/en-us/engine/6000.0/script-reference/unityengine/physics/simulate)

## Editor-free C# compile check

Run `ci/csharp-check/check.sh` from the repository root with .NET 8 installed at
`~/.dotnet/dotnet`. It compiles all HBench scripts against NuGet
`RocketModFix.UnityEngine.Redist` 2022.3.62.3 and Newtonsoft.Json 13.0.3, using pinned
ML-Agents side-channel/action source plus signature-only Academy/Agent/policy/sensor
stubs. The check passes with zero errors; no script fixes were needed. See
[`ci/csharp-check/README.md`](../ci/csharp-check/README.md) for exact source coverage.
This checks the Unity 2022.3 branch; serialization, scene wiring, native execution,
package compatibility and Unity 6 still require the actual Editor/build.
