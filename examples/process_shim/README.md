# Simulator process shims

From the repository root, run the deterministic mock through a real subprocess:

```sh
.venv/bin/python -m hbench run --suite suites/smoke.yaml --adapter process \
  --adapter-arg 'cmd=.venv/bin/python examples/process_shim/mock_shim.py' --no-report
```

Use an existing suite path if `suites/smoke.yaml` is unavailable. Add
`--adapter-arg mode=step` to exercise individual fixed steps. To select a mock
controller, include `--controller cautious` **inside the cmd string**. The
adapter's metadata records the shim's controller and the command used to launch it.
Use absolute executable/script paths if verification may run from another directory.

For a simulator with a TCP listener:

```sh
.venv/bin/python -m hbench run --suite suites/smoke.yaml --adapter process \
  --adapter-arg host=127.0.0.1 --adapter-arg port=7777 \
  --adapter-arg timeout_s=180 --no-report
```

`mock_shim.py` is fully runnable and supports trial and step modes.
`ros_bridge_template.py` is an intentionally incomplete integration skeleton:
replace metadata and implement `Bridge.run_trial` for your organizer's API.
`--backend ros2` lazily imports `rclpy`; HTTP mode has no ROS dependency. Launch
with the ROS Python interpreter/environment when required. HTTP paths, ROS
service types, reset semantics, and task predicates must come from the organizers.

Keep stdout exclusively for one JSON object per line, flush every reply, and
write diagnostics to stderr (captured in `.hbench-process.log` in hbench's cwd).
See [the protocol](../../docs/PROCESS_PROTOCOL.md) for schema and Unity TCP guidance.
