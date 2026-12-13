// Opens a stand-in scene and points the Scene view at its station. Menu: HBench > Show ...
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;

public static class HBenchViewer
{
    [MenuItem("HBench/Show Drawer (Panda)")] static void DrawerPanda() => Show("StandinDrawer", "DrawerTask");
    [MenuItem("HBench/Show Lever (Panda)")] static void LeverPanda() => Show("StandinLever", "LeverTask");
    [MenuItem("HBench/Show Drawer (Unitree G1)")] static void DrawerG1() => Show("StandinDrawerG1", "DrawerTask");
    [MenuItem("HBench/Show Lever (Unitree G1)")] static void LeverG1() => Show("StandinLeverG1", "LeverTask");

    [InitializeOnLoadMethod]
    static void ShowOnce()
    {
        if (Application.isBatchMode || SessionState.GetBool("hbench_shown", false))
            return;
        SessionState.SetBool("hbench_shown", true);
        EditorApplication.delayCall += () => Show("StandinDrawerG1", "DrawerTask");
    }

    static void Show(string scene, string rootName)
    {
        var path = $"Assets/Scenes/{scene}.unity";
        if (EditorSceneManager.GetActiveScene().path != path)
        {
            if (!EditorSceneManager.SaveCurrentModifiedScenesIfUserWantsTo())
                return;
            EditorSceneManager.OpenScene(path);
        }
        var root = GameObject.Find(rootName);
        if (root == null) { Debug.LogWarning($"HBENCH_VIEW {rootName} not found in {scene}"); return; }
        var bounds = new Bounds(root.transform.position, Vector3.zero);
        var first = true;
        foreach (var r in root.GetComponentsInChildren<Renderer>())
        {
            if (first) { bounds = r.bounds; first = false; } else bounds.Encapsulate(r.bounds);
        }
        Selection.activeGameObject = root;
        var view = SceneView.lastActiveSceneView ?? EditorWindow.GetWindow<SceneView>();
        view.Focus();
        // Seen from the robot's side: looking forward (+X) and down a little, from its left.
        view.LookAt(bounds.center, Quaternion.Euler(20f, 55f, 0f), Mathf.Max(bounds.extents.magnitude, 0.2f) * 1.6f, false, true);
        view.Repaint();
        Debug.Log($"HBENCH_VIEW showing {scene} centre {bounds.center} size {bounds.size}");
    }
}
