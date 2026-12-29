# Age of Abundance — Deterministic AI Cinema Pipeline

![AoA Cinema Pipeline](assets/aoa-pipeline-flow.svg)

The open-source engineering backbone behind **Age of Abundance** (`@AoA_Series`, Pilot 00 premiering Dec 29, 2026) — solving the three hardest failure modes in generative AI filmmaking: **multi-shot character drift, warped anatomy/camera motion, and garbled on-screen typography**.

> **IP Boundary Notice:** This repository contains **strictly open-source pipeline tooling, JSON schemas, procedural HUD renderers, and ComfyUI templates**. Private episode scripts, unpublished storyboards, and private LoRA weights stay out of this public repo.

## Architecture: Coded Geometry First -> Stylized 4K Cinema Second
```mermaid
flowchart LR
    A["CONTINUITY_LEDGER.json"] --> B["Coded 3D Scene (Three.js / Godot / Open Maker)"]
    B --> C["Exact Z-Depth + Normal Maps"]
    C --> D["ComfyUI Wan 2.2 VACE / Fun Control (Preprocessor OFF)"]
    D --> E["Procedural Typography & HUD Overlay"]
    E --> F["-14 LUFS Stereo Master"]
```

## What's Inside (Tested & Ready to Fork)
- **`cinema-engine/continuity_ledger.schema.json` + `validate_ledger.py`** — Deterministic JSON schema validator catching broken triggers, duplicate lens locks, and missing seeds before GPU spend.
- **`cinema-engine/aoa_procedural_plates.py`** — Python/Pillow procedural vector HUD & crisp typography overlay generator (zero AI text hallucinations).
- **`cinema-engine/comfyui_wan22_template.json`** — Reproducible Wan 2.2 MoE / VACE workflow template.
- **`cinema-engine/audio_master.py`** — Automated `-14 LUFS` broadcast loudness mastering utility.
- **`tests/test_cinema_engine.py` + `.github/workflows/ci.yml`** — Automated unit tests verifying ledger schema & audio utilities.

## Help Wanted — Collaborators Welcome!
- **Three.js / Godot 4 Depth-Pass Exporters:** Clean 1-click camera-track → Z-Depth + Normal MP4 exporters with deterministic seed metadata.
- **ComfyUI Wan 2.2 VACE / ControlNet Optimization:** High-efficiency H200 / RTX 4070 hybrid batch workflows.
- **Open Maker / Procedural 3D Asset Bridges:** Automated CAD/3D prop ingestion into deterministic shot scenes.

## Links
- Official Series Channel: https://www.youtube.com/@AoA_Series
- Studio HQ: https://m53studios.com
- Live Build Stream: https://www.twitch.tv/ma5t3rj
