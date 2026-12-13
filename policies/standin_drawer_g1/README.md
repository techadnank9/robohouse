# Trained policy: Unitree G1 opens the stand-in drawer

Policy for `nist_arena/drawer_g1` (`standin_drawer_g1`): PPO, 500 iterations, 64 envs, seed 1, MuJoCo CPU,
trained with Kinema's `rlkit` on an Apple M4 (about 2.5 minutes). 50/50 seeded trials through
`hbench --adapter kinema`; see `nist_arena/README.md` for the full table and caveats (braced torso, right arm
only, unrealistically fast motion).

| File | What it is |
|---|---|
| `policy.onnx` | Actor with observation normalisation included. Input `state`, output `actions` (7 right-arm joint offsets). |
| `policy.kinema.json` | Observation and action layout. |
| `viewer_camera.json` | Camera behind the robot's right shoulder, for Kinema's viewer. |

## Watch it in Unity (Kinema viewer)

The viewer app embeds Kinema, which is pre-release and not public, so the built app is **not** in this repo.
Build it locally from your own copy of Kinema (`third_party/kinema/kinema-modules`, gitignored):

```sh
cd third_party/kinema/kinema-modules
.venv-kinema/bin/pip install -e 05_unity_mujoco_runtime/python
.venv-kinema/bin/python -m policydeploy standalone --run runs/v5_drawer_g1_strong --out /tmp/bundle_drawer_g1 --states 16
cp ../../../policies/standin_drawer_g1/viewer_camera.json /tmp/bundle_drawer_g1/
```

In a Unity 6000.7 project with URP, add to `Packages/manifest.json`: `com.kinema-modules.scene-to-mjcf`,
`com.kinema-modules.render-server` and `com.kinema-modules.policy-runtime` (each `file:` to its `unity/`
folder) and `"com.unity.ai.inference": "2.6.1"`. Set Player > Active Input Handling to **Both** (the viewer
reads the legacy input class). Then:

```sh
Unity -batchmode -quit -projectPath <project> -executeMethod Sky.Kinema.Editor.KinemaStandaloneApp.Build \
  -kinemaBundle /tmp/bundle_drawer_g1 -kinemaOut <project>/Builds/G1Drawer.app
open <project>/Builds/G1Drawer.app
```

`policydeploy standalone` needs the training run directory, which is local to the machine that trained it;
retrain with the command in `nist_arena/README.md` to get one. Checked on macOS: the app ran 6 of 6 episodes
successfully in a 3 second test.
