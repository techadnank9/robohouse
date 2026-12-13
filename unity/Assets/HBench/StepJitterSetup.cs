using System;
using System.Collections.Generic;
using UnityEngine;

namespace HBench
{
    public sealed class StepJitterSetup : MonoBehaviour, ISeededTaskSetup
    {
        public Transform robotRoot;
        public Transform[] placedObjects = new Transform[0];
        public float startJitterM = 0.02f, objectJitterM = 0.02f, yawJitterDegrees = 2;
        public void Setup(System.Random rng, Dictionary<string, object> parameters)
        {
            float start = Read(parameters, "start_jitter_m", startJitterM);
            float objects = Read(parameters, "object_jitter_m", objectJitterM);
            float yaw = Read(parameters, "yaw_jitter_degrees", yawJitterDegrees);
            if (robotRoot != null) Jitter(robotRoot, rng, start, yaw);
            foreach (var obj in placedObjects) if (obj != null) Jitter(obj, rng, objects, yaw);
        }
        static float Read(Dictionary<string, object> p, string key, float fallback)
        { return p.TryGetValue(key, out object value) ? Convert.ToSingle(value) : fallback; }
        static float Offset(System.Random rng, float max) { return (float)(rng.NextDouble() * 2 - 1) * max; }
        static void Jitter(Transform tr, System.Random rng, float position, float yaw)
        {
            var p = tr.position + new Vector3(Offset(rng, position), 0, Offset(rng, position));
            var q = Quaternion.AngleAxis(Offset(rng, yaw), Vector3.up) * tr.rotation;
            var articulation = tr.GetComponent<ArticulationBody>();
            if (articulation != null && articulation.isRoot) articulation.TeleportRoot(p, q);
            else tr.SetPositionAndRotation(p, q);
        }
    }
}
