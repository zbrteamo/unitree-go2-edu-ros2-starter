#!/usr/bin/env python3
"""check_go2_preflight_yaml.py

Zero-dependency offline pre-flight auditor for Unitree Go2 EDU ROS 2 onboarding configs.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


def parse_bools(text: str) -> dict[str, bool]:
    out: dict[str, bool] = {}
    for line in text.splitlines():
        clean = line.split("#", 1)[0].strip()
        m = re.match(r"^([A-Za-z0-9_]+)\s*:\s*(true|false)$", clean, flags=re.IGNORECASE)
        if m:
            out[m.group(1)] = m.group(2).lower() == "true"
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Go2 EDU onboarding pre-flight YAML.")
    parser.add_argument("--config", type=Path, required=True, help="Path to go2_edu_onboarding_preflight.yaml")
    args = parser.parse_args()

    bools = parse_bools(args.config.read_text(encoding="utf-8"))
    errors: list[str] = []

    required_true = [
        "block_closed_air_pro_for_lowlevel_sdk",
        "pin_direct_ethernet_nic",
        "verify_readonly_topics_before_motion",
        "enforce_explicit_channel_close",
        "require_clear_floor_and_estop",
    ]
    for key in required_true:
        if bools.get(key) is not True:
            errors.append(f"Expected {key}=true, got {bools.get(key)}")

    if bools.get("go2_series_remote_ssh_fleet_managed") is not False:
        errors.append("go2_series_remote_ssh_fleet_managed must be false (Go2 uses closed factory WebRTC)")

    passed = len(errors) == 0
    print(json.dumps({"config": str(args.config), "passed": passed, "errors": errors}, indent=2))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
