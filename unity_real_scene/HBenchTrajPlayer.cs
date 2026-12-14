// Replays an hbench/Kinema trajectory (Assets/Real/<traj>.json) on the scene's G1 bodies and object, in Play mode, looping.
using System.IO;
using UnityEngine;

public class HBenchTrajPlayer : MonoBehaviour
{
    public string traj = "traj_dex3";
    public float fps = 50f;
    public bool orbitCamera = true;
    [System.Serializable] class Traj { public int nframes, nbodies; public string[] names; public float[] data; public float[] goal; public string kind; public int hand; }
    Traj t; Transform[] bodies; float clock; Transform cam;

    void Start()
    {
        t = JsonUtility.FromJson<Traj>(File.ReadAllText(Path.Combine(Application.dataPath, "Real", traj + ".json")));
        var robot = GameObject.Find("unitree_g1").transform; bodies = new Transform[t.nbodies];
        int nRobot = t.nbodies - 1 - (t.hand == 1 ? 1 : 0);
        for (int i = 0; i < nRobot; i++) bodies[i] = robot.GetChild(i);
        foreach (var n in new[] { "cola_can", "bottle", "mug" }) { var o = GameObject.Find(n); if (o) { bodies[t.nbodies - 1] = o.transform; break; } }
        var c = GameObject.Find("camera"); if (c) cam = c.transform;
    }

    void Update()
    {
        if (t == null) return;
        clock += Time.deltaTime * fps;
        int lead = 25, hold = 75, total = lead + t.nframes + hold, f = (int)clock % total, k = Mathf.Clamp(f - lead, 0, t.nframes - 1);
        for (int i = 0; i < t.nbodies; i++)
        {
            if (bodies[i] == null) continue; int o = (k * t.nbodies + i) * 7;
            bodies[i].SetPositionAndRotation(new Vector3(t.data[o], t.data[o + 1], t.data[o + 2]), new Quaternion(t.data[o + 3], t.data[o + 4], t.data[o + 5], t.data[o + 6]));
        }
        if (orbitCamera && cam)
        {
            float u = f / (float)total;
            cam.position = new Vector3(Mathf.Lerp(0.15f, 0.55f, u), Mathf.Lerp(1.38f, 1.30f, u), Mathf.Lerp(-2.75f, -2.45f, u));
            cam.LookAt(new Vector3(0.42f, 0.95f, 0));
        }
    }
}
