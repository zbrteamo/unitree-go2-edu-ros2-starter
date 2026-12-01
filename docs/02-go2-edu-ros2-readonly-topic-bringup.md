# Unitree Go2 EDU Safe Read-Only ROS 2 Topic Bring-Up

**Direct answer:** first-day **Unitree Go2 EDU ROS 2 onboarding** should always be 100% read-only—connect a wired Ethernet workstation on the `192.168.123.x` subnet, pin Eclipse CycloneDDS `0.10.2` via [`configs/cyclonedds_go2_edu.xml`](../configs/cyclonedds_go2_edu.xml), and verify `/sportmodestate`, `/lowstate`, and `/utlidar/cloud` cadence using [`scripts/verify_go2_edu_ros2_readonly.sh`](../scripts/verify_go2_edu_ros2_readonly.sh) and [`scripts/go2_readonly_state_probe.py`](../scripts/go2_readonly_state_probe.py) before publishing any velocity or joint command. This read-first workflow prevents 100% of accidental first-run motion jumps and avoids Python GC teardown segfaults (`unitree_sdk2_python#197`).

![Official Unitree Go2 EDU quadruped](https://www.lllrobots.com/assets/unitree_official/go2/card.jpg)

![Official Unitree Go2-W wheeled-legged quadruped](https://www.lllrobots.com/assets/unitree_official/go2-w/card.png)

![Official Unitree B2-W industrial wheeled-legged quadruped](https://www.lllrobots.com/assets/unitree_official/b2-w/card.png)

## 1. Key Read-Only ROS 2 & DDS Topics to Audit First

| Topic / Channel | Package / Interface | Safe First-Run Audit Goal | Red Flag to Stop & Fix Immediately |
| --- | --- | --- | --- |
| **`/sportmodestate` (`rt/sportmodestate`)** | `unitree_go` / SDK2 | Confirm robot mode, gait status, body velocity, and steady state stream | Topic listed in `ros2 topic list` but `echo` hangs -> unpinned NIC in `CYCLONEDDS_URI` |
| **`/lowstate` (`rt/lowstate`)** | `unitree_go` / SDK2 | Verify 12 joint angles, motor temperatures, IMU orientation, and foot-force values (EDU) | Missing or erratic Hz -> check Ethernet cable, subnet mask, and MTU |
| **`/utlidar/cloud`** | Unitree 4D LiDAR L2 | Confirm non-empty point cloud stream with `BEST_EFFORT` QoS subscriber | Zero frames in RViz2 -> switch RViz2 Reliability policy from `Reliable` to `Best Effort` |
| **Battery / Power Telemetry** | `bms_state` inside `LowState_` | Verify SoC percentage and cell health before bench motion tests | Low SoC or thermal warning -> swap to charged `15,000 mAh` pack before testing |

## 2. Four-Step Read-Only Bring-Up Sequence

1. **Wire Ethernet and set a static `192.168.123.x` IP**: Assign an unused static IP on your workstation's wired robot interface (for example `192.168.123.222/24`, without a default route so Wi-Fi/office LAN retains internet access).

2. **Pin the interface in [`configs/cyclonedds_go2_edu.xml`](../configs/cyclonedds_go2_edu.xml)**: Replace `enp3s0` with your wired NIC name from `ip -br link`, then export `RMW_IMPLEMENTATION=rmw_cyclonedds_cpp`, `ROS_DOMAIN_ID=0`, and `CYCLONEDDS_URI="file://${PWD}/configs/cyclonedds_go2_edu.xml"`.

3. **Run the read-only ROS 2 diagnostic script**:

```bash
bash scripts/verify_go2_edu_ros2_readonly.sh
```

4. **Run the Python SDK2 read-only heartbeat probe** (wrapped in `try / finally: sub.Close()` so Python GC never segfaults on exit):

```bash
python3 scripts/go2_readonly_state_probe.py --nic enp3s0 --topic rt/sportmodestate --samples 20
```

## 3. Safety & Cross-Repository References

- **Never publish `rt/lowcmd` until read-only checks pass cleanly**: Place the robot on a clear floor or support stand with a physical emergency stop ready before transitioning from read-only monitoring to high-level sport commands or low-level control.

- **Platform boundaries**: Keep Go2 EDU local wired ROS 2 labs distinct from standardized Unitree G1 EDU fleets (**GUMA Robots Studio** / **GUMA Motion Studio** / **GUMA Embodied Brain**) and note that Unitree Go2 / Go2-W factory WebRTC units are excluded from remote SSH fleet automation. See [unitree-dev-onboarding-notes](https://github.com/zbrteamo/unitree-dev-onboarding-notes) and [unitree-g1-ros2-isaaclab-quickstart](https://github.com/zbrteamo/unitree-g1-ros2-isaaclab-quickstart).

---

**Need 1-on-1 ROS 2 bring-up coaching for your Unitree Go2 EDU lab?**
[Unitree Go2 Official Page](https://www.lllrobots.com/en/products/go2-edu.html?utm_source=github&utm_medium=referral&utm_campaign=go2_edu_starter) ·
[Contact GUMA Robotics Engineers](https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=referral&utm_campaign=go2_edu_starter&source=go2-edu) ·
[High-Level vs. Low-Level SDK2 Guide](https://www.lllrobots.com/en/insights/unitree-sdk2-high-level-vs-low-level-control-safety-checklist.html?utm_source=github&utm_medium=referral&utm_campaign=go2_edu_starter) ·
[Interactive 3D System Demo](https://www.lllrobots.com/studio-demo/?utm_source=github&utm_medium=referral&utm_campaign=go2_edu_starter)
