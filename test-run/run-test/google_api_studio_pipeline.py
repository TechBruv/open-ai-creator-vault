#!/usr/bin/env python3
"""
Madam Snow (9:16 Vertical Director's Cut) — Google Gemini API Voice + Motion Pipeline
=====================================================================================
1. Connects to Google Gemini API (`GEMINI_API_KEY`) via official `google-genai` SDK (`v1beta`).
2. Locks 3 Google Studio Voices (`gemini-3.8-flash-tts`):
     - Voice 1: `Kore`   -> Tosin / Madam Snow (+ Housekeeper / Assistant with distinct styles)
     - Voice 2: `Puck`   -> Amii (ages 8–9 & 12)
     - Voice 3: `Charon` -> Gorge, Presenter, Voice on Phone, Gala Guests
3. Synthesizes every dialogue line with expressive acting `speech_metadata` annotations,
   exporting BOTH:
     - Individual per-line WAVs (`voice_stems/lines/`)
     - Per-shot / per-speaker synced WAV stems (`voice_stems/shots/`) for InfiniteTalk / MultiTalk / LatentSync lip-sync
4. Probes `gemini-omni-1.2-flash` (Paid Tier) for real full-motion 9:16 moving/gesturing/talking
   video generation from our 9:16 keyframes:
     - If available (or `--generate-video`): generates real moving 9:16 video clips (`S00-HOOK` + scenes)
     - If Free Tier only: cleanly falls back to dynamic motion + cold-open flash cut while exporting
       a complete `InfiniteTalk / Wan 2.2 MultiTalk` manifest pre-wired to your Google TTS stems.
5. Assembles `madam_snow_9x16_directors_cut.mp4` (720x1280 9:16, 24fps H.264 + 44.1kHz AAC stereo)
   with mobile-safe ASS subtitles, cold-open bass sting & flash-white transition, sidechain-ducked
   orchestral score, and ffprobe + volumedetect verification.
"""

import argparse
import base64
import json
import math
import os
import re
import shutil
import subprocess
import sys
import time
import wave
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
from google import genai

RUN_DIR = Path(__file__).resolve().parent
TEST_RUN_DIR = RUN_DIR.parent
STORYBOARD_PATH = TEST_RUN_DIR / "storyboard-and-prompts.json"
FRAMES_DIR = RUN_DIR / "frames"
STEMS_DIR = RUN_DIR / "voice_stems"
OMNI_CLIPS_DIR = RUN_DIR / "omni_clips"
WORK_DIR = RUN_DIR / "_build_v2"
OUTPUT_MP4 = RUN_DIR / "madam_snow_9x16_directors_cut.mp4"
SUBTITLES_ASS = RUN_DIR / "madam_snow_directors_cut.ass"
REPORT_PATH = RUN_DIR / "directors_cut_report.json"

SAMPLE_RATE = 44100
FPS = 24
WIDTH = 720
HEIGHT = 1280

# Map all 15 shots (including S00-HOOK) to our 8 9:16 vertical keyframes
SHOT_FRAME_MAP: Dict[str, Dict[str, Any]] = {
    "S00-HOOK": {"frame": "frame_03_kitchen_flashback.jpg", "motion": (1.06, 1.24, 0.50, 0.46, 0.48, 0.52), "badge": None},
    "S02-01":   {"frame": "frame_01_elara_heights.jpg",     "motion": (1.00, 1.16, 0.50, 0.48, 0.36, 0.56), "badge": "THREE YEARS LATER\nELARA HEIGHTS · 6:35 PM"},
    "S02-02":   {"frame": "frame_02_marble_hall.jpg",       "motion": (1.00, 1.22, 0.52, 0.38, 0.42, 0.72), "badge": None},
    "S02-03":   {"frame": "frame_03_kitchen_flashback.jpg", "motion": (1.04, 1.16, 0.48, 0.52, 0.52, 0.48), "badge": "FLASHBACK — 3 YEARS EARLIER\nOLD DAMILARE KITCHEN"},
    "S02-04":   {"frame": "frame_03_kitchen_flashback.jpg", "motion": (1.14, 1.02, 0.54, 0.52, 0.46, 0.44), "badge": None},
    "S02-05":   {"frame": "frame_04_amii_arrives.jpg",      "motion": (1.00, 1.12, 0.50, 0.48, 0.46, 0.50), "badge": "PRESENT — DAMILARE RESIDENCE"},
    "S02-06":   {"frame": "frame_04_amii_arrives.jpg",      "motion": (1.12, 1.26, 0.46, 0.28, 0.52, 0.70), "badge": None},
    "S03-01":   {"frame": "frame_05_madam_snow_mirror.jpg", "motion": (1.00, 1.10, 0.54, 0.56, 0.46, 0.44), "badge": "THE WOMAN THEY CALL\nMADAM SNOW"},
    "S03-02":   {"frame": "frame_05_madam_snow_mirror.jpg", "motion": (1.08, 1.24, 0.50, 0.42, 0.56, 0.76), "badge": None},
    "S03-03":   {"frame": "frame_06_sofa_flashback.jpg",    "motion": (1.02, 1.16, 0.50, 0.48, 0.48, 0.46), "badge": "FLASHBACK — 4 YEARS EARLIER\nOLD FAMILY LIVING ROOM"},
    "S03-04":   {"frame": "frame_05_madam_snow_mirror.jpg", "motion": (1.08, 1.20, 0.58, 0.60, 0.44, 0.38), "badge": "PRESENT — TOSIN'S DRESSING ROOM"},
    "S04-01":   {"frame": "frame_07_nexus_tower.jpg",       "motion": (1.14, 1.02, 0.50, 0.48, 0.64, 0.38), "badge": "THE PRICE OF A NAME\nNEXUS GLOBAL HOLDINGS"},
    "S04-02":   {"frame": "frame_08_grand_stage.jpg",       "motion": (1.00, 1.09, 0.52, 0.48, 0.48, 0.46), "badge": "GRAND EVENT HALL — NIGHT"},
    "S04-03":   {"frame": "frame_08_grand_stage.jpg",       "motion": (1.08, 1.24, 0.46, 0.40, 0.46, 0.42), "badge": None},
    "S04-04":   {"frame": "frame_08_grand_stage.jpg",       "motion": (1.18, 1.03, 0.42, 0.50, 0.46, 0.48), "badge": None},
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


def resolve_voice_and_style(storyboard: Dict[str, Any], speaker: str, style_key: str) -> Tuple[str, str]:
    """Resolve one of the 3 locked Google Studio voices + acting style annotation."""
    spk = speaker.upper()
    voices_cfg = storyboard["locked_google_voices"]["voices"]
    for slot_data in voices_cfg.values():
        if spk in slot_data["assigned_characters"]:
            voice_id = slot_data["voice_id"]
            style = slot_data["role_styles"].get(style_key) or slot_data["role_styles"].get(spk) or slot_data["tone"]
            return voice_id, style
    return "Kore", "natural cinematic drama performance"


def synth_gemini_tts_line(
    client: genai.Client,
    text: str,
    voice_id: str,
    style: str,
    speaker: str,
    shot_id: str,
    out_wav: Path,
    model: str = "gemini-3.8-flash-tts",
) -> Tuple[float, str]:
    """Synthesize a single line via Gemini 3.8 Flash TTS into a normalized 44.1kHz stereo WAV."""
    raw_wav = out_wav.with_suffix(".raw.wav")
    used_engine = model

    if not raw_wav.exists() or raw_wav.stat().st_size < 1000:
        last_err = None
        for attempt in range(3):
            try:
                interaction = client.interactions.create(
                    model=model,
                    input=[{
                        "type": "user_input",
                        "content": [{
                            "type": "text",
                            "text": text,
                            "annotations": [{
                                "type": "speech_metadata",
                                "style": style,
                            }],
                        }],
                    }],
                    response_format={"type": "audio"},
                    generation_config={
                        "speech_config": [{"voice": voice_id}],
                    },
                )
                if interaction.output_audio and interaction.output_audio.data:
                    raw_wav.write_bytes(base64.b64decode(interaction.output_audio.data))
                    break
                raise RuntimeError("No output_audio returned by Gemini TTS")
            except Exception as exc:
                last_err = exc
                wait_s = 3 * (attempt + 1)
                print(f"  [RETRY {attempt+1}/3] Gemini TTS ({voice_id}) error: {str(exc)[:100]} -> waiting {wait_s}s")
                time.sleep(wait_s)
        else:
            raise RuntimeError(f"Gemini TTS failed after 3 attempts for {shot_id} {speaker}: {last_err}")

    # Acoustic post-processing matching scene environment (clean, phone filter, hall PA)
    afilter = "highpass=f=75,acompressor=threshold=-18dB:ratio=2.5:attack=10:release=120"
    if speaker.upper() == "VOICE ON PHONE":
        afilter = "highpass=f=380,lowpass=f=3200,acompressor=threshold=-20dB:ratio=4,volume=0.92"
    elif speaker.upper() == "PRESENTER":
        afilter = "highpass=f=90,aecho=0.8:0.75:38|72:0.22|0.12,acompressor=threshold=-16dB:ratio=2.5"
    elif shot_id == "S04-03" and speaker.upper() == "TOSIN":
        afilter = "highpass=f=85,aecho=0.85:0.8:26:0.14,acompressor=threshold=-16dB:ratio=2.5"
    elif speaker.upper() in ("GUEST 1", "GUEST 2"):
        afilter = "highpass=f=120,lowpass=f=5800,volume=0.86"

    run_cmd([
        "ffmpeg", "-y", "-i", str(raw_wav),
        "-af", afilter,
        "-ar", str(SAMPLE_RATE), "-ac", "2", "-c:a", "pcm_s16le",
        str(out_wav),
    ])
    return ffprobe_duration(out_wav), used_engine


def try_generate_omni_clip(
    client: genai.Client,
    shot: Dict[str, Any],
    first_frame_path: Path,
    out_mp4: Path,
    resolution: str = "720p",
) -> Tuple[bool, str]:
    """Generate a real full-motion 9:16 video clip with gemini-omni-1.2-flash from a 9:16 keyframe."""
    if out_mp4.exists() and out_mp4.stat().st_size > 100_000:
        return True, "cached"

    dur = max(3, min(15, int(round(shot["duration_sec"]))))
    prompt = shot["omni_1_2_prompt"]

    # Append verbatim spoken dialogue cue so Omni animates authentic lip-sync & timing
    if shot.get("dialogue"):
        lines_txt = " ".join(f'{d["speaker"]} says: "{d["line"]}"' for d in shot["dialogue"])
        prompt = f"{prompt} Spoken lines in this shot: {lines_txt}"

    try:
        uploaded = client.files.upload(file=str(first_frame_path))
        while getattr(uploaded.state, "name", str(uploaded.state)) == "PROCESSING":
            time.sleep(2)
            uploaded = client.files.get(name=uploaded.name)

        interaction = client.interactions.create(
            model="gemini-omni-1.2-flash",
            input=[
                {"type": "image", "uri": uploaded.uri, "mime_type": uploaded.mime_type or "image/jpeg"},
                {"type": "text", "text": prompt},
            ],
            response_format={
                "type": "video",
                "delivery": "uri",
                "aspect_ratio": "9:16",
                "resolution": resolution,
                "duration": f"{dur}s",
            },
        )
        vid = getattr(interaction, "output_video", None)
        if vid and getattr(vid, "uri", None):
            video_bytes = client.files.download(file=vid.uri)
            out_mp4.write_bytes(video_bytes)
            return True, f"generated ({dur}s, {resolution})"
        if vid and getattr(vid, "data", None):
            out_mp4.write_bytes(base64.b64decode(vid.data))
            return True, f"generated ({dur}s, {resolution})"
        return False, "No video content returned by gemini-omni-1.2-flash"
    except Exception as exc:
        return False, str(exc)[:260]


def load_wav_stereo(path: Path) -> np.ndarray:
    with wave.open(str(path), "rb") as wf:
        frames = wf.readframes(wf.getnframes())
        arr = np.frombuffer(frames, dtype=np.int16).astype(np.float32) / 32768.0
        ch = wf.getnchannels()
        return arr.reshape(-1, ch) if ch == 2 else np.stack([arr, arr], axis=1)


def write_wav_stereo(path: Path, data: np.ndarray) -> None:
    clipped = np.clip(data, -0.99, 0.99)
    pcm = (clipped * 32767.0).astype(np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        wf.writeframes(pcm.tobytes())


def generate_orchestral_score(total_dur: float, segments: List[Dict[str, Any]]) -> np.ndarray:
    """Compose dynamic cinematic score: kinetic hook + bass sting + D-minor luxury + F-major flashbacks + gala swell."""
    n_samples = int(math.ceil(total_dur * SAMPLE_RATE))
    left = np.zeros(n_samples, dtype=np.float32)
    right = np.zeros(n_samples, dtype=np.float32)
    rng = np.random.default_rng(42)

    N = {
        "D2": 73.42, "F2": 87.31, "G2": 98.00, "A2": 110.00, "Bb2": 116.54, "C3": 130.81,
        "D3": 146.83, "E3": 164.81, "F3": 174.61, "G3": 196.00, "A3": 220.00, "Bb3": 233.08,
        "C4": 261.63, "D4": 293.66, "E4": 329.63, "F4": 349.23, "A4": 440.00,
    }
    PRESENT_CHORDS = [
        [N["D2"], N["A2"], N["D3"], N["F3"], N["A3"]],
        [N["Bb2"], N["F2"], N["Bb3"], N["D4"], N["F4"]],
        [N["G2"], N["D3"], N["G3"], N["Bb3"], N["D4"]],
        [N["A2"], N["E3"], N["A3"], N["C4"], N["E4"]],
    ]
    FLASH_CHORDS = [
        [N["F2"], N["C3"], N["F3"], N["A3"], N["C4"]],
        [N["C3"], N["G3"], N["C4"], N["E4"]],
        [N["Bb2"], N["F3"], N["Bb3"], N["D4"]],
        [N["D3"], N["A3"], N["D4"], N["F4"]],
    ]

    def add_pad(t0: float, t1: float, freqs: List[float], amp: float):
        i0 = max(0, int(t0 * SAMPLE_RATE))
        i1 = min(n_samples, int(t1 * SAMPLE_RATE))
        if i1 <= i0:
            return
        t = np.arange(i1 - i0, dtype=np.float32) / SAMPLE_RATE
        dur = t[-1] + 1.0 / SAMPLE_RATE
        env = np.minimum(1.0, t / min(1.0, dur * 0.35)) * np.minimum(1.0, (dur - t) / min(1.0, dur * 0.35))
        sig_l = np.zeros_like(t)
        sig_r = np.zeros_like(t)
        for idx, f in enumerate(freqs):
            w = 1.0 / (1.0 + 0.16 * idx)
            sig_l += w * (0.72 * np.sin(2 * np.pi * f * t) + 0.22 * np.sin(2 * np.pi * f * 2.001 * t))
            sig_r += w * (0.72 * np.sin(2 * np.pi * f * 1.0015 * t) + 0.22 * np.sin(2 * np.pi * f * 1.999 * t))
        norm = amp / max(1.0, len(freqs) * 0.55)
        left[i0:i1] += sig_l * env * norm
        right[i0:i1] += sig_r * env * norm

    def add_piano(t0: float, freq: float, amp: float = 0.16, decay: float = 2.6, pan: float = 0.5):
        i0 = max(0, int(t0 * SAMPLE_RATE))
        i1 = min(n_samples, i0 + int(decay * SAMPLE_RATE))
        if i1 <= i0:
            return
        t = np.arange(i1 - i0, dtype=np.float32) / SAMPLE_RATE
        env = np.minimum(1.0, t / 0.012) * np.exp(-t * (3.2 / decay))
        sig = (0.75 * np.sin(2 * np.pi * freq * t) + 0.20 * np.sin(2 * np.pi * freq * 2 * t) * np.exp(-t * 2.5)) * env * amp
        left[i0:i1] += sig * (1.0 - pan * 0.45)
        right[i0:i1] += sig * (0.55 + pan * 0.45)

    def add_bass_sting(t0: float, dur: float = 0.9, amp: float = 0.38):
        i0 = max(0, int(t0 * SAMPLE_RATE))
        i1 = min(n_samples, i0 + int(dur * SAMPLE_RATE))
        if i1 <= i0:
            return
        t = np.arange(i1 - i0, dtype=np.float32) / SAMPLE_RATE
        freq_sweep = 115.0 * np.exp(-t * 2.4) + 38.0
        phase = 2 * np.pi * np.cumsum(freq_sweep) / SAMPLE_RATE
        env = np.minimum(1.0, t / 0.015) * np.exp(-t * 3.1)
        boom = np.sin(phase) * env * amp
        left[i0:i1] += boom
        right[i0:i1] += boom

    def add_applause(t0: float, t1: float, amp: float = 0.075):
        i0 = max(0, int(t0 * SAMPLE_RATE))
        i1 = min(n_samples, int(t1 * SAMPLE_RATE))
        if i1 <= i0:
            return
        ln = i1 - i0
        t = np.arange(ln, dtype=np.float32) / SAMPLE_RATE
        dur = max(0.1, t[-1])
        env = np.minimum(1.0, t / 0.6) * np.minimum(1.0, (dur - t) / 0.8)
        n_l = rng.standard_normal(ln).astype(np.float32)
        n_r = rng.standard_normal(ln).astype(np.float32)
        k = np.ones(11, dtype=np.float32) / 11.0
        n_l = np.convolve(n_l, k, mode="same")
        n_r = np.convolve(n_r, k, mode="same")
        left[i0:i1] += n_l * env * amp
        right[i0:i1] += n_r * env * amp

    chord_idx = 0
    for seg in segments:
        sid = seg["shot_id"]
        t0, t1, dur = seg["start"], seg["end"], seg["duration"]
        if sid == "BLACK":
            continue
        if sid == "S00-HOOK":
            add_pad(t0, t1 - 0.3, FLASH_CHORDS[0], amp=0.14)
            add_piano(t0 + 0.15, N["F4"], amp=0.14, decay=1.4)
            add_piano(t0 + 0.75, N["A4"], amp=0.14, decay=1.4)
            # Dramatic bass sting right before flash-cut to present mansion!
            add_bass_sting(max(t0, t1 - 0.45), dur=1.1, amp=0.36)
        elif seg["timeline"] == "flashback":
            ch = FLASH_CHORDS[chord_idx % len(FLASH_CHORDS)]
            add_pad(t0, t1 + 0.4, ch, amp=0.12)
            add_piano(t0 + 0.25, ch[-1], amp=0.12, decay=2.4, pan=0.45)
            add_piano(t0 + dur * 0.5, ch[-2], amp=0.11, decay=2.4, pan=0.55)
            chord_idx += 1
        elif sid.startswith("S04"):
            ch_a = PRESENT_CHORDS[chord_idx % len(PRESENT_CHORDS)]
            ch_b = PRESENT_CHORDS[(chord_idx + 1) % len(PRESENT_CHORDS)]
            mid = t0 + dur * 0.5
            add_pad(t0, mid + 0.4, ch_a, amp=0.17)
            add_pad(mid, t1 + 0.3, ch_b, amp=0.18)
            add_piano(t0 + 0.2, ch_a[0], amp=0.18, decay=2.8)
            if sid in ("S04-02", "S04-03"):
                add_applause(t1 - 2.6, t1 + 0.4, amp=0.08)
            elif sid == "S04-04":
                add_applause(t0, t0 + 2.2, amp=0.05)
            chord_idx += 2
        else:
            ch = PRESENT_CHORDS[chord_idx % len(PRESENT_CHORDS)]
            add_pad(t0, t1 + 0.4, ch, amp=0.14)
            add_piano(t0 + 0.3, N["D2"], amp=0.15, decay=3.0)
            chord_idx += 1

    # Hard silence on CUT TO BLACK
    for seg in segments:
        if seg["shot_id"] == "BLACK":
            i0 = max(0, int(seg["start"] * SAMPLE_RATE))
            fade = min(int(0.05 * SAMPLE_RATE), i0)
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


def esc_ass(s: str) -> str:
    return s.replace("\\", "\\\\").replace("{", "\\{").replace("}", "\\}").replace("\n", "\\N")


def write_ass_subtitles(path: Path, segments: List[Dict[str, Any]], dialogue_events: List[Dict[str, Any]]) -> None:
    header = """[Script Info]
Title: Madam Snow — 9:16 Director's Cut
ScriptType: v4.00+
PlayResX: 720
PlayResY: 1280
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Dialogue,DejaVu Sans,33,&H00F8F8F8,&H000000FF,&H00121216,&H88080A10,0,0,0,0,100,100,0.3,0,1,2.6,1.2,2,46,46,175,1
Style: SceneBadge,DejaVu Sans,21,&H00E8D5A8,&H000000FF,&H000A0C12,&H90080A10,1,0,0,0,100,100,1.4,0,3,6.5,0,8,32,32,92,1
Style: HookTitle,DejaVu Serif,48,&H00F4E6C8,&H000000FF,&H00080A10,&H00000000,1,0,0,0,100,100,4.0,0,1,2.0,2.0,5,40,40,30,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    lines = [header]
    for seg in segments:
        if seg["shot_id"] == "HOOK_FLASH":
            t0, t1 = seg["start"], seg["end"]
            lines.append(
                f"Dialogue: 2,{fmt_ass_time(t0 + 0.15)},{fmt_ass_time(t1 - 0.1)},HookTitle,,0,0,0,,"
                f"{{\\fad(180,220)\\pos(360,610)}}MADAM SNOW\n"
            )
        elif seg.get("badge"):
            t0 = seg["start"] + 0.2
            t1 = min(seg["end"] - 0.2, seg["start"] + 3.8)
            if t1 > t0 + 0.5:
                lines.append(
                    f"Dialogue: 1,{fmt_ass_time(t0)},{fmt_ass_time(t1)},SceneBadge,,0,0,0,,"
                    f"{{\\fad(300,400)}}{esc_ass(seg['badge'])}\n"
                )
    for ev in dialogue_events:
        spk = esc_ass(ev["speaker"])
        txt = esc_ass(ev["line"])
        lines.append(
            f"Dialogue: 2,{fmt_ass_time(ev['start'])},{fmt_ass_time(ev['end'] + 0.15)},Dialogue,,0,0,0,,"
            f"{{\\fad(100,120)}}{{\\c&H00E8C98A&\\b1}}{spk}:{{\\b0\\c&H00F8F8F8&}} {txt}\n"
        )
    path.write_text("".join(lines), encoding="utf-8")


def render_motion_segment(
    shot_id: str,
    frame_path: Path,
    omni_clip_path: Optional[Path],
    dur: float,
    timeline: str,
    motion: Tuple[float, float, float, float, float, float],
    out_mp4: Path,
) -> None:
    """Normalize a real Omni 1.2 Flash video clip OR render kinetic 9:16 Ken Burns fallback."""
    grade = (
        "eq=saturation=1.18:brightness=0.03:contrast=1.02,"
        "colorbalance=rs=0.09:gs=0.03:bs=-0.10:rm=0.05:bm=-0.06"
        if timeline == "flashback"
        else "colorbalance=rs=-0.03:gs=0.00:bs=0.04,eq=contrast=1.05:saturation=0.96"
    )
    n_frames = max(1, int(round(dur * FPS)))

    if omni_clip_path and omni_clip_path.exists() and omni_clip_path.stat().st_size > 100_000:
        src_dur = ffprobe_duration(omni_clip_path)
        vf = (
            f"scale={WIDTH}:{HEIGHT}:force_original_aspect_ratio=increase,"
            f"crop={WIDTH}:{HEIGHT},fps={FPS},{grade},format=yuv420p"
        )
        # If clip is slightly shorter than dialogue-adjusted duration, gently slow/pad last frames
        if src_dur < dur - 0.15:
            pad_s = dur - src_dur + 0.2
            vf += f",tpad=stop_mode=clone:stop_duration={pad_s:.3f}"
        run_cmd([
            "ffmpeg", "-y", "-i", str(omni_clip_path),
            "-vf", vf,
            "-frames:v", str(n_frames), "-r", str(FPS),
            "-c:v", "libx264", "-preset", "fast", "-crf", "19",
            "-pix_fmt", "yuv420p", "-an",
            str(out_mp4),
        ])
        return

    # Fallback: dynamic Ken Burns (with kinetic handheld micro-shake on S00-HOOK)
    z0, z1, x0, x1, y0, y1 = motion
    denom = max(1, n_frames - 1)
    z_expr = f"{z0:.4f}+({z1 - z0:.4f})*on/{denom}"
    if shot_id == "S00-HOOK":
        cx_expr = f"({x0:.4f}+({x1 - x0:.4f})*on/{denom}+0.014*sin(on*0.55))*iw"
        cy_expr = f"({y0:.4f}+({y1 - y0:.4f})*on/{denom}+0.012*cos(on*0.70))*ih"
    else:
        cx_expr = f"({x0:.4f}+({x1 - x0:.4f})*on/{denom})*iw"
        cy_expr = f"({y0:.4f}+({y1 - y0:.4f})*on/{denom})*ih"
    x_expr = f"max(0,min(iw-iw/zoom,{cx_expr}-iw/zoom/2))"
    y_expr = f"max(0,min(ih-ih/zoom,{cy_expr}-ih/zoom/2))"

    vf = (
        f"scale=1440:2560:flags=lanczos,"
        f"zoompan=z='{z_expr}':x='{x_expr}':y='{y_expr}':d={n_frames}:s={WIDTH}x{HEIGHT}:fps={FPS},"
        f"{grade},format=yuv420p"
    )
    if shot_id == "S00-HOOK":
        vf += f",fade=t=out:st={max(0.0, dur - 0.25):.3f}:d=0.25:color=white"
    elif shot_id in ("S02-01", "S02-03", "S03-03"):
        vf += ",fade=t=in:st=0:d=0.5"

    run_cmd([
        "ffmpeg", "-y", "-loop", "1", "-i", str(frame_path),
        "-vf", vf,
        "-frames:v", str(n_frames), "-r", str(FPS),
        "-c:v", "libx264", "-preset", "fast", "-crf", "19",
        "-pix_fmt", "yuv420p", "-an",
        str(out_mp4),
    ])


def render_solid_clip(dur: float, out_mp4: Path, color: str = "0x06080d") -> None:
    n_frames = max(1, int(round(dur * FPS)))
    run_cmd([
        "ffmpeg", "-y", "-f", "lavfi", "-i", f"color=c={color}:s={WIDTH}x{HEIGHT}:r={FPS}",
        "-frames:v", str(n_frames),
        "-c:v", "libx264", "-preset", "fast", "-crf", "19",
        "-pix_fmt", "yuv420p", "-an",
        str(out_mp4),
    ])


def main() -> None:
    parser = argparse.ArgumentParser(description="Render 9:16 Director's Cut using Google Gemini 3.8 TTS + Omni 1.2 Flash.")
    parser.add_argument("--skip-omni", action="store_true", help="Skip gemini-omni-1.2-flash video generation (TTS + animatic only).")
    parser.add_argument("--omni-res", default="720p", choices=["360p", "720p", "1080p"], help="Resolution for gemini-omni-1.2-flash.")
    parser.add_argument("--omni-shots", default="ALL", help="Comma-separated shot IDs to generate via Omni, or ALL.")
    args = parser.parse_args()

    if not os.environ.get("GEMINI_API_KEY"):
        print("ERROR: GEMINI_API_KEY is not set in environment.", file=sys.stderr)
        sys.exit(1)

    storyboard = json.loads(STORYBOARD_PATH.read_text(encoding="utf-8"))
    client_v1beta = genai.Client(http_options={"api_version": "v1beta", "timeout": 300_000})
    client_v1 = genai.Client(http_options={"timeout": 600_000})

    lines_dir = STEMS_DIR / "lines"
    shots_stems_dir = STEMS_DIR / "shots"
    lines_dir.mkdir(parents=True, exist_ok=True)
    shots_stems_dir.mkdir(parents=True, exist_ok=True)
    OMNI_CLIPS_DIR.mkdir(parents=True, exist_ok=True)

    if WORK_DIR.exists():
        shutil.rmtree(WORK_DIR)
    clips_dir = WORK_DIR / "clips"
    clips_dir.mkdir(parents=True)

    print("=== STEP 1: Recording Locked 3-Voice Google Cast (gemini-3.8-flash-tts) ===")
    segments: List[Dict[str, Any]] = []
    dialogue_events: List[Dict[str, Any]] = []
    stem_manifest: List[Dict[str, Any]] = []
    cursor = 0.0
    line_num = 0

    for shot in storyboard["shots"]:
        sid = shot["shot_id"]
        tl = shot["timeline"]
        nom_dur = float(shot["duration_sec"])
        dlgs = shot.get("dialogue", [])

        shot_dlgs = []
        rel_t = 0.45 if sid != "S00-HOOK" else 0.30
        for i, dl in enumerate(dlgs):
            line_num += 1
            spk = dl["speaker"]
            txt = dl["line"]
            skey = dl.get("style_key", spk)
            voice_id, style = resolve_voice_and_style(storyboard, spk, skey)
            wav_path = lines_dir / f"{line_num:02d}_{sid}_{re.sub(r'[^A-Za-z0-9]+', '_', spk)}.wav"
            dur_line, eng = synth_gemini_tts_line(client_v1beta, txt, voice_id, style, spk, sid, wav_path)
            print(f"  [{sid}] {spk:<14} ({voice_id:<6}, {dur_line:.2f}s): {txt[:54]}")
            if sid == "S04-03" and i == 2:
                rel_t += 0.45
            shot_dlgs.append({
                "speaker": spk, "voice_id": voice_id, "line": txt,
                "wav": wav_path, "rel_start": rel_t, "duration": dur_line,
            })
            rel_t += dur_line + (0.35 if sid != "S00-HOOK" else 0.15)

        tail_pad = 1.4 if sid in ("S04-02", "S04-03") else (0.7 if sid != "S00-HOOK" else 0.45)
        actual_dur = max(nom_dur, rel_t + tail_pad) if shot_dlgs else nom_dur
        actual_dur = round(round(actual_dur * FPS) / FPS, 4)

        # Build isolated per-speaker shot-length WAV stems for InfiniteTalk / MultiTalk / LatentSync!
        if shot_dlgs:
            n_shot_samples = int(math.ceil(actual_dur * SAMPLE_RATE))
            speakers_in_shot = sorted({d["speaker"] for d in shot_dlgs})
            shot_stem_files = {}
            for spk in speakers_in_shot:
                bus = np.zeros((n_shot_samples, 2), dtype=np.float32)
                for d in shot_dlgs:
                    if d["speaker"] != spk:
                        continue
                    arr = load_wav_stereo(d["wav"])
                    i0 = int(round(d["rel_start"] * SAMPLE_RATE))
                    i1 = min(n_shot_samples, i0 + len(arr))
                    if i1 > i0:
                        bus[i0:i1] += arr[: i1 - i0]
                stem_out = shots_stems_dir / f"{sid}_{re.sub(r'[^A-Za-z0-9]+', '_', spk)}.wav"
                write_wav_stereo(stem_out, bus)
                shot_stem_files[spk] = str(stem_out.relative_to(RUN_DIR))
            stem_manifest.append({
                "shot_id": sid,
                "duration_sec": actual_dur,
                "infinitetalk_mode": shot.get("infinitetalk_mode", "infinitetalk_single"),
                "keyframe": f"frames/{SHOT_FRAME_MAP[sid]['frame']}",
                "speaker_stems": shot_stem_files,
                "action_and_gestures": shot.get("action_and_gestures", ""),
            })

        for d in shot_dlgs:
            dialogue_events.append({
                "shot_id": sid, "speaker": d["speaker"], "voice_id": d["voice_id"],
                "line": d["line"], "wav": d["wav"],
                "start": cursor + d["rel_start"], "end": cursor + d["rel_start"] + d["duration"],
            })

        segments.append({
            "shot_id": sid, "timeline": tl, "start": cursor, "end": cursor + actual_dur,
            "duration": actual_dur, "badge": SHOT_FRAME_MAP[sid]["badge"], "shot": shot,
        })
        cursor += actual_dur

        # Insert a punchy 1.6s title flash sting right after the 4s Cold Open Hook!
        if sid == "S00-HOOK":
            flash_dur = 1.625
            segments.append({
                "shot_id": "HOOK_FLASH", "timeline": "present",
                "start": cursor, "end": cursor + flash_dur,
                "duration": flash_dur, "badge": None, "shot": None,
            })
            cursor += flash_dur

    black_dur = 1.75
    segments.append({
        "shot_id": "BLACK", "timeline": "present",
        "start": cursor, "end": cursor + black_dur,
        "duration": black_dur, "badge": None, "shot": None,
    })
    total_dur = cursor + black_dur
    (STEMS_DIR / "lipsync_stems_manifest.json").write_text(json.dumps(stem_manifest, indent=2), encoding="utf-8")
    print(f"\nExported {len(stem_manifest)} talking-shot lip-sync WAV stem groups -> {STEMS_DIR}")

    print("\n=== STEP 2: Checking gemini-omni-1.2-flash for Real Moving/Talking 9:16 Video ===")
    omni_results: Dict[str, str] = {}
    omni_available = not args.skip_omni
    wanted = None if args.omni_shots == "ALL" else {x.strip() for x in args.omni_shots.split(",")}

    for seg in segments:
        sid = seg["shot_id"]
        if sid in ("HOOK_FLASH", "BLACK") or not omni_available:
            continue
        if wanted and sid not in wanted:
            continue
        frame_path = FRAMES_DIR / SHOT_FRAME_MAP[sid]["frame"]
        omni_out = OMNI_CLIPS_DIR / f"{sid}_omni.mp4"
        print(f"  Generating moving 9:16 clip for {sid} ({seg['shot']['duration_sec']}s, {args.omni_res})...")
        ok, msg = try_generate_omni_clip(client_v1, seg["shot"], frame_path, omni_out, resolution=args.omni_res)
        omni_results[sid] = ("OK: " if ok else "UNAVAILABLE: ") + msg
        print(f"    -> {omni_results[sid]}")
        if not ok and any(k in msg.lower() for k in ("paid", "quota", "billing", "permission", "not available", "403", "429", "404")):
            print("  [INFO] Stopping Omni video loop (free-tier or quota limit). Falling back cleanly to InfiniteTalk/MultiTalk Colab pipeline + Director's Cut render.")
            omni_available = False

    print("\n=== STEP 3: Mixing Locked Google Voices + Orchestral Score ===")
    n_samples = int(math.ceil(total_dur * SAMPLE_RATE))
    music = generate_orchestral_score(total_dur, segments)
    speech_bus = np.zeros((n_samples, 2), dtype=np.float32)
    duck_mask = np.ones(n_samples, dtype=np.float32)

    for ev in dialogue_events:
        arr = load_wav_stereo(ev["wav"])
        i0 = int(round(ev["start"] * SAMPLE_RATE))
        i1 = min(n_samples, i0 + len(arr))
        if i1 > i0:
            speech_bus[i0:i1] += arr[: i1 - i0] * 0.98
            d0 = max(0, i0 - int(0.18 * SAMPLE_RATE))
            d1 = min(n_samples, i1 + int(0.28 * SAMPLE_RATE))
            duck_mask[d0:d1] = np.minimum(duck_mask[d0:d1], 0.28)

    win = int(0.16 * SAMPLE_RATE)
    smooth_duck = np.clip(np.convolve(duck_mask, np.ones(win, dtype=np.float32) / win, mode="same"), 0.26, 1.0)
    master = np.tanh((speech_bus + music * smooth_duck[:, None]) * 1.05) * 0.92
    raw_mix = WORK_DIR / "master_raw.wav"
    final_mix = WORK_DIR / "master_mix.wav"
    write_wav_stereo(raw_mix, master)
    run_cmd([
        "ffmpeg", "-y", "-i", str(raw_mix),
        "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-ar", str(SAMPLE_RATE), "-ac", "2", "-c:a", "pcm_s16le",
        str(final_mix),
    ])

    print("\n=== STEP 4: Rendering 9:16 Vertical Director's Cut & Burning Mobile-Safe Subtitles ===")
    write_ass_subtitles(SUBTITLES_ASS, segments, dialogue_events)
    concat_lines = []
    for idx, seg in enumerate(segments):
        sid = seg["shot_id"]
        dur = seg["duration"]
        clip_out = clips_dir / f"{idx:02d}_{sid}.mp4"
        if sid == "HOOK_FLASH":
            render_solid_clip(dur, clip_out, color="0x05070c")
        elif sid == "BLACK":
            render_solid_clip(dur, clip_out, color="0x000000")
        else:
            omni_clip = OMNI_CLIPS_DIR / f"{sid}_omni.mp4"
            render_motion_segment(
                shot_id=sid,
                frame_path=FRAMES_DIR / SHOT_FRAME_MAP[sid]["frame"],
                omni_clip_path=omni_clip if omni_clip.exists() else None,
                dur=dur,
                timeline=seg["timeline"],
                motion=SHOT_FRAME_MAP[sid]["motion"],
                out_mp4=clip_out,
            )
        concat_lines.append(f"file '{clip_out.resolve()}'\n")
        mode_tag = "OMNI-MOTION" if (OMNI_CLIPS_DIR / f"{sid}_omni.mp4").exists() else "FALLBACK-MOTION"
        print(f"  Rendered {sid:<10} ({dur:.2f}s, {mode_tag})")

    concat_txt = WORK_DIR / "concat.txt"
    concat_txt.write_text("".join(concat_lines), encoding="utf-8")
    nosub = WORK_DIR / "video_nosub.mp4"
    run_cmd(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(concat_txt), "-c", "copy", str(nosub)])

    ass_esc = str(SUBTITLES_ASS.resolve()).replace("\\", "/").replace(":", "\\:")
    run_cmd([
        "ffmpeg", "-y", "-i", str(nosub), "-i", str(final_mix),
        "-vf", f"ass='{ass_esc}'",
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-ar", str(SAMPLE_RATE), "-ac", "2",
        "-movflags", "+faststart", "-shortest",
        str(OUTPUT_MP4),
    ])

    probe = json.loads(run_cmd(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(OUTPUT_MP4)]).stdout)
    vol = run_cmd(["ffmpeg", "-i", str(OUTPUT_MP4), "-af", "volumedetect", "-f", "null", "-"]).stderr
    mean_v = re.search(r"mean_volume:\s*([-\d.]+)\s*dB", vol)
    max_v = re.search(r"max_volume:\s*([-\d.]+)\s*dB", vol)
    vs = next(s for s in probe["streams"] if s["codec_type"] == "video")
    as_ = next(s for s in probe["streams"] if s["codec_type"] == "audio")

    report = {
        "status": "PASS",
        "output_mp4": str(OUTPUT_MP4),
        "size_mb": round(int(probe["format"]["size"]) / (1024 * 1024), 2),
        "duration_sec": round(float(probe["format"]["duration"]), 2),
        "resolution": f"{vs['width']}x{vs['height']}",
        "tts_model": "gemini-3.8-flash-tts",
        "locked_voices": ["Kore", "Puck", "Charon"],
        "dialogue_lines_recorded": len(dialogue_events),
        "talking_shot_stem_groups": len(stem_manifest),
        "omni_clips_generated": sum(1 for v in omni_results.values() if v.startswith("OK:")),
        "omni_results": omni_results,
        "audio_mean_db": float(mean_v.group(1)) if mean_v else None,
        "audio_max_db": float(max_v.group(1)) if max_v else None,
    }
    REPORT_PATH.write_text(json.dumps(report, indent=2), encoding="utf-8")
    shutil.rmtree(WORK_DIR, ignore_errors=True)
    print("\n=== DIRECTOR'S CUT REPORT ===")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
