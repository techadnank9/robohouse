using Unity.MLAgents;
using Unity.MLAgents.Actuators;
using Unity.MLAgents.Sensors;

namespace HBench
{
    // Transport only. The humanoid must use its own controller/inference bridge.
    public sealed class HBenchTransportAgent : Agent
    {
        public override void CollectObservations(VectorSensor sensor) { sensor.AddObservation(0f); }
        public override void OnActionReceived(ActionBuffers actions) { }
        public override void Heuristic(in ActionBuffers actionsOut)
        {
            var values = actionsOut.ContinuousActions;
            values[0] = 0f;
        }
    }
}
