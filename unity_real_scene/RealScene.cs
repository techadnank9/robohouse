// Builds a dressed handover scene and renders recorded G1 mug, can or bottle handovers.
// Assets: Poly Haven (CC0) furniture, textures and HDRI; Microsoft Rocketbox avatar (MIT). Robot motion: Assets/Real/traj.json.
using System.Collections.Generic;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.Rendering.Universal;

public static class RealScene
{
    const string A = "Assets/Real/";
    [System.Serializable] class Geom { public int body; public string obj; public float r, g, b; }
    [System.Serializable] class Traj { public int nframes, nbodies; public string[] names; public Geom[] geoms; public float[] data; public float[] goal; public float[] palm; public string kind; public float object_radius, object_height; }

    static string Arg(string k, string d) { var a = System.Environment.GetCommandLineArgs(); int i = System.Array.IndexOf(a, k); return i >= 0 && i + 1 < a.Length ? a[i + 1] : d; }

    static Texture2D Tex(string path) { return AssetDatabase.LoadAssetAtPath<Texture2D>(path); }
    static string Find(string dir, params string[] keys)
    {
        foreach (var f in Directory.GetFiles(dir))
        {
            if (f.EndsWith(".meta")) continue; var n = Path.GetFileName(f).ToLower();
            if (keys.All(k => n.Contains(k))) return f.Replace("\\", "/");
        }
        return null;
    }
    static Material Lit(Color c, float smooth, float metal, string diff = null, string nor = null, float tile = 1f)
    {
        var m = new Material(Shader.Find("Universal Render Pipeline/Lit"));
        m.SetColor("_BaseColor", c); m.SetFloat("_Smoothness", smooth); m.SetFloat("_Metallic", metal);
        if (diff != null) { m.SetTexture("_BaseMap", Tex(diff)); m.SetTextureScale("_BaseMap", new Vector2(tile, tile)); }
        if (nor != null && Tex(nor) != null) { m.SetTexture("_BumpMap", Tex(nor)); m.SetTextureScale("_BumpMap", new Vector2(tile, tile)); m.EnableKeyword("_NORMALMAP"); }
        return m;
    }
    static void Cutout(Material m, float cutoff) { m.SetFloat("_AlphaClip", 1); m.SetFloat("_Cutoff", cutoff); m.EnableKeyword("_ALPHATEST_ON"); m.SetFloat("_Cull", 0); m.renderQueue = 2450; }

    static void FixImports()
    {
        AssetDatabase.Refresh();
        foreach (var guid in AssetDatabase.FindAssets("t:Texture2D", new[] { "Assets/Real" }))
        {
            var p = AssetDatabase.GUIDToAssetPath(guid); var ti = AssetImporter.GetAtPath(p) as TextureImporter; if (ti == null) continue;
            var n = Path.GetFileName(p).ToLower(); bool ch = false;
            if ((n.Contains("_nor") || n.Contains("normal")) && ti.textureType != TextureImporterType.NormalMap) { ti.textureType = TextureImporterType.NormalMap; ch = true; }
            if (n.EndsWith(".hdr") && ti.textureShape != TextureImporterShape.TextureCube) { ti.textureShape = TextureImporterShape.TextureCube; ti.maxTextureSize = 2048; ch = true; }
            if (n.Contains("opacity") && !ti.alphaIsTransparency) { ti.alphaIsTransparency = true; ch = true; }
            if (ch) ti.SaveAndReimport();
        }
        foreach (var guid in AssetDatabase.FindAssets("t:Model", new[] { "Assets/Real/G1" }))
        {
            var mi = AssetImporter.GetAtPath(AssetDatabase.GUIDToAssetPath(guid)) as ModelImporter; if (mi == null) continue;
            if (mi.importNormals != ModelImporterNormals.Calculate) { mi.importNormals = ModelImporterNormals.Calculate; mi.normalSmoothingAngle = 45; mi.SaveAndReimport(); }
        }
    }

    static Bounds BoundsOf(GameObject g)
    {
        var rs = g.GetComponentsInChildren<Renderer>(); var b = rs[0].bounds; foreach (var r in rs) b.Encapsulate(r.bounds); return b;
    }
    static GameObject Furniture(string name, Vector3 pos, float yaw, Vector3? fitSize = null, float pitch = 0)
    {
        string dir = A + "Models/" + name; var prefab = AssetDatabase.LoadAssetAtPath<GameObject>(dir + "/" + name + ".fbx");
        if (prefab == null) { Debug.LogWarning("REAL missing model " + name); return null; }
        var g = (GameObject)Object.Instantiate(prefab); g.name = name;
        var cache = new Dictionary<string, Material>();
        foreach (var r in g.GetComponentsInChildren<Renderer>())
        {
            var mats = r.sharedMaterials;
            for (int i = 0; i < mats.Length; i++)
            {
                string mn = mats[i] != null ? mats[i].name.ToLower() : ""; string key = "";
                foreach (var k in new[] { "leaves", "pot", "legs", "pillow" }) if (mn.Contains(k) && Find(dir, k, "_diff_") != null) key = k;
                if (!cache.ContainsKey(key))
                {
                    string d = key == "" ? Find(dir, "_diff_") : Find(dir, key, "_diff_"), n = key == "" ? Find(dir, "_nor_gl_") : Find(dir, key, "_nor_gl_");
                    var m = Lit(Color.white, 0.25f, 0f, d, n);
                    if (key == "leaves" || Find(dir, "_opacity_") != null) { Cutout(m, 0.4f); var al = Find(dir, "alpha"); }
                    cache[key] = m;
                }
                mats[i] = cache[key];
            }
            r.sharedMaterials = mats;
        }
        g.transform.rotation = Quaternion.Euler(0, yaw, 0) * Quaternion.Euler(pitch, 0, 0) * g.transform.rotation;
        var b = BoundsOf(g);
        if (fitSize.HasValue) { var s = fitSize.Value; var wrap = new GameObject(name + "_fit"); g.transform.SetParent(wrap.transform, true); wrap.transform.localScale = new Vector3(s.x / b.size.x, s.y / b.size.y, s.z / b.size.z); g = wrap; b = BoundsOf(g); }
        g.transform.position += new Vector3(pos.x - b.center.x, pos.y - b.min.y, pos.z - b.center.z);
        Debug.Log("REAL furniture " + name + " size " + BoundsOf(g).size);
        return g;
    }
    static Vector3 Abs(this Vector3 v) { return new Vector3(Mathf.Abs(v.x), Mathf.Abs(v.y), Mathf.Abs(v.z)); }

    static Mesh Lathe(List<Vector2> prof, int seg)
    {
        var v = new List<Vector3>(); var t = new List<int>();
        for (int i = 0; i < prof.Count; i++) for (int s = 0; s <= seg; s++) { float a = 2 * Mathf.PI * s / seg; v.Add(new Vector3(prof[i].x * Mathf.Cos(a), prof[i].y, prof[i].x * Mathf.Sin(a))); }
        for (int i = 0; i < prof.Count - 1; i++) for (int s = 0; s < seg; s++)
            { int a = i * (seg + 1) + s, b = a + 1, c = a + seg + 1, d = c + 1; t.AddRange(new[] { a, c, b, b, c, d }); }
        var m = new Mesh(); m.SetVertices(v); m.SetTriangles(t, 0); m.RecalculateNormals(); m.RecalculateBounds(); return m;
    }
    static Mesh Tube(List<Vector3> path, float rad, int seg)
    {
        var v = new List<Vector3>(); var t = new List<int>();
        for (int i = 0; i < path.Count; i++)
        {
            Vector3 d = (path[Mathf.Min(i + 1, path.Count - 1)] - path[Mathf.Max(i - 1, 0)]).normalized; Vector3 n = Vector3.forward; Vector3 bn = Vector3.Cross(d, n).normalized;
            for (int s = 0; s <= seg; s++) { float a = 2 * Mathf.PI * s / seg; v.Add(path[i] + rad * (Mathf.Cos(a) * n + Mathf.Sin(a) * bn)); }
        }
        for (int i = 0; i < path.Count - 1; i++) for (int s = 0; s < seg; s++)
            { int a = i * (seg + 1) + s, b = a + 1, c = a + seg + 1, d = c + 1; t.AddRange(new[] { a, c, b, b, c, d }); }
        var m = new Mesh(); m.SetVertices(v); m.SetTriangles(t, 0); m.RecalculateNormals(); m.RecalculateBounds(); return m;
    }
    static GameObject MeshGo(string name, Mesh mesh, Material mat, Transform parent)
    {
        var g = new GameObject(name); g.transform.SetParent(parent, false); g.AddComponent<MeshFilter>().sharedMesh = mesh; g.AddComponent<MeshRenderer>().sharedMaterial = mat; return g;
    }
    static GameObject Mug()
    {
        var root = new GameObject("mug");
        var glaze = Lit(new Color(0.05f, 0.27f, 0.55f), 0.9f, 0f); glaze.SetFloat("_Cull", 0);
        var prof = new List<Vector2> { new Vector2(0, -0.07f), new Vector2(0.040f, -0.07f), new Vector2(0.044f, -0.067f), new Vector2(0.045f, -0.062f), new Vector2(0.045f, 0.064f),
            new Vector2(0.0445f, 0.068f), new Vector2(0.0425f, 0.07f), new Vector2(0.0405f, 0.068f), new Vector2(0.040f, 0.064f), new Vector2(0.040f, -0.058f), new Vector2(0.037f, -0.061f), new Vector2(0, -0.061f) };
        MeshGo("body", Lathe(prof, 64), glaze, root.transform);
        var path = new List<Vector3>(); for (int i = 0; i <= 24; i++) { float a = Mathf.Lerp(-Mathf.PI / 2, Mathf.PI / 2, i / 24f); path.Add(new Vector3(0.043f + 0.030f * Mathf.Cos(a), 0.002f + 0.036f * Mathf.Sin(a), 0)); }
        MeshGo("handle", Tube(path, 0.0065f, 16), glaze, root.transform);
        var coffee = GameObject.CreatePrimitive(PrimitiveType.Cylinder); Object.DestroyImmediate(coffee.GetComponent<Collider>()); coffee.name = "coffee";
        coffee.transform.SetParent(root.transform, false); coffee.transform.localPosition = new Vector3(0, 0.045f, 0); coffee.transform.localScale = new Vector3(0.0795f, 0.001f, 0.0795f);
        coffee.GetComponent<Renderer>().sharedMaterial = Lit(new Color(0.10f, 0.05f, 0.02f), 0.95f, 0f);
        return root;
    }

    static GameObject Can(float radius, float height)
    {
        var root = new GameObject("generic_red_cola_can");
        float h = height / 2;
        var red = Lit(new Color(0.72f, 0.015f, 0.025f), 0.65f, 0.3f);
        var silver = Lit(new Color(0.75f, 0.78f, 0.81f), 0.82f, 0.8f);
        var white = Lit(new Color(0.97f, 0.96f, 0.91f), 0.55f, 0.05f);
        // Closed spun aluminium profile; outer envelope equals the physics cylinder.
        MeshGo("red_body", Lathe(new List<Vector2> {
            new Vector2(0, -h), new Vector2(radius * .86f, -h),
            new Vector2(radius, -h + .008f), new Vector2(radius, h - .012f),
            new Vector2(radius * .87f, h - .004f), new Vector2(0, h - .004f)
        }, 96), red, root.transform);
        foreach (float y in new[] { -h + .002f, h - .002f })
        {
            float r = radius * .90f;
            MeshGo("silver_rolled_rim", Lathe(new List<Vector2> {
                new Vector2(r - .002f, y - .002f), new Vector2(r + .001f, y - .002f),
                new Vector2(r + .002f, y), new Vector2(r + .001f, y + .002f),
                new Vector2(r - .002f, y + .002f), new Vector2(r - .002f, y - .002f)
            }, 96), silver, root.transform);
        }
        MeshGo("silver_lid", Lathe(new List<Vector2> { new Vector2(radius * .88f, h - .003f), new Vector2(0, h - .003f) }, 96), silver, root.transform);
        var tab = GameObject.CreatePrimitive(PrimitiveType.Cube);
        Object.DestroyImmediate(tab.GetComponent<Collider>()); tab.name = "pull_tab";
        tab.transform.SetParent(root.transform, false); tab.transform.localPosition = new Vector3(0, h - .001f, .003f);
        tab.transform.localScale = new Vector3(.012f, .002f, .023f); tab.GetComponent<Renderer>().sharedMaterial = silver;
        // A generic sinusoidal white band, no logo, letters or trademark graphics.
        var v = new List<Vector3>(); var triangles = new List<int>();
        for (int i = 0; i <= 128; i++)
        {
            float a = 2 * Mathf.PI * i / 128f;
            float y = .018f * Mathf.Sin(2 * a + .4f);
            foreach (float edge in new[] { -.009f, .009f })
                v.Add(new Vector3((radius + .0003f) * Mathf.Cos(a), y + edge, (radius + .0003f) * Mathf.Sin(a)));
            if (i < 128) { int k = 2 * i; triangles.AddRange(new[] { k, k+1, k+2, k+2, k+1, k+3 }); }
        }
        var wave = new Mesh(); wave.SetVertices(v); wave.SetTriangles(triangles, 0); wave.RecalculateNormals(); wave.RecalculateBounds();
        MeshGo("white_wave", wave, white, root.transform);
        return root;
    }

    static GameObject Bottle()
    {
        var root = new GameObject("bottle");
        var coat = Lit(new Color(0.04f, 0.42f, 0.40f), 0.38f, 0.1f); coat.SetFloat("_Cull", 0);
        var body = new List<Vector2> { new Vector2(0, -0.07f), new Vector2(0.041f, -0.07f), new Vector2(0.0445f, -0.067f), new Vector2(0.045f, -0.062f), new Vector2(0.045f, 0.045f), new Vector2(0.043f, 0.058f), new Vector2(0.036f, 0.068f), new Vector2(0.026f, 0.074f), new Vector2(0.0215f, 0.078f) };
        MeshGo("body", Lathe(body, 64), coat, root.transform);
        var steel = Lit(new Color(0.78f, 0.79f, 0.80f), 0.7f, 1f); steel.SetFloat("_Cull", 0);
        MeshGo("neck", Lathe(new List<Vector2> { new Vector2(0.0215f, 0.078f), new Vector2(0.020f, 0.082f), new Vector2(0.020f, 0.128f), new Vector2(0.0215f, 0.130f) }, 48), steel, root.transform);
        var cap = Lit(new Color(0.03f, 0.03f, 0.035f), 0.45f, 0f); cap.SetFloat("_Cull", 0);
        MeshGo("cap", Lathe(new List<Vector2> { new Vector2(0.0225f, 0.128f), new Vector2(0.0235f, 0.131f), new Vector2(0.0235f, 0.150f), new Vector2(0.021f, 0.154f), new Vector2(0, 0.154f) }, 48), cap, root.transform);
        return root;
    }
    static void Aim(Transform joint, Transform child, Vector3 dir) { if (joint != null && child != null) joint.rotation = Quaternion.FromToRotation(child.position - joint.position, dir) * joint.rotation; }

    static Transform Bone(Transform root, string name) { return root.GetComponentsInChildren<Transform>().FirstOrDefault(t => t.name == name); }
    static void Reach(Transform up, Transform fore, Transform hand, Vector3 target, Vector3 elbowBias)
    {
        if (up == null || fore == null || hand == null) { Debug.LogWarning("REAL arm bones missing"); return; }
        float la = (fore.position - up.position).magnitude, lb = (hand.position - fore.position).magnitude;
        Vector3 toT = target - up.position; float c = Mathf.Min(toT.magnitude, la + lb - 0.002f); Vector3 dT = toT.normalized;
        float x = (la * la - lb * lb + c * c) / (2 * c); float h = Mathf.Sqrt(Mathf.Max(0, la * la - x * x));
        Vector3 perp = Vector3.ProjectOnPlane(elbowBias, dT).normalized; Vector3 elbow = up.position + dT * x + perp * h;
        up.rotation = Quaternion.FromToRotation(fore.position - up.position, elbow - up.position) * up.rotation;
        fore.rotation = Quaternion.FromToRotation(hand.position - fore.position, target - fore.position) * fore.rotation;
        Debug.Log("REAL reach " + hand.name + " arm " + (la + lb).ToString("F3") + " need " + toT.magnitude.ToString("F3") + " miss " + (target - hand.position).magnitude.ToString("F3"));
    }
    static GameObject Human(Vector3 pos, Vector3 lookAt, Vector3 rTarget, Vector3 lTarget, bool seated = false, float height = 1.68f, bool palmUp = false)
    {
        var prefab = AssetDatabase.LoadAssetAtPath<GameObject>(A + "Human/Female_Adult_01.fbx"); if (prefab == null) { Debug.LogWarning("REAL no human"); return null; }
        var g = (GameObject)Object.Instantiate(prefab); g.name = "person";
        var body = Lit(Color.white, 0.2f, 0f, A + "Human/f001_body_color.tga", A + "Human/f001_body_normal.tga");
        var head = Lit(Color.white, 0.3f, 0f, A + "Human/f001_head_color.tga", A + "Human/f001_head_normal.tga");
        var hair = Lit(Color.white, 0.25f, 0f, A + "Human/f001_opacity_color.tga"); Cutout(hair, 0.35f);
        foreach (var r in g.GetComponentsInChildren<Renderer>())
        {
            var mats = r.sharedMaterials;
            for (int i = 0; i < mats.Length; i++) { string n = mats[i] != null ? mats[i].name.ToLower() : ""; Debug.Log("REAL human mat " + r.name + " / " + n); mats[i] = n.Contains("opacity") ? hair : n.Contains("head") ? head : body; }
            r.sharedMaterials = mats;
            var sk = r as SkinnedMeshRenderer; if (sk != null) sk.updateWhenOffscreen = true;
        }
        var b = BoundsOf(g); g.transform.localScale *= height / b.size.y;
        Transform foot = Bone(g.transform, "Bip01 L Foot"), toe = Bone(g.transform, "Bip01 L Toe0");
        if (foot != null && toe != null)
        {
            Vector3 f = toe.position - foot.position; f.y = 0; Vector3 want = lookAt - pos; want.y = 0;
            g.transform.rotation = Quaternion.FromToRotation(f.normalized, want.normalized) * g.transform.rotation;
        }
        b = BoundsOf(g); g.transform.position += new Vector3(pos.x - b.center.x, pos.y - b.min.y, pos.z - b.center.z);
        Vector3 fwd = (lookAt - pos); fwd.y = 0; fwd.Normalize(); Vector3 side = Vector3.Cross(Vector3.up, fwd);
        if (seated)
        {
            foreach (var sd in new[] { "L", "R" })
            {
                Transform th = Bone(g.transform, "Bip01 " + sd + " Thigh"), cf = Bone(g.transform, "Bip01 " + sd + " Calf"), ft = Bone(g.transform, "Bip01 " + sd + " Foot"), to = Bone(g.transform, "Bip01 " + sd + " Toe0");
                Aim(th, cf, (fwd + new Vector3(0, -0.08f, 0) + side * (sd == "L" ? -0.12f : 0.12f)).normalized); Aim(cf, ft, (Vector3.down + fwd * 0.12f).normalized); Aim(ft, to, (fwd + Vector3.down * 0.25f).normalized);
            }
            float lean = float.Parse(Arg("-realLean", "38"));
            foreach (var sp in new[] { "Bip01 Spine", "Bip01 Spine1", "Bip01 Spine2" }) { var t = Bone(g.transform, sp); if (t != null) t.rotation = Quaternion.AngleAxis(lean / 3f, side) * t.rotation; else Debug.LogWarning("REAL no bone " + sp); }
            Transform pel = Bone(g.transform, "Bip01 Pelvis"), toe0 = Bone(g.transform, "Bip01 L Toe0");
            if (pel != null && toe0 != null) g.transform.position += new Vector3(pos.x - pel.position.x, 0.035f - toe0.position.y, pos.z - pel.position.z);
            Debug.Log("REAL seated pelvis " + (pel != null ? pel.position.ToString("F2") : "none"));
        }
        Vector3 bias = new Vector3(0, -0.9f, 0);
        Reach(Bone(g.transform, "Bip01 R UpperArm"), Bone(g.transform, "Bip01 R Forearm"), Bone(g.transform, "Bip01 R Hand"), rTarget, bias);
        Reach(Bone(g.transform, "Bip01 L UpperArm"), Bone(g.transform, "Bip01 L Forearm"), Bone(g.transform, "Bip01 L Hand"), lTarget, bias);
        if (palmUp)
        {
            Transform hand = Bone(g.transform, "Bip01 R Hand"), f2 = Bone(g.transform, "Bip01 R Finger2"), f0 = Bone(g.transform, "Bip01 R Finger0");
            if (hand != null && f2 != null && f0 != null)
            {
                Vector3 wantF = (fwd + Vector3.up * 0.04f).normalized;
                hand.rotation = Quaternion.FromToRotation(f2.position - hand.position, wantF) * hand.rotation;
                Vector3 f = (f2.position - hand.position).normalized; Vector3 n = Vector3.Cross(f, f0.position - hand.position);
                float sign = float.Parse(Arg("-realPalmSign", "1"));
                float ang = Vector3.SignedAngle(Vector3.ProjectOnPlane(n, f), Vector3.up * sign, f);
                hand.rotation = Quaternion.AngleAxis(ang, f) * hand.rotation;
                Vector3 gap = rTarget - hand.position; if (gap.magnitude < 0.04f) hand.position += gap; Debug.Log("REAL hand gap " + gap.magnitude.ToString("F3"));
            }
            else Debug.LogWarning("REAL hand bones missing");
        }
        var hd = Bone(g.transform, "Bip01 Head"); if (hd != null) hd.rotation = Quaternion.AngleAxis(seated ? -24 : 14, Vector3.Cross(Vector3.up, (lookAt - pos).normalized)) * hd.rotation;
        Debug.Log("REAL human height " + BoundsOf(g).size.y + " bones " + (foot != null) + (Bone(g.transform, "Bip01 R UpperArm") != null));
        return g;
    }

    public static void Render()
    {
        string outDir = Arg("-realOut", "/tmp/real_frames"); int maxFrames = int.Parse(Arg("-realFrames", "100000")); int W = int.Parse(Arg("-realW", "1920")), H = int.Parse(Arg("-realH", "1080"));
        Directory.CreateDirectory(outDir);
        ShaderUtil.allowAsyncCompilation = false;
        FixImports();
        QualitySettings.SetQualityLevel(QualitySettings.names.Length - 1, true);
        var scene = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);
        var traj = JsonUtility.FromJson<Traj>(File.ReadAllText(A + Arg("-realTraj", "traj") + ".json")); bool toPalm = traj.palm != null && traj.palm.Length == 3;

        // This checkout's generic Kinema profile disables HDR and clips room shadows.
        // Prefer its existing cinematic URP profile when available; other URP projects
        // continue to use their own assigned pipeline.
        var cinematic = AssetDatabase.LoadAssetAtPath<UniversalRenderPipelineAsset>("Assets/Kinema/URP/KinemaURP_Cinematic.asset");
        if (traj.kind == "can" && cinematic != null) QualitySettings.renderPipeline = cinematic;

        // lighting
        var sky = new Material(Shader.Find("Skybox/Cubemap")); sky.SetTexture("_Tex", AssetDatabase.LoadAssetAtPath<Cubemap>(A + "HDRI/room.hdr")); sky.SetFloat("_Exposure", 1.0f);
        RenderSettings.skybox = sky; RenderSettings.ambientMode = AmbientMode.Skybox; RenderSettings.ambientIntensity = 1.0f; RenderSettings.defaultReflectionMode = DefaultReflectionMode.Skybox; RenderSettings.reflectionIntensity = 1f;
        var sun = new GameObject("window_light").AddComponent<Light>(); sun.type = LightType.Directional; sun.transform.rotation = Quaternion.Euler(42, 150, 0); sun.color = new Color(1f, 0.97f, 0.92f); sun.intensity = traj.kind == "can" ? 1.2f : 2.6f; sun.shadows = LightShadows.Soft; sun.shadowStrength = 0.85f;
        var fill = new GameObject("fill_light").AddComponent<Light>(); fill.type = LightType.Point; fill.transform.position = new Vector3(0.3f, 2.3f, -0.4f); fill.intensity = traj.kind == "can" ? 2f : 6f; fill.range = 7f; fill.color = new Color(1f, 0.9f, 0.78f); fill.shadows = LightShadows.Soft;
        DynamicGI.UpdateEnvironment();

        // room
        var floor = GameObject.CreatePrimitive(PrimitiveType.Plane); floor.name = "floor"; floor.transform.localScale = new Vector3(1.2f, 1, 1.2f);
        floor.GetComponent<Renderer>().sharedMaterial = Lit(Color.white, 0.45f, 0f, Find(A + "Textures", "floor_diff"), Find(A + "Textures", "floor_nor"), 6f);
        var wallMat = Lit(new Color(0.90f, 0.89f, 0.85f), 0.1f, 0f, null, Find(A + "Textures", "wall_nor"), 3f);
        foreach (var w in new[] { new[] { 0f, 1.4f, 2.6f, 12f, 2.8f, 0.1f }, new[] { -2.4f, 1.4f, 0f, 0.1f, 2.8f, 12f }, new[] { 3.6f, 1.4f, 0f, 0.1f, 2.8f, 12f } })
        { var g = GameObject.CreatePrimitive(PrimitiveType.Cube); g.name = "wall"; g.transform.position = new Vector3(w[0], w[1], w[2]); g.transform.localScale = new Vector3(w[3], w[4], w[5]); g.GetComponent<Renderer>().sharedMaterial = wallMat; }
        var skirt = GameObject.CreatePrimitive(PrimitiveType.Cube); skirt.name = "skirting"; skirt.transform.position = new Vector3(0, 0.05f, 2.54f); skirt.transform.localScale = new Vector3(12, 0.1f, 0.02f); skirt.GetComponent<Renderer>().sharedMaterial = Lit(new Color(0.95f, 0.95f, 0.93f), 0.5f, 0f);

        Furniture("small_wooden_table_01", new Vector3(0.29f, 0, 0), 0, new Vector3(0.30f, 0.71f, 0.50f));
        Furniture("wooden_bookshelf_worn", new Vector3(-1.25f, 0, 2.25f), 0);
        Furniture("potted_plant_02", new Vector3(-0.1f, 0, 2.15f), 0);
        if (toPalm) Furniture("modern_arm_chair_01", new Vector3(float.Parse(Arg("-realSeatX", "0.79")) + 0.10f, 0, 0), float.Parse(Arg("-realChairYaw", "-90")));
        else Furniture("modern_arm_chair_01", new Vector3(1.75f, 0, 1.75f), 180);
        Furniture("side_table_01", new Vector3(2.75f, 0, 2.1f), 0);

        // robot
        var robot = new GameObject("unitree_g1"); var bodies = new Transform[traj.nbodies]; var matCache = new Dictionary<string, Material>();
        for (int i = 0; i < traj.nbodies; i++) { var go = i == traj.nbodies - 1 ? (traj.kind == "can" ? Can(traj.object_radius, traj.object_height) : traj.kind == "bottle" ? Bottle() : Mug()) : new GameObject(traj.names[i]); if (i < traj.nbodies - 1) go.transform.SetParent(robot.transform, false); bodies[i] = go.transform; }
        foreach (var ge in traj.geoms)
        {
            var prefab = AssetDatabase.LoadAssetAtPath<GameObject>(A + "G1/" + ge.obj + ".obj"); if (prefab == null) continue;
            var g = (GameObject)Object.Instantiate(prefab, bodies[ge.body]); g.transform.localPosition = Vector3.zero; g.transform.localRotation = Quaternion.identity; g.transform.localScale = Vector3.one;
            string key = ge.r.ToString("F2") + ge.g.ToString("F2") + ge.b.ToString("F2");
            if (!matCache.ContainsKey(key)) { float lum = (ge.r + ge.g + ge.b) / 3f; var m = Lit(new Color(ge.r, ge.g, ge.b), lum > 0.5f ? 0.55f : 0.7f, lum > 0.5f ? 0.05f : 0.3f); m.SetFloat("_Cull", 0); matCache[key] = m; }
            foreach (var r in g.GetComponentsInChildren<Renderer>()) { var ms = r.sharedMaterials; for (int k = 0; k < ms.Length; k++) ms[k] = matCache[key]; r.sharedMaterials = ms; }
        }
        var steel = Lit(new Color(0.72f, 0.73f, 0.75f), 0.55f, 0.85f);
        foreach (var bz in new[] { new[] { 0.094f, 0.93f, 0f, 0.016f, 0.16f, 0.08f }, new[] { -0.086f, 0.93f, 0f, 0.016f, 0.16f, 0.20f } })
        { var g = GameObject.CreatePrimitive(PrimitiveType.Cube); g.name = "torso_brace"; g.transform.position = new Vector3(bz[0], bz[1], bz[2]); g.transform.localScale = new Vector3(bz[3], bz[4], bz[5]); g.GetComponent<Renderer>().sharedMaterial = steel; }

        // person, hands just beyond the handover point
        Vector3 goal = new Vector3(traj.goal[0], traj.goal[1], traj.goal[2]);
        if (toPalm)
        {
            Vector3 palm = new Vector3(traj.palm[0], traj.palm[1], traj.palm[2]); float sx = float.Parse(Arg("-realSeatX", "0.79"));
            Human(new Vector3(sx, 0, 0), new Vector3(0, 0, 0), palm + new Vector3(0.085f, -0.022f, 0.0f), new Vector3(sx - 0.38f, 0.60f, -0.20f), true, 1.66f, true);
        }
        else if (traj.kind == "can")
        {
            // Render-only receiving pose: the simulated can stays clamped by the robot.
            var person = Human(new Vector3(0.70f, 0, 0), Vector3.zero,
                goal + new Vector3(0.15f, -0.025f, 0.09f), goal + new Vector3(0.15f, -0.025f, -0.09f), false, 1.58f);
            foreach (var sd in new[] { "R", "L" })
            {
                var hand = Bone(person.transform, "Bip01 " + sd + " Hand");
                var finger = Bone(person.transform, "Bip01 " + sd + " Finger2");
                Aim(hand, finger, new Vector3(-1, 0.15f, 0));
            }
        }
        else Human(new Vector3(0.80f, 0, 0), new Vector3(0, 0, 0), goal + new Vector3(0.30f, -0.02f, 0.09f), goal + new Vector3(0.30f, -0.02f, -0.09f));

        // camera + post
        var camGo = new GameObject("camera"); var cam = camGo.AddComponent<Camera>(); cam.fieldOfView = 34; cam.nearClipPlane = 0.05f; cam.allowHDR = true; cam.allowMSAA = true;
        var cd = camGo.AddComponent<UniversalAdditionalCameraData>(); cd.renderPostProcessing = true; cd.antialiasing = AntialiasingMode.SubpixelMorphologicalAntiAliasing; cd.antialiasingQuality = AntialiasingQuality.High; cd.renderShadows = true;
        var vol = new GameObject("post").AddComponent<Volume>(); vol.isGlobal = true; var prof = ScriptableObject.CreateInstance<VolumeProfile>(); vol.sharedProfile = prof;
        var tm = prof.Add<Tonemapping>(true); tm.mode.Override(TonemappingMode.ACES);
        var bl = prof.Add<Bloom>(true); bl.intensity.Override(0.25f); bl.threshold.Override(1.0f);
        var vg = prof.Add<Vignette>(true); vg.intensity.Override(0.22f);
        var ca = prof.Add<ColorAdjustments>(true); ca.postExposure.Override(float.Parse(Arg("-realExposure", "0.5"))); ca.contrast.Override(8f); ca.saturation.Override(-4f);
        AssetDatabase.DeleteAsset(A + "PostProfile.asset");
        AssetDatabase.CreateAsset(prof, A + "PostProfile.asset");
        EditorSceneManager.SaveScene(scene, "Assets/Scenes/" + (traj.kind == "can" ? "RealCanHandover" : toPalm ? "RealBottleHandover" : "RealHandover") + ".unity");

        var rt = new RenderTexture(W, H, 24, RenderTextureFormat.ARGB32, RenderTextureReadWrite.sRGB); rt.antiAliasing = 4; var tex = new Texture2D(W, H, TextureFormat.RGB24, false);
        int lead = 20, hold = 70, total = Mathf.Min(maxFrames, lead + traj.nframes + hold); int stride = maxFrames < 1000 ? Mathf.Max(1, (lead + traj.nframes + hold) / maxFrames) : 1;
        Vector3 look = toPalm ? new Vector3(0.48f, 0.88f, 0) : new Vector3(0.36f, 0.98f, 0);
        Shader.WarmupAllShaders();
        for (int f = 0; f < total; f++)
        {
            int ff = f * stride; if (Arg("-realPose", "") == "final") ff = lead + traj.nframes + hold - 1; int k = Mathf.Clamp(ff - lead, 0, traj.nframes - 1);
            for (int i = 0; i < traj.nbodies; i++)
            {
                int o = (k * traj.nbodies + i) * 7;
                bodies[i].SetPositionAndRotation(new Vector3(traj.data[o], traj.data[o + 1], traj.data[o + 2]), new Quaternion(traj.data[o + 3], traj.data[o + 4], traj.data[o + 5], traj.data[o + 6]));
            }
            float u = ff / (float)(lead + traj.nframes + hold);
            camGo.transform.position = new Vector3(Mathf.Lerp(0.15f, 0.55f, u), Mathf.Lerp(1.38f, 1.30f, u), Mathf.Lerp(-2.75f, -2.45f, u)); camGo.transform.LookAt(look);
            if (Arg("-realShot", "wide") == "close") { camGo.transform.position = new Vector3(.60f, 1.25f, -1.25f); camGo.transform.LookAt(new Vector3(.30f, 1.02f, 0)); cam.fieldOfView = 32; }
            if (Arg("-realDebug", "") == "front") { camGo.transform.position = new Vector3(0.75f, 1.15f, -0.45f); camGo.transform.LookAt(new Vector3(0, 1.05f, 0)); }
            cam.targetTexture = rt;
            // URP's first renders can use stale material bindings after batch imports.
            // Warm the exact scene/camera before saving frame zero.
            if (f == 0) for (int warm = 0; warm < 16; warm++) cam.Render();
            cam.Render();
            RenderTexture.active = rt; tex.ReadPixels(new Rect(0, 0, W, H), 0, 0); tex.Apply(); RenderTexture.active = null;
            File.WriteAllBytes(Path.Combine(outDir, "f_" + f.ToString("D4") + ".jpg"), tex.EncodeToJPG(95));
        }
        EditorSceneManager.SaveScene(scene, "Assets/Scenes/" + (traj.kind == "can" ? "RealCanHandover" : toPalm ? "RealBottleHandover" : "RealHandover") + ".unity");
        Debug.Log("REAL rendered " + total + " frames to " + outDir);
        EditorApplication.Exit(0);
    }
}
