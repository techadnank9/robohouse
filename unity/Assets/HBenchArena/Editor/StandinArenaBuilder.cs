// hbench-built stand-in, NOT the official NIST arena.
// Menu: HBench > Build Stand-in Arena (Panda). Batch: -executeMethod StandinArenaBuilder.BuildAndSave
// Builds Kinema task roots, one scene each, for two robots:
//   Panda arm:   StandinDrawer.unity (DrawerTask),   StandinLever.unity (LeverTask)
//   Unitree G1:  StandinDrawerG1.unity (DrawerTask), StandinLeverG1.unity (LeverTask)
// Drawer: ConfigurableJoint with only xMotion free (-> MuJoCo slide), pull bar in front, front panel shrouded
//         so the bar is the only part that can be pulled.
// Lever:  spring-return lever on a HingeJoint (-> MuJoCo hinge).
// Each root carries a KinemaTaskAuthoring, so Kinema's exporter writes props.xml + task.yaml directly.
//
// Kinema axes: MuJoCo (x, y, z) = Unity (x, z, y). The robot stands at the origin and faces Unity +X; Unity Y is
// height. Every dimension, spring, limit and pass threshold here is ours (provisional).
using System.Collections.Generic;
using System.Linq;
using Sky.Kinema.Authoring;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;

public static class StandinArenaBuilder
{
    // Success uses the form scripts/check_arena_export.py verifies: distance to a fixed goal point below a tolerance.
    public const float Tolerance = 0.03f;         // pass: within 3 cm of the goal point, held 10 control steps
    public const float LeverGoalDegrees = 40f;    // lever goal: press point where it is at 40 deg; travel stops at 50

    /// <summary>What differs between robots: who acts, with what, and where the apparatus stands.</summary>
    public class Rig
    {
        public string robot, hand, robotRoot, handGroup, keyframe, suffix;
        public string[] actuators;
        public float actionScale, jointNoise;
        public Vector3 drawerBar;      // Unity position of the pull bar centre when closed
        public float drawerOpen;       // goal: metres the bar is pulled out; travel stops 2 cm further
        public Vector3 leverPress;     // Unity position of the lever's press point at rest
        public string fallBody;        // body whose height marks a fall when it drops below fallHeight (empty = none)
        public float fallHeight;
        public bool torsoBrace;        // static plates in front of and behind the torso (a stand-in for a safety gantry)
    }

    public static readonly Rig Panda = new()
    {
        robot = "panda", hand = "body:hand@0,0,0.1034", robotRoot = "subtree:link0", handGroup = "subtree:hand",
        keyframe = "home", suffix = "",
        actuators = Enumerable.Range(1, 7).Select(i => $"actuator{i}").ToArray(),
        actionScale = 0.25f, jointNoise = 0.1f,
        drawerBar = new Vector3(0.56f, 0.35f, 0f), drawerOpen = 0.20f,
        leverPress = new Vector3(0.59f, 0.40f, 0.05f),
        fallBody = "",
    };

    // Unitree G1 (29 DoF, no hands) standing at the origin. Only the right arm is actuated; every other joint
    // holds the 'stand' keyframe on its position servo. A dropped pelvis is penalised every step.
    public static readonly Rig G1 = new()
    {
        robot = "g1", hand = "body:right_wrist_yaw_link@0.05,0,0", robotRoot = "subtree:pelvis",
        handGroup = "subtree:right_wrist_yaw_link", keyframe = "stand", suffix = "G1",
        actuators = new[]
        {
            "right_shoulder_pitch_joint", "right_shoulder_roll_joint", "right_shoulder_yaw_joint",
            "right_elbow_joint", "right_wrist_roll_joint", "right_wrist_pitch_joint", "right_wrist_yaw_joint",
        },
        // position_offset actions are offsets from the keyframe, so the scale bounds the reach: at 0.8 rad the
        // right hand covers roughly x -0.4..0.35, z 0.66..1.2 (sampled), and the stations sit inside that.
        actionScale = 0.8f, jointNoise = 0.05f,
        drawerBar = new Vector3(0.26f, 0.85f, -0.15f), drawerOpen = 0.12f,
        leverPress = new Vector3(0.28f, 0.90f, -0.15f),
        fallBody = "body:pelvis", fallHeight = 0.6f, torsoBrace = true,
    };

    [MenuItem("HBench/Build Stand-in Arena (Panda)")]
    public static void BuildPanda() => Selection.objects = new Object[] { BuildDrawerTask(Panda), BuildLeverTask(Panda) };

    [MenuItem("HBench/Build Stand-in Arena (Unitree G1)")]
    public static void BuildG1() => Selection.objects = new Object[] { BuildDrawerTask(G1), BuildLeverTask(G1) };

    // Batch entry point. Writes one scene per task and robot so each exports alone.
    public static void BuildAndSave()
    {
        System.IO.Directory.CreateDirectory("Assets/Scenes");
        foreach (var rig in new[] { Panda, G1 })
        {
            EditorSceneManager.NewScene(NewSceneSetup.DefaultGameObjects, NewSceneMode.Single);
            BuildDrawerTask(rig);
            EditorSceneManager.SaveScene(EditorSceneManager.GetActiveScene(), $"Assets/Scenes/StandinDrawer{rig.suffix}.unity");
            EditorSceneManager.NewScene(NewSceneSetup.DefaultGameObjects, NewSceneMode.Single);
            BuildLeverTask(rig);
            EditorSceneManager.SaveScene(EditorSceneManager.GetActiveScene(), $"Assets/Scenes/StandinLever{rig.suffix}.unity");
        }
        Debug.Log("HBENCH_STANDIN_SAVED StandinDrawer, StandinLever, StandinDrawerG1, StandinLeverG1");
    }

    static GameObject Box(string name, Transform parent, Vector3 localPos, Vector3 size, Color color)
    {
        var go = GameObject.CreatePrimitive(PrimitiveType.Cube);   // comes with a BoxCollider and a renderer
        go.name = name;
        go.transform.SetParent(parent, false);
        go.transform.localPosition = localPos;
        go.transform.localScale = size;
        var renderer = go.GetComponent<Renderer>();
        renderer.sharedMaterial = new Material(renderer.sharedMaterial) { color = color };
        return go;
    }

    static KinemaTaskAuthoring Task(GameObject root, Rig rig, string name, float seconds)
    {
        var task = root.AddComponent<KinemaTaskAuthoring>();
        task.taskName = name;
        task.robot = rig.robot;
        task.controlDt = 0.02f;
        task.episodeSeconds = seconds;
        task.actionKind = KinemaActionKind.PositionOffset;
        task.actuators = rig.actuators;
        task.actionScale = rig.actionScale;
        task.keyframe = rig.keyframe;
        task.jointNoise = rig.jointNoise;        // seeded starts differ through the reset joint noise
        return task;
    }

    // The G1 has no balance controller here: it only holds its standing pose, and swinging one arm tips it over.
    // Two static plates, 5 mm in front of and behind the torso, keep it upright the way a safety gantry would.
    static void AddTorsoBrace(GameObject root, Rig rig)
    {
        if (!rig.torsoBrace)
            return;
        var steel = new Color(0.55f, 0.55f, 0.6f);
        Box("brace_front", root.transform, new Vector3(0.094f, 0.93f, 0f), new Vector3(0.016f, 0.16f, 0.20f), steel);
        Box("brace_back", root.transform, new Vector3(-0.086f, 0.93f, 0f), new Vector3(0.016f, 0.16f, 0.20f), steel);
    }

    // A fall is penalised on every step instead of ending the episode. Per-step reward is negative at rest, so
    // ending the episode early would make falling over the best strategy; a fallen robot then simply times out.
    static void AddFallPenalty(KinemaTaskAuthoring task, Rig rig)
    {
        if (string.IsNullOrEmpty(rig.fallBody))
            return;
        task.quantities.Add(new KinemaQuantity { name = "base_height", kind = KinemaQuantityKind.Height, a = rig.fallBody });
        task.rewards.Add(new KinemaRewardTerm
        {
            kind = KinemaRewardKind.Expression, expression = $"base_height < {rig.fallHeight:0.##}", weight = -50f,
        });
    }

    static string Name(Rig rig, string task) => $"standin_{task}" + (rig.suffix == "" ? "" : "_" + rig.suffix.ToLowerInvariant());

    public static GameObject BuildDrawerTask(Rig rig)
    {
        var wood = new Color(0.6f, 0.45f, 0.3f);
        var dark = new Color(0.15f, 0.15f, 0.15f);
        var frame = new Color(0.45f, 0.35f, 0.25f);
        var root = new GameObject("DrawerTask");
        Undo.RegisterCreatedObjectUndo(root, "Build Stand-in Arena");
        var bar = rig.drawerBar;

        // Static carcass (colliders without a Rigidbody -> static world geoms). It sits 1 mm behind the front
        // panel, and a hood, sill and two cheeks shroud the panel's edges, so nothing but the bar can be pulled.
        var carcass = new GameObject("carcass");
        carcass.transform.SetParent(root.transform, false);
        carcass.transform.position = bar;
        Box("carcass_body", carcass.transform, new Vector3(0.241f, 0f, 0f), new Vector3(0.30f, 0.20f, 0.44f), frame);
        Box("carcass_hood", carcass.transform, new Vector3(0.16f, 0.092f, 0f), new Vector3(0.18f, 0.016f, 0.44f), frame);
        Box("carcass_sill", carcass.transform, new Vector3(0.16f, -0.092f, 0f), new Vector3(0.18f, 0.016f, 0.44f), frame);
        Box("carcass_cheek_l", carcass.transform, new Vector3(0.16f, 0f, -0.212f), new Vector3(0.18f, 0.20f, 0.016f), frame);
        Box("carcass_cheek_r", carcass.transform, new Vector3(0.16f, 0f, 0.212f), new Vector3(0.18f, 0.20f, 0.016f), frame);

        // Moving drawer. Its origin is the centre of the pull bar, so "prop:drawer" is the point to grab.
        var drawer = new GameObject("drawer");
        drawer.transform.SetParent(root.transform, false);
        drawer.transform.position = bar;
        Box("front", drawer.transform, new Vector3(0.08f, 0f, 0f), new Vector3(0.02f, 0.16f, 0.40f), wood);
        Box("pull_bar", drawer.transform, Vector3.zero, new Vector3(0.02f, 0.02f, 0.16f), dark);
        Box("standoff_l", drawer.transform, new Vector3(0.04f, 0f, -0.07f), new Vector3(0.06f, 0.015f, 0.015f), dark);
        Box("standoff_r", drawer.transform, new Vector3(0.04f, 0f, 0.07f), new Vector3(0.06f, 0.015f, 0.015f), dark);
        drawer.AddComponent<Rigidbody>().mass = 2f;

        var travel = rig.drawerOpen + 0.02f;
        var slide = drawer.AddComponent<ConfigurableJoint>();
        slide.axis = Vector3.left;                 // opens toward the robot
        slide.secondaryAxis = Vector3.up;
        slide.xMotion = ConfigurableJointMotion.Limited;
        slide.yMotion = slide.zMotion = ConfigurableJointMotion.Locked;
        slide.angularXMotion = slide.angularYMotion = slide.angularZMotion = ConfigurableJointMotion.Locked;
        slide.linearLimit = new SoftJointLimit { limit = travel / 2f };
        slide.autoConfigureConnectedAnchor = false;
        slide.anchor = Vector3.zero;
        slide.connectedAnchor = bar + Vector3.left * (travel / 2f);   // travel 0 .. `travel` from closed
        slide.xDrive = new JointDrive { positionSpring = 0f, positionDamper = 8f, maximumForce = float.MaxValue };

        // Fixed goal point: where the pull bar is when the drawer is open by `drawerOpen`.
        var open = new GameObject("drawer_open");
        open.transform.SetParent(root.transform, false);
        open.transform.position = bar + Vector3.left * rig.drawerOpen;
        var goal = open.AddComponent<KinemaGoal>();
        goal.goalName = "drawer_open";
        goal.halfExtents = Vector3.zero;
        goal.markerRadius = 0.02f;

        var task = Task(root, rig, Name(rig, "drawer"), 6f);
        task.quantities = new List<KinemaQuantity>
        {
            new() { name = "reach", kind = KinemaQuantityKind.Distance, a = rig.hand, b = "prop:drawer" },
            new() { name = "open", kind = KinemaQuantityKind.Distance, a = "prop:drawer", b = "goal:drawer_open" },
            new() { name = "touch", kind = KinemaQuantityKind.Contact, a = rig.handGroup, b = "prop:pull_bar" },
            new() { name = "bump", kind = KinemaQuantityKind.Contact, a = rig.robotRoot, b = "prop:carcass_body" },
            new() { name = "bump_hood", kind = KinemaQuantityKind.Contact, a = rig.robotRoot, b = "prop:carcass_hood" },
        };
        task.observations = new List<KinemaObservationTerm>
        {
            new() { kind = KinemaObservationKind.JointPos },
            new() { kind = KinemaObservationKind.JointVel },
            new() { kind = KinemaObservationKind.LastAction },
            new() { kind = KinemaObservationKind.Relative, a = "prop:drawer", b = rig.hand },
            new() { kind = KinemaObservationKind.Relative, a = "goal:drawer_open", b = "prop:drawer" },
        };
        task.rewards = new List<KinemaRewardTerm>
        {
            new() { kind = KinemaRewardKind.Expression, expression = "1 - tanh(10 * reach)", weight = 1f },
            new() { kind = KinemaRewardKind.Expression, expression = "touch", weight = 0.5f },
            new() { kind = KinemaRewardKind.Potential, expression = "1 - tanh(5 * open)", weight = 20f, gamma = 0.98f },
            new() { kind = KinemaRewardKind.Expression, expression = "bump + bump_hood", weight = -1f },
            new() { kind = KinemaRewardKind.Success, weight = 10f },
            new() { kind = KinemaRewardKind.ActionRate, weight = 0.05f },
            new() { kind = KinemaRewardKind.JointVel, weight = 0.0005f },
        };
        task.success = new KinemaSuccess
        {
            enabled = true, when = $"open < {Tolerance:0.###}", holdSteps = 10, terminate = true,
        };
        AddFallPenalty(task, rig);
        AddTorsoBrace(root, rig);
        return root;
    }

    public static GameObject BuildLeverTask(Rig rig)
    {
        var root = new GameObject("LeverTask");
        Undo.RegisterCreatedObjectUndo(root, "Build Stand-in Arena");
        var press = rig.leverPress;

        // Static backplate (6 cm behind the lever) and the post the lever pivots on.
        Box("backplate", root.transform, press + new Vector3(0.07f, 0f, -0.05f), new Vector3(0.02f, 0.30f, 0.30f),
            new Color(0.45f, 0.35f, 0.25f));
        Box("pivot_post", root.transform, press + new Vector3(0.0375f, 0f, -0.12f), new Vector3(0.045f, 0.03f, 0.03f),
            new Color(0.3f, 0.3f, 0.3f));

        // Lever: arm along Unity Z, pivot at its -Z end. Its origin is the press point near the free end,
        // so "prop:lever" is where to push. Positive hinge angle swings the free end down.
        var lever = new GameObject("lever");
        lever.transform.SetParent(root.transform, false);
        lever.transform.position = press;
        Box("lever_arm", lever.transform, new Vector3(0f, 0f, -0.05f), new Vector3(0.024f, 0.024f, 0.14f),
            new Color(0.2f, 0.3f, 0.8f));
        lever.AddComponent<Rigidbody>().mass = 0.2f;
        var hinge = lever.AddComponent<HingeJoint>();
        hinge.anchor = new Vector3(0f, 0f, -0.12f);
        hinge.axis = Vector3.right;
        hinge.useLimits = true;
        hinge.limits = new JointLimits { min = 0f, max = 50f };
        hinge.useSpring = true;
        hinge.spring = new JointSpring { spring = 6f, damper = 0.1f, targetPosition = 0f };   // return spring

        // Fixed goal point: where the press point is when the lever is at 40 deg.
        var pivot = lever.transform.TransformPoint(hinge.anchor);
        var a = LeverGoalDegrees * Mathf.Deg2Rad;
        var pressed = new GameObject("lever_pressed");
        pressed.transform.SetParent(root.transform, false);
        pressed.transform.position = pivot + new Vector3(0f, -Mathf.Sin(a), Mathf.Cos(a)) * 0.12f;
        var goal = pressed.AddComponent<KinemaGoal>();
        goal.goalName = "lever_pressed";
        goal.halfExtents = Vector3.zero;
        goal.markerRadius = 0.015f;

        var task = Task(root, rig, Name(rig, "lever"), 5f);
        task.quantities = new List<KinemaQuantity>
        {
            new() { name = "reach", kind = KinemaQuantityKind.Distance, a = rig.hand, b = "prop:lever" },
            new() { name = "press", kind = KinemaQuantityKind.Distance, a = "prop:lever", b = "goal:lever_pressed" },
            new() { name = "bump", kind = KinemaQuantityKind.Contact, a = rig.robotRoot, b = "prop:backplate" },
        };
        task.observations = new List<KinemaObservationTerm>
        {
            new() { kind = KinemaObservationKind.JointPos },
            new() { kind = KinemaObservationKind.JointVel },
            new() { kind = KinemaObservationKind.LastAction },
            new() { kind = KinemaObservationKind.Relative, a = "prop:lever", b = rig.hand },
            new() { kind = KinemaObservationKind.Relative, a = "goal:lever_pressed", b = "prop:lever" },
        };
        task.rewards = new List<KinemaRewardTerm>
        {
            new() { kind = KinemaRewardKind.Expression, expression = "1 - tanh(10 * reach)", weight = 1f },
            new() { kind = KinemaRewardKind.Potential, expression = "1 - tanh(10 * press)", weight = 20f, gamma = 0.98f },
            new() { kind = KinemaRewardKind.Expression, expression = "bump", weight = -1f },
            new() { kind = KinemaRewardKind.Success, weight = 10f },
            new() { kind = KinemaRewardKind.ActionRate, weight = 0.05f },
            new() { kind = KinemaRewardKind.JointVel, weight = 0.0005f },
        };
        task.success = new KinemaSuccess
        {
            enabled = true, when = $"press < {Tolerance:0.###}", holdSteps = 10, terminate = true,
        };
        AddFallPenalty(task, rig);
        AddTorsoBrace(root, rig);
        return root;
    }
}
