#!/usr/bin/env python3
"""Open-source broadcast audio mastering & vocal-band lip-sync analyzer.

Part of M53 Human Optimization HUD & Deterministic Cinema Engine (MIT).
Provides zero-mystery NumPy utilities used across M53 Studios' live cinema
and broadcast pipelines:
  1. Target broadcast leveling (~-14 LUFS RMS proxy + smooth tanh soft-limiter)
  2. Vocal-formant bandpass (380Hz-3200Hz) frame envelope extraction so 2D/3D
     talking avatars sync strictly to human speech instead of background score.
  3. Procedural UI micro-SFX synthesis (sub-bass hit, soft whoosh, lock tick).
"""

from __future__ import annotations

import math
from typing import Literal

import numpy as np


def master_broadcast_stereo(
    audio_stereo: np.ndarray,
    target_rms: float = 0.19,
    max_gain: float = 4.5,
    ceiling: float = 0.86,
) -> np.ndarray:
    """Level float32 stereo audio (shape [2, N]) with smooth soft-limiting."""
    arr = np.nan_to_num(audio_stereo.astype(np.float32), nan=0.0, posinf=0.0, neginf=0.0)
    rms = float(np.sqrt(np.mean(arr ** 2)) + 1e-8)
    gain = min(max_gain, target_rms / rms)
    return (np.tanh(arr * gain * 1.08) * ceiling).astype(np.float32)


def extract_vocal_envelope(
    mono_audio: np.ndarray,
    sample_rate: int = 48000,
    fps: int = 30,
    low_hz: float = 380.0,
    high_hz: float = 3200.0,
) -> np.ndarray:
    """Return normalized [0..1.5] per-frame speech RMS isolated from sub-bass music."""
    sig = np.nan_to_num(mono_audio.astype(np.float32), nan=0.0)
    if sig.size == 0:
        return np.zeros(0, dtype=np.float32)

    fft = np.fft.rfft(sig)
    freqs = np.fft.rfftfreq(sig.size, d=1.0 / sample_rate)
    fft[(freqs < low_hz) | (freqs > high_hz)] = 0.0
    vocal = np.fft.irfft(fft, n=sig.size).astype(np.float32)

    spf = max(1, sample_rate // fps)
    n_frames = max(1, sig.size // spf)
    rms_vals = np.zeros(n_frames, dtype=np.float32)
    for fi in range(n_frames):
        seg = vocal[fi * spf : (fi + 1) * spf]
        if seg.size:
            rms_vals[fi] = float(np.sqrt(np.mean(seg ** 2)))

    nonzero = rms_vals[rms_vals > 0]
    p90 = float(np.percentile(nonzero, 90)) + 1e-6 if nonzero.size else 1.0
    return np.clip(rms_vals / p90, 0.0, 1.5)


def synthesize_ui_sfx(
    kind: Literal["whoosh", "boom", "tick"] = "tick",
    sample_rate: int = 48000,
    seed: int = 53,
) -> np.ndarray:
    """Synthesize clean deterministic UI SFX as mono float32 PCM."""
    if kind == "whoosh":
        dur = int(0.32 * sample_rate)
        tt = np.linspace(0.0, 0.32, dur, dtype=np.float32)
        env = np.maximum(0.0, np.sin(math.pi * (tt / 0.32))) ** 1.4
        noise = np.random.default_rng(seed).normal(0.0, 1.0, dur).astype(np.float32)
        smooth_noise = np.convolve(noise, np.ones(19, dtype=np.float32) / 19.0, mode="same")
        tone = np.sin(2.0 * math.pi * (160.0 + 380.0 * (tt / 0.32)) * tt) * 0.14
        return ((smooth_noise * 0.09 + tone) * env).astype(np.float32)

    if kind == "boom":
        dur = int(0.28 * sample_rate)
        tt = np.linspace(0.0, 0.28, dur, dtype=np.float32)
        env = np.exp(-tt * 14.0)
        return (np.sin(2.0 * math.pi * (95.0 * np.exp(-tt * 5.0)) * tt) * env * 0.22).astype(np.float32)

    dur = int(0.11 * sample_rate)
    tt = np.linspace(0.0, 0.11, dur, dtype=np.float32)
    env = np.exp(-tt * 38.0)
    sig = (np.sin(2.0 * math.pi * 880.0 * tt) * 0.09 + np.sin(2.0 * math.pi * 1760.0 * tt) * 0.06) * env
    return sig.astype(np.float32)
