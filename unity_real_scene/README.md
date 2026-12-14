# Dressed Unity scene for the G1 mug handover (render only)

![still](still.jpg)

`g1_mug_handover_real_scene.mp4`: one successful two-arm mug handover (`nist_arena/cup_handover_g1`, seed 42,
episode 0, scripted controller) played back at half speed inside a furnished Unity room with a person. 1080p,
236 frames, rendered in Unity 6 (URP) batch mode by `RealScene.cs`. No Kinema or Domain Randomizer package is in
this Unity project; the motion itself was simulated with Kinema's environment and exported as body poses.

## Bottle handed to a seated person

![still](still_bottle.jpg)

`g1_bottle_handover_real_scene.mp4`: one successful episode of `nist_arena/bottle_handover_g1` (seed 42, episode 0):
the robot sets the bottle on the open palm and lets go. In the simulation the palm is a fixed plate; in the render
a seated avatar's hand is posed under that plate's position (the wrist is within 1 cm of its target). The person
does not move, and her knees pass through the table. Rebuild with step 3 given two more arguments,
`to_palm traj_bottle`, and step 4 given `-realTraj traj_bottle`.

## What is real and what is not

- The robot motion and the mug's motion are the simulation's, frame for frame. Robot meshes are the MuJoCo
  Menagerie G1's visual meshes.
- Everything else is set dressing with no physics: the room, the furniture, the person. The wooden table is
  stretched to the physics table's size (0.30 x 0.50 x 0.71 m).
- The person is a static posed avatar. Nothing is handed over: the robot stops with the mug about 20 cm short of
  her hands, and there is no release.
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
