# Unitree Go2 EDU CycloneDDS Troubleshooting & Architecture Boundaries

**Direct answer:** 90% of **Unitree Go2 EDU ROS 2 onboarding** failures trace to six deterministic middleware and scope issues—unpinned multi-NIC CycloneDDS routing, default Docker bridge NAT instead of `--net=host`, Python 3.13 `cyclonedds` incompatibility (`unitree_sdk2_python#29`), implicit Python GC teardown segfaults (`#197`), RViz2 QoS `RELIABLE` mismatches on `/utlidar/cloud`, and conflating Go2 closed factory WebRTC units with open wired-Ethernet EDU development or remote SSH fleets.

![Official Unitree Go2 quadruped](https://www.lllrobots.com/assets/unitree_official/go2/card.jpg)

![Official Unitree B2 heavy-duty industrial quadruped](https://www.lllrobots.com/assets/unitree_official/b2/card.jpg)

![Official Unitree As2 industrial quadruped](https://www.lllrobots.com/assets/unitree_official/as2/card.jpg)

## 1. CycloneDDS 0.10.2 & ROS 2 Failure-to-Fix Table

| Failure Symptom | Root Cause | Diagnostic Check | Verified Fix |
| --- | --- | --- | --- |
| **`ros2 topic list` works, `echo` prints nothing** | CycloneDDS broadcasts over Wi-Fi / LAN instead of the wired `192.168.123.x` NIC | `echo "$CYCLONEDDS_URI"` and `ip -br addr` | Pin the robot Ethernet interface in [`configs/cyclonedds_go2_edu.xml`](../configs/cyclonedds_go2_edu.xml) |
| **Zero topics visible inside Docker container** | Default Docker bridge NAT blocks DDS multicast discovery | `docker inspect` network mode | Run container with `--net=host --ipc=host` and mount `cyclonedds_go2_edu.xml` |
| **Process segfaults cleanly at script exit** | Python GC destroys `ChannelSubscriber`/`Publisher` before C++ DDS teardown (`#197`) | Reproduces on exit in Python SDK2 scripts | Wrap every channel in `try / finally: channel.Close()` (see [`scripts/go2_readonly_state_probe.py`](../scripts/go2_readonly_state_probe.py)) |
| **`ImportError` or wheel build crash on `cyclonedds`** | Unsupported Python 3.13 interpreter (`unitree_sdk2_python#29`) | `python3 --version` | Pin **Ubuntu 22.04 + Python 3.10 or 3.11 + Eclipse CycloneDDS 0.10.2** |
| **RViz2 receives 0 points on `/utlidar/cloud`** | QoS mismatch (`RELIABLE` subscriber vs. `BEST_EFFORT` sensor publisher) | `ros2 topic info -v /utlidar/cloud` | Set RViz2 / subscriber Reliability QoS to `Best Effort` |
| **Cannot reach low-level topics on Go2 AIR / PRO** | Consumer trims lock low-level SDK2 and run closed factory WebRTC | Verify SKU invoice & trim name | Procure **Unitree Go2 EDU (U1–U4)** for open ROS 2 / SDK2 lab development |

## 2. Explicit Architecture Boundaries (Read Before Designing Fleet Automation)

1. **Go2 / Go2-W closed factory WebRTC boundary**: Unitree Go2 and Go2-W run Unitree's closed factory WebRTC architecture and are **strictly excluded from remote SSH fleet management**. Do not build unattended remote-SSH fleet provisioning around Go2 consumer units.

2. **Standardized humanoid fleet stack vs. quadruped inspection**: **GUMA Robots Studio** (Ubuntu 20.04/22.04 JetPack 6 one-click provisioning, chip-level ECID binding, 19-point clone hygiene, 530MB Orin TensorRT YOLOE at 10Hz avoidance across 8 physical units), **GUMA Motion Studio** (140,946 simulation-screened motion pool via MuJoCo + SONIC v1.1, not 140,946 individually real-robot-tested clips), and **GUMA Embodied Brain** target standardized Unitree G1 EDU fleets. For heavy-payload outdoor industrial quadruped SLAM inspection (`unitree_slam#1–#3`), evaluate **Unitree B2 / B2-W** or firmware-verified **As2 EDU**.

3. **3-way companion repository cluster**: Explore [unitree-dev-onboarding-notes](https://github.com/zbrteamo/unitree-dev-onboarding-notes) for cross-model Unitree procurement and [unitree-g1-ros2-isaaclab-quickstart](https://github.com/zbrteamo/unitree-g1-ros2-isaaclab-quickstart) for G1 EDU ROS 2 Humble/Jazzy Docker bridges and Isaac Lab sim-to-real scripts.

---

**Stuck on Go2 EDU CycloneDDS or scoping an academic/industrial quadruped pilot?**
[Unitree Go2 Official Page](https://www.lllrobots.com/en/products/go2-edu.html?utm_source=github&utm_medium=referral&utm_campaign=go2_edu_starter) ·
[Get Written Engineering Advice / Quote](https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=referral&utm_campaign=go2_edu_starter&source=go2-edu) ·
[B2 / Go2-W Industrial SLAM Checklist](https://www.lllrobots.com/en/insights/unitree-b2-go2w-industrial-slam-inspection-checklist.html?utm_source=github&utm_medium=referral&utm_campaign=go2_edu_starter) ·
[GUMA Robotics Shanghai Showroom](https://www.lllrobots.com/en/shanghai-showroom.html?utm_source=github&utm_medium=referral&utm_campaign=go2_edu_starter)
