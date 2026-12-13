using UnityEngine;

namespace HBench
{
    public sealed class CarryBoxSuccess : MonoBehaviour, ITaskSuccess
    {
        public Collider carriedObject;
        public Collider targetZone;
        public bool Succeeded()
        {
            if (carriedObject == null || !carriedObject.enabled ||
                !carriedObject.gameObject.activeInHierarchy || targetZone == null) return false;
            // Conservative containment: all eight corners of the object's world AABB.
            var b = carriedObject.bounds;
            for (int i = 0; i < 8; i++)
            {
                var p = b.center + Vector3.Scale(b.extents, new Vector3((i & 1) == 0 ? -1 : 1,
                    (i & 2) == 0 ? -1 : 1, (i & 4) == 0 ? -1 : 1));
                if (!HBenchTrialRunner.Inside(targetZone, p)) return false;
            }
            return true;
        }
        public bool Failed(out string reason) { reason = null; return false; }
    }
}
