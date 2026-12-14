// hbench-built stand-in, NOT the official NIST arena.
// Builds a Domain Randomizer scenario around the stand-in drawer station: each iteration it draws a new drawer
// opening (0 to 0.20 m), carcass and panel colours, light and camera pose, and writes a labelled image
// (YOLO boxes, segmentation, depth) for three classes: carcass, drawer_front, pull_bar.
// Menu: HBench > Build Drawer Dataset Scene. Batch: -executeMethod StandinDrDataset.BuildAndSave, then
//   -executeMethod DomainRandomizer.DomainRandomizerBatch.RunFromArgs -drScene Assets/Scenes/StandinDrawerDR.unity
using DomainRandomizer;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;

public static class StandinDrDataset
{
    public const string ScenePath = "Assets/Scenes/StandinDrawerDR.unity";

    [MenuItem("HBench/Build Drawer Dataset Scene")]
    public static void BuildAndSave()
    {
        System.IO.Directory.CreateDirectory("Assets/Scenes");
        var scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);

        var lightGo = new GameObject("Key Light");
        var light = lightGo.AddComponent<Light>();
        light.type = LightType.Directional; light.intensity = 1.1f; light.shadows = LightShadows.Soft;
        lightGo.transform.rotation = Quaternion.Euler(55f, 20f, 0f);

        var floor = GameObject.CreatePrimitive(PrimitiveType.Plane);
        floor.name = "Floor";
        floor.transform.localScale = new Vector3(1f, 1f, 1f);
        floor.GetComponent<Renderer>().sharedMaterial = new Material(floor.GetComponent<Renderer>().sharedMaterial) { color = new Color(0.35f, 0.35f, 0.38f) };

        // The same station the Kinema task uses, made static: the randomizer moves the drawer, not physics.
        var rig = StandinArenaBuilder.Panda;
        var root = StandinArenaBuilder.BuildDrawerTask(rig);
        Object.DestroyImmediate(root.GetComponent<Sky.Kinema.Authoring.KinemaTaskAuthoring>());
        var drawer = root.transform.Find("drawer");
        Object.DestroyImmediate(drawer.GetComponent<ConfigurableJoint>());
        Object.DestroyImmediate(drawer.GetComponent<Rigidbody>());
        // Half open, so a +/- 0.10 m jitter along the slide covers closed (0) to the open goal (0.20 m).
        drawer.position = rig.drawerBar + Vector3.left * (rig.drawerOpen / 2f);
        drawer.gameObject.AddComponent<PoseTag>();

        Label(root.transform.Find("carcass/carcass_body"), 1, "carcass", true);
        Label(drawer.Find("front"), 2, "drawer_front", true);
        Label(drawer.Find("pull_bar"), 3, "pull_bar", false);

        // Camera roughly where the robot's head camera would be, looking at the pull bar.
        var camGo = new GameObject("capture_cam");
        camGo.transform.position = new Vector3(-0.15f, 0.85f, 0.30f);
        camGo.transform.LookAt(rig.drawerBar + Vector3.left * 0.1f);
        var cam = camGo.AddComponent<Camera>();
        cam.fieldOfView = 55f; cam.nearClipPlane = 0.05f; cam.farClipPlane = 50f;
        camGo.AddComponent<UnityEngine.Rendering.Universal.UniversalAdditionalCameraData>();

        var go = new GameObject("Scenario");
        var s = go.AddComponent<Scenario>();
        s.captureCamera = cam; s.imageWidth = 640; s.imageHeight = 480; s.runNamePrefix = "standin_drawer";
        s.captureDeltaTime = 0.1f; s.firstCaptureFrame = 2; s.showOverlay = false;
        s.writeYolo = true; s.writeSegmentation = true; s.writeDepth = true; s.writeMetadata = true;
        s.writeStatistics = true; s.writeCameraPoses = true;
        s.iterationCount = 40; s.framesPerIteration = 1;
        s.unlabeledObjectsOcclude = true;
        s.randomizers.Add(new PoseRandomizer
        {
            positionJitter = new Vector3(rig.drawerOpen / 2f, 0f, 0f), randomizeYaw = false,
            scaleMultiplier = new Sampler { distribution = Sampler.Distribution.Constant, constant = 1f },
        });
        s.randomizers.Add(new ColorRandomizer
        {
            color = new ColorHsvParameter { hue = new Sampler(0f, 1f), saturation = new Sampler(0.2f, 0.8f), value = new Sampler(0.4f, 0.9f) },
        });
        s.randomizers.Add(new LightRandomizer { targetLight = light, intensity = new Sampler(0.6f, 1.5f), pitch = new Sampler(35f, 75f), yaw = new Sampler(0f, 360f) });
        s.randomizers.Add(new CameraRandomizer
        {
            camera = cam, positionJitter = new Vector3(0.08f, 0.06f, 0.10f), jitterRotation = true, maxPitchYawDeg = 4f,
            fieldOfView = new Sampler(50f, 60f),
        });

        EditorSceneManager.SaveScene(scene, ScenePath);
        AssetDatabase.SaveAssets();
        Debug.Log("HBENCH_DR_SAVED " + ScenePath);
    }

    static void Label(Transform t, int id, string name, bool recolour)
    {
        t.gameObject.AddComponent<LabeledObject>().SetLabel(id, name, LabeledObject.AutoColor(id));
        if (recolour) t.gameObject.AddComponent<ColorTag>();
    }
}
