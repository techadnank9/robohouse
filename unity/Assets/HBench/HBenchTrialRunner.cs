using System;
using System.Collections;
using System.Collections.Generic;
using System.Linq;
using Newtonsoft.Json.Linq;
using UnityEngine;
using UnityEngine.SceneManagement;

namespace HBench
{
    public sealed class HBenchTrialRunner : MonoBehaviour
    {
        HBenchChannel channel;
        HBenchBootstrap bootstrap;
        HBenchSceneBindings bindings;
        IHumanoidController controller;
        ITaskSuccess predicate;
        HBenchFrameCapture capture;
        JObject config;
        bool active, groundContact;
        public bool IsLoading { get; private set; }
        public bool HasFallen { get; private set; }
        float t, timeout, nextSample, distance, deviation, energy;
        int ticks, maxTicks, nextEvent;
        Vector3 start, previous, goal;
        ArticulationBody[] joints;
        Transform[] fallbackJoints;
        Quaternion[] previousRotations;
        readonly List<Dictionary<string, object>> events = new List<Dictionary<string, object>>();
        readonly List<float[]> trace = new List<float[]>();
        public void Configure(HBenchChannel c, HBenchBootstrap b) { channel = c; bootstrap = b; }
        public void Abort() { active = false; IsLoading = false; }
        public void Handle(JObject command)
        {
            switch ((string)command["cmd"])
            {
                case "reset":
                    StopAllCoroutines();
                    Abort(); config = command;
                    StartCoroutine(Load());
                    break;
                case "run_trial":
                    RequireActive();
                    while (active) Tick();
                    break;
                case "step": RequireActive(); Tick(); break;
                default: throw new ArgumentException("Unknown HBench command");
            }
        }
        IEnumerator Load()
        {
            IsLoading = true;
            // LoadScene is synchronous API, but activation/lifecycle finish next frame.
            int seed = 0;
            bool loaded = false;
            try
            {
                // Iterator exceptions do not propagate to Handle's caller. Keep
                // decoding inside this catch too, or IsLoading stays true forever.
                string scene = (string)config["scene"];
                if (string.IsNullOrWhiteSpace(scene)) throw new ArgumentException("Missing scene");
                seed = (int)config["seed"];
                UnityEngine.Random.InitState(seed); // also seed scene Awake/OnEnable
                SceneManager.LoadScene(scene, LoadSceneMode.Single);
                loaded = true;
            }
            catch (Exception e)
            {
                Abort(); channel.Send(new { type = "error", message = e.ToString() });
            }
            if (!loaded) yield break;
            yield return null;
            try { InitializeTrial(seed); }
            catch (Exception e) { Abort(); channel.Send(new { type = "error", message = e.ToString() }); }
            IsLoading = false;
        }
        void InitializeTrial(int seed)
        {
#if UNITY_6000_0_OR_NEWER
            var behaviours = FindObjectsByType<MonoBehaviour>(FindObjectsSortMode.None);
#else
            var behaviours = FindObjectsOfType<MonoBehaviour>();
#endif
            var all = behaviours.Where(x => x.gameObject.scene == SceneManager.GetActiveScene())
                .OrderBy(x => StablePath(x.transform), StringComparer.Ordinal).ThenBy(x => x.GetType().FullName, StringComparer.Ordinal).ToArray();
            var candidates = all.OfType<HBenchSceneBindings>().ToArray();
            if (candidates.Length != 1) throw new Exception("Scene needs exactly one HBenchSceneBindings");
            bindings = candidates[0];
            controller = bindings.controller as IHumanoidController;
            predicate = bindings.success as ITaskSuccess;
            if (bindings.robotRoot == null || bindings.torso == null || controller == null || predicate == null)
                throw new Exception("Bind robotRoot, torso, controller and success on HBenchSceneBindings");
            if (bindings.successPredicate != (string)config["success"])
                throw new Exception("Scene successPredicate does not match task.success");
            timeout = (float)config["timeout_s"];
            if (timeout <= 0 || float.IsNaN(timeout) || float.IsInfinity(timeout)) throw new Exception("Invalid timeout_s");
            double tickBudget = Math.Ceiling((double)timeout / bootstrap.FixedDt);
            if (tickBudget > int.MaxValue || tickBudget * bootstrap.FixedDt > float.MaxValue)
                throw new Exception("timeout_s / fixedDt exceeds the supported tick budget");
            maxTicks = (int)tickBudget;
            var parameters = config["params"] is JObject p ? p.ToObject<Dictionary<string, object>>() : new Dictionary<string, object>();
            UnityEngine.Random.InitState(seed);
            var rng = new System.Random(seed);
            foreach (var setup in all.OfType<ISeededTaskSetup>()) setup.Setup(rng, parameters);
            controller.Init(seed);
            Physics.SyncTransforms();
            joints = bindings.robotRoot.GetComponentsInChildren<ArticulationBody>().OrderBy(x => StablePath(x.transform), StringComparer.Ordinal).ToArray();
            fallbackJoints = bindings.robotRoot.GetComponentsInChildren<Transform>().OrderBy(StablePath, StringComparer.Ordinal).ToArray();
            previousRotations = fallbackJoints.Select(x => x.localRotation).ToArray();
            foreach (var collider in bindings.robotRoot.GetComponentsInChildren<Collider>())
            {
                GameObject owner = collider.attachedRigidbody != null ? collider.attachedRigidbody.gameObject :
                    collider.attachedArticulationBody != null ? collider.attachedArticulationBody.gameObject : collider.gameObject;
                var sensor = owner.GetComponent<HBenchGroundContact>() ?? owner.AddComponent<HBenchGroundContact>();
                sensor.bindings = bindings; sensor.runner = this;
            }
            t = nextSample = distance = deviation = energy = 0;
            ticks = nextEvent = 0; HasFallen = groundContact = false;
            events.Clear(); trace.Clear();
            start = previous = bindings.robotRoot.position;
            goal = bindings.goal != null ? bindings.goal.position : start;
            capture = GetComponent<HBenchFrameCapture>() ?? gameObject.AddComponent<HBenchFrameCapture>();
            capture.Configure((bool?)config["capture_video"] ?? false, (string)config["video_path"], bindings.captureCamera);
            active = true;
            Event("task_start"); Sample(); nextSample = .1f;
            capture.Capture(t);
            bootstrap.SendHello(controller, bindings.robotName);
            SendStep();
        }
        void RequireActive() { if (!active) throw new InvalidOperationException("Reset a scene before running a trial"); }
        public void ReportGroundContact() { if (active) groundContact = true; }
        void Event(string kind) { events.Add(new Dictionary<string, object> { { "t", t }, { "type", kind } }); }
        void Sample()
        {
            var p = bindings.robotRoot.position;
            trace.Add(new[] { t, p.x, p.y, p.z, bindings.robotRoot.eulerAngles.y });
        }
        void Tick()
        {
            float dt = bootstrap.FixedDt;
            controller.Tick(dt);
            Physics.SyncTransforms();
            Physics.Simulate(dt);
            t = ++ticks * dt;
            var position = bindings.robotRoot.position;
            distance += Vector3.Distance(position, previous); previous = position;
            Vector3 segment = goal - start;
            var nearest = start + segment * (segment.sqrMagnitude > 0 ? Mathf.Clamp01(Vector3.Dot(position - start, segment) / segment.sqrMagnitude) : 0);
            deviation += Vector3.Distance(position, nearest);
            if (joints.Length > 0)
            {
                foreach (var joint in joints)
                {
                    var velocity = joint.jointVelocity;
                    var force = joint.jointForce;
                    for (int i = 0; i < velocity.dofCount; i++) energy += Mathf.Abs(force[i] * velocity[i]) * dt;
                }
            }
            else
            {
                for (int i = 0; i < fallbackJoints.Length; i++)
                {
                    energy += Quaternion.Angle(previousRotations[i], fallbackJoints[i].localRotation) * Mathf.Deg2Rad;
                    previousRotations[i] = fallbackJoints[i].localRotation;
                }
            }
            if (t + 1e-6f >= nextSample) { Sample(); nextSample += .1f; }
            capture.Capture(t);
            // Failure wins over success on the same physics tick.
            if (groundContact || bindings.torso.position.y < bindings.torsoMinHeight)
            { HasFallen = true; Finish(false, "fall"); }
            else if (bindings.allowedBounds != null && !Inside(bindings.allowedBounds, position)) Finish(false, "out_of_bounds");
            else if (predicate.Failed(out string reason)) Finish(false, NormalizeReason(reason));
            else if (predicate.Succeeded()) Finish(true, null);
            else if (ticks >= maxTicks || t + 1e-6f >= timeout) Finish(false, "timeout");
            if (active) SendStep();
        }
        void SendStep()
        {
            // StepInfo.events is a list of strings; result.events contains objects.
            var stepEvents = events.Skip(nextEvent).Select(e => (string)e["type"]).ToArray();
            channel.Send(new { type = "step", t, torso_h = bindings.torso.position.y, events = stepEvents });
            nextEvent = events.Count;
        }
        static string NormalizeReason(string value)
        {
            return value == "fall" || value == "timeout" || value == "out_of_bounds" || value == "crash"
                ? value : "task_failed";
        }
        public static bool Inside(Collider volume, Vector3 p)
        {
            // ClosestPoint returns p for a disabled collider, which would otherwise
            // make a disabled goal accept every position.
            return volume != null && volume.enabled && volume.gameObject.activeInHierarchy &&
                (volume.ClosestPoint(p) - p).sqrMagnitude < 1e-8f;
        }
        void Finish(bool success, string reason)
        {
            if (reason == "fall") HasFallen = true;
            Event(success ? "task_success" : reason);
            if (trace.Count == 0 || trace[trace.Count - 1][0] != t) Sample();
            var robot = Pose(bindings.robotRoot).ToList();
            foreach (var joint in joints)
            {
                var positions = joint.jointPosition;
                for (int i = 0; i < positions.dofCount; i++) robot.Add(Round(positions[i]));
            }
            var objects = new SortedDictionary<string, float[]>(StringComparer.Ordinal);
            if (!string.IsNullOrEmpty(bindings.recordedObjectTag))
                foreach (var obj in GameObject.FindGameObjectsWithTag(bindings.recordedObjectTag))
                    objects.Add(StablePath(obj.transform), Pose(obj.transform));
            active = false;
            SendStep();
            channel.Send(new {
                type = "result", success, failure_reason = reason, sim_time_s = t,
                events, pose_trace = trace,
                final_state = new { robot, objects }, falls = HasFallen ? 1 : 0,
                distance_m = distance, path_deviation_m = ticks > 0 ? deviation / ticks : 0,
                energy_proxy = energy, video_path = capture.OutputDirectory
            });
        }
        static float Round(float v) { return (float)Math.Round(v, 4, MidpointRounding.ToEven); }
        static float[] Pose(Transform tr)
        {
            var p = tr.position; var q = tr.rotation;
            return new[] { Round(p.x), Round(p.y), Round(p.z), Round(q.x), Round(q.y), Round(q.z), Round(q.w) };
        }
        static string StablePath(Transform tr)
        {
            string path = tr.name + "[" + tr.GetSiblingIndex() + "]";
            while (tr.parent != null) { tr = tr.parent; path = tr.name + "[" + tr.GetSiblingIndex() + "]/" + path; }
            return path;
        }
    }
}
