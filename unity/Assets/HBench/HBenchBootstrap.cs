using System;
using System.IO;
using System.Linq;
using UnityEngine;
using UnityEngine.SceneManagement;
using Unity.MLAgents;
using Unity.MLAgents.Policies;
using Unity.MLAgents.Actuators;
using Unity.MLAgents.SideChannels;

namespace HBench
{
    [DefaultExecutionOrder(-10000)]
    public sealed class HBenchBootstrap : MonoBehaviour
    {
        public float fixedDt = 0.02f;
        [Tooltip("Explicit attestation: Project Settings > Physics > Enhanced Determinism. Not a runtime toggle.")]
        public bool enhancedDeterminismConfirmed;
        HBenchChannel channel;
        HBenchTrialRunner runner;
        HBenchTransportAgent pump;
        static HBenchBootstrap instance;
        bool previousAutomaticStepping;
        float previousFixedDt;
#if UNITY_2022_2_OR_NEWER
        SimulationMode previousSimulationMode;
#else
        bool previousAutoSimulation;
#endif
        void Awake()
        {
            if (instance != null) { Destroy(gameObject); return; }
            instance = this;
            DontDestroyOnLoad(gameObject);
            if (fixedDt <= 0 || float.IsNaN(fixedDt) || float.IsInfinity(fixedDt))
                throw new ArgumentException("HBench fixedDt must be positive and finite");
            channel = new HBenchChannel();
            SideChannelManager.RegisterSideChannel(channel);
            previousFixedDt = Time.fixedDeltaTime;
            Time.fixedDeltaTime = fixedDt;
#if UNITY_2022_2_OR_NEWER
            previousSimulationMode = Physics.simulationMode;
            Physics.simulationMode = SimulationMode.Script;
#else
            previousAutoSimulation = Physics.autoSimulation;
            Physics.autoSimulation = false;
#endif
            if (!enhancedDeterminismConfirmed)
                Debug.LogWarning("HBench: enhanced determinism is NOT confirmed. Enable Project Settings > Physics > Enhanced Determinism and attest on bootstrap.");
            runner = gameObject.AddComponent<HBenchTrialRunner>();
            runner.Configure(channel, this);
            // A dedicated remote agent guarantees an exchange even if every robot
            // uses HeuristicOnly/InferenceOnly. Its dummy action never controls a joint.
            var child = new GameObject("HBenchTransport");
            child.transform.SetParent(transform);
            var behavior = child.AddComponent<BehaviorParameters>();
            behavior.BehaviorName = "HBenchTransport";
            behavior.BehaviorType = BehaviorType.Default;
            behavior.BrainParameters.VectorObservationSize = 1;
            behavior.BrainParameters.ActionSpec = ActionSpec.MakeContinuous(1);
            pump = child.AddComponent<HBenchTransportAgent>();
            previousAutomaticStepping = Academy.Instance.AutomaticSteppingEnabled;
            Academy.Instance.AutomaticSteppingEnabled = false;
            SendHello(null, null);
        }
        public void SendHello(IHumanoidController controller, string robot)
        {
            channel.Send(new {
                type = "hello", unity_version = Application.unityVersion,
                fixed_dt = fixedDt, solver_iterations = Physics.defaultSolverIterations,
                enhanced_determinism = enhancedDeterminismConfirmed,
                enhanced_determinism_source = "inspector_attestation",
                scene_list = Enumerable.Range(0, SceneManager.sceneCountInBuildSettings)
                    .Select(i => Path.GetFileNameWithoutExtension(SceneUtility.GetScenePathByBuildIndex(i))).ToArray(),
                controller = controller == null ? "unbound" : controller.Name,
                controller_checksum = controller == null ? "unknown" : controller.Checksum,
                robot = robot ?? "unbound"
            });
        }
        void Update()
        {
            // Commands from the previous exchange run before the next observation.
            // Results are therefore delivered during the next Python env.step().
            if (runner.IsLoading) return;
            while (channel.Commands.Count > 0 && !runner.IsLoading)
            {
                try { runner.Handle(channel.Commands.Dequeue()); }
                catch (Exception e) { runner.Abort(); channel.Send(new { type = "error", message = e.ToString() }); }
            }
            if (runner.IsLoading) return;
            pump.RequestDecision();
            Academy.Instance.EnvironmentStep();
        }
        void OnDestroy()
        {
            if (instance != this) return;
            SideChannelManager.UnregisterSideChannel(channel);
            if (Academy.IsInitialized) Academy.Instance.AutomaticSteppingEnabled = previousAutomaticStepping;
            Time.fixedDeltaTime = previousFixedDt;
#if UNITY_2022_2_OR_NEWER
            Physics.simulationMode = previousSimulationMode;
#else
            Physics.autoSimulation = previousAutoSimulation;
#endif
            instance = null;
        }
    }
}
