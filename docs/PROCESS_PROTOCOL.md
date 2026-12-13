# Generic simulator process protocol

`ProcessAdapter` implements the `SimAdapter` interface without requiring
ML-Agents, ROS, or any simulator-specific Python package. It uses UTF-8 JSON
objects separated by LF (`\n`), over a child process's stdin/stdout or a TCP
connection initiated by hbench. Flush every message. JSON strings must escape
embedded newlines. Only one request is outstanding at a time; no request IDs.

## Configuration and lifecycle

| Constructor / `--adapter-arg` | Default | Meaning |
| --- | --- | --- |
| `cmd` | None | Command string parsed with `shlex.split`, executed without a shell |
| `host`, `port` | None | TCP server address; provide both instead of `cmd` |
| `mode` | `trial` | `trial` or `step` |
| `timeout_s` | 120 | Positive finite wall-clock limit for each reply and TCP connection establishment |

Examples: `--adapter process --adapter-arg 'cmd=python my_shim.py'` or
`--adapter process --adapter-arg host=127.0.0.1 --adapter-arg port=7777`.
Shell expansion, redirection, and pipelines do not run inside `cmd`. Child stderr
appends to `.hbench-process.log` in the current working directory. Child stdin
and stdout are reserved for the protocol. TCP is plain and unauthenticated;
use a trusted local endpoint or an external tunnel for remote machines.

Connection and hello happen lazily on `info()` or `reset()`. `info()` returns the
hello metadata with `adapter_kwargs` replaced by this adapter's constructor
arguments, so manifest verification can rebuild it. The shim must remain
available with the same build/controller; use absolute command paths for replay
from another directory. `close()` sends close without awaiting a reply, then
releases sockets/pipes and terminates a child that does not exit promptly.

A missing reply or unfinished line raises built-in `TimeoutError`. An error
reply raises `RuntimeError`; EOF or malformed messages also raise. Read/protocol
failure closes the connection to prevent stale replies being assigned to later
trials. Create a new adapter to reconnect. The runner records exceptions during
a trial as crashes; a hello failure during manifest setup instead aborts setup.
The read deadline is separate from simulator task timeouts. Increase it for a
slow whole-trial run. Writes are synchronous; this timeout is not a general
watchdog for an endpoint that refuses to read requests.

## Requests: hbench → simulator

| `cmd` | Other fields | Reply |
| --- | --- | --- |
| `hello` | none | `hello` metadata |
| `run_trial` | `task`: TaskConfig object, `seed`: integer | `result` after the entire trial |
| `reset` | `task`: TaskConfig object, `seed`: integer | `step` with initial `t`, `done:false`, `torso_h` (or an immediate result) |
| `step` | `n`: positive integer (currently 1) | `step`; if done, immediately followed by `result` |
| `close` | none | No reply; close connection / exit shim |

Task fields are `id`, `category`, `scene`, `timeout_s`, `success`, `source`,
`provisional`, `params`, and `description`, exactly as in `hbench/types.py`.
Apply both simulator and controller seeds before advancing physics. Task time is
simulation time. End the trial on success, fall, out of bounds, or task timeout.

Trial mode maps adapter `reset()` to `run_trial`, caches the returned TrialRaw,
and makes `done()` true. No individual steps cross the transport. Step mode
maps `reset()` to reset and `step()` to one fixed step; terminal results are
cached for `result()`. A terminal `result` can also directly replace a step
reply. A terminal step's following result needs no additional request. Do not
send unsolicited messages or acknowledgements beyond this table.

## Replies: simulator → hbench

| `type` | Fields |
| --- | --- |
| `hello` | `robot`, `controller`, `controller_checksum`, `sim`, `sim_version`, `fixed_dt`; optional build/checksum/physics metadata |
| `step` | `t`: simulation seconds, `done`: boolean, `torso_h`: meters; optional `events`: list of event-name strings |
| `result` | TrialRaw fields below, directly on this object (no nested `result` key) |
| `error` | `message`: diagnostic string |

Required result fields: `success` (bool), `failure_reason` (null or `fall`,
`timeout`, `out_of_bounds`, `crash`, `task_failed`), `sim_time_s` (seconds),
`events` (objects such as `{"t":0.0,"type":"task_start"}`), `pose_trace`
(rows `[t,x,y,z,yaw]`), and `final_state` (JSON object, normally `robot` pose/joints
plus an `objects` mapping). Optional fields default as in TrialRaw:
`falls=0`, `distance_m=0.0`, `path_deviation_m=0.0`, `energy_proxy=0.0`,
`video_path=null`. Additional result keys are ignored. Use finite JSON numbers
and stable object IDs/order of numeric arrays for deterministic hashes. Send
actual simulator state, not a claimed hash; hbench calculates the hash itself.

## Minimal Python shim (20 lines)

This trial-only example wraps the mock. Run with hbench installed or repository
root on `PYTHONPATH`. The full checkout-friendly shim also supports step mode.

```python
import json, sys
from dataclasses import asdict
from hbench.adapters.mock import MockAdapter
from hbench.types import TaskConfig
sim = MockAdapter()
for line in sys.stdin:
    try:
        q = json.loads(line)
        if q['cmd'] == 'close': break
        if q['cmd'] == 'hello':
            r = dict(sim.info(), type='hello')
        elif q['cmd'] == 'run_trial':
            sim.reset(TaskConfig(**q['task']), q['seed'])
            while not sim.done(): sim.step()
            r = dict(asdict(sim.result()), type='result')
        else: raise ValueError('unsupported command')
    except Exception as e:
        r = dict(type='error', message=str(e))
    print(json.dumps(r), flush=True)
sim.close()
```

## Unity / C# TCP skeleton (~40 lines)

Use Unity's Newtonsoft JSON package (`com.unity.nuget.newtonsoft-json`) or adapt
the serializer. This skeleton demonstrates framing and request dispatch. Supply
an `IBenchSim` component implementing real reset, seeded fixed stepping, task
predicates, and TrialRaw serialization. It deliberately invents no robot API.
`Tick()` advances exactly one fixed simulation step; return result fields with
snake_case keys. `Info()` returns the metadata fields, without `type`.

Network reads run asynchronously, while dispatch resumes on Unity's main-thread
synchronization context because `Start()` is invoked there. Never move the
Unity API calls to `Task.Run`. Only one client is served at once; disposal on
play-mode exit cancels blocked socket operations.

```csharp
using System;
using System.IO;
using System.Net;
using System.Net.Sockets;
using System.Threading.Tasks;
using UnityEngine;
using Newtonsoft.Json.Linq;
public interface IBenchSim {
    JObject Info(); void Reset(JObject task, int seed);
    bool Done { get; } void Tick(); JObject Result();
}
public class BenchTcp : MonoBehaviour {
    public MonoBehaviour bridge; // assign a component implementing IBenchSim
    TcpListener listener; TcpClient client;
    bool stopping;
    async void Start() {
        var sim = (IBenchSim)bridge;
        listener = new TcpListener(IPAddress.Loopback, 7777);
        listener.Start();
        try { while (!stopping) {
            using (client = await listener.AcceptTcpClientAsync())
            using (var stream = client.GetStream())
            using (var reader = new StreamReader(stream))
            using (var writer = new StreamWriter(stream, new System.Text.UTF8Encoding(false)) { AutoFlush = true }) {
                string line;
                while ((line = await reader.ReadLineAsync()) != null) {
                    JObject reply;
                    try {
                        var q = JObject.Parse(line); var cmd = (string)q["cmd"];
                        if (cmd == "close") break;
                        if (cmd == "hello") { reply = sim.Info(); reply["type"] = "hello"; }
                        else if (cmd == "run_trial") {
                            sim.Reset((JObject)q["task"], (int)q["seed"]);
                            while (!sim.Done) { sim.Tick(); await Task.Yield(); }
                            reply = sim.Result(); reply["type"] = "result";
                        } else throw new Exception("trial mode only");
                    } catch (Exception e) { reply = new JObject { ["type"] = "error", ["message"] = e.Message }; }
                    await writer.WriteLineAsync(reply.ToString(Newtonsoft.Json.Formatting.None));
                }
            }
        }} catch (Exception e) { if (!stopping) Debug.LogException(e); }
    }
    void OnDestroy() { stopping = true; client?.Close(); listener?.Stop(); }
}
```

For step mode add reset and step dispatch using the reply table. Keep physics
manual and fixed-dt, seed all random sources, and disable competing automatic
physics/controller updates as appropriate for the supplied robot. Determinism
must be established on the actual build and machine; this bridge only preserves
messages. The C# skeleton has not been compiled against the organizer project.
