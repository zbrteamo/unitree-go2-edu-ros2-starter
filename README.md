# Unitree Go2 EDU ROS 2 Starter

<!-- JIFUBAO_TOP_DESK:START -->
> **Direct Hardware & Engineering Desk**: WhatsApp [**`+86 199 0379 9558`**](https://wa.me/8619903799558) | [**Direct Quote & Email Desk**](https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=readme_top_r64&utm_campaign=unitree-go2-edu-ros2-starter) | CN `400-160-6010` / Used `400-110-1606`
> **New Unitree Export & Event Rental (EXW-DDP, custom quote)**: [**goomrobot.com Wholesale Quote**](https://goomrobot.com/en/wholesale-quote.html?utm_source=github&utm_medium=readme_top_r64&utm_campaign=unitree-go2-edu-ros2-starter) | [**Event Rental**](https://goomrobot.com/en/services/robot-rental.html?utm_source=github&utm_medium=readme_top_r64&utm_campaign=unitree-go2-edu-ros2-starter) *(H1-2/H2/H2-X research & static display only; stage choreography uses G1/R1)*
> **48-Pt Inspected Used Unitree Export**: [**JiFuBao (`robotandpet.com`) 48-Pt Video Inspection**](https://robotandpet.com/en/guides/48-point-video-inspection.html?utm_source=github&utm_medium=readme_top_r64&utm_campaign=unitree-go2-edu-ros2-starter) | [**Unitree Stock Guide**](https://robotandpet.com/guides/brand-unitree.html?utm_source=github&utm_medium=readme_top_r64&utm_campaign=unitree-go2-edu-ros2-starter)
> **Custom Dev & Shanghai Showroom**: [**Go2 EDU / B2 ROS 2 Patrol & Lab Dev**](https://www.lllrobots.com/solutions/power-grid-substation-inspection.html?utm_source=github&utm_medium=readme_top_r64&utm_campaign=unitree-go2-edu-ros2-starter) | [**Book Shanghai Showroom Visit**](https://www.lllrobots.com/en/shanghai-showroom.html?utm_source=github&utm_medium=readme_top_r64&utm_campaign=unitree-go2-edu-ros2-starter)

| Quick Spec | Verified Engineering Scope |
|---|---|
| **Target Hardware** | Unitree Go2 EDU / B2 (Go2 AIR/PRO lack low-level SDK2) *(B2/B2-W standard IP67 != B2-Ex)* |
| **Core Stack** | ROS 2 Humble/Jazzy, CycloneDDS, unitree_sdk2 starter |
| **Local Verification** | `python3 -m unittest discover -s tests` |
<!-- JIFUBAO_TOP_DESK:END -->

This repository provides a safe, hardware-verified **Unitree Go2 EDU ROS 2 onboarding** starter kit for Ubuntu 22.04, ROS 2 Humble, and Eclipse CycloneDDS 0.10.2 in 2026. Maintained by **GUMA Robotics (Shanghai)**—builders of **Robots Studio**, **Motion Studio**, and **DAQ Center**—it includes 3 engineering guides, 2 pre-flight configs, and 3 read-only diagnostic scripts that cut 80% of first-day Go2 EDU network, CycloneDDS, and trim-selection mistakes without sending unverified actuator commands.

<!-- GUMA_OFFICIAL_STUDIO_BANNER:START -->
<div align="center">
  <a href="https://github.com/guma-robots/guma-unitree-devkit">
    <img src="https://www.lllrobots.com/assets/github-media/hero_banner_guma_unitree.png" alt="GUMA Unitree Toolkit — Real Unitree G1, H2-X, As2-W &amp; B2-Ex Open-Source Stack" width="100%">
  </a>
  <p>
    <strong>⭐ Upgrade to the All-in-One <a href="https://github.com/guma-robots/guma-unitree-devkit">GUMA Unitree Toolkit (<code>guma-unitree-devkit</code>)</a> — 8 Real-Robot Demo GIFs &amp; 1-Command CLI</strong><br>
    Unitree G1 Stage Choreography · G1-Boxing Battle · Autonomous Box Carrying · Quest 3 Whole-Body Teleop · 9-Layer Semantic SLAM · As2-W / B2-Ex Oilfield Patrol
  </p>
  <p>
    <a href="https://github.com/guma-robots/guma-unitree-devkit"><strong>⭐ Star guma-unitree-devkit</strong></a> ·
    <a href="https://github.com/guma-robots"><strong>GitHub Org (guma-robots)</strong></a> ·
    <a href="https://guma-robots.github.io/?utm_source=github&utm_medium=readme_banner_v2&utm_campaign=unitree-go2-edu-ros2-starter"><strong>Open-Source Hub</strong></a> ·
    <a href="https://www.lllrobots.com/studio-demo/?utm_source=github&utm_medium=readme_banner_v2&utm_campaign=unitree-go2-edu-ros2-starter"><strong>Zero-Login 3D Sandbox</strong></a>
  </p>
  <sub>Production consoles for genuine Unitree whole robots: <strong>Robots Studio</strong> &amp; <strong>Motion Studio</strong></sub>
</div>
<!-- GUMA_OFFICIAL_STUDIO_BANNER:END -->

<!-- R47_2026_VISUAL_HERO:START -->
<div align="center">
  <table>
    <tr>
      <td width="50%" align="center"><img src="https://www.lllrobots.com/assets/media/real_20261218_sgcc_substation_field.webp" alt="Unitree quadruped substation navigation starter 2026"><br><sub><strong>2026 Real Hardware Field Clip</strong> · <a href="https://www.lllrobots.com/studio-demo/?utm_source=github&utm_medium=readme_r47&utm_campaign=unitree-go2-edu-ros2-starter">Robots Studio Sandbox</a></sub></td>
      <td width="50%" align="center"><img src="https://www.lllrobots.com/assets/media/real_20261218_substation_sim_patrol.webp" alt="Unitree Go2 and B2 patrol simulation 2026"><br><sub><strong>Export, Duty &amp; 48-Pt Used Guides</strong> · <a href="https://robotandpet.com/en/guides/eu-ce-vat-ddp-robot-import.html?utm_source=github&utm_medium=readme_r47&utm_campaign=unitree-go2-edu-ros2-starter">EU CE/DDP Guide</a> · <a href="https://robotandpet.com/guides/faq.html?utm_source=github&utm_medium=readme_r47&utm_campaign=unitree-go2-edu-ros2-starter">中文 FAQ</a></sub></td>
    </tr>
  </table>
  <p><strong>30-Second Quickstart:</strong> <code>git clone https://github.com/guma-robots/unitree-go2-edu-sdk2-ros2-preflight-checker.git && cd unitree-go2-edu-sdk2-ros2-preflight-checker && PYTHONPATH=src python3 -m unitree_go2_preflight.cli demo</code></p>
  <p><a href="https://www.lllrobots.com/daq-demo/?utm_source=github&utm_medium=readme_r47&utm_campaign=unitree-go2-edu-ros2-starter"><strong>DAQ Center (No Login)</strong></a> · <a href="https://www.lllrobots.com/motion-demo/?utm_source=github&utm_medium=readme_r47&utm_campaign=unitree-go2-edu-ros2-starter"><strong>Motion Studio Demo</strong></a> · <a href="https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=readme_r47&utm_campaign=unitree-go2-edu-ros2-starter"><strong>GUMA Fleet Quote</strong></a> · <a href="https://robotandpet.com/en/guides/brand-unitree.html?utm_source=github&utm_medium=readme_r47&utm_campaign=unitree-go2-edu-ros2-starter"><strong>JiFuBao Unitree 48-Pt Guide</strong></a></p>
</div>
<!-- R47_2026_VISUAL_HERO:END -->

![Official Unitree Go2 quadruped robot platform](https://www.lllrobots.com/assets/unitree_official/go2/card.jpg)

![Official Unitree Go2-W wheeled-legged quadruped platform](https://www.lllrobots.com/assets/unitree_official/go2-w/card.png)

![Official Unitree B2 industrial heavy-payload quadruped platform](https://www.lllrobots.com/assets/unitree_official/b2/card.jpg)

<!-- TOP_SANDBOX_3D_CTA:START -->
## Interactive 3D Sandbox, Quadruped Buyer Guide & 1080P Demos

- **Industrial Quadruped Comparison (As2 vs. B2 vs. Go2 EDU)**: [Read the 2026 Unitree As2 vs. B2 vs. Go2 Buyer Guide](https://www.lllrobots.com/en/insights/unitree-as2-vs-b2-vs-go2-industrial-quadruped-buyer-guide.html?utm_source=github&utm_medium=readme&utm_campaign=unitree-go2-edu-ros2-starter) — compare payload, IP protection, SDK2 low-level access, and deployment TCO before scaling beyond Go2 EDU.

- **Zero-Login Real-Robot 3D Virtual Sandbox**: [Launch Robots Studio 3D Sandbox](https://www.lllrobots.com/studio-demo/?lang=en&utm_source=github&utm_medium=readme_top&utm_campaign=unitree-go2-edu-ros2-starter) — test multi-robot LiDAR point-cloud scenes, navigation paths, and fleet workflows directly in your browser with zero account signup.

- **1080P Real-Robot Autonomous & Motion Demos**: [Watch Robots Studio 1080P Demos](https://www.lllrobots.com/en/studio.html?utm_source=github&utm_medium=readme_top&utm_campaign=unitree-go2-edu-ros2-starter) · [Explore Motion Studio 1080P Demos](https://www.lllrobots.com/en/motion-studio.html?utm_source=github&utm_medium=readme_top&utm_campaign=unitree-go2-edu-ros2-starter)
<!-- TOP_SANDBOX_3D_CTA:END -->

## 1. Global Onboarding Flow & Starter Guides

| Resource | What It Solves | Path |
| --- | --- | --- |
| **Go2 EDU Hardware, Compute & LiDAR Selection Matrix** | Official Unitree AIR vs. PRO vs. Go2 EDU (U1–U4, Orin 40–100 TOPS, 4D LiDAR L2, 15,000 mAh battery) vs. Go2-W / B2 / As2 EDU | [docs/01-go2-edu-hardware-compute-lidar-selection-matrix.md](docs/01-go2-edu-hardware-compute-lidar-selection-matrix.md) |
| **Go2 EDU Read-Only ROS 2 Topic Bring-Up** | Safe first-contact wired Ethernet (`192.168.123.x`), `unitree_go` IDL topics (`/sportmodestate`, `/lowstate`, `/utlidar/cloud`), and `.Close()` guard | [docs/02-go2-edu-ros2-readonly-topic-bringup.md](docs/02-go2-edu-ros2-readonly-topic-bringup.md) |
| **CycloneDDS Troubleshooting & Architecture Boundaries** | Fixing empty `ros2 topic echo`, Docker `--net=host`, Python 3.13 `#29`, GC segfault `#197`, QoS mismatch, and closed-WebRTC scope | [docs/03-go2-edu-cyclonedds-troubleshooting-and-boundaries.md](docs/03-go2-edu-cyclonedds-troubleshooting-and-boundaries.md) |
| **CycloneDDS Go2 EDU Direct NIC XML** | Pins CycloneDDS 0.10.2 to the wired Ethernet port facing the Go2 EDU | [configs/cyclonedds_go2_edu.xml](configs/cyclonedds_go2_edu.xml) |
| **Go2 EDU Onboarding Pre-Flight YAML** | Written procurement, compute/LiDAR tier, read-only check, and safety checklist | [configs/go2_edu_onboarding_preflight.yaml](configs/go2_edu_onboarding_preflight.yaml) |
| **Read-Only ROS 2 Verification Script** | One-command Bash check of subnet, `RMW_IMPLEMENTATION`, `ros2 doctor`, and read-only topic cadence | [scripts/verify_go2_edu_ros2_readonly.sh](scripts/verify_go2_edu_ros2_readonly.sh) |
| **Safe Read-Only Python State Probe** | Subscribes to `rt/sportmodestate` or `rt/lowstate` wrapped in `try / finally: sub.Close()` (zero motor writes) | [scripts/go2_readonly_state_probe.py](scripts/go2_readonly_state_probe.py) |
| **Offline Pre-Flight YAML Auditor** | Verifies Go2 EDU tier flags and safety boundaries before bench bring-up | [scripts/check_go2_preflight_yaml.py](scripts/check_go2_preflight_yaml.py) |

## 2. Companion Unitree Open-Source Repositories (5-Repo Cluster)

- **Awesome Unitree Master Index (19 Official Repos + 5 Hardware Matrices)**: [awesome-unitree-sdk2-ros2](https://github.com/guma-robots/awesome-unitree-robotics)

- Companion R1-7a SDK & hand-eye calibration toolkit (UniCalib v0.2.1 + fail-closed auditor + unit tests): <https://github.com/guma-robots/guma-unitree-devkit>

- **Multi-Model Onboarding & G1 Procurement Checklists**: [unitree-dev-onboarding-notes](https://guma-robots.github.io/) (5-trim G1 buying guide, cross-model ROS 2 matrix for Dex5-1/R1/H2-X/As2, and sim-to-real safety gates).

- **Unitree G1 EDU ROS 2 & Isaac Lab Quickstart**: [unitree-g1-ros2-isaaclab-quickstart](https://github.com/guma-robots/guma-unitree-devkit) (Ubuntu 24.04 Jazzy -> Humble Docker bridge, ONNX & `deploy.yaml` auditor, and Isaac Lab troubleshooting).

## 3. Honest Engineering & Architecture Boundaries

- **Consumer AIR/PRO vs. Go2 EDU**: Unitree Go2 AIR and Go2 PRO are closed consumer trims without open low-level SDK2 access. Specify **Unitree Go2 EDU (U1–U4)** in writing on your purchase order for ROS 2, NVIDIA Jetson Orin, foot-force sensor, and secondary-development workloads.

- **Factory WebRTC vs. Fleet SSH Boundary**: Unitree Go2 and Go2-W run Unitree's closed factory WebRTC stack and are **strictly excluded from remote SSH fleet automation** (**Robots Studio** and **Motion Studio** target standardized Unitree G1 EDU fleets; **DAQ Center** supports scoped custom integration). For heavy-payload industrial ROS 2 inspection, evaluate Unitree B2 / B2-W or As2 EDU.

## 4. Official Specs, 1-on-1 Onboarding & Engineering Contact

- **Unitree Go2 Official Specifications & Export Options**: <https://www.lllrobots.com/en/products/go2-edu.html?utm_source=github&utm_medium=referral&utm_campaign=go2_edu_starter>

- **Request Go2 EDU (U1–U4) Quote or 1-on-1 ROS 2 Onboarding**: <https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=referral&utm_campaign=go2_edu_starter&source=go2-edu>

- **Go2 & B2 ROS 2 / DDS Custom Development Guide**: <https://www.lllrobots.com/en/insights/unitree-go2-b2-ros2-dds-custom-dev.html?utm_source=github&utm_medium=referral&utm_campaign=go2_edu_starter>

- **Unitree B2 Thermal Inspection Pilot Integration**: <https://www.lllrobots.com/en/solutions/unitree-b2-thermal-inspection-pilot.html?utm_source=github&utm_medium=referral&utm_campaign=go2_edu_starter>

- **As2 EDU vs. B2 vs. Go2-W Industrial TCO & LowCmd Access Guide**: <https://www.lllrobots.com/en/insights/unitree-as2-edu-b2-go2w-industrial-tco.html?utm_source=github&utm_medium=referral&utm_campaign=go2_edu_starter>

- **Related Guides & Demo**: [Unitree Go2-W Specs](https://www.lllrobots.com/en/products/go2-w.html?utm_source=github&utm_medium=referral&utm_campaign=go2_edu_starter) · [B2 / Go2-W Industrial SLAM Checklist](https://www.lllrobots.com/en/insights/unitree-b2-go2w-industrial-slam-inspection-checklist.html?utm_source=github&utm_medium=referral&utm_campaign=go2_edu_starter) · [Interactive 3D System Demo](https://www.lllrobots.com/studio-demo/?utm_source=github&utm_medium=referral&utm_campaign=go2_edu_starter) · [GUMA Robotics Shanghai Showroom](https://www.lllrobots.com/en/shanghai-showroom.html?utm_source=github&utm_medium=referral&utm_campaign=go2_edu_starter) · WhatsApp Business: [+86 199 0379 9558](https://wa.me/8619903799558)

## 5. License

Code, configs, and scripts are licensed under the **MIT License** ([`LICENSE`](LICENSE)). Written documentation (`README.md` and `docs/`) is licensed under **CC BY 4.0** ([`LICENSE-DOCS.md`](LICENSE-DOCS.md)). Contains zero credentials, internal hosts, or customer data.

<!-- DUAL-BRAND-HUB:START -->
## Canonical GUMA Open-Source Hub & Dual-Brand Desk

- **GUMA Open-Source Organization & Docs**: [guma-robots](https://github.com/guma-robots) · [Developer Hub](https://guma-robots.github.io/) · [Sim2Real Preflight Bench (HF)](https://huggingface.co/datasets/zbr/unitree-sim2real-preflight-bench)
- **Zero-Login Online Workbenches**: [Robots Studio](https://www.lllrobots.com/studio-demo/?utm_source=github&utm_medium=github_readme&utm_campaign=unitree-go2-edu-ros2-starter) · [Motion Studio](https://www.lllrobots.com/motion-demo/?utm_source=github&utm_medium=github_readme&utm_campaign=unitree-go2-edu-ros2-starter) · [DAQ Center](https://www.lllrobots.com/daq-demo/?utm_source=github&utm_medium=github_readme&utm_campaign=unitree-go2-edu-ros2-starter)
- **New Hardware Procurement & Export (Shanghai GUMA Robotics Co., Ltd. · 400-160-6010)**: [Unitree R1/G1/Go2 Specs & Quote](https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=github_readme&utm_campaign=unitree-go2-edu-ros2-starter) · [GoomRobot Export Portal](https://goomrobot.com/?utm_source=github&utm_medium=github_readme&utm_campaign=unitree-go2-edu-ros2-starter)
- **48-Point Pre-Owned Robot Inspection & Valuation (JiFuBao / Guangzhou Xiawa Technology Co., Ltd. · 400-110-1606)**: [48-Point Video Inspection Guide](https://robotandpet.com/en/guides/48-point-video-inspection.html?utm_source=github&utm_medium=github_readme&utm_campaign=unitree-go2-edu-ros2-starter)
<!-- DUAL-BRAND-HUB:END -->
