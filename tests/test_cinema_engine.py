import json
import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "cinema-engine"))

import audio_master  # noqa: E402
import validate_ledger  # noqa: E402


class TestCinemaEngine(unittest.TestCase):
    def test_example_ledger_is_valid(self) -> None:
        ok, errors, summary = validate_ledger.validate_ledger(
            REPO_ROOT / "cinema-engine" / "example_ledger.json"
        )
        self.assertTrue(ok, f"Expected valid ledger, got errors: {errors}")
        self.assertEqual(summary["shot_count"], 3)
        self.assertEqual(summary["total_frames"], 690)

    def test_duplicate_shot_id_rejected(self) -> None:
        bad = {
            "project_id": "BAD_TEST",
            "master_fps": 60,
            "target_loudness_lufs": -14.0,
            "shots": [
                {"shot_id": "S1", "route": "pure_code_plate", "duration_sec": 2.0, "seed": 1},
                {"shot_id": "S1", "route": "pure_code_plate", "duration_sec": 2.0, "seed": 2},
            ],
        }
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "bad.json"
            p.write_text(json.dumps(bad), encoding="utf-8")
            ok, errors, _ = validate_ledger.validate_ledger(p)
        self.assertFalse(ok)
        self.assertTrue(any("duplicate" in e.lower() for e in errors))

    def test_comfyui_template_valid_json(self) -> None:
        tpl = json.loads(
            (REPO_ROOT / "cinema-engine" / "comfyui_wan22_template.json").read_text(encoding="utf-8")
        )
        self.assertIn("8", tpl)
        self.assertEqual(tpl["8"]["class_type"], "KSampler")

    def test_audio_master_levels_and_removes_nans(self) -> None:
        t = np.linspace(0.0, 1.0, 48000, dtype=np.float32)
        stereo = np.vstack([np.sin(2 * np.pi * 440 * t) * 0.05, np.sin(2 * np.pi * 440 * t) * 0.05])
        stereo[0, 100] = np.nan
        out = audio_master.master_broadcast_stereo(stereo)
        self.assertFalse(np.isnan(out).any())
        self.assertLessEqual(float(np.max(np.abs(out))), 0.87)

    def test_vocal_envelope_rejects_sub_bass(self) -> None:
        sr = 48000
        t = np.linspace(0.0, 1.0, sr, dtype=np.float32)
        # First half: 60Hz orchestral sub-bass only; second half: 900Hz human vocal formant
        sig = np.where(t < 0.5, np.sin(2 * np.pi * 60 * t), np.sin(2 * np.pi * 900 * t)).astype(np.float32)
        env = audio_master.extract_vocal_envelope(sig, sample_rate=sr, fps=30)
        self.assertEqual(env.size, 30)
        self.assertGreater(float(np.mean(env[18:])), float(np.mean(env[:12])) * 4.0)

    def test_sfx_synthesis_is_finite(self) -> None:
        for kind in ("whoosh", "boom", "tick"):
            pcm = audio_master.synthesize_ui_sfx(kind)
            self.assertGreater(pcm.size, 1000)
            self.assertTrue(np.isfinite(pcm).all())


if __name__ == "__main__":
    unittest.main()
