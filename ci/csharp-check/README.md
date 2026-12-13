# Editor-free HBench C# compile check

From the repository root, run `ci/csharp-check/check.sh`. Requires the .NET 8 SDK
at `~/.dotnet/dotnet`, git, curl, shasum, and network access on first use. The script
keeps DOTNET_CLI_HOME and NUGET_PACKAGES inside this directory. No Unity Editor
or Python dependencies are required. Do not run or deploy the resulting DLL.

Equivalent direct invocation (including automatic dependency preparation):

```sh
DOTNET_CLI_HOME="$PWD/ci/csharp-check/.home" \
NUGET_PACKAGES="$PWD/ci/csharp-check/.nuget" \
~/.dotnet/dotnet build ci/csharp-check
```

The project uses netstandard2.1, C# 9, nullable disabled, and the Unity 2022.2+
physics branch. It includes every `unity/Assets/HBench/*.cs` file.

## Pinned references

- [RocketModFix.UnityEngine.Redist 2022.3.62.3](https://www.nuget.org/packages/RocketModFix.UnityEngine.Redist/2022.3.62.3):
  third-party redistribution of Unity engine assemblies, including
  UnityEngine.CoreModule, PhysicsModule and ImageConversionModule. These are real
  assemblies used as compiler references, not homemade Unity stubs. The suggested
  Unity3D.UnityEngine, UnityEngine.Modules and Unity3D.SDK packages only offered
  2020/2021 versions when checked.
- [Newtonsoft.Json 13.0.3](https://www.nuget.org/packages/Newtonsoft.Json/13.0.3).
- [ML-Agents source revision 4649106d09088a6135397e0f8ed7015ec600834a](https://github.com/Unity-Technologies/ml-agents/tree/4649106d09088a6135397e0f8ed7015ec600834a/com.unity.ml-agents/Runtime).
  `fetch-mlagents.sh` sparse-clones Runtime into ignored `.deps/ml-agents`.

NuGet's service-index request failed with NU1301 in the restricted macOS builder,
while curl successfully downloaded the same NuGet resources. `fetch-packages.sh`
therefore downloads the two original archives over verified HTTPS into an ignored
local feed, checks pinned SHA-256 hashes, then NuGet performs normal locked restore.
`packages.lock.json` also records NuGet content hashes. NuGet audit is disabled for
this isolated offline feed; this check is not a dependency vulnerability scan.

## Real source versus stubs

Unmodified upstream source is compiled for SideChannel, SideChannelManager,
IncomingMessage, OutgoingMessage, UnityAgentsException, BrainParameters, ActionSpec,
ActionSegment, ActionBuffers (in IActionReceiver.cs), and actuator interfaces.

Academy imports Unity.InferenceEngine; Agent and BehaviorParameters pull in policy,
inference and communicator dependencies. Instead of rebuilding those Unity packages,
`Stubs/MLAgents.cs` contains only the API subset needed by HBench, copied from these
files at the pinned revision:

| Stub | Upstream Runtime file | Checked members |
| --- | --- | --- |
| Academy | Academy.cs | Instance, IsInitialized, AutomaticSteppingEnabled, EnvironmentStep, Dispose |
| Agent | Agent.cs | RequestDecision, CollectObservations, OnActionReceived, Heuristic (`in` ActionBuffers), serialization and action-mask interfaces |
| BehaviorParameters / BehaviorType | Policies/BehaviorParameters.cs | BrainParameters (internal setter), BehaviorName, BehaviorType, enum values |
| VectorSensor / ObservationType | Sensors/VectorSensor.cs / Sensors/ISensor.cs | Constructor and AddObservation(float), enum values |

This is a signature subset, not the complete ML-Agents API or implementation.
VectorSensor's unrelated sensor interfaces and methods are omitted. Stub bodies
throw NotSupportedException; the side-channel classes and action buffer types are
real source. Do not broaden a stub to make a failing call compile without checking
the upstream declaration first. Upstream source is Apache-2.0 licensed; its license
is retained in the checkout, with attribution in the stub file.

## Result and limits

Initial check: all 11 HBench scripts compiled with **0 warnings and 0 errors**.
No genuine C# compile errors were found and no Unity scripts were changed.

This does not validate serialization/inspector assignments, scene loading, native
physics, lifecycle ordering, Python/ML-Agents protocol compatibility, inference,
or rendering. ML-Agents is pinned to the source revision above, not necessarily
the workshop's package. Compile in the actual Editor with its actual package set.
Unity 6's conditional FindObjectsByType branch is not compiled by this 2022.3
check, and Unity 6 versus 2022 API/runtime differences still need Editor coverage.
