# Dressed Unity scene for G1 drink handovers (render only)

![still](still.jpg)

`g1_mug_handover_real_scene.mp4`: one successful two-arm mug handover (`nist_arena/cup_handover_g1`, seed 42,
episode 0, scripted controller) played back at half speed inside a furnished Unity room with a person. 1080p,
236 frames, rendered in Unity 6 (URP) batch mode by `RealScene.cs`. The renderer does not use Kinema or Domain Randomizer at render time; the motion itself was simulated
with Kinema's environment and exported as body poses. The local project may have those packages installed.

## Drink can handed to a person whose hand moves (latest)

![still](still_can.jpg)

`g1_cola_can_handover_real_scene.mp4`: one successful episode of `nist_arena/can_give_g1` (seed 42, episode 0),
475 frames. The robot lifts a 330 ml can; the person's hand reaches in under it, takes it and draws back.

- The hand's motion is the simulation's: the avatar's right arm is re-solved every frame so her palm follows the
  simulated hand (wrist within 4 cm of its target at full reach, within 1.5 cm otherwise), and she leans in as
  she reaches. The simulated hand is a cupped plate; her fingers do not close on the can.
- The can is modelled to the physics cylinder's size (66 x 122 mm). Its label (`cola_label.png`) is a generic
  design drawn by script; it is not a real brand's artwork.
- Her other arm, her legs and her head are a fixed pose. Furniture has no physics.
- Rebuild: step 3 with two more arguments, `give traj_give`; step 4 with `-realTraj traj_give`; put
  `cola_label.png` at `Assets/Real/Can/label.png`.

## Bottle handed to a seated person

![still](still_bottle.jpg)

`g1_bottle_handover_real_scene.mp4`: one successful episode of `nist_arena/bottle_handover_g1` (seed 42, episode 0):
the robot sets the bottle on the open palm and lets go. In the simulation the palm is a fixed plate; in the render
a seated avatar's hand is posed under that plate's position (the wrist is within 1 cm of its target). The person
does not move, and her knees pass through the table. Rebuild with step 3 given two more arguments,
`to_palm traj_bottle`, and step 4 given `-realTraj traj_bottle`.

## Red cola can clamp handover

![Can handover](still_can.jpg)

`g1_can_handover_real_scene.mp4` replays a successful episode of
`nist_arena/can_handover_g1` (seed 42, episode 0), using
`examples/kinema_shim/g1_can_controller.py`, mode `full`. The generic can has a red
body, a white wave band and silver rims/lid; there is no logo or wordmark. Its
body follows the physics cylinder dimensions: radius 0.045 m, height 0.14 m.
The robot clamps it between both wrists and holds it near the person's hands;
**it does not release the can**. The standing avatar is posed for this render only.

The exporter checks Kinema's actual task success metric and captures the terminal
pose before auto-reset. This can trajectory contains 144 poses at a 0.02 s
simulation interval. Playback at 25 fps is half speed, with opening/final holds.
The can render uses the local project's `KinemaURP_Cinematic` profile when present
(HDR and room-scale shadows), reduced key/fill lighting for the can, plus
synchronous shader warm-up and discarded camera
frames to prevent unfinished materials in the opening frames. Other URP projects
use their assigned profile. Mug and bottle selection remain supported.

From the repository root, with the existing Unity 6000.7.0f1 URP project:

```bash
project="$HOME/Documents/hbench-unity"
# Existing downloads are checksum-checked and reused by this helper.
bash scripts/real_scene_fetch.sh "$project"
cp unity_real_scene/RealScene.cs "$project/Assets/Editor/RealScene.cs"
SCENE2MJCF_CACHE="$PWD/.codex-logs/tmp/kinema-cache" \
  third_party/kinema/kinema-modules/.venv-kinema/bin/python \
  unity_real_scene/export_traj.py "$PWD/nist_arena/can_handover_g1/task.yaml" \
  "$PWD/examples/kinema_shim" "$project/Assets/Real" full traj_can
/Applications/Unity/Hub/Editor/6000.7.0f1/Unity.app/Contents/MacOS/Unity \
  -batchmode -projectPath "$project" -executeMethod RealScene.Render \
  -realTraj traj_can -realOut "$PWD/.codex-logs/real-scene/can-frames" \
  -logFile "$PWD/.codex-logs/real-scene/unity-can-final.log"
ffmpeg -y -framerate 25 -i .codex-logs/real-scene/can-frames/f_%04d.jpg \
  -c:v libx264 -crf 18 -pix_fmt yuv420p -movflags +faststart \
  unity_real_scene/g1_can_handover_real_scene.mp4
cp .codex-logs/real-scene/can-frames/f_0180.jpg unity_real_scene/still_can.jpg
```

For quick previews add `-realFrames 8 -realW 1280 -realH 720` and use a separate
output directory. For a close inspection add `-realShot close`; for a final-pose
still add `-realFrames 1 -realPose final`. The scene is saved as
`Assets/Scenes/RealCanHandover.unity`. Downloaded assets stay outside this checkout;
the fetch manifest records source URLs, licences and SHA-256 hashes.

## What is real and what is not

- The robot motion and the mug's motion are the simulation's, frame for frame. Robot meshes are the MuJoCo
  Menagerie G1's visual meshes.
- Everything else is set dressing with no physics: the room, the furniture, the person. The wooden table is
  stretched to the physics table's size (0.30 x 0.50 x 0.71 m).
- The person is a static posed avatar. In the mug render the robot stops about 20 cm short of her hands.
  In the can render her hands reach toward the clamped can; neither clamp render includes release.
  Only the bottle task releases onto a simulated fixed palm plate.
- The torso brace plates are drawn because they hold the robot up in the simulation.
- The rendered mug handle is a smooth loop; the simulated one is three small boxes.

## Assets (not committed, about 240 MB; downloaded at build time)

| Asset | Source | Licence |
|---|---|---|
| Table, bookshelf, plant, armchair, side table (`small_wooden_table_01`, `wooden_bookshelf_worn`, `potted_plant_02`, `modern_arm_chair_01`, `side_table_01`), floor `wood_floor`, wall normal map `beige_wall_001`, lighting `hotel_room` | Poly Haven (polyhaven.com) | CC0 |
| Person `Female_Adult_01` | Microsoft Rocketbox avatar library (github.com/microsoft/Microsoft-Rocketbox) | MIT |
| Unitree G1 meshes | MuJoCo Menagerie, via Kinema's robot fetch | see Menagerie |

## Rebuild

1. New Unity 6 URP project; put `RealScene.cs` in `Assets/Editor/`.
2. Download the assets above into `Assets/Real/Models/<name>/`, `Assets/Real/Textures/` (`floor_diff`, `floor_nor`,
   `wall_nor`), `Assets/Real/HDRI/room.hdr`, `Assets/Real/Human/` (FBX plus body/head colour and normal, opacity TGA).
3. From `third_party/kinema/kinema-modules`, with Kinema's Python:
   `python export_traj.py <repo>/nist_arena/cup_handover_g1/task.yaml <repo>/examples/kinema_shim <project>/Assets/Real`
   (writes `traj.json` and the G1 meshes as OBJ).
4. `Unity -batchmode -projectPath <project> -executeMethod RealScene.Render -realOut <frames dir>`, then
   `ffmpeg -framerate 25 -i <frames dir>/f_%04d.jpg -c:v libx264 -pix_fmt yuv420p out.mp4`.
   The scene is also saved as `Assets/Scenes/RealHandover.unity`.

Checked: the batch render exits 0 and writes 236 frames; two frames were inspected, and a front view showed the
chest logo unmirrored. Step 2 was done by a throwaway script, so the rebuild steps as written are untested.
