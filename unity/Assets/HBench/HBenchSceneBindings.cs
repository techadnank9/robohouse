using UnityEngine;

namespace HBench
{
    public sealed class HBenchSceneBindings : MonoBehaviour
    {
        public Transform robotRoot;
        public Transform torso;
        public Transform goal;
        [Tooltip("Component implementing IHumanoidController; owns control and inference stepping.")]
        public MonoBehaviour controller;
        [Tooltip("Component implementing ITaskSuccess. Must match the task's success predicate.")]
        public MonoBehaviour success;
        public string successPredicate = "reached_goal_without_fall";
        public string robotName = "unknown";
        [Tooltip("Workshop-specific threshold, not a NIST requirement. World Y coordinate.")]
        public float torsoMinHeight = 0.4f;
        public LayerMask groundLayers;
        public Collider[] footColliders;
        [Tooltip("Optional bounds; robot root must stay inside. Use a trigger collider.")]
        public Collider allowedBounds;
        [Tooltip("Assign a project tag to include tagged objects in final state; empty disables.")]
        public string recordedObjectTag = "";
        public Camera captureCamera;
    }
}
