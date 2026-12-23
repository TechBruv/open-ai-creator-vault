# Model Recommendation & Test-Run Strategy — *Madam Snow* (Scenes 2–4)

> **Goal:** Replace expensive Google Flow credits and Higgsfield subscriptions with a **$0 open-weights pipeline** (runnable on free cloud GPUs like Google Colab T4 15 GB) plus a **low-cost direct API fallback** — tailored specifically to Scenes 2–4 (*"A Different World"*, *"The Woman They Call Madam Snow"*, *"The Price of a Name"*).

---

## 1. Screenplay Technical Requirements

Inspecting `test-run/script.txt` reveals four make-or-break requirements for any AI video model:

1. **Multi-speaker dialogue & lip-sync (7+ roles):** Kitchen banter (Tosin, 9yo Amii, Gorge), hallway exchange (12yo Amii, Housekeeper), dressing room & phone call (Tosin, Assistant, Voice on Phone), and the **Grand Event Hall keynote speech** (Presenter PA announcement, Tosin's 3-sentence stage address, Guests 1 & 2).
2. **Character continuity across a 3–4 year gap:** Tosin/Madam Snow (warm mother in flashbacks vs. composed luxury CEO in black gown), Amii (age 8 sofa, age 9 flour-cheeked kitchen, age 12 neat schoolboy), plus framed family photographs acting as visual match-cuts between timelines.
3. **High-contrast cinematography & text legibility:** Cool architectural evening/night luxury (Elara Heights modern Nigerian mansion aerial, marble chandelier hall, glass tower + readable `NEXUS GLOBAL HOLDINGS` folder/signage/emblem) contrasted against warm golden morning/afternoon handheld flashbacks.
4. **Orchestral soundscape:** Slow strings and deep piano notes + distant city ambience, softening during flashbacks and swelling into Scene 4 gala applause.

---

## 2. Primary Open-Weights Recommendation ($0 / Free Cloud GPU)

### Winner: **`deepbeepmeep/WanGP`** (Unified Low-VRAM Engine running **`Wan 2.2`** + **`LTX-2.5 Distilled`**)

Instead of wrestling with raw 60–80 GB BF16 repositories that crash free cloud GPUs, use **[`deepbeepmeep/WanGP`](https://github.com/deepbeepmeep/WanGP)** (13,511★) as the runtime. WanGP's **MMGP** block-by-block offloading and INT8/FP8/GGUF quantization run both **Wan 2.2** and **LTX-2.5** in **4–8 GB VRAM**, fitting comfortably inside **Google Colab Free T4 (15 GB VRAM / 12.7 GB RAM)** and **Kaggle Free T4×2 (16 GB VRAM / 30 GB RAM)**.

**Why this hybrid pairing inside WanGP fits *Madam Snow* best:**
- **Establishing, architectural & silent continuity shots** (Elara Heights aerial, marble chandelier hall, framed photos, Nexus glass tower night tilt) → **`Wan 2.2 TI2V-5B` / quantized `Wan 2.2 I2V-A14B`** (from `Wan-Video/Wan2.2`, 20,579★, Apache-2.0) seeded from our 16:9 keyframes. Delivers the cleanest lighting, marble/glass reflections, and camera stability on T4.
- **Spoken dialogue & native audio shots** (Kitchen flour scene, Sofa flashback, Dressing room, Gala speech) → **`LTX-2.5 Distilled` (8-step native audio+video)** & **`LTX-2.5 MSR` (1–4 character/scene reference images)** (from `Lightricks/LTX-2`, 10,780★), **or** **`Wan 2.2 S2V-14B` / `MultiTalk` / `Soulmancer Studio`** inside WanGP to lip-sync pre-generated neural voice tracks cleanly onto locked character keyframes.
- **Score & voice polish inside the same UI:** Built-in **ACE-Step 1.5 / MMAudio** (orchestral strings/piano & gala ambience) and **dots.tts** (voice cloning/emotion editing).

### Head-to-Head Open-Weights Comparison (Verified Against `data/catalog.json`)

| Candidate (Catalog Repo) | Stars / License | Native Audio & Lip-Sync | Character Consistency | Raw VRAM vs. Quantized | Free Colab T4 (15 GB) Verdict |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`deepbeepmeep/WanGP`** *(Recommended Runner)* | 13,511★ · Free local (custom/NOASSERTION) | **Yes** (hosts LTX-2.5, Wan 2.2 S2V/MultiTalk, Soulmancer, ACE-Step) | **Strong** (I2V keyframes, LTX-2.5 MSR, JoyAI-Echo, VACE/Lynx) | **4–8 GB VRAM** (MMGP INT8/FP8/GGUF) | **Best Choice** — runs smoothly with `--profile 5 --attention sdpa` on T4 |
| **`Wan-Video/Wan2.2`** *(Standalone)* | 20,579★ · Apache-2.0 | Partial (`Wan2.2-S2V-14B` audio-driven; T2V/I2V silent) | **Strong** via I2V keyframes & `Animate-14B` | 80 GB raw (`A14B`); ~24 GB (`TI2V-5B`) | **Run via WanGP** (standalone `generate.py` OOMs T4 without heavy offload) |
| **`Lightricks/LTX-2`** (`LTX-2.5` / `2.3`) *(Standalone)* | 10,780★ · Code Apache-2.0; weights LTX-2.x Community | **Best native AV** (joint speech, foley, ambience in 8 steps) | **Strong** via `LTX-2.5 MSR` (1–4 refs) & `JoyAI-Echo` | ~66 GiB BF16 download (22B DiT + Gemma4-12B) | **Run via WanGP or ComfyUI-LTXVideo** (standalone BF16 OOMs T4; needs FP8/GGUF + disk/CPU offload) |
| **`Lightricks/LTX-Video`** *(v0.9.x)* | 11,805★ · Apache-2.0 | **No** (video only) | Moderate (drifts on human faces) | 8–12 GB VRAM | Superseded by LTX-2 for dialogue drama |
| **`Tencent-Hunyuan/HunyuanVideo-1.5`** | 4,645★ · Custom (NOASSERTION) | **No** (T2V/I2V only; needs external TTS + lip-sync) | Good via 480p I2V step-distilled (8–12 steps) | 8.3B params; **6 GB VRAM** inside WanGP | Good silent B-roll alternative, weak for dialogue-heavy script |
| **`neuregex/freefield`** *(ComfyUI Higgsfield Clone)* | 2,376★ · MIT | Yes (via bundled ComfyUI audio/video workflows) | Strong (64 ComfyUI apps) | **≥24 GB VRAM + CUDA 13.0 + 60 GB disk** | **Not free-Colab compatible** — built for rented RunPod/Vast.ai (L40S/4090, ~$0.35–$0.70/hr) or local 24 GB GPU |

> **Local desktop bonus from catalog:** If the user later moves to an Apple Silicon Mac (32 GB+ unified memory), **`mrbizarro/Phosphene`** (757★, MIT) runs **LTX-2.5** with native sound, lip-sync, and character LoRAs completely offline. On a Windows NVIDIA PC, **`Blizaine/Maestro`** (1,153★) wraps WanGP with a short-film Director Mode.

---

## 3. Best Low-Cost Hosted / API Fallback (Zero Setup, No Higgsfield/Flow Markup)

### Winner: **Alibaba `HappyWan` (Wan 4.0) via Direct API** + Free Local Pre-Flight Tools

When the user wants zero GPU setup and wants to avoid Google Flow credit burn or Higgsfield subscription markups, **[`AlibabaCloud-Official/HappyWan`](https://github.com/AlibabaCloud-Official/HappyWan)** (Wan 4.0) is the strongest hosted match for this screenplay:

- **45 seconds in one continuous pass** — can render an entire scene beat (e.g., the full kitchen flashback or Madam Snow's gala speech) without cutting every 5 seconds.
- **Up to 70 omni-modal references** — lock Tosin (present & past), Amii (8/9/12), Gorge, Elara Heights mansion, and `NEXUS GLOBAL HOLDINGS` branding in one reference pack.
- **Native multilingual dialogue, background score, and crisp on-screen text** (`NEXUS GLOBAL HOLDINGS` folder & corporate tower signage).
- **Zero-cost companion tooling from our catalog:**
  - **`SuncNoob/happywan-auteur`** (Apache-2.0): Free offline director's sheet compiler & validator (`auteur plan`) that catches prompt errors, shot overruns, and unused references *before* spending a cent.
  - **`gnipbao/happywan-45s-prompt-skill`** (MIT): `1 + 3 + 1` three-beat 45s prompt framework with character-lock and lip-sync dialogue syntax.
  - **`slpstream/fluidflow`** (MIT) & **`aicreatoru/glide`** (MIT): Free local Python fixers for HappyWan's known 4-frame cadence stutter.
  - **`blackai-dev/motionlock`** (MIT): Free 3-click Google Colab T4 3D white-model generator for locking complex actor blocking/camera motion in HappyWan or Flow.

### Verified Hosted API Cost Comparison (Snapshot Dec 2026 via `watchingyourback1/ai-video-pricing-index`)

| Model | Cheapest Direct API (No Markup) | 480p Draft / 10s | 720p / 10s | 1080p / 10s | Est. Cost for 90s *Madam Snow* (2× retry factor) | Best Use Case |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Open-Weights (`WanGP` on Colab T4)** | Free Colab / Kaggle GPU | **$0.00** | **$0.00** | — (upscale free) | **$0.00** | Zero-budget full production & testing |
| **`HappyWan` (Wan 4.0)** *(Recommended API)* | Elyum AI / PoYo AI / fal.ai / QwenCloud | **$0.39** ($0.039/s; fal promo $0.25) | **$0.78–$1.00** (audio on) | **$0.97–$0.99** (audio on) | **~$7.00 (480p)** · **~$17.50 (1080p)** | 45s multi-ref drama, dialogue + on-screen text |
| **`LTX-2.5` API** *(Budget Short-Clip API)* | Kie.ai / fal.ai / Deep Infra | — | **$0.54–$0.90** (audio on) | **$0.78** (Kie.ai) | **~$9.70 (720p)** · **~$14.00 (1080p)** | Fast 5–10s native-audio dialogue shots |
| **`Wan 3.0`** | Pika API Club / Lovart / Elyum | **$0.30–$0.35** | — | **$1.18–$1.30** | **~$21–$23 (1080p)** | Older Wan tier; HappyWan beats it at 1080p |
| **Google `Veo 3.1 Fast`** *(Flow baseline)* | MuAPI / EvoLink / Pika API Club | — | **$0.75–$0.80** | — | **~$13.50–$14.40 (720p)** | Faster Veo tier, 5–8s clips only |
| **Google `Veo 3.1`** *(Full)* | fal.ai / Replicate / Krea | — | **$2.00+** (audio off) | **$2.00+** (audio off) | **$36.00+ (before audio)** | 2×–5× costlier than HappyWan/LTX-2.5 |
| **`Seedance 2.5`** | Elyum AI / Luma | **$0.72–$0.97** | — | **$4.00–$5.62** | **$72–$101 (1080p)** | 4×–5.6× pricier than HappyWan 1080p |

> **Cost-saving workflow:** Draft and iterate blocking at **480p ($0.039/s)** or **$0 on Colab WanGP**, then re-render only approved shots at **1080p** (or upscale free via WanGP's built-in **FlashVSR / SeedVR2 / LTX-2.5 Upscaler**).

---

## 4. Test-Run Strategy for This CPU-Only VM

### Why Full Video Diffusion Cannot Render Locally Here
This VM has **4 vCPUs, 15 GB RAM, 85 GB free disk, and NO NVIDIA/CUDA GPU**. Running 5B–22B parameter 3D spatio-temporal diffusion models (`Wan 2.2`, `LTX-2.5`) on CPU-only hardware fails for three reasons:
1. **No CUDA / FP8 / INT8 Tensor Cores:** Required inference backends (`natten`, `sageattention`, Triton/WGPKernels, CUDA FP8/BF16) require an NVIDIA GPU.
2. **Memory ceiling:** `LTX-2.5` BF16 weights alone are ~66 GiB (and even quantized FP8/INT8 checkpoints + text encoder + VAE decode peak past 15 GB system RAM without GPU VRAM offload).
3. **Runtime infeasibility:** Pure CPU diffusion takes several hours for a single 5-second 480p clip.

### Recommended 2-Part Test Run for `@producer`

#### Part A — Playable Proof-of-Concept Animatic MP4 (Executed Now on This VM)
Build a complete, watchable 16:9 test cut (`test-run/run-test/madam_snow_test_run.mp4`) directly on this CPU VM to validate pacing, framing, character visual identity, dialogue timing, and score before burning any GPU minutes:
1. **Generate 8 cinematic 16:9 keyframes** (`test-run/run-test/frames/`) matching `@director-scripter`'s character bible & timeline palettes:
   - Elara Heights luxury Nigerian mansion aerial (6:35 PM dusk)
   - Damilare residence marble chandelier hall + framed family outing photo
   - Warm golden morning kitchen flashback (9yo Amii with flour on cheek, Tosin laughing, Gorge entering)
   - 12yo Amii arriving in marble hall with schoolbag
   - Madam Snow in black gown at dressing mirror with `NEXUS GLOBAL HOLDINGS` folder
   - Warm afternoon living room sofa flashback (Tosin stroking 8yo Amii's curly hair)
   - Nexus Global Holdings glass corporate tower at night
   - Madam Tosin Damilare speaking at the Grand Event Hall stage microphone
2. **Synthesize multi-voice dialogue & orchestral bed:**
   - Distinct neural voices (`edge-tts` Nigerian/British English voices such as `en-NG-EzinneNeural` and `en-NG-AbeoNeural`, with offline fallback) for Tosin/Madam Snow, Amii, Gorge, Housekeeper, Assistant, Presenter, and Guests.
   - Procedural slow orchestral strings + deep piano chord bed (softening in flashbacks, swelling in Scene 4, ducked cleanly under speech).
3. **Assemble 720p H.264 + AAC MP4 via `ffmpeg`:** Smooth Ken Burns camera pans/zooms, cool present vs. warm golden flashback color grading, burnt-in subtitles, and cut-to-black ending — verified with `ffprobe` and `volumedetect`.
4. **Validate prompts offline:** Run a reproducible Python validator (`test-run/run-test/validate_and_render.py`) checking `storyboard-and-prompts.json` schema, shot timings, character tags, and prompt hygiene (inspired by `happywan-auteur` / `happywan-45s-prompt-skill`).

#### Part B — 1-Click Free Google Colab T4 GPU Notebook (`test-run/run-test/colab_free_gpu_video_render.ipynb`)
Deliver a clean, ready-to-run Colab notebook pre-loaded with:
- **Runtime setup:** T4 GPU check (`nvidia-smi`), shallow clone & install of **`deepbeepmeep/WanGP`** configured with `--profile 5 --attention sdpa --share` (safe for Colab's 15 GB VRAM / 12.7 GB RAM limits).
- **Pre-loaded Shot Table & Prompts:** Imports every shot, `wan22_prompt`, and `ltx2_prompt` from `storyboard-and-prompts.json`.
- **Two ready rendering tracks (zero code edits required):**
  1. **Track 1 (I2V Keyframe-to-Video via `Wan 2.2 TI2V-5B` / quantized `Wan 2.2 I2V`):** Animates the 8 generated 16:9 keyframes into full-motion cinematic clips (ideal for Elara Heights aerial, marble hall, Nexus tower, and framing transitions).
  2. **Track 2 (Native Audio+Video Dialogue via `LTX-2.5 Distilled` / `Wan 2.2 S2V` inside WanGP):** Renders the speaking beats (kitchen flashback, sofa flashback, dressing room, gala speech) with synchronized voices and ambience — all for **$0** on Google Colab's free T4 tier.
