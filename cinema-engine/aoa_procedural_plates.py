"""AOA PILOT_00 — Procedural Code Plates, Overlays & Deterministic Motion Engine (v2.10.0 — 210.0s / 12,600f @ 60fps).

Replaces fragile AI-rendered typography, static plates, and abstract particle tunnels with
deterministic Python/PIL/NumPy renders ($0 Nano Banana API calls, $0 Wan GPU re-renders)
and outputs frame-accurate camera/animation easing curves for Stage B / Post compositing.
"""

from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W_4K, H_4K = 3840, 2160
FONT_CANDIDATES = (
    r"C:\Windows\Fonts\segoeuib.ttf",
    r"C:\Windows\Fonts\arialbd.ttf",
    r"C:\Windows\Fonts\consolab.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
)


def _load_font(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    for fp in FONT_CANDIDATES:
        if Path(fp).exists():
            try:
                return ImageFont.truetype(fp, size=size)
            except OSError:
                continue
    return ImageFont.load_default()


def generate_static_white_void(out_path: Path, width: int = W_4K, height: int = H_4K) -> None:
    """SC01_SH01 (2.0s): Exact seamless matte-white Construct plate (#FFFFFF)."""
    img = Image.new("RGB", (width, height), (255, 255, 255))
    img.save(out_path, optimize=True)


def generate_iris_portal_plate(out_path: Path, width: int = W_4K, height: int = H_4K) -> None:
    """SC05_SH01 (3.0s): Pure-code radial hazel-amber & teal iris vortex tunnel keyframe."""
    yy, xx = np.mgrid[0:height, 0:width]
    cx, cy = width * 0.5, height * 0.5
    nx = (xx - cx) / (height * 0.5)
    ny = (yy - cy) / (height * 0.5)
    r = np.sqrt(nx * nx + ny * ny)
    theta = np.arctan2(ny, nx)

    striations = 0.55 + 0.45 * np.sin(theta * 44.0 + np.sin(theta * 11.0) * 1.4 + r * 9.0)
    fine_rays = 0.5 + 0.5 * np.cos(theta * 96.0 - r * 14.0)
    iris_band = np.exp(-((r - 0.54) ** 2) / (2.0 * 0.17**2))
    amber_ring = np.exp(-((r - 0.37) ** 2) / (2.0 * 0.09**2))
    pupil_mask = np.clip((r - 0.27) / 0.04, 0.0, 1.0)

    rgb = np.zeros((height, width, 3), dtype=np.float32)
    # Deep crimson-vault dark base around outer edge
    rgb[..., 0] = 10.0 + 30.0 * np.exp(-((r - 0.92) ** 2) / 0.25)
    rgb[..., 1] = 6.0 + 18.0 * np.exp(-((r - 0.85) ** 2) / 0.20)
    rgb[..., 2] = 12.0 + 28.0 * np.exp(-((r - 0.85) ** 2) / 0.20)

    # Teal-cyan outer iris striations + warm amber-hazel inner collarette
    teal_weight = iris_band * (0.45 + 0.55 * striations) * pupil_mask
    amber_weight = amber_ring * (0.55 + 0.45 * fine_rays) * pupil_mask
    rgb[..., 0] += teal_weight * 38.0 + amber_weight * 238.0
    rgb[..., 1] += teal_weight * 192.0 + amber_weight * 158.0
    rgb[..., 2] += teal_weight * 204.0 + amber_weight * 52.0

    # Faint crimson portal sparks spiraling inside dilated pupil void
    pupil_sparks = (1.0 - pupil_mask) * np.clip(np.sin(theta * 24.0 + r * 35.0) - 0.82, 0.0, 1.0) * 5.5
    rgb[..., 0] += pupil_sparks * 255.0
    rgb[..., 1] += pupil_sparks * 110.0
    rgb[..., 2] += pupil_sparks * 35.0

    arr = np.clip(rgb, 0, 255).astype(np.uint8)
    Image.fromarray(arr, mode="RGB").save(out_path, optimize=True)


def generate_optic_nerve_tunnel_plate(out_path: Path, width: int = W_4K, height: int = H_4K) -> None:
    """SC12_SH01C (6.5s): Pure-code radial golden-white optic-nerve beam tunnel keyframe."""
    yy, xx = np.mgrid[0:height, 0:width]
    cx, cy = width * 0.5, height * 0.5
    nx = (xx - cx) / (height * 0.5)
    ny = (yy - cy) / (height * 0.5)
    r = np.sqrt(nx * nx + ny * ny)
    theta = np.arctan2(ny, nx)

    streaks = np.clip(0.55 + 0.45 * np.sin(theta * 58.0 + r * 4.5), 0.0, 1.0) ** 2.2
    core_bloom = np.exp(-(r**2) / (2.0 * 0.24**2))
    tunnel_walls = np.clip(1.0 - np.exp(-((r - 0.5) ** 2) / 0.16), 0.0, 1.0)

    rgb = np.zeros((height, width, 3), dtype=np.float32)
    rgb[..., 0] = 255.0 * core_bloom + streaks * (220.0 * tunnel_walls + 25.0)
    rgb[..., 1] = 248.0 * core_bloom + streaks * (165.0 * tunnel_walls + 18.0)
    rgb[..., 2] = 215.0 * core_bloom + streaks * (55.0 * tunnel_walls + 8.0)

    # Subtle neural indigo depth shadows outside core beam
    outer = np.clip((r - 0.35) / 1.2, 0.0, 1.0)
    rgb[..., 0] += outer * 14.0
    rgb[..., 1] += outer * 18.0
    rgb[..., 2] += outer * 42.0

    arr = np.clip(rgb, 0, 255).astype(np.uint8)
    Image.fromarray(arr, mode="RGB").save(out_path, optimize=True)


def generate_act1_neon_hud_overlay(out_path: Path, width: int = W_4K, height: int = H_4K) -> None:
    """SC01_SH02A/B/02: Crisp transparent 4K open-air Neon Green Income vs Neon Pink Cost HUD."""
    img = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    f_hdr = _load_font(48)
    f_big = _load_font(84)
    f_row = _load_font(38)

    # Left Air-Traced Stroke Panel: Neon Green Income (no dark opaque slab over white void)
    lx0, ly0, lx1, ly1 = 150, 260, 1280, 1820
    draw.rounded_rectangle([lx0, ly0, lx1, ly1], radius=34, fill=(240, 255, 248, 36), outline=(0, 185, 102, 245), width=6)
    draw.text((lx0 + 48, ly0 + 42), "INCOME · EARNING POWER", fill=(0, 155, 82, 255), font=f_hdr)
    draw.text((lx0 + 48, ly0 + 118), "$36,000 / YR", fill=(0, 120, 62, 255), font=f_big)
    draw.text((lx0 + 48, ly0 + 224), "~$17.31/hr · ~$2,550/mo take-home", fill=(10, 115, 68, 245), font=f_row)

    candles = [(240, 1320, 1240, True), (390, 1240, 1165, True), (540, 1165, 1100, True), (690, 1100, 1045, True), (840, 1045, 995, True)]
    for cx_off, y_open, y_close, up in candles:
        col = (0, 185, 102, 255) if up else (235, 28, 105, 255)
        draw.line([lx0 + cx_off, min(y_open, y_close) - 55, lx0 + cx_off, max(y_open, y_close) + 55], fill=col, width=8)
        draw.rectangle([lx0 + cx_off - 34, min(y_open, y_close), lx0 + cx_off + 34, max(y_open, y_close)], fill=col)
    draw.text((lx0 + 48, ly1 - 110), "DEFICIT: -$989 TO -$1,474 / MO", fill=(220, 20, 95, 255), font=f_row)

    # Right Air-Traced Stroke Panel: Neon Pink Itemized US Single-Adult Cost to Live
    rx0, ry0, rx1, ry1 = 2560, 260, 3690, 1820
    draw.rounded_rectangle([rx0, ry0, rx1, ry1], radius=34, fill=(255, 240, 248, 36), outline=(235, 28, 105, 245), width=6)
    draw.text((rx0 + 48, ry0 + 42), "COST TO LIVE · US SINGLE ADULT", fill=(215, 18, 92, 255), font=f_hdr)
    draw.text((rx0 + 48, ry0 + 118), "$3,539–$4,024 / MO", fill=(175, 10, 72, 255), font=f_big)

    items = [
        ("1-BR Apartment Rent", "$1,550"),
        ("Real Food (USDA Healthy Plan)", "$584"),
        ("Car (Pmt $400 · Ins $200 · Gas/Mnt)", "$800"),
        ("Elec / Water / Phone / Fiber", "$325"),
        ("Health Insurance (Emp / ACA)", "$130–$615"),
        ("Copays & Household Basics", "$150"),
    ]
    y_cur = ry0 + 275
    for label, val in items:
        draw.text((rx0 + 48, y_cur), label, fill=(90, 16, 48, 255), font=f_row)
        vbbox = draw.textbbox((0, 0), val, font=f_row)
        draw.text((rx1 - 48 - (vbbox[2] - vbbox[0]), y_cur), val, fill=(215, 18, 92, 255), font=f_row)
        y_cur += 108

    # Steep unbroken rising neon pink cost line
    pts = [(rx0 + 70, ry0 + 1260), (rx0 + 340, ry0 + 1120), (rx0 + 620, ry0 + 980), (rx0 + 880, ry0 + 840), (rx1 - 70, ry0 + 700)]
    draw.line(pts, fill=(235, 28, 105, 245), width=10)
    draw.text((rx0 + 48, ry1 - 175), "SYSTEM HITS: Rent Hike · Inflation · Medical", fill=(215, 18, 92, 245), font=f_row)
    draw.text((rx0 + 48, ry1 - 110), "BEHAVIORAL BREAKS: 4h Sleep · Stress Spiral", fill=(215, 18, 92, 245), font=f_row)

    img.save(out_path, optimize=True)


def generate_district3_ai_sequence_plates(out_dir: Path, width: int = 1920, height: int = 1080) -> list[str]:
    """SC06_SH05: Generates crisp cyan-emerald dark AI monitor terminal plates for the 3-step sequence."""
    messages = [
        ("SC06_SH05_ai_prompt_01.png", "AI AGENT // COGNITIVE MONITOR 01", "PATTERN RECOGNIZED: KEEP LEARNING."),
        ("SC06_SH05_ai_prompt_02.png", "AI AGENT // COGNITIVE MONITOR 01", "GO TO SLEEP."),
        ("SC06_SH05_ai_prompt_03.png", "AI AGENT // COGNITIVE MONITOR 01", "BOTTOM FOUND: PREPARE TO ASCEND."),
    ]
    f_tag = _load_font(34)
    f_main = _load_font(76)
    saved: list[str] = []
    for fname, tag, body in messages:
        img = Image.new("RGBA", (width, height), (5, 12, 16, 235))
        draw = ImageDraw.Draw(img)
        draw.rounded_rectangle([40, 40, width - 40, height - 40], radius=28, outline=(16, 240, 185, 220), width=6)
        # Central cyan-emerald AI core halo
        draw.ellipse([width // 2 - 140, 130, width // 2 + 140, 410], fill=(12, 95, 86, 170), outline=(45, 255, 200, 240), width=6)
        draw.text((100, 95), tag, fill=(75, 255, 210, 220), font=f_tag)
        bbox = draw.textbbox((0, 0), body, font=f_main)
        tw = bbox[2] - bbox[0]
        draw.text(((width - tw) // 2, 590), body, fill=(235, 255, 250, 255), font=f_main)
        p = out_dir / fname
        img.save(p, optimize=True)
        saved.append(fname)
    return saved


def generate_pyramid_stencil_masks(out_dir: Path, width: int = 2048, height: int = 512) -> list[str]:
    """SC10_SH01 & SC10_SH02: Clean carved limestone stencil templates for single-word tiers."""
    words = ["GROUNDING", "SLEEP", "BREATH", "MOVE", "FAITH", "SUNLIGHT"]
    f_stone = _load_font(176)
    saved: list[str] = []
    for word in words:
        img = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        bbox = draw.textbbox((0, 0), word, font=f_stone)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        x, y = (width - tw) // 2, (height - th) // 2 - 20
        # Chiseled dark groove + warm golden catchlight bevel
        draw.text((x + 4, y + 6), word, fill=(255, 214, 120, 210), font=f_stone)
        draw.text((x, y), word, fill=(38, 34, 28, 245), font=f_stone)
        blurred = img.filter(ImageFilter.GaussianBlur(radius=0.6))
        fname = f"SC10_stencil_{word}.png"
        blurred.save(out_dir / fname, optimize=True)
        saved.append(fname)
    return saved


def generate_vice_naples_telemetry_overlay(out_path: Path, width: int = W_4K, height: int = H_4K) -> None:
    """SC14_SH01: Subtle retro coral-aqua first-person horizontal HUD telemetry for Naples Gulf dawn."""
    img = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    f_hud = _load_font(42)
    f_sub = _load_font(32)
    m = 90
    coral = (255, 118, 138, 210)
    aqua = (46, 238, 212, 210)
    draw.line([(m, m + 90), (m, m), (m + 140, m)], fill=coral, width=6)
    draw.line([(width - m - 140, m), (width - m, m), (width - m, m + 90)], fill=aqua, width=6)
    draw.line([(m, height - m - 90), (m, height - m), (m + 140, height - m)], fill=aqua, width=6)
    draw.line([(width - m - 140, height - m), (width - m, height - m), (width - m, height - m - 90)], fill=coral, width=6)
    draw.text((m + 24, m + 22), "FIRST-PERSON HORIZON // NAPLES COASTLINE DAWN", fill=coral, font=f_hud)
    draw.text((width - 890, m + 24), "AOA SYS · SOVEREIGN BASELINE", fill=aqua, font=f_sub)
    draw.text((m + 24, height - m - 64), "26.1420 N · 81.7948 W // NAPLES SHORELINE", fill=aqua, font=f_sub)
    img.save(out_path, optimize=True)


def build_motion_curves() -> dict[str, Any]:
    """Deterministic mathematical easing & physics curves synced to PILOT_00 30fps/60fps timeline."""
    # Act I damped pendulum swing at t=14.0..19.5s (5.5s @ 60fps -> 330 frames)
    pendulum_frames = []
    for f in range(330):
        t = f / 60.0
        angle_deg = round(24.0 * math.exp(-0.85 * t) * math.cos(2.0 * math.pi * 0.72 * t), 4)
        pendulum_frames.append({"frame_offset": f, "t_sec": round(t, 4), "swing_deg": angle_deg})

    # Act IV 5-tier vertical Tetris drop cubic-out curves (2.2s per tier across 11.0s @ 60fps -> 132 frames/tier)
    tiers = ["SLEEP", "BREATH", "MOVE", "FAITH", "SUNLIGHT"]
    tier_curves = []
    for idx, word in enumerate(tiers):
        samples = []
        for f in (0, 22, 44, 66, 88, 110, 131):
            u = f / 131.0
            ease_out_cubic = 1.0 - (1.0 - u) ** 3
            samples.append({"local_frame": f, "drop_progress": round(ease_out_cubic, 5)})
        tier_curves.append({"tier_index": idx + 1, "word": word, "window_sec": [round(idx * 2.2, 1), round((idx + 1) * 2.2, 1)], "samples": samples})

    # Act II/IV Iris plunge & Optic-Nerve radial exponent curves
    iris_accel = [round((i / 90.0) ** 2.4, 5) for i in range(0, 91, 15)]
    optic_beam = [round(1.0 - (1.0 - (i / 180.0)) ** 3.0, 5) for i in range(0, 181, 30)]

    return {
        "schema": "aoa_procedural_motion_curves_v2_10",
        "fps_master": 60,
        "pure_code_shots": ["PILOT00_SC01_SH01", "PILOT00_SC05_SH01", "PILOT00_SC12_SH01C"],
        "reference_guided_horizontal_composite_shots": ["PILOT00_SC14_SH01"],
        "curves": {
            "act1_rail_pendulum_swing": {
                "shot_id": "PILOT00_SC01_SH02",
                "formula": "24.0 * exp(-0.85 * t) * cos(2 * pi * 0.72 * t)",
                "sample_count": len(pendulum_frames),
                "key_samples": pendulum_frames[::30],
            },
            "act4_tetris_vertical_tiers": {
                "shot_id": "PILOT00_SC10_SH02",
                "formula": "1 - (1 - u)^3 per 2.2s vertical step across 11.0s (zero spiral)",
                "tiers": tier_curves,
            },
            "act2_iris_portal_accel": {
                "shot_id": "PILOT00_SC05_SH01",
                "formula": "u^2.4",
                "samples": iris_accel,
            },
            "act4_optic_nerve_beam_ease": {
                "shot_id": "PILOT00_SC12_SH01C",
                "formula": "1 - (1 - u)^3",
                "samples": optic_beam,
            },
        },
    }


def generate_all_assets(out_dir: Path | str | None = None) -> dict[str, Any]:
    """Generate all pure-code base keyframes, HUD overlays, stencils, and motion JSON."""
    base = Path(out_dir) if out_dir else Path(__file__).resolve().parent / "procedural_assets"
    base.mkdir(parents=True, exist_ok=True)

    generate_static_white_void(base / "PILOT00_SC01_SH01_keyframe_4k.png")
    generate_iris_portal_plate(base / "PILOT00_SC05_SH01_keyframe_4k.png")
    generate_optic_nerve_tunnel_plate(base / "PILOT00_SC12_SH01C_keyframe_4k.png")
    generate_act1_neon_hud_overlay(base / "PILOT00_Act1_Neon_HUD_4k.png")
    ai_plates = generate_district3_ai_sequence_plates(base)
    stencils = generate_pyramid_stencil_masks(base)
    generate_vice_naples_telemetry_overlay(base / "PILOT00_SC14_Naples_Coast_HUD_4k.png")

    curves = build_motion_curves()
    curves_path = base / "procedural_motion_curves_v2_9.json"
    curves_path.write_text(json.dumps(curves, indent=2), encoding="utf-8")

    return {
        "out_dir": str(base),
        "pure_code_4k_plates": [
            "PILOT00_SC01_SH01_keyframe_4k.png",
            "PILOT00_SC05_SH01_keyframe_4k.png",
            "PILOT00_SC12_SH01C_keyframe_4k.png",
        ],
        "overlay_and_stencil_plates": [
            "PILOT00_Act1_Neon_HUD_4k.png",
            "PILOT00_SC14_Naples_Coast_HUD_4k.png",
            *ai_plates,
            *stencils,
        ],
        "curves_json": curves_path.name,
    }


if __name__ == "__main__":
    summary = generate_all_assets()
    print(json.dumps(summary, indent=2))
