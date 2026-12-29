#!/usr/bin/env python3
"""Zero-dependency validator for M53 Deterministic Cinema Continuity Ledgers.

Verifies required fields, unique shot IDs, valid routing modes, deterministic seeds,
and exact frame counts at master_fps before kicking off cloud GPU render jobs.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

VALID_ROUTES = {"pure_code_plate", "image_to_video_gpu", "hybrid_overlay_composite"}
VALID_FPS = {24, 30, 60}


def validate_ledger(path: Path) -> tuple[bool, list[str], dict]:
    errors: list[str] = []
    data = json.loads(path.read_text(encoding="utf-8"))

    for key in ("project_id", "master_fps", "target_loudness_lufs", "shots"):
        if key not in data:
            errors.append(f"Missing top-level field: {key}")

    fps = data.get("master_fps")
    if fps not in VALID_FPS:
        errors.append(f"Invalid master_fps={fps}; expected one of {sorted(VALID_FPS)}")

    lufs = data.get("target_loudness_lufs")
    if not isinstance(lufs, (int, float)) or not (-24.0 <= float(lufs) <= -8.0):
        errors.append(f"target_loudness_lufs={lufs} outside [-24.0, -8.0]")

    shots = data.get("shots", [])
    if not isinstance(shots, list) or not shots:
        errors.append("shots must be a non-empty list")

    seen_ids: set[str] = set()
    total_sec = 0.0
    route_counts = {r: 0 for r in VALID_ROUTES}

    for idx, shot in enumerate(shots):
        sid = shot.get("shot_id")
        if not sid or sid in seen_ids:
            errors.append(f"Shot #{idx}: missing or duplicate shot_id ({sid})")
        else:
            seen_ids.add(sid)

        route = shot.get("route")
        if route not in VALID_ROUTES:
            errors.append(f"{sid}: invalid route '{route}'")
        else:
            route_counts[route] += 1

        dur = shot.get("duration_sec")
        if not isinstance(dur, (int, float)) or dur <= 0:
            errors.append(f"{sid}: duration_sec must be > 0 (got {dur})")
        else:
            total_sec += float(dur)

        seed = shot.get("seed")
        if not isinstance(seed, int) or seed < 0:
            errors.append(f"{sid}: seed must be a non-negative integer")

    summary = {
        "project_id": data.get("project_id"),
        "shot_count": len(shots),
        "total_duration_sec": round(total_sec, 3),
        "total_frames": int(round(total_sec * (fps or 60))),
        "route_counts": route_counts,
    }
    return len(errors) == 0, errors, summary


def main() -> int:
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "example_ledger.json"
    ok, errors, summary = validate_ledger(target)
    print(json.dumps({"valid": ok, "summary": summary, "errors": errors}, indent=2))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
