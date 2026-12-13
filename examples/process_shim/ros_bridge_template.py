#!/usr/bin/env python3
"""Integration template, NOT a simulator. Implement Bridge methods before use.

The stdio loop runs independently of hbench. Keep all diagnostics on stderr.
For ROS 2, source your ROS environment before launching this script.
"""
import argparse
import json
import sys


class Bridge:
    def __init__(self, backend):
        self.node = None
        self.ros = None
        if backend == 'ros2':
            # Optional dependency: never imported when using the HTTP backend.
            import rclpy
            self.ros = rclpy
            rclpy.init()
            self.node = rclpy.create_node('hbench_bridge')
            # Import your generated service/message types here. Create service
            # clients for reset/seed, fixed-step, and task outcome/state queries.
        else:
            # Use urllib.request.Request(..., method='POST') and urlopen(...,
            # timeout=...) here to call an Ultimate Bots / organizer HTTP API.
            # Never print HTTP responses or ROS diagnostics to stdout.
            pass

    def info(self):
        # Replace every placeholder with actual build/controller metadata.
        return dict(type='hello', robot='REPLACE_ME', controller='REPLACE_ME',
                    controller_checksum='REPLACE_ME', sim='REPLACE_ME',
                    sim_version='REPLACE_ME', fixed_dt=0.02)

    def run_trial(self, task, seed):
        # 1. Load task['scene'], task['params'], and task['timeout_s'].
        # 2. Seed simulator AND controller; wait for reset acknowledgement.
        # 3. Run fixed steps until task success/failure, collecting poses/events.
        # ROS: spin_until_future_complete(node, future, timeout_sec=...) or
        # use an executor thread if telemetry subscriptions must keep running.
        # HTTP: POST /reset, POST /step, GET /result (actual paths are API-specific).
        # 4. Return {'type': 'result', **TrialRaw fields}; see protocol spec.
        # Report simulator task timeout as failure_reason='timeout'; transport
        # failures should raise so the shim emits type='error'.
        raise NotImplementedError('wire the organizer simulator API into run_trial')

    def close(self):
        if self.node is not None:
            self.node.destroy_node()
        if self.ros is not None:
            self.ros.shutdown()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--backend', choices=['ros2', 'http'], default='http')
    bridge = Bridge(parser.parse_args().backend)
    try:
        for line in sys.stdin:
            try:
                req = json.loads(line)
                if req['cmd'] == 'close':
                    break
                if req['cmd'] == 'hello':
                    reply = bridge.info()
                elif req['cmd'] == 'run_trial':
                    reply = bridge.run_trial(req['task'], req['seed'])
                else:
                    raise ValueError('template supports trial mode only')
            except Exception as exc:
                reply = dict(type='error', message=str(exc))
            print(json.dumps(reply), flush=True)
    finally:
        bridge.close()


if __name__ == '__main__':
    main()
