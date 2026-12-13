using UnityEngine;

namespace HBench
{
    public sealed class GoalRegionSuccess : MonoBehaviour, ITaskSuccess
    {
        public Transform robotRoot;
        public Collider goalZone;
        public bool Succeeded()
        {
            // Runner checks falls first, including contact on the winning tick.
            return robotRoot != null && goalZone != null && HBenchTrialRunner.Inside(goalZone, robotRoot.position);
        }
        public bool Failed(out string reason) { reason = null; return false; }
    }
}
