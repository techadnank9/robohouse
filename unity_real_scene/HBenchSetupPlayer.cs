using UnityEditor; using UnityEditor.SceneManagement; using UnityEngine;
public static class HBenchSetupPlayer
{
    [MenuItem("HBench/Make Handover Scene Playable")]
    public static void Setup()
    {
        var path = "Assets/Scenes/RealCanHandover.unity"; var s = EditorSceneManager.OpenScene(path);
        var old = GameObject.Find("hbench_player"); if (old) Object.DestroyImmediate(old);
        var go = new GameObject("hbench_player"); var p = go.AddComponent<HBenchTrajPlayer>(); p.traj = "traj_dex3";
        var cam = GameObject.Find("camera"); if (cam) { cam.tag = "MainCamera"; cam.GetComponent<Camera>().targetTexture = null; }
        EditorSceneManager.SaveScene(s); EditorBuildSettings.scenes = new[] { new EditorBuildSettingsScene(path, true) };
        Debug.Log("HBENCH playable scene ready");
    }
}
