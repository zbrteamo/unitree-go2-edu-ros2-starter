#!/usr/bin/env python3
"""go2_readonly_state_probe.py

100% read-only Unitree Go2 EDU DDS telemetry probe using `unitree_sdk2_python`.
Subscribes to `rt/sportmodestate` or `rt/lowstate` without sending any actuator or velocity commands.
Wraps channel teardown in `try / finally: sub.Close()` to prevent Python GC segfaults (#197).
"""

from __future__ import annotations

import argparse
import time


def main() -> int:
    parser = argparse.ArgumentParser(description="Read-only Unitree Go2 EDU DDS state probe.")
    parser.add_argument("--nic", default="enp3s0", help="Wired Ethernet interface facing Go2 EDU")
    parser.add_argument("--domain-id", type=int, default=0, help="CycloneDDS domain ID (default: 0)")
    parser.add_argument(
        "--topic",
        choices=("rt/sportmodestate", "rt/lowstate"),
        default="rt/sportmodestate",
        help="Read-only state topic to audit",
    )
    parser.add_argument("--samples", type=int, default=20, help="Number of samples to read")
    parser.add_argument("--timeout", type=float, default=1.0, help="Per-read timeout in seconds")
    args = parser.parse_args()

    from unitree_sdk2py.core.channel import ChannelFactoryInitialize, ChannelSubscriber
    from unitree_sdk2py.idl.unitree_go.msg.dds_ import LowState_, SportModeState_

    msg_type = SportModeState_ if args.topic == "rt/sportmodestate" else LowState_
    ChannelFactoryInitialize(args.domain_id, args.nic)
    sub = ChannelSubscriber(args.topic, msg_type)
    received = 0
    t0 = time.monotonic()
    try:
        sub.Init()
        for _ in range(args.samples):
            msg = sub.Read(timeout=args.timeout)
            if msg is not None:
                received += 1
        elapsed = max(time.monotonic() - t0, 1e-6)
        print(
            f"mode=READ_ONLY nic={args.nic} topic={args.topic} "
            f"received={received}/{args.samples} rate_hz={received/elapsed:.1f}"
        )
        return 0 if received > 0 else 1
    finally:
        # Always release DDS handles explicitly before interpreter teardown (#197).
        sub.Close()


if __name__ == "__main__":
    raise SystemExit(main())
