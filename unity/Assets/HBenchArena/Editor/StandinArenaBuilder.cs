// hbench-built stand-in, NOT the official NIST arena.
// Menu: HBench > Build Stand-in Arena. Builds two Kinema task roots in the open scene:
//   DrawerTask: a drawer on a ConfigurableJoint with only xMotion free (-> MuJoCo slide), pull bar in front.
//   LeverTask:  a spring-return lever on a HingeJoint (-> MuJoCo hinge).
// Each root carries a KinemaTaskAuthoring (robot, action, observations, rewards, success, reset noise), so
// Kinema > Export Selection as Task (or the batch exporter) writes props.xml + task.yaml directly.
//
// Kinema axes: MuJoCo (x, y, z) = Unity (x, z, y). The Panda sits at the origin and faces Unity +X,
// so the stations stand about 0.6 m along +X; Unity Y is height.
// Every dimension, spring, limit and pass threshold here is ours (provisional).
using System.Collections.Generic;
using System.Linq;
using Sky.Kinema.Authoring;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;

public static class StandinArenaBuilder
{
    const string Hand = "body:hand@0,0,0.1034";   // point between the Panda fingertips (same as Kinema's tutorials)
    // Success uses the form Adnan's checker verifies: a distance to a fixed goal point below a tolerance.
    public const float DrawerOpenMetres = 0.20f;  // goal: pull bar 0.20 m out; travel stops at 0.22 m
    public const float LeverGoalDegrees = 40f;    // goal: press point where it is at 40 deg; travel stops at 50 deg
    public const float Tolerance = 0.03f;         // pass: within 3 cm of the goal (drawer >= 0.17 m, lever >= ~26 deg)

    [MenuItem("HBench/Build Stand-in Arena")]
    public static void Build()
    {
        var drawer = BuildDrawerTask();
        var lever = BuildLeverTask();
        Selection.objects = new Object[] { drawer, lever };
        Debug.Log("HBench stand-in arena built: DrawerTask, LeverTask (not the official NIST arena).");
    }

    // Batch entry point: Unity -batchmode -quit -projectPath <project> -executeMethod StandinArenaBuilder.BuildAndSave
    // Writes one scene per task so each exports alone.
    public static void BuildAndSave()
    {
        System.IO.Directory.CreateDirectory("Assets/Scenes");
        EditorSceneManager.NewScene(NewSceneSetup.DefaultGameObjects, NewSceneMode.Single);
        BuildDrawerTask();
        EditorSceneManager.SaveScene(EditorSceneManager.GetActiveScene(), "Assets/Scenes/StandinDrawer.unity");
        EditorSceneManager.NewScene(NewSceneSetup.DefaultGameObjects, NewSceneMode.Single);
        BuildLeverTask();
        EditorSceneManager.SaveScene(EditorSceneManager.GetActiveScene(), "Assets/Scenes/StandinLever.unity");
        Debug.Log("HBENCH_STANDIN_SAVED Assets/Scenes/StandinDrawer.unity Assets/Scenes/StandinLever.unity");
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

    static KinemaTaskAuthoring Task(GameObject root, string name, float seconds)
    {
        var task = root.AddComponent<KinemaTaskAuthoring>();
        task.taskName = name;
        task.robot = "panda";
        task.controlDt = 0.02f;
        task.episodeSeconds = seconds;
        task.actionKind = KinemaActionKind.PositionOffset;
        task.actuators = Enumerable.Range(1, 7).Select(i => $"actuator{i}").ToArray();
        task.actionScale = 0.5f;
        task.keyframe = "home";
        task.jointNoise = 0.1f;        // seeded starts differ through the reset joint noise
        return task;
    }

    public static GameObject BuildDrawerTask()
    {
        var wood = new Color(0.6f, 0.45f, 0.3f);
        var dark = new Color(0.15f, 0.15f, 0.15f);
        var root = new GameObject("DrawerTask");
        Undo.RegisterCreatedObjectUndo(root, "Build Stand-in Arena");

        // Static carcass: collider without a Rigidbody -> static world geom. Front face at x = 0.655.
        Box("carcass", root.transform, new Vector3(0.805f, 0.35f, 0f), new Vector3(0.30f, 0.20f, 0.44f),
            new Color(0.45f, 0.35f, 0.25f));

        // Moving drawer. Its origin is the centre of the pull bar, so "prop:drawer" is the point to grab.
        var drawer = new GameObject("drawer");
        drawer.transform.SetParent(root.transform, false);
        drawer.transform.position = new Vector3(0.56f, 0.35f, 0f);
        Box("front", drawer.transform, new Vector3(0.08f, 0f, 0f), new Vector3(0.02f, 0.16f, 0.40f), wood);
        Box("pull_bar", drawer.transform, Vector3.zero, new Vector3(0.02f, 0.02f, 0.16f), dark);
        Box("standoff_l", drawer.transform, new Vector3(0.04f, 0f, -0.07f), new Vector3(0.06f, 0.015f, 0.015f), dark);
        Box("standoff_r", drawer.transform, new Vector3(0.04f, 0f, 0.07f), new Vector3(0.06f, 0.015f, 0.015f), dark);
        drawer.AddComponent<Rigidbody>().mass = 2f;

        var slide = drawer.AddComponent<ConfigurableJoint>();
        slide.axis = Vector3.left;                 // opens toward the robot
        slide.secondaryAxis = Vector3.up;
        slide.xMotion = ConfigurableJointMotion.Limited;
        slide.yMotion = slide.zMotion = ConfigurableJointMotion.Locked;
        slide.angularXMotion = slide.angularYMotion = slide.angularZMotion = ConfigurableJointMotion.Locked;
        slide.linearLimit = new SoftJointLimit { limit = 0.11f };
        slide.autoConfigureConnectedAnchor = false;
        slide.anchor = Vector3.zero;
        slide.connectedAnchor = drawer.transform.position + Vector3.left * 0.11f;   // travel 0 .. 0.22 m from closed
        slide.xDrive = new JointDrive { positionSpring = 0f, positionDamper = 4f, maximumForce = float.MaxValue };

        // Fixed goal point: where the pull bar is when the drawer is 0.20 m open.
        var open = new GameObject("drawer_open");
        open.transform.SetParent(root.transform, false);
        open.transform.position = drawer.transform.position + Vector3.left * DrawerOpenMetres;
        var goal = open.AddComponent<KinemaGoal>();
        goal.goalName = "drawer_open";
        goal.halfExtents = Vector3.zero;
        goal.markerRadius = 0.02f;

        var task = Task(root, "standin_drawer", 6f);
        task.quantities = new List<KinemaQuantity>
        {
            new() { name = "reach", kind = KinemaQuantityKind.Distance, a = Hand, b = "prop:drawer" },
            new() { name = "open", kind = KinemaQuantityKind.Distance, a = "prop:drawer", b = "goal:drawer_open" },
        };
        task.observations = new List<KinemaObservationTerm>
        {
            new() { kind = KinemaObservationKind.JointPos },
            new() { kind = KinemaObservationKind.JointVel },
            new() { kind = KinemaObservationKind.LastAction },
            new() { kind = KinemaObservationKind.Relative, a = "prop:drawer", b = Hand },
            new() { kind = KinemaObservationKind.Relative, a = "goal:drawer_open", b = "prop:drawer" },
        };
        task.rewards = new List<KinemaRewardTerm>
        {
            new() { kind = KinemaRewardKind.Expression, expression = "1 - tanh(10 * reach)", weight = 1f },
            new() { kind = KinemaRewardKind.Potential, expression = "1 - tanh(5 * open)", weight = 20f, gamma = 0.98f },
            new() { kind = KinemaRewardKind.Success, weight = 10f },
            new() { kind = KinemaRewardKind.ActionRate, weight = 0.01f },
        };
        task.success = new KinemaSuccess
        {
            enabled = true, when = $"open < {Tolerance:0.###}", holdSteps = 10, terminate = true,
        };
        return root;
    }

    public static GameObject BuildLeverTask()
    {
        var root = new GameObject("LeverTask");
        Undo.RegisterCreatedObjectUndo(root, "Build Stand-in Arena");

        // Static backplate (face at x = 0.65) and the post the lever pivots on.
        Box("backplate", root.transform, new Vector3(0.66f, 0.40f, 0f), new Vector3(0.02f, 0.30f, 0.30f),
            new Color(0.45f, 0.35f, 0.25f));
        Box("pivot_post", root.transform, new Vector3(0.6275f, 0.40f, -0.07f), new Vector3(0.045f, 0.03f, 0.03f),
            new Color(0.3f, 0.3f, 0.3f));

        // Lever: arm along Unity Z, pivot at its -Z end. Its origin is the press point near the free end,
        // so "prop:lever" is where to push. Positive hinge angle swings the free end down.
        var lever = new GameObject("lever");
        lever.transform.SetParent(root.transform, false);
        lever.transform.position = new Vector3(0.59f, 0.40f, 0.05f);
        Box("lever_arm", lever.transform, new Vector3(0f, 0f, -0.05f), new Vector3(0.024f, 0.024f, 0.14f),
            new Color(0.2f, 0.3f, 0.8f));
        lever.AddComponent<Rigidbody>().mass = 0.2f;
        var hinge = lever.AddComponent<HingeJoint>();
        hinge.anchor = new Vector3(0f, 0f, -0.12f);
        hinge.axis = Vector3.right;
        hinge.useLimits = true;
        hinge.limits = new JointLimits { min = 0f, max = 50f };
        hinge.useSpring = true;
        hinge.spring = new JointSpring { spring = 3f, damper = 0.05f, targetPosition = 0f };   // return spring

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

        var task = Task(root, "standin_lever", 5f);
        task.quantities = new List<KinemaQuantity>
        {
            new() { name = "reach", kind = KinemaQuantityKind.Distance, a = Hand, b = "prop:lever" },
            new() { name = "press", kind = KinemaQuantityKind.Distance, a = "prop:lever", b = "goal:lever_pressed" },
        };
        task.observations = new List<KinemaObservationTerm>
        {
            new() { kind = KinemaObservationKind.JointPos },
            new() { kind = KinemaObservationKind.JointVel },
            new() { kind = KinemaObservationKind.LastAction },
            new() { kind = KinemaObservationKind.Relative, a = "prop:lever", b = Hand },
            new() { kind = KinemaObservationKind.Relative, a = "goal:lever_pressed", b = "prop:lever" },
        };
        task.rewards = new List<KinemaRewardTerm>
        {
            new() { kind = KinemaRewardKind.Expression, expression = "1 - tanh(10 * reach)", weight = 1f },
            new() { kind = KinemaRewardKind.Potential, expression = "1 - tanh(10 * press)", weight = 20f, gamma = 0.98f },
            new() { kind = KinemaRewardKind.Success, weight = 10f },
            new() { kind = KinemaRewardKind.ActionRate, weight = 0.01f },
        };
        task.success = new KinemaSuccess
        {
            enabled = true, when = $"press < {Tolerance:0.###}", holdSteps = 10, terminate = true,
        };
        return root;
    }
}
