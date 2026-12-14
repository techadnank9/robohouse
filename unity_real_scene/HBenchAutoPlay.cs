// If Assets/../hbench_autoplay.txt exists: open the handover scene and enter Play mode once the editor is ready.
using System.IO; using UnityEditor; using UnityEditor.SceneManagement;
[InitializeOnLoad]
public static class HBenchAutoPlay
{
    static HBenchAutoPlay() { EditorApplication.delayCall += Go; }
    public static void OpenAndPlay()
    {
        EditorSceneManager.OpenScene("Assets/Scenes/RealCanHandover.unity");
        EditorApplication.delayCall += () => { EditorApplication.ExecuteMenuItem("Window/General/Game"); EditorApplication.isPlaying = true; };
    }
    static void Go()
    {
        var flag = Path.Combine(Directory.GetCurrentDirectory(), "hbench_autoplay.txt");
        if (!File.Exists(flag) || EditorApplication.isPlayingOrWillChangePlaymode) return;
        var scene = File.ReadAllText(flag).Trim(); File.Delete(flag);
        EditorSceneManager.OpenScene(string.IsNullOrEmpty(scene) ? "Assets/Scenes/RealCanHandover.unity" : scene);
        EditorApplication.ExecuteMenuItem("Window/General/Game");
        EditorApplication.isPlaying = true;
    }
}
