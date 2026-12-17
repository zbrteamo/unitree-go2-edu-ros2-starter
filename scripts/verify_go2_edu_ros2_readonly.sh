#!/usr/bin/env bash
# verify_go2_edu_ros2_readonly.sh
# 100% read-only first-contact verification for Unitree Go2 EDU over wired Ethernet + ROS 2 Humble + CycloneDDS 0.10.2.
# Publishes ZERO commands to the robot.
set -u

echo "== 1. OS & Python Version Check (avoid Python 3.13 cyclonedds issue #29) =="
lsb_release -ds 2>/dev/null || uname -a
python3 --version 2>/dev/null || echo "python3 not found"
python3 -c "import sys; v=sys.version_info[:2]; print('python_3_10_or_3_11:', v in ((3,10),(3,11)))" 2>/dev/null || true

echo ""
echo "== 2. Wired Ethernet Interface & 192.168.123.x Subnet =="
if command -v ip >/dev/null 2>&1; then
  ip -br addr show
  ip -br addr show | grep -q "192\.168\.123\." && echo "OK: 192.168.123.x subnet found" || echo "WARN: configure static 192.168.123.x IP on robot-facing Ethernet NIC"
else
  echo "ip command not available"
fi

echo ""
echo "== 3. ROS 2 & CycloneDDS Read-Only Diagnostics =="
echo "ROS_DISTRO=${ROS_DISTRO:-unset}"
echo "ROS_DOMAIN_ID=${ROS_DOMAIN_ID:-unset}"
echo "RMW_IMPLEMENTATION=${RMW_IMPLEMENTATION:-unset}"
echo "CYCLONEDDS_URI=${CYCLONEDDS_URI:-unset}"
if command -v ros2 >/dev/null 2>&1; then
  ros2 doctor --report 2>/dev/null | grep -iE "rmw|middleware|platform" || true
  echo "-- Visible Go2 / LiDAR topics (read-only) --"
  timeout 5 ros2 topic list 2>/dev/null | grep -iE "sportmodestate|lowstate|utlidar|wirelesscontroller" || echo "(no Go2 topics detected yet)"
  echo "-- QoS info for /utlidar/cloud (confirm BEST_EFFORT) --"
  timeout 5 ros2 topic info -v /utlidar/cloud 2>/dev/null | head -n 20 || true
else
  echo "ros2 CLI not found in PATH"
fi

echo ""
echo "== Boundary Reminder =="
echo "Read-only check complete. Unitree Go2 / Go2-W factory WebRTC units are excluded from remote SSH fleet management."
