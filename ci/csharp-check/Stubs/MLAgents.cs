// Compile-only API subset; NEVER copy into a Unity project or execute this assembly.
// Signatures copied from Unity-Technologies/ml-agents at
// 4649106d09088a6135397e0f8ed7015ec600834a, com.unity.ml-agents/Runtime.
// See README.md for source paths and coverage. Bodies deliberately throw.
using System;
using UnityEngine;
using Unity.MLAgents.Actuators;
using Unity.MLAgents.Sensors;

namespace Unity.MLAgents
{
    // Academy.cs (depends on Unity.InferenceEngine in the real runtime).
    public class Academy : IDisposable
    {
        protected Academy() { throw new NotSupportedException(); }
        public static bool IsInitialized => throw new NotSupportedException();
        public static Academy Instance => throw new NotSupportedException();
        public bool AutomaticSteppingEnabled
        {
            get => throw new NotSupportedException();
            set => throw new NotSupportedException();
        }
        public void EnvironmentStep() { throw new NotSupportedException(); }
        public void Dispose() { throw new NotSupportedException(); }
    }

    // Agent.cs: retain inheritance, interfaces, virtual and `in` modifiers.
    public partial class Agent : MonoBehaviour, ISerializationCallbackReceiver, IActionReceiver, IHeuristicProvider
    {
        public void RequestDecision() { throw new NotSupportedException(); }
        public virtual void CollectObservations(VectorSensor sensor) { throw new NotSupportedException(); }
        public virtual void OnActionReceived(ActionBuffers actions) { throw new NotSupportedException(); }
        public virtual void Heuristic(in ActionBuffers actionsOut) { throw new NotSupportedException(); }
        public virtual void WriteDiscreteActionMask(IDiscreteActionMask actionMask) { throw new NotSupportedException(); }
        public void OnBeforeSerialize() { throw new NotSupportedException(); }
        public void OnAfterDeserialize() { throw new NotSupportedException(); }
    }
}

namespace Unity.MLAgents.Policies
{
    // Policies/BehaviorParameters.cs. BrainParameters itself is real upstream source.
    [Serializable]
    public enum BehaviorType { Default, HeuristicOnly, InferenceOnly }
    public class BehaviorParameters : MonoBehaviour
    {
        public BrainParameters BrainParameters
        {
            get => throw new NotSupportedException();
            internal set => throw new NotSupportedException();
        }
        public BehaviorType BehaviorType
        {
            get => throw new NotSupportedException();
            set => throw new NotSupportedException();
        }
        public string BehaviorName
        {
            get => throw new NotSupportedException();
            set => throw new NotSupportedException();
        }
    }
}

namespace Unity.MLAgents.Sensors
{
    // Sensors/ISensor.cs.
    public enum ObservationType { Default = 0, GoalSignal = 1 }
    // Sensors/VectorSensor.cs: only the float overload used by HBench is exposed.
    public class VectorSensor
    {
        public VectorSensor(int observationSize, string name = null, ObservationType observationType = ObservationType.Default)
        { throw new NotSupportedException(); }
        public void AddObservation(float observation) { throw new NotSupportedException(); }
    }
}
