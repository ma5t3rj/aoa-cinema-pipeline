# Architecture — M53 Dual-Reality Cinema & Telemetry Stack

## Core Design Principle
Generative models are extraordinary at **lighting, texture, organic motion, and atmosphere**—and terrible at **strict multi-shot math, readable UI text, and deterministic state**.

M53 Studios splits every frame into two strict layers:

1. **Deterministic Code Layer (`$0` Inference Cost)**
   - Shot timing, seed allocation, resolution, and loudness targets live in `CONTINUITY_LEDGER.json` and pass `validate_ledger.py` before any GPU dollar is spent.
   - All typography, HUD readouts, camera-scale graphs, and geometric transitions render procedurally via Python (`NumPy` / `Pillow` / `OpenCV`) or HTML5 Canvas.
   - Audio mastering (`audio_master.py`) normalizes voice tracks cleanly to broadcast loudness and isolates the `380Hz–3200Hz` vocal formant band so animated avatars lip-sync cleanly even over cinematic orchestral scores.

2. **Generative Film-Styling Layer (Local Prototype → Cloud Burst)**
   - **Local Iteration:** RTX 4070 12GB running quantized ComfyUI workflows for framing, pose, and lighting checks.
   - **Production Bursts:** Cloud NVIDIA H200 SXM (RunPod) and serverless inference endpoints (fal.ai) running locked-seed **Wan 2.2 MoE I2V 14B** + **RIFE 4.9** 60fps interpolation (`comfyui_wan22_template.json`).
   - **Active R&D Roadmap:** Driving Wan 2.2 VACE / ControlNet directly from real-time coded 3D camera & physics pre-vis passes (Three.js / Blender Python) to preserve 35mm cinema texture while eliminating physics drift.

## Why Keep Private IP Separate?
This open-source repository contains **100% of our reusable engineering primitives, schemas, templates, and HUD prototypes**, while keeping private story scripts, character LoRA weights, and studio business credentials strictly outside version control.
