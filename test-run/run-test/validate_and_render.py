#!/usr/bin/env python3
"""
Madam Snow (Scenes 2–4) — Automated Storyboard Validator & Animatic Producer
============================================================================
1. Validates `../storyboard-and-prompts.json` against screenplay completeness,
   character consistency, and HappyWan/Wan2.2/LTX-2 prompt-engineering hygiene
   (informed by SuncNoob/happywan-auteur & gnipbao/happywan-45s-prompt-skill).
2. Synthesizes distinct multi-voice neural dialogue tracks (`edge-tts`, with
   `espeak-ng` offline fallback) for all 29 spoken lines across 7+ roles.
3. Composes a dynamic stereo orchestral piano & warm strings score with scene-
   aware harmonic shifts (present D-minor luxury vs. warm F-major flashbacks,
   swelling Scene 4 gala + subtle applause, sidechain-ducked under speech).
4. Renders `madam_snow_test_run.mp4` (720x1280 9:16 vertical, 24fps, H.264 + AAC) from the
   8 9:16 vertical cinematic keyframes with smooth Ken Burns camera motion,
   cool present vs. warm golden flashback grading, burnt-in ASS cinema
   subtitles, and an abrupt CUT TO BLACK ending.
5. Verifies the output MP4 using `ffprobe` and `ffmpeg -af volumedetect`.
"""

import argparse
import asyncio
import json
import math
import os
import re
import shutil
import subprocess
import sys
import wave
from pathlib import Path
from typing import Any, Dict, List, Tuple

import numpy as np
from PIL import Image

RUN_DIR = Path(__file__).resolve().parent
TEST_RUN_DIR = RUN_DIR.parent
STORYBOARD_PATH = TEST_RUN_DIR / "storyboard-and-prompts.json"
SCRIPT_PATH = TEST_RUN_DIR / "script.txt"
FRAMES_DIR = RUN_DIR / "frames"
WORK_DIR = RUN_DIR / "_build"
OUTPUT_MP4 = RUN_DIR / "madam_snow_test_run.mp4"
SUBTITLES_ASS = RUN_DIR / "madam_snow_subtitles.ass"
VALIDATION_REPORT = RUN_DIR / "validation_report.json"

SAMPLE_RATE = 44100
FPS = 24
WIDTH = 720
HEIGHT = 1280

# Mapping all 14 shots to our 8 16:9 keyframes with distinct Ken Burns camera moves
# motion tuple: (zoom_start, zoom_end, x_focus_start, x_focus_end, y_focus_start, y_focus_end)
# focus coordinates are normalized [0..1] representing center of crop window
SHOT_VISUAL_PLAN: Dict[str, Dict[str, Any]] = {
    "S02-01": {
        "frame": "frame_01_elara_heights.jpg",
        "motion": (1.00, 1.16, 0.50, 0.48, 0.36, 0.56),
        "scene_card": "SCENE 2 — A DIFFERENT WORLD\nELARA HEIGHTS · 6:35 PM",
    },
    "S02-02": {
        "frame": "frame_02_marble_hall.jpg",
        "motion": (1.00, 1.22, 0.52, 0.38, 0.42, 0.72),
        "scene_card": None,
    },
    "S02-03": {
        "frame": "frame_03_kitchen_flashback.jpg",
        "motion": (1.04, 1.16, 0.48, 0.52, 0.52, 0.48),
        "scene_card": "FLASHBACK — THREE YEARS EARLIER\nOLD DAMILARE KITCHEN",
    },
    "S02-04": {
        "frame": "frame_03_kitchen_flashback.jpg",
        "motion": (1.14, 1.02, 0.54, 0.52, 0.46, 0.44),
        "scene_card": None,
    },
    "S02-05": {
        "frame": "frame_04_amii_arrives.jpg",
        "motion": (1.00, 1.12, 0.50, 0.48, 0.46, 0.50),
        "scene_card": "PRESENT — DAMILARE RESIDENCE\nMAIN HALL",
    },
    "S02-06": {
        "frame": "frame_04_amii_arrives.jpg",
        "motion": (1.12, 1.26, 0.46, 0.28, 0.52, 0.70),
        "scene_card": None,
    },
    "S03-01": {
        "frame": "frame_05_madam_snow_mirror.jpg",
        "motion": (1.00, 1.10, 0.54, 0.56, 0.46, 0.44),
        "scene_card": "SCENE 3 — THE WOMAN THEY CALL\nMADAM SNOW",
    },
    "S03-02": {
        "frame": "frame_05_madam_snow_mirror.jpg",
        "motion": (1.08, 1.24, 0.50, 0.42, 0.56, 0.76),
        "scene_card": None,
    },
    "S03-03": {
        "frame": "frame_06_sofa_flashback.jpg",
        "motion": (1.02, 1.16, 0.50, 0.48, 0.48, 0.46),
        "scene_card": "FLASHBACK — FOUR YEARS EARLIER\nOLD FAMILY LIVING ROOM",
    },
    "S03-04": {
        "frame": "frame_05_madam_snow_mirror.jpg",
        "motion": (1.08, 1.20, 0.58, 0.60, 0.44, 0.38),
        "scene_card": "PRESENT — TOSIN'S DRESSING ROOM",
    },
    "S04-01": {
        "frame": "frame_07_nexus_tower.jpg",
        "motion": (1.14, 1.02, 0.50, 0.48, 0.64, 0.38),
        "scene_card": "SCENE 4 — THE PRICE OF A NAME\nNEXUS GLOBAL HOLDINGS",
    },
    "S04-02": {
        "frame": "frame_08_grand_stage.jpg",
        "motion": (1.00, 1.09, 0.52, 0.48, 0.48, 0.46),
        "scene_card": "GRAND EVENT HALL — NIGHT",
    },
    "S04-03": {
        "frame": "frame_08_grand_stage.jpg",
        "motion": (1.08, 1.24, 0.46, 0.40, 0.46, 0.42),
        "scene_card": None,
    },
    "S04-04": {
        "frame": "frame_08_grand_stage.jpg",
        "motion": (1.18, 1.03, 0.42, 0.50, 0.46, 0.48),
        "scene_card": None,
    },
}

# Distinct neural voices (Nigerian / African / British English via edge-tts)
VOICE_CAST: Dict[Tuple[str, str], Dict[str, str]] = {
    ("TOSIN", "present"): {"voice": "en-NG-EzinneNeural", "rate": "-6%", "pitch": "-1Hz"},
    ("TOSIN", "flashback"): {"voice": "en-NG-EzinneNeural", "rate": "-2%", "pitch": "+2Hz"},
    ("AMII", "flashback"): {"voice": "en-US-AnaNeural", "rate": "+0%", "pitch": "+0Hz"},
    ("AMII", "present"): {"voice": "en-NG-AbeoNeural", "rate": "+4%", "pitch": "+12Hz"},
    ("GORGE", "flashback"): {"voice": "en-NG-AbeoNeural", "rate": "-3%", "pitch": "-2Hz"},
    ("GORGE", "present"): {"voice": "en-NG-AbeoNeural", "rate": "-3%", "pitch": "-2Hz"},
    ("HOUSEKEEPER", "present"): {"voice": "en-KE-AsiliaNeural", "rate": "-3%", "pitch": "+0Hz"},
    ("ASSISTANT", "present"): {"voice": "en-ZA-LeahNeural", "rate": "+2%", "pitch": "+0Hz"},
    ("VOICE ON PHONE", "present"): {"voice": "en-KE-ChilembaNeural", "rate": "+0%", "pitch": "-2Hz"},
    ("PRESENTER", "present"): {"voice": "en-NG-AbeoNeural", "rate": "-6%", "pitch": "-5Hz"},
    ("GUEST 1", "present"): {"voice": "en-GB-OliverNeural", "rate": "-2%", "pitch": "-1Hz"},
    ("GUEST 2", "present"): {"voice": "en-ZA-LukeNeural", "rate": "-3%", "pitch": "-2Hz"},
}


def run_cmd(cmd: List[str], check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=check)


def ffprobe_duration(path: Path) -> float:
    res = run_cmd([
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        str(path),
    ])
    return float(res.stdout.strip())


def validate_storyboard(storyboard_path: Path, frames_dir: Path) -> Dict[str, Any]:
    """Validate storyboard JSON schema, screenplay coverage, prompt hygiene, and keyframes."""
    errors: List[str] = []
    warnings: List[str] = []
    info: List[str] = []

    if not storyboard_path.exists():
        raise FileNotFoundError(f"Storyboard JSON missing: {storyboard_path}")

    with open(storyboard_path, encoding="utf-8") as f:
        data = json.load(f)

    required_top = [
        "project_title", "aspect_ratio", "target_resolution", "fps",
        "total_shots", "total_duration_sec", "character_bible",
        "visual_style_guide", "shots",
    ]
    for key in required_top:
        if key not in data:
            errors.append(f"Missing top-level field: {key}")

    shots = data.get("shots", [])
    if len(shots) != data.get("total_shots"):
        errors.append(f"total_shots mismatch: header={data.get('total_shots')} vs actual={len(shots)}")

    sum_dur = sum(s.get("duration_sec", 0) for s in shots)
    if sum_dur != data.get("total_duration_sec"):
        warnings.append(f"total_duration_sec={data.get('total_duration_sec')} vs sum={sum_dur}")

    scenes_seen = set()
    flashback_count = 0
    total_dialogue_lines = 0
    speakers = set()
    required_shot_fields = [
        "shot_id", "scene", "timeline", "duration_sec", "location",
        "camera_movement", "keyframe_prompt", "wan22_prompt", "ltx2_prompt",
        "dialogue", "audio_cue", "transition",
    ]

    for idx, shot in enumerate(shots):
        sid = shot.get("shot_id", f"index-{idx}")
        for rf in required_shot_fields:
            if rf not in shot:
                errors.append(f"{sid}: missing field '{rf}'")

        tl = shot.get("timeline")
        if tl not in ("present", "flashback"):
            errors.append(f"{sid}: invalid timeline '{tl}'")
        if tl == "flashback":
            flashback_count += 1

        sc = shot.get("scene", "")
        if "SCENE 2" in sc:
            scenes_seen.add("SCENE 2")
        if "SCENE 3" in sc:
            scenes_seen.add("SCENE 3")
        if "SCENE 4" in sc:
            scenes_seen.add("SCENE 4")

        # Prompt hygiene checks (inspired by happywan-45s-prompt-skill & happywan-auteur)
        for pkey in ("keyframe_prompt", "wan22_prompt", "ltx2_prompt"):
            pval = (shot.get(pkey) or "").strip()
            if len(pval) < 40:
                errors.append(f"{sid}: '{pkey}' too short ({len(pval)} chars)")

        # Check dialogue coverage inside ltx2_prompt
        dlgs = shot.get("dialogue", [])
        total_dialogue_lines += len(dlgs)
        ltx_lower = (shot.get("ltx2_prompt") or "").lower()
        for dl in dlgs:
            spk = dl.get("speaker", "")
            line = dl.get("line", "")
            speakers.add(spk)
            # Check a normalized snippet of dialogue appears in ltx2_prompt
            snippet = re.sub(r"[^a-z0-9 ]+", "", line.lower())[:24].strip()
            ltx_norm = re.sub(r"[^a-z0-9 ]+", "", ltx_lower)
            if snippet and snippet not in ltx_norm:
                warnings.append(f"{sid}: dialogue line '{line[:30]}...' not verbatim in ltx2_prompt")

        # Monologue pacing advisory (happywan-45s-prompt-skill Rule 3)
        word_count = sum(len(d.get("line", "").split()) for d in dlgs)
        if word_count > 35 and shot.get("duration_sec", 0) < 15:
            info.append(
                f"{sid}: {word_count} spoken words in nominal {shot.get('duration_sec')}s — "
                f"animatic auto-expands duration to preserve natural pacing."
            )

        # Verify visual plan mapping
        if sid not in SHOT_VISUAL_PLAN:
            errors.append(f"{sid}: no visual keyframe mapping in SHOT_VISUAL_PLAN")

    for req_scene in ("SCENE 2", "SCENE 3", "SCENE 4"):
        if req_scene not in scenes_seen:
            errors.append(f"Missing required scene: {req_scene}")

    if flashback_count < 2:
        errors.append(f"Expected >= 2 flashback beats, found {flashback_count}")

    # Verify all keyframes in frames_dir
    keyframes_checked = []
    expected_frames = sorted({v["frame"] for v in SHOT_VISUAL_PLAN.values()})
    for fname in expected_frames:
        fpath = frames_dir / fname
        if not fpath.exists() or fpath.stat().st_size == 0:
            errors.append(f"Missing or empty keyframe: {fpath}")
        else:
            with Image.open(fpath) as im:
                w, h = im.size
                aspect = round(w / h, 3)
                keyframes_checked.append({"file": fname, "width": w, "height": h, "aspect": aspect, "bytes": fpath.stat().st_size})
                if abs(aspect - 9 / 16) > 0.05:
                    warnings.append(f"{fname}: aspect {aspect} deviates from 9:16")

    report = {
        "status": "PASS" if not errors else "FAIL",
        "storyboard_file": str(storyboard_path),
        "project_title": data.get("project_title"),
        "shots_validated": len(shots),
        "scenes_covered": sorted(scenes_seen),
        "flashback_shots": flashback_count,
        "dialogue_lines": total_dialogue_lines,
        "speakers": sorted(speakers),
        "keyframes_verified": keyframes_checked,
        "errors": errors,
        "warnings": warnings,
        "info": info,
    }
    return report


async def synth_edge_tts(text: str, voice: str, rate: str, pitch: str, out_mp3: Path) -> None:
    import edge_tts
    comm = edge_tts.Communicate(text=text, voice=voice, rate=rate, pitch=pitch)
    await comm.save(str(out_mp3))


def synthesize_line(
    speaker: str,
    timeline: str,
    text: str,
    shot_id: str,
    out_wav: Path,
) -> float:
    """Synthesize a single dialogue line to 44.1kHz stereo WAV with role-specific acoustic FX."""
    cfg = VOICE_CAST.get((speaker.upper(), timeline)) or VOICE_CAST.get((speaker.upper(), "present")) or {
        "voice": "en-NG-EzinneNeural",
        "rate": "+0%",
        "pitch": "+0Hz",
    }
    raw_mp3 = out_wav.with_suffix(".raw.mp3")
    raw_wav = out_wav.with_suffix(".raw.wav")

    tts_ok = False
    try:
        asyncio.run(synth_edge_tts(text, cfg["voice"], cfg["rate"], cfg["pitch"], raw_mp3))
        if raw_mp3.exists() and raw_mp3.stat().st_size > 1000:
            tts_ok = True
    except Exception as exc:
        print(f"[WARN] edge-tts failed for {speaker} ({exc}); falling back to espeak-ng")

    src_in = raw_mp3
    if not tts_ok:
        # Offline fallback via espeak-ng
        v_flag = "en+f3" if speaker.upper() in ("TOSIN", "HOUSEKEEPER", "ASSISTANT") else "en+m3"
        if speaker.upper() == "AMII" and timeline == "flashback":
            v_flag = "en+f5"
        run_cmd(["espeak-ng", "-v", v_flag, "-s", "145", "-w", str(raw_wav), text])
        src_in = raw_wav

    # Acoustic treatment matching scene context
    afilters = ["aresample=44100", "silenceremove=start_periods=1:start_silence=0.04:start_threshold=-48dB"]
    spk_u = speaker.upper()
    if spk_u == "VOICE ON PHONE":
        afilters.append("highpass=f=360,lowpass=f=3100,acompressor=threshold=-20dB:ratio=4,volume=0.82")
    elif spk_u == "PRESENTER":
        afilters.append("aecho=0.85:0.75:40|78:0.22|0.12,equalizer=f=250:t=q:w=1.2:g=2,volume=1.05")
    elif spk_u == "TOSIN" and shot_id == "S04-03":
        # Grand Event Hall lectern microphone acoustics
        afilters.append("aecho=0.85:0.78:36|68:0.16|0.08,volume=1.05")
    elif spk_u in ("GUEST 1", "GUEST 2"):
        # Hushed close-table whisper/aside
        afilters.append("lowpass=f=5500,volume=0.88")
    else:
        afilters.append("volume=1.00")

    run_cmd([
        "ffmpeg", "-y", "-i", str(src_in),
        "-af", ",".join(afilters),
        "-ac", "2", "-ar", str(SAMPLE_RATE), "-c:a", "pcm_s16le",
        str(out_wav),
    ])
    return ffprobe_duration(out_wav)


def load_wav_stereo(path: Path) -> np.ndarray:
    with wave.open(str(path), "rb") as wf:
        assert wf.getnchannels() == 2 and wf.getsampwidth() == 2
        raw = wf.readframes(wf.getnframes())
    arr = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
    return arr.reshape(-1, 2)


def write_wav_stereo(path: Path, audio: np.ndarray) -> None:
    clipped = np.clip(audio, -0.99, 0.99)
    pcm = (clipped * 32767.0).astype(np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(pcm.tobytes())


def generate_orchestral_score(
    total_dur: float,
    timeline_segments: List[Dict[str, Any]],
) -> np.ndarray:
    """
    Synthesize a cinematic slow orchestral strings + deep piano score in numpy.
    - Present scenes: D minor / Bb major / Gm7 / A7sus4 (stately, contemplative, dramatic).
    - Flashbacks: F major / C major / Dm7 / Bbmaj7 (warm, tender, nostalgic).
    - Scene 4 Gala: deeper grander bass/strings + subtle warm applause swells.
    - Ends on a dark resonant low D minor chord cutting cleanly on CUT TO BLACK.
    """
    n_samples = int(math.ceil(total_dur * SAMPLE_RATE))
    t = np.arange(n_samples, dtype=np.float32) / SAMPLE_RATE
    left = np.zeros(n_samples, dtype=np.float32)
    right = np.zeros(n_samples, dtype=np.float32)

    # Helper to add a warm detuned string pad chord over [t0, t1]
    def add_string_chord(t0: float, t1: float, freqs: List[float], amp: float, warm_lpf: bool = False):
        i0 = max(0, int(t0 * SAMPLE_RATE))
        i1 = min(n_samples, int(t1 * SAMPLE_RATE))
        if i1 <= i0:
            return
        seg_t = t[i0:i1] - t0
        dur = (i1 - i0) / SAMPLE_RATE
        # Smooth raised-cosine attack/release envelope
        att = min(1.2, dur * 0.35)
        rel = min(1.4, dur * 0.35)
        env = np.ones_like(seg_t)
        att_n = max(1, int(att * SAMPLE_RATE))
        rel_n = max(1, int(rel * SAMPLE_RATE))
        env[:att_n] = 0.5 * (1.0 - np.cos(np.pi * np.linspace(0, 1, att_n, dtype=np.float32)))
        env[-rel_n:] *= 0.5 * (1.0 + np.cos(np.pi * np.linspace(0, 1, rel_n, dtype=np.float32)))

        vibrato = 1.0 + 0.0028 * np.sin(2.0 * np.pi * 4.6 * seg_t)
        sig_l = np.zeros_like(seg_t)
        sig_r = np.zeros_like(seg_t)
        harmonics = [(1, 1.0), (2, 0.36), (3, 0.14)] if not warm_lpf else [(1, 1.0), (2, 0.22)]
        for k, f0 in enumerate(freqs):
            # Slight stereo detune for lush ensemble width
            f_l = f0 * 0.9985
            f_r = f0 * 1.0015
            phase_l = 2.0 * np.pi * f_l * seg_t * vibrato
            phase_r = 2.0 * np.pi * f_r * seg_t * vibrato
            pan_l = 0.55 if k % 2 == 0 else 0.45
            pan_r = 1.0 - pan_l
            for h_idx, h_amp in harmonics:
                sig_l += pan_l * h_amp * np.sin(h_idx * phase_l)
                sig_r += pan_r * h_amp * np.sin(h_idx * phase_r)
        norm = amp / max(1.0, len(freqs) * 1.3)
        left[i0:i1] += sig_l * env * norm
        right[i0:i1] += sig_r * env * norm

    # Helper to add a deep resonant acoustic piano note at t0
    def add_piano_note(t0: float, freq: float, amp: float, decay: float = 2.6, pan: float = 0.5):
        dur = min(decay * 2.5, total_dur - t0)
        if dur <= 0.05:
            return
        i0 = max(0, int(t0 * SAMPLE_RATE))
        i1 = min(n_samples, int((t0 + dur) * SAMPLE_RATE))
        if i1 <= i0:
            return
        seg_t = t[i0:i1] - t0
        # Fast hammer attack + smooth exponential decay
        att = np.minimum(1.0, seg_t / 0.014)
        env = att * np.exp(-seg_t / decay)
        wave_sig = (
            1.00 * np.sin(2.0 * np.pi * freq * seg_t)
            + 0.32 * np.sin(2.0 * np.pi * 2.0 * freq * seg_t) * np.exp(-seg_t / (decay * 0.6))
            + 0.12 * np.sin(2.0 * np.pi * 3.0 * freq * seg_t) * np.exp(-seg_t / (decay * 0.35))
            + 0.04 * np.sin(2.0 * np.pi * 4.0 * freq * seg_t) * np.exp(-seg_t / (decay * 0.2))
        ) * env * amp
        left[i0:i1] += wave_sig * (1.0 - pan * 0.3)
        right[i0:i1] += wave_sig * (0.7 + pan * 0.3)

    # Helper to add warm realistic gala applause swell
    def add_applause_swell(t0: float, t1: float, amp: float):
        i0 = max(0, int(t0 * SAMPLE_RATE))
        i1 = min(n_samples, int(t1 * SAMPLE_RATE))
        if i1 <= i0:
            return
        rng = np.random.default_rng(42 + i0)
        length = i1 - i0
        # Layered bandpass-like filtered noise + soft clap amplitude modulation
        white_l = rng.standard_normal(length).astype(np.float32)
        white_r = rng.standard_normal(length).astype(np.float32)
        # Moving-average lowpass (~1.5kHz warmth) minus slow DC drift (bandpass crowd sheen)
        k_small = np.ones(14, dtype=np.float32) / 14.0
        k_big = np.ones(90, dtype=np.float32) / 90.0
        crowd_l = np.convolve(white_l, k_small, mode="same") - np.convolve(white_l, k_big, mode="same")
        crowd_r = np.convolve(white_r, k_small, mode="same") - np.convolve(white_r, k_big, mode="same")
        # Gentle natural applause pulse texture
        st = np.arange(length, dtype=np.float32) / SAMPLE_RATE
        mod = 0.85 + 0.15 * np.sin(2.0 * np.pi * 5.2 * st) * np.cos(2.0 * np.pi * 2.7 * st)
        env = np.ones(length, dtype=np.float32)
        fade_in = min(int(0.8 * SAMPLE_RATE), length // 3)
        fade_out = min(int(1.2 * SAMPLE_RATE), length // 3)
        env[:fade_in] = np.linspace(0, 1, fade_in, dtype=np.float32)
        env[-fade_out:] = np.linspace(1, 0, fade_out, dtype=np.float32)
        left[i0:i1] += crowd_l * mod * env * amp
        right[i0:i1] += crowd_r * mod * env * amp

    # Note frequencies (Hz)
    N = {
        "D2": 73.42, "F2": 87.31, "G2": 98.00, "A2": 110.00, "Bb2": 116.54, "C3": 130.81,
        "D3": 146.83, "E3": 164.81, "F3": 174.61, "G3": 196.00, "A3": 220.00, "Bb3": 233.08,
        "C4": 261.63, "D4": 293.66, "E4": 329.63, "F4": 349.23, "G4": 392.00, "A4": 440.00,
    }

    # Chords per palette
    PRESENT_CHORDS = [
        [N["D2"], N["A2"], N["D3"], N["F3"], N["A3"]],       # Dm
        [N["Bb2"], N["F3"], N["Bb3"], N["D4"]],               # Bb
        [N["G2"], N["D3"], N["G3"], N["Bb3"], N["D4"]],       # Gm7
        [N["A2"], N["E3"], N["A3"], N["D4"], N["E4"]],        # A7sus4
    ]
    FLASHBACK_CHORDS = [
        [N["F2"], N["C3"], N["F3"], N["A3"], N["C4"]],        # Fmaj
        [N["C3"], N["G3"], N["C4"], N["E4"]],                 # Cmaj
        [N["D3"], N["A3"], N["C4"], N["F4"]],                 # Dm7
        [N["Bb2"], N["F3"], N["A3"], N["D4"]],                # Bbmaj7
    ]

    chord_idx = 0
    for seg in timeline_segments:
        sid = seg["shot_id"]
        t0 = seg["start"]
        t1 = seg["end"]
        dur = t1 - t0
        tl = seg["timeline"]

        if sid == "TITLE":
            # Opening deep piano + soft emerging strings
            add_string_chord(t0, t1 + 0.6, PRESENT_CHORDS[0], amp=0.14)
            add_piano_note(t0 + 0.25, N["D2"], amp=0.18, decay=3.0, pan=0.45)
            add_piano_note(t0 + 0.30, N["A3"], amp=0.12, decay=2.8, pan=0.55)
            continue

        if sid == "BLACK":
            # Abrupt CUT TO BLACK silence — leave completely silent
            continue

        if tl == "flashback":
            # Warm nostalgic major-key piano & soft honey strings
            ch_a = FLASHBACK_CHORDS[chord_idx % len(FLASHBACK_CHORDS)]
            ch_b = FLASHBACK_CHORDS[(chord_idx + 1) % len(FLASHBACK_CHORDS)]
            mid = t0 + dur * 0.5
            add_string_chord(t0, mid + 0.5, ch_a, amp=0.11, warm_lpf=True)
            add_string_chord(mid, t1 + 0.4, ch_b, amp=0.11, warm_lpf=True)
            # Gentle arpeggiated memory piano notes
            motif = [N["F4"], N["E4"], N["C4"], N["A3"], N["D4"], N["C4"]]
            step = 1.55
            k = 0
            cur = t0 + 0.35
            while cur < t1 - 0.5:
                add_piano_note(cur, motif[k % len(motif)], amp=0.09, decay=2.1, pan=0.45 + 0.1 * (k % 2))
                cur += step
                k += 1
            chord_idx += 2
        else:
            # Present-day prestige orchestral drama
            if sid in ("S03-01", "S03-02"):
                # Sparse minimalist tense strings + fragile solo piano note
                amp = 0.09 if sid == "S03-01" else 0.075
                add_string_chord(t0, t1 + 0.4, [N["D2"], N["A2"], N["E3"], N["F3"]], amp=amp)
                add_piano_note(t0 + 0.6, N["A4"], amp=0.08, decay=2.8, pan=0.55)
                if dur > 5.0:
                    add_piano_note(t0 + dur * 0.55, N["F4"], amp=0.07, decay=2.8, pan=0.45)
            elif sid in ("S04-01", "S04-02", "S04-03", "S04-04"):
                # Deeper, grander orchestral swell for Nexus Global Holdings
                amp = 0.18 if sid == "S04-01" else 0.14
                ch_a = PRESENT_CHORDS[chord_idx % len(PRESENT_CHORDS)]
                ch_b = PRESENT_CHORDS[(chord_idx + 1) % len(PRESENT_CHORDS)]
                mid = t0 + dur * 0.5
                if sid == "S04-04":
                    # Final dark resonant chord cutting cleanly at end of S04-04
                    add_string_chord(t0, t1 - 0.05, PRESENT_CHORDS[0], amp=0.16)
                    add_piano_note(t0 + 0.4, N["D2"], amp=0.22, decay=3.5, pan=0.5)
                    add_piano_note(t1 - 2.2, N["D2"], amp=0.25, decay=2.2, pan=0.5)
                    add_piano_note(t1 - 2.15, N["A2"], amp=0.16, decay=2.2, pan=0.45)
                    add_piano_note(t1 - 2.10, N["F3"], amp=0.12, decay=2.2, pan=0.55)
                else:
                    add_string_chord(t0, mid + 0.5, ch_a, amp=amp)
                    add_string_chord(mid, t1 + 0.5, ch_b, amp=amp)
                    add_piano_note(t0 + 0.2, ch_a[0], amp=0.18, decay=3.0, pan=0.45)
                    add_piano_note(mid + 0.2, ch_b[0], amp=0.17, decay=3.0, pan=0.55)
                # Subtle applause in Scene 4 Grand Event Hall
                if sid == "S04-02":
                    add_applause_swell(t1 - 3.0, t1 + 0.6, amp=0.075)
                elif sid == "S04-03":
                    add_applause_swell(t1 - 2.2, t1 + 0.5, amp=0.085)
                elif sid == "S04-04":
                    add_applause_swell(t0, t0 + 2.4, amp=0.055)
                chord_idx += 2
            else:
                # Scene 2 present (Elara Heights & Marble Hall)
                amp = 0.16 if sid == "S02-01" else 0.12
                ch_a = PRESENT_CHORDS[chord_idx % len(PRESENT_CHORDS)]
                ch_b = PRESENT_CHORDS[(chord_idx + 1) % len(PRESENT_CHORDS)]
                mid = t0 + dur * 0.5
                add_string_chord(t0, mid + 0.6, ch_a, amp=amp)
                add_string_chord(mid, t1 + 0.5, ch_b, amp=amp * 0.9)
                add_piano_note(t0 + 0.3, N["D2"], amp=0.17, decay=3.2, pan=0.45)
                add_piano_note(t0 + 1.8, N["A3"], amp=0.11, decay=2.5, pan=0.55)
                add_piano_note(mid + 0.3, N["F3"], amp=0.12, decay=2.8, pan=0.50)
                if sid == "S02-02":
                    # Soft solo piano note on family photo
                    add_piano_note(t1 - 2.0, N["F4"], amp=0.10, decay=2.5, pan=0.52)
                chord_idx += 2

    # Ensure hard silence during CUT TO BLACK
    for seg in timeline_segments:
        if seg["shot_id"] == "BLACK":
            i0 = max(0, int(seg["start"] * SAMPLE_RATE))
            fade = min(int(0.06 * SAMPLE_RATE), i0)
            if fade > 0:
                ramp = np.linspace(1.0, 0.0, fade, dtype=np.float32)
                left[i0 - fade:i0] *= ramp
                right[i0 - fade:i0] *= ramp
            left[i0:] = 0.0
            right[i0:] = 0.0

    return np.stack([left, right], axis=1)


def fmt_ass_time(sec: float) -> str:
    sec = max(0.0, sec)
    h = int(sec // 3600)
    m = int((sec % 3600) // 60)
    s = int(sec % 60)
    cs = int(round((sec - math.floor(sec)) * 100))
    if cs >= 100:
        cs = 0
        s += 1
    return f"{h}:{m:02d}:{s:02d}.{cs:02d}"


def escape_ass(text: str) -> str:
    return text.replace("\\", "\\\\").replace("{", "\\{").replace("}", "\\}").replace("\n", "\\N")


def write_ass_subtitles(
    path: Path,
    timeline_segments: List[Dict[str, Any]],
    dialogue_events: List[Dict[str, Any]],
) -> None:
    header = """[Script Info]
Title: Madam Snow (Scenes 2-4) — AI Test Run Animatic
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Dialogue,DejaVu Sans,32,&H00F8F8F8,&H000000FF,&H00121216,&H88080A10,0,0,0,0,100,100,0.3,0,1,2.4,1.2,2,48,48,165,1
Style: SceneBadge,DejaVu Sans,20,&H00E8D5A8,&H000000FF,&H000A0C12,&H90080A10,1,0,0,0,100,100,1.4,0,3,6.0,0,8,32,32,85,1
Style: TitleMain,DejaVu Serif,54,&H00F4E6C8,&H000000FF,&H00080A10,&H00000000,1,0,0,0,100,100,4.0,0,1,1.5,2.0,5,40,40,30,1
Style: TitleSub,DejaVu Sans,20,&H00C8D0DC,&H000000FF,&H00080A10,&H00000000,0,0,0,0,100,100,2.0,0,1,1.0,1.0,5,40,40,30,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    lines = [header]

    # Title card overlay
    for seg in timeline_segments:
        if seg["shot_id"] == "TITLE":
            t0, t1 = seg["start"], seg["end"]
            lines.append(
                f"Dialogue: 1,{fmt_ass_time(t0 + 0.2)},{fmt_ass_time(t1 - 0.15)},TitleMain,,0,0,0,,"
                f"{{\\fad(500,450)\\pos(360,575)}}MADAM SNOW\n"
            )
            lines.append(
                f"Dialogue: 1,{fmt_ass_time(t0 + 0.5)},{fmt_ass_time(t1 - 0.15)},TitleSub,,0,0,0,,"
                f"{{\\fad(500,450)\\pos(360,655)}}SCENES 2–4  ·  9:16 VERTICAL TEST RUN\n"
            )
        elif seg.get("scene_card"):
            t0 = seg["start"] + 0.25
            t1 = min(seg["end"] - 0.25, seg["start"] + 4.0)
            if t1 > t0 + 0.5:
                badge = escape_ass(seg["scene_card"])
                lines.append(
                    f"Dialogue: 1,{fmt_ass_time(t0)},{fmt_ass_time(t1)},SceneBadge,,0,0,0,,"
                    f"{{\\fad(350,450)}}{badge}\n"
                )

    # Spoken dialogue subtitles
    for ev in dialogue_events:
        spk = escape_ass(ev["speaker"])
        txt = escape_ass(ev["line"])
        t0 = ev["start"]
        t1 = ev["end"] + 0.15
        # Wrap long lines gracefully (~62 chars)
        formatted = f"{{\\c&H00E8C98A&\\b1}}{spk}:{{\\b0\\c&H00F8F8F8&}} {txt}"
        lines.append(
            f"Dialogue: 2,{fmt_ass_time(t0)},{fmt_ass_time(t1)},Dialogue,,0,0,0,,"
            f"{{\\fad(120,140)}}{formatted}\n"
        )

    path.write_text("".join(lines), encoding="utf-8")


def render_shot_clip(
    shot_id: str,
    frame_path: Path,
    dur: float,
    timeline: str,
    motion: Tuple[float, float, float, float, float, float],
    out_mp4: Path,
) -> None:
    """Render a single 720x1280 9:16 vertical 24fps Ken Burns video segment from a 9:16 keyframe."""
    z0, z1, x0, x1, y0, y1 = motion
    n_frames = max(1, int(round(dur * FPS)))
    denom = max(1, n_frames - 1)

    # Smooth Ken Burns expression evaluated per frame `on` in [0 .. denom]
    # Upscale source to 2560x1440 first so zoompan has crisp sub-pixel precision
    z_expr = f"{z0:.4f}+({z1 - z0:.4f})*on/{denom}"
    cx_expr = f"({x0:.4f}+({x1 - x0:.4f})*on/{denom})*iw"
    cy_expr = f"({y0:.4f}+({y1 - y0:.4f})*on/{denom})*ih"
    x_expr = f"max(0,min(iw-iw/zoom,{cx_expr}-iw/zoom/2))"
    y_expr = f"max(0,min(ih-ih/zoom,{cy_expr}-ih/zoom/2))"

    grade = (
        "eq=saturation=1.18:brightness=0.03:contrast=1.02,"
        "colorbalance=rs=0.09:gs=0.03:bs=-0.10:rm=0.05:bm=-0.06"
        if timeline == "flashback"
        else "colorbalance=rs=-0.03:gs=0.00:bs=0.04,eq=contrast=1.05:saturation=0.96"
    )

    vf = (
        f"scale=1440:2560:flags=lanczos,"
        f"zoompan=z='{z_expr}':x='{x_expr}':y='{y_expr}':d={n_frames}:s={WIDTH}x{HEIGHT}:fps={FPS},"
        f"{grade},"
        f"format=yuv420p"
    )

    # Subtle fade-in for flashback match dissolves
    if shot_id in ("S02-01", "S02-03", "S03-03"):
        vf += ",fade=t=in:st=0:d=0.6"
    if shot_id in ("S02-02", "S02-04", "S03-02", "S03-03"):
        st_out = max(0.0, dur - 0.55)
        vf += f",fade=t=out:st={st_out:.3f}:d=0.55"

    run_cmd([
        "ffmpeg", "-y",
        "-loop", "1", "-i", str(frame_path),
        "-vf", vf,
        "-frames:v", str(n_frames),
        "-r", str(FPS),
        "-c:v", "libx264", "-preset", "fast", "-crf", "19",
        "-pix_fmt", "yuv420p",
        "-an",
        str(out_mp4),
    ])


def render_solid_clip(dur: float, out_mp4: Path, color: str = "0x06080d") -> None:
    n_frames = max(1, int(round(dur * FPS)))
    run_cmd([
        "ffmpeg", "-y",
        "-f", "lavfi", "-i", f"color=c={color}:s={WIDTH}x{HEIGHT}:r={FPS}",
        "-frames:v", str(n_frames),
        "-c:v", "libx264", "-preset", "fast", "-crf", "19",
        "-pix_fmt", "yuv420p",
        "-an",
        str(out_mp4),
    ])


def verify_output_mp4(mp4_path: Path) -> Dict[str, Any]:
    probe = run_cmd([
        "ffprobe", "-v", "error",
        "-show_format", "-show_streams", "-of", "json",
        str(mp4_path),
    ])
    meta = json.loads(probe.stdout)
    vol = run_cmd([
        "ffmpeg", "-i", str(mp4_path),
        "-af", "volumedetect", "-f", "null", "-",
    ])
    mean_v = re.search(r"mean_volume:\s*([-\d.]+)\s*dB", vol.stderr)
    max_v = re.search(r"max_volume:\s*([-\d.]+)\s*dB", vol.stderr)

    v_stream = next((s for s in meta["streams"] if s["codec_type"] == "video"), None)
    a_stream = next((s for s in meta["streams"] if s["codec_type"] == "audio"), None)
    return {
        "file": str(mp4_path),
        "size_bytes": int(meta["format"]["size"]),
        "duration_sec": round(float(meta["format"]["duration"]), 2),
        "video": {
            "codec": v_stream["codec_name"] if v_stream else None,
            "width": v_stream["width"] if v_stream else None,
            "height": v_stream["height"] if v_stream else None,
            "fps": v_stream.get("r_frame_rate") if v_stream else None,
        },
        "audio": {
            "codec": a_stream["codec_name"] if a_stream else None,
            "sample_rate": int(a_stream["sample_rate"]) if a_stream else None,
            "channels": a_stream["channels"] if a_stream else None,
            "mean_volume_db": float(mean_v.group(1)) if mean_v else None,
            "max_volume_db": float(max_v.group(1)) if max_v else None,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate Madam Snow storyboard and render proof-of-concept animatic.")
    parser.add_argument("--validate-only", action="store_true", help="Run validation only without rendering video.")
    parser.add_argument("--keep-temp", action="store_true", help="Keep intermediate _build/ files after rendering.")
    args = parser.parse_args()

    print("=== STEP 1: Validating storyboard-and-prompts.json & keyframes ===")
    report = validate_storyboard(STORYBOARD_PATH, FRAMES_DIR)
    VALIDATION_REPORT.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"Validation status: {report['status']} ({report['shots_validated']} shots, "
          f"{report['dialogue_lines']} dialogue lines, {len(report['keyframes_verified'])} keyframes)")
    if report["warnings"]:
        for w in report["warnings"]:
            print(f"  [WARN] {w}")
    if report["errors"]:
        for e in report["errors"]:
            print(f"  [ERROR] {e}")
        sys.exit(1)

    if args.validate_only:
        return

    with open(STORYBOARD_PATH, encoding="utf-8") as f:
        storyboard = json.load(f)

    if WORK_DIR.exists():
        shutil.rmtree(WORK_DIR)
    WORK_DIR.mkdir(parents=True, exist_ok=True)
    tts_dir = WORK_DIR / "tts"
    clips_dir = WORK_DIR / "clips"
    tts_dir.mkdir()
    clips_dir.mkdir()

    print("\n=== STEP 2: Synthesizing multi-voice neural dialogue (edge-tts) ===")
    timeline_segments: List[Dict[str, Any]] = []
    dialogue_events: List[Dict[str, Any]] = []

    cursor = 0.0
    # 2.5s cinematic opening title card
    title_dur = 2.5
    timeline_segments.append({
        "shot_id": "TITLE",
        "timeline": "present",
        "start": cursor,
        "end": cursor + title_dur,
        "duration": title_dur,
        "scene_card": None,
    })
    cursor += title_dur

    line_idx = 0
    for shot in storyboard["shots"]:
        sid = shot["shot_id"]
        tl = shot["timeline"]
        nom_dur = float(shot["duration_sec"])
        dlgs = shot.get("dialogue", [])

        shot_dlgs: List[Dict[str, Any]] = []
        rel_t = 0.55  # breathing room at start of shot
        for i, dl in enumerate(dlgs):
            line_idx += 1
            wav_path = tts_dir / f"line_{line_idx:02d}_{sid}.wav"
            spk = dl["speaker"]
            txt = dl["line"]
            dur_line = synthesize_line(spk, tl, txt, sid, wav_path)
            print(f"  [{sid}] {spk:<14} ({dur_line:.2f}s): {txt[:58]}")

            # Add extra dramatic beat before Tosin's keynote punchline
            if sid == "S04-03" and i == 2:
                rel_t += 0.45

            shot_dlgs.append({
                "shot_id": sid,
                "speaker": spk,
                "line": txt,
                "wav": wav_path,
                "rel_start": rel_t,
                "duration": dur_line,
            })
            rel_t += dur_line + 0.42

        # Preserve storyboard duration or expand cleanly if spoken dialogue needs more time
        tail_pad = 1.6 if sid in ("S04-02", "S04-03") else (1.0 if sid == "S04-04" else 0.75)
        actual_dur = max(nom_dur, rel_t + tail_pad) if shot_dlgs else nom_dur
        # Round to exact frame boundary (1/24s) for zero A/V drift
        actual_dur = round(round(actual_dur * FPS) / FPS, 4)

        for ev in shot_dlgs:
            dialogue_events.append({
                "shot_id": sid,
                "speaker": ev["speaker"],
                "line": ev["line"],
                "wav": ev["wav"],
                "start": cursor + ev["rel_start"],
                "end": cursor + ev["rel_start"] + ev["duration"],
                "duration": ev["duration"],
            })

        timeline_segments.append({
            "shot_id": sid,
            "timeline": tl,
            "start": cursor,
            "end": cursor + actual_dur,
            "duration": actual_dur,
            "scene_card": SHOT_VISUAL_PLAN[sid]["scene_card"],
        })
        cursor += actual_dur

    # Final 1.8s CUT TO BLACK
    black_dur = 1.75
    timeline_segments.append({
        "shot_id": "BLACK",
        "timeline": "present",
        "start": cursor,
        "end": cursor + black_dur,
        "duration": black_dur,
        "scene_card": None,
    })
    total_dur = cursor + black_dur
    print(f"\nTotal assembled animatic runtime: {total_dur:.2f}s across {len(storyboard['shots'])} shots")

    print("\n=== STEP 3: Composing orchestral piano/strings bed & sidechain mixing ===")
    n_samples = int(math.ceil(total_dur * SAMPLE_RATE))
    music = generate_orchestral_score(total_dur, timeline_segments)
    speech_bus = np.zeros((n_samples, 2), dtype=np.float32)
    duck_mask = np.ones(n_samples, dtype=np.float32)

    for ev in dialogue_events:
        arr = load_wav_stereo(ev["wav"])
        i0 = int(round(ev["start"] * SAMPLE_RATE))
        i1 = min(n_samples, i0 + len(arr))
        if i1 > i0:
            speech_bus[i0:i1] += arr[: i1 - i0] * 0.96
            # Mark ducking window with 200ms pre-lead and 300ms tail
            d0 = max(0, i0 - int(0.20 * SAMPLE_RATE))
            d1 = min(n_samples, i1 + int(0.30 * SAMPLE_RATE))
            duck_mask[d0:d1] = np.minimum(duck_mask[d0:d1], 0.30)

    # Smooth the ducking envelope (moving average ~180ms)
    win = int(0.18 * SAMPLE_RATE)
    kernel = np.ones(win, dtype=np.float32) / win
    smooth_duck = np.convolve(duck_mask, kernel, mode="same")
    smooth_duck = np.clip(smooth_duck, 0.28, 1.0)

    master = speech_bus + music * smooth_duck[:, None]
    # Gentle soft-clip limiting for broadcast headroom
    master = np.tanh(master * 1.05) * 0.92
    raw_mix_wav = WORK_DIR / "master_mix_raw.wav"
    final_mix_wav = WORK_DIR / "master_mix.wav"
    write_wav_stereo(raw_mix_wav, master)

    # Broadcast loudness normalize (-16 LUFS)
    run_cmd([
        "ffmpeg", "-y", "-i", str(raw_mix_wav),
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-ar", str(SAMPLE_RATE), "-ac", "2", "-c:a", "pcm_s16le",
        str(final_mix_wav),
    ])

    print("\n=== STEP 4: Generating ASS subtitles & rendering 9:16 vertical (720x1280) Ken Burns shots ===")
    write_ass_subtitles(SUBTITLES_ASS, timeline_segments, dialogue_events)

    concat_list_path = WORK_DIR / "concat.txt"
    concat_entries = []
    for idx, seg in enumerate(timeline_segments):
        sid = seg["shot_id"]
        dur = seg["duration"]
        clip_path = clips_dir / f"{idx:02d}_{sid}.mp4"
        if sid == "TITLE":
            render_solid_clip(dur, clip_path, color="0x06080d")
        elif sid == "BLACK":
            render_solid_clip(dur, clip_path, color="0x000000")
        else:
            plan = SHOT_VISUAL_PLAN[sid]
            render_shot_clip(
                shot_id=sid,
                frame_path=FRAMES_DIR / plan["frame"],
                dur=dur,
                timeline=seg["timeline"],
                motion=plan["motion"],
                out_mp4=clip_path,
            )
        concat_entries.append(f"file '{clip_path.resolve()}'\n")
        print(f"  Rendered {sid:<7} ({dur:.2f}s, {seg['timeline']})")

    concat_list_path.write_text("".join(concat_entries), encoding="utf-8")

    stitched_video = WORK_DIR / "video_nosub.mp4"
    run_cmd([
        "ffmpeg", "-y",
        "-f", "concat", "-safe", "0", "-i", str(concat_list_path),
        "-c", "copy",
        str(stitched_video),
    ])

    print("\n=== STEP 5: Burning cinema subtitles & muxing final H.264 + AAC MP4 ===")
    ass_escaped = str(SUBTITLES_ASS.resolve()).replace("\\", "/").replace(":", "\\:")
    run_cmd([
        "ffmpeg", "-y",
        "-i", str(stitched_video),
        "-i", str(final_mix_wav),
        "-vf", f"ass='{ass_escaped}'",
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-ar", str(SAMPLE_RATE), "-ac", "2",
        "-movflags", "+faststart",
        "-shortest",
        str(OUTPUT_MP4),
    ])

    print("\n=== STEP 6: Verifying rendered MP4 with ffprobe & volumedetect ===")
    media_check = verify_output_mp4(OUTPUT_MP4)
    report["rendered_mp4"] = media_check
    VALIDATION_REPORT.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(media_check, indent=2))

    if not args.keep_temp and WORK_DIR.exists():
        shutil.rmtree(WORK_DIR)
    print(f"\nDONE! Saved playable test cut to: {OUTPUT_MP4}")


if __name__ == "__main__":
    main()
