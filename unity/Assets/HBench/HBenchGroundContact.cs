using System;
using UnityEngine;

namespace HBench
{
    // Installed on each rigid/articulation body, because collision callbacks are
    // delivered to the owning body rather than necessarily to child colliders.
    public sealed class HBenchGroundContact : MonoBehaviour
    {
        public HBenchSceneBindings bindings;
        public HBenchTrialRunner runner;
        void OnCollisionEnter(Collision collision) { Check(collision); }
        void OnCollisionStay(Collision collision) { Check(collision); }
        void Check(Collision collision)
        {
            if (bindings == null || runner == null) return;
            foreach (var contact in collision.contacts)
            {
                Collider own = contact.thisCollider;
                Collider other = contact.otherCollider;
                if (!own.transform.IsChildOf(bindings.robotRoot))
                { var swap = own; own = other; other = swap; }
                if (!own.transform.IsChildOf(bindings.robotRoot)) continue;
                if ((bindings.groundLayers.value & (1 << other.gameObject.layer)) == 0) continue;
                if (Array.IndexOf(bindings.footColliders ?? new Collider[0], own) < 0)
                    runner.ReportGroundContact();
            }
        }
    }
}
