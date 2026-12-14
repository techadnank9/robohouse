# Unity-rendered video and Domain Randomizer dataset (Lane A)

Both run on macOS (Apple M4) with Unity 6000.7.0f1 and URP 17.7.0. Kinema and Domain Randomizer are pre-release
and are not in this repo; get them as described in the main README. Rendered images and video are **not
committed**: the early-access terms ask us to check with the Ultimate Bots team before publishing screenshots
or video. Everything here is the recipe, our own code and the text outputs.

## 1. Video from Kinema's render server (module 6)

Python steps the physics and the policy; a Unity player draws each frame with URP shading.

```sh
# once: a Unity project with the Kinema scene-to-mjcf, render-server and policy-runtime packages + URP
Unity -batchmode -quit -projectPath <project> -executeMethod Sky.Kinema.Editor.Urp.KinemaUrpSetup.EnsureFromCommandLine
Unity -batchmode -quit -projectPath <project> -executeMethod Sky.Kinema.Editor.KinemaBuild.BuildPlayer \
  -kinemaOut <project>/Builds/Render/KinemaRender.app

cd third_party/kinema/kinema-modules
.venv-kinema/bin/pip install -e "06_unity_render_server/python[video]"      # needs ffmpeg on PATH
.venv-kinema/bin/python -m renderlink video --run runs/v5_drawer_g1_strong --out g1_drawer_urp.mp4 \
  --seconds 8 --shading urp --size 1280x720 \
  --player <project>/Builds/Render/KinemaRender.app/Contents/MacOS/KinemaRender
```

On macOS `--player` must be the executable inside the `.app`; passing the `.app` folder fails with
`PermissionError`.

Result: 400 frames at 50 fps (8 s, 1280x720, 1.6 MB) of the braced Unitree G1 opening the stand-in drawer with
the 500-iteration policy; 18 episodes end inside the 8 seconds. Known weak point: the default camera looks from
the front, so the cabinet hides the hand; `renderlink video` offers no free camera for this task.

## 2. Labelled dataset from Domain Randomizer

`unity/Assets/HBenchArena/Editor/StandinDrDataset.cs` builds a Domain Randomizer scenario around the same
drawer station the Kinema task uses (made static). Each iteration draws:

| Randomized | Range |
|---|---|
| Drawer opening | 0 to 0.20 m along the slide (closed to the task's open goal) |
| Light | intensity 0.6 to 1.5, pitch 35 to 75 deg, any yaw |
| Camera | about where a head camera would be; position jitter 8 / 6 / 10 cm, up to 4 deg, field of view 50 to 60 deg |
| Colour of carcass and front panel | requested, but the images show almost no colour change (see below) |

Labels: `carcass`, `drawer_front`, `pull_bar`. Outputs: YOLO boxes, instance and semantic segmentation, depth,
camera poses, statistics.

```sh
Unity -batchmode -quit -projectPath <project> -executeMethod StandinDrDataset.BuildAndSave
Unity -batchmode -projectPath <project> -executeMethod DomainRandomizer.DomainRandomizerBatch.RunFromArgs \
  -drScene Assets/Scenes/StandinDrawerDR.unity -drSeed 7 -drIterations 40 -drOutDir <folder> -drTimeoutSeconds 240
```

Result (seed 7): exit code 0, 40 frames at 640x480, all three classes labelled in every frame (120 instances),
split 32 / 4 / 4. The text outputs are in `examples/dr_drawer_dataset/` (`statistics.txt`, `classes.txt`,
`class_map.json`, and the 40 YOLO label files).

Limits:
- **This is not connected to a policy.** Our policies read simulator state, not images. The dataset is the
  input a perception model would need (find the pull bar, estimate how far the drawer is open); no such model
  was trained.
- The colour randomizer had almost no visible effect on the labelled parts; we did not find out why.
- No robot is in the images. The station is our stand-in, not the official arena.
- 40 frames shows the pipeline works; it is far too few to train on.

## 3. Unity-rendered video of the scripted G1 can handover

`scripts/render_g1_can_handover_unity.py` steps the can handover task with the scripted controller in Python and
sends each frame's body poses to the same Unity render player (URP shading, camera in front of the table).

```sh
cd third_party/kinema/kinema-modules
RENDERLINK_PLAYER=<project>/Builds/Render/KinemaRender.app/Contents/MacOS/KinemaRender \
  .venv-kinema/bin/python ../../../scripts/render_g1_can_handover_unity.py \
  ../../../nist_arena/can_handover_g1/task.yaml g1_can_handover_unity.mp4 12 42
```

Result: 600 frames (12 s at 50 fps, 1280x720, 1.5 MB); two episodes end inside the 12 seconds. A checked frame
shows the G1 holding the can at the handover marker. The video is not committed, for the same reason as above.
