# Open AI Creator Vault

> **Zero-Subscription Cloud Hub for AI Video & YouTube Creators** — 88 verified, spam-filtered GitHub repositories covering **HappyWan & Wan 2.2**, **open-source vidIQ alternatives**, **Higgsfield & Google Flow alternatives**, **open-weights video models**, and **free creator resource directories**.

![Verified Repos](https://img.shields.io/badge/Verified_Repos-88-10b981?style=for-the-badge) ![Pinned Submodules](https://img.shields.io/badge/Pinned_Submodules-20-6366f1?style=for-the-badge) ![Last Scraped](https://img.shields.io/badge/Scraped-2026--12--23-0ea5e9?style=for-the-badge)

## Why This Vault Exists

Paid AI video credits (Google Flow, Higgsfield) and YouTube SaaS subscriptions (vidIQ, TubeBuddy, OpusClip) burn through budgets fast. This cloud repository indexes, categorizes, and pins the best legitimate open-source alternatives on GitHub so you can:

1. **Browse anytime from the cloud** via Markdown tables, `data/catalog.csv`, or the interactive web dashboard (`docs/index.html` — GitHub Pages ready).
2. **Jump directly to pinned repos** inside [`pinned/`](pinned/) (20 top repos linked as lightweight Git submodules).
3. **Download any tool on demand** (locally or inside a cloud workspace) with a single command using [`scripts/download.py`](scripts/download.py).
4. **Auto-refresh weekly** via GitHub Actions ([`.github/workflows/refresh-catalog.yml`](.github/workflows/refresh-catalog.yml)) or manually with [`scripts/scrape_github.py`](scripts/scrape_github.py).

---

## 🎬 Featured 9:16 Vertical Director's Cut — *Madam Snow (Scenes 2–4)*

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/TechBruv/open-ai-creator-vault/blob/main/test-run/run-test/colab_free_gpu_video_render.ipynb)

Complete vertical **9:16 (`720×1280`)** retention-edited production pack with a **4-second Cold Open Action Hook**, **3 locked Google Studio Voices (`Kore`, `Puck`, `Charon` via `gemini-3.8-flash-tts`)**, isolated **lip-sync WAV stems**, and a **\$0 Free Colab T4 `InfiniteTalk` + `Wan 2.2 MultiTalk` talking/gesturing video pipeline**:

- **9:16 Director's Cut MP4 (Hook-First + Locked Google Voices):** [`test-run/run-test/madam_snow_9x16_directors_cut.mp4`](test-run/run-test/madam_snow_9x16_directors_cut.mp4)
- **Locked Google TTS Lip-Sync Stems (10 Talking Shot Groups):** [`test-run/run-test/voice_stems/`](test-run/run-test/voice_stems/)
- **Shot List & Gesture/Lip-Sync Prompt Pack (15 shots, 30 lines):** [`test-run/shot-list.md`](test-run/shot-list.md) · [`test-run/storyboard-and-prompts.json`](test-run/storyboard-and-prompts.json)
- **9:16 Vertical Keyframes (8 stills):** [`test-run/run-test/frames/`](test-run/run-test/frames/)
- **Google Gemini TTS + Omni 1.2 Flash Pipeline Script:** [`test-run/run-test/google_api_studio_pipeline.py`](test-run/run-test/google_api_studio_pipeline.py)
- **1-Click Free Colab GPU Renderer (`InfiniteTalk` / `Wan 2.2 MultiTalk`):** [`test-run/run-test/colab_free_gpu_video_render.ipynb`](test-run/run-test/colab_free_gpu_video_render.ipynb)
- **Model Evaluation:** [`test-run/model-recommendation.md`](test-run/model-recommendation.md)

---

## Honest Cost-Model Guide

Many repos labeled *"free open-source alternative"* are actually open-source UIs that still require paid API keys. Every repository in this vault is explicitly tagged so you never waste time setting up a hidden paywall:

| Tag | Count | Meaning |
|---|---:|---|
| 🟢 **Free & Local** (`free-local`) | **31** | 100% free open-weights models or local engines — runs on your GPU/CPU or free Google Colab/Kaggle with **zero credit cost**. |
| 🔵 **Free / Zero-Bill** (`free-offline-or-quota`) | **17** | 100% offline browser extensions, free YouTube API quota tools, or verified free-tier directories. |
| 🟡 **Open UI (BYOK)** (`byok-open-ui`) | **19** | Free open-source frontend, CLI, or MCP server — bring your own API key (pay raw API cents instead of $30–$100/mo SaaS markups). |
| 🟣 **Prompts & Guides** (`prompts-skills-list`) | **21** | Free prompt libraries, Claude/agent creator skills, workflows, and curated awesome lists. |

---

## Best $0 Replacements (Quick Picks)

| Replacing | Best Free Open-Source Pick | Stars | Why Start Here |
|---|---|---:|---|
| **Higgsfield (Full Studio)** | [neuregex/freefield](https://github.com/neuregex/freefield) | 2.4k | 120 open-weights image, video, VFX & audio apps on ComfyUI |
| **Higgsfield (Character Swap)** | [D3voz/openjutsu](https://github.com/D3voz/openjutsu) | 3.0k | 1-click local video character swap on ComfyUI (MIT) |
| **Higgsfield / CapCut Editor** | [Orkas-AI/Orkas-VideoStudio](https://github.com/Orkas-AI/Orkas-VideoStudio) | 747 | Local open-source AI video editor, motion graphics & captions |
| **HappyWan / Paid Video Credits** | [deepbeepmeep/WanGP](https://github.com/deepbeepmeep/WanGP) + [Wan-Video/Wan2.2](https://github.com/Wan-Video/Wan2.2) | 13.5k / 20.6k | Run Alibaba's open-weights Wan 2.2 on consumer GPUs (6–8GB VRAM+) |
| **Google Flow (Audio+Video)** | [Lightricks/LTX-2](https://github.com/Lightricks/LTX-2) + [LTX-Desktop](https://github.com/Lightricks/LTX-Desktop) | 10.8k / 2.6k | Apache-2.0 synchronized audio + video generation locally |
| **HappyWan Stutter Fix** | [slpstream/fluidflow](https://github.com/slpstream/fluidflow) & [aicreatoru/glide](https://github.com/aicreatoru/glide) | — | Free local Python fixers for HappyWan's 4-frame cadence stutter |
| **vidIQ (100% Offline)** | [BizMapper/Open-Tube-SEO](https://github.com/BizMapper/Open-Tube-SEO) | 45 | Offline Chrome/Brave extension for YouTube SEO, zero tracking |
| **vidIQ (Outliers & Niche)** | [pandich93/youtube-niche-finder](https://github.com/pandich93/youtube-niche-finder) & [codelasak/openoutlier](https://github.com/codelasak/openoutlier) | 72 | Find viral outlier videos with zero monthly subscription |
| **vidIQ + OpusClip** | [openclaw-easy/ViralMint](https://github.com/openclaw-easy/ViralMint) & [mutonby/openshorts](https://github.com/mutonby/openshorts) | 249 / 10.8k | Local AI clip extraction into 9:16 viral shorts |
| **Free Cloud & API Tiers** | [ripienaar/free-for-dev](https://github.com/ripienaar/free-for-dev) & [abbosaliboev/free-ai-bible](https://github.com/abbosaliboev/free-ai-bible) | 146k / 257 | Free GPU/cloud tiers and free-tier AI APIs |

---

## Browse by Category

| Category | Repos | Direct Guide |
|---|---:|---|
| 🎬 **HappyWan & Alibaba Wan Ecosystem** | 19 | [Open 01-happywan-and-wan.md](categories/01-happywan-and-wan.md) |
| 📈 **Open-Source vidIQ Alternatives & YouTube Growth** | 19 | [Open 02-vidiq-and-youtube-growth.md](categories/02-vidiq-and-youtube-growth.md) |
| 🎥 **Open-Source Higgsfield & Google Flow Alternatives** | 18 | [Open 03-higgsfield-and-google-flow.md](categories/03-higgsfield-and-google-flow.md) |
| 🧠 **Free Open-Weights Video Models & Local Engines** | 13 | [Open 04-open-weights-video-models.md](categories/04-open-weights-video-models.md) |
| 🎁 **Free Creator Tools, Free APIs & Resource Vaults** | 19 | [Open 05-free-creator-resources.md](categories/05-free-creator-resources.md) |

---

## Quick Start: Download Any Repo On Demand

```bash
# 1. Clone this lightweight vault
git clone https://github.com/TechBruv/open-ai-creator-vault.git
cd open-ai-creator-vault

# 2. Search or list available repos
python3 scripts/download.py --list --category vidiq-and-youtube-growth
python3 scripts/download.py --list --cost free-local
python3 scripts/download.py --search happywan

# 3. Download one specific repo (shallow clone into ./downloads/)
python3 scripts/download.py --repo BizMapper/Open-Tube-SEO

# 4. Download the top 5 repos from any category
python3 scripts/download.py --category happywan-and-wan --limit 5

# 5. Or pull any of the 20 pinned Git submodules directly
git submodule update --init --depth 1 pinned/vidiq/Open-Tube-SEO
```

### Enable the Interactive Cloud Dashboard (GitHub Pages)

This repo includes a zero-dependency interactive search & filter web app in [`docs/index.html`](docs/index.html). To publish it as your personal live cloud portal:
1. Open **Settings → Pages** in this GitHub repository.
2. Under **Build and deployment**, select **Deploy from a branch** → Branch `main` → Folder `/docs` → **Save**.
3. Your searchable vault dashboard will go live at `https://techbruv.github.io/open-ai-creator-vault/`.

---

## Pinned Submodules (`pinned/`)

20 high-signal repositories are pinned as lightweight Git submodules (commit pointers only — zero bloat in this repo, one-command checkout anytime):

| Submodule Path | Upstream Repo | Branch |
|---|---|---|
| `pinned/happywan/HappyWan` | [AlibabaCloud-Official/HappyWan](https://github.com/AlibabaCloud-Official/HappyWan) | `main` |
| `pinned/happywan/Wan2.2` | [Wan-Video/Wan2.2](https://github.com/Wan-Video/Wan2.2) | `main` |
| `pinned/happywan/WanGP` | [deepbeepmeep/WanGP](https://github.com/deepbeepmeep/WanGP) | `main` |
| `pinned/happywan/motionlock` | [blackai-dev/motionlock](https://github.com/blackai-dev/motionlock) | `main` |
| `pinned/happywan/fluidflow` | [slpstream/fluidflow](https://github.com/slpstream/fluidflow) | `main` |
| `pinned/happywan/glide` | [aicreatoru/glide](https://github.com/aicreatoru/glide) | `main` |
| `pinned/happywan/happywan-45s-prompt-skill` | [gnipbao/happywan-45s-prompt-skill](https://github.com/gnipbao/happywan-45s-prompt-skill) | `main` |
| `pinned/vidiq/ViralMint` | [openclaw-easy/ViralMint](https://github.com/openclaw-easy/ViralMint) | `main` |
| `pinned/vidiq/Open-Tube-SEO` | [BizMapper/Open-Tube-SEO](https://github.com/BizMapper/Open-Tube-SEO) | `main` |
| `pinned/vidiq/youtube-niche-finder` | [pandich93/youtube-niche-finder](https://github.com/pandich93/youtube-niche-finder) | `main` |
| `pinned/vidiq/open-vidiq` | [mrabr381/open-vidiq](https://github.com/mrabr381/open-vidiq) | `main` |
| `pinned/vidiq/vidiq-mcp` | [vid-io/vidiq-mcp](https://github.com/vid-io/vidiq-mcp) | `main` |
| `pinned/higgsfield-flow/freefield` | [neuregex/freefield](https://github.com/neuregex/freefield) | `main` |
| `pinned/higgsfield-flow/openjutsu` | [D3voz/openjutsu](https://github.com/D3voz/openjutsu) | `main` |
| `pinned/higgsfield-flow/Orkas-VideoStudio` | [Orkas-AI/Orkas-VideoStudio](https://github.com/Orkas-AI/Orkas-VideoStudio) | `main` |
| `pinned/higgsfield-flow/BeatDesign` | [BeatAPI/BeatDesign](https://github.com/BeatAPI/BeatDesign) | `main` |
| `pinned/higgsfield-flow/open-source-higgsfield` | [jutsuhq/open-source-higgsfield](https://github.com/jutsuhq/open-source-higgsfield) | `main` |
| `pinned/higgsfield-flow/gflow-cli` | [ffroliva/gflow-cli](https://github.com/ffroliva/gflow-cli) | `develop` |
| `pinned/free-resources/LTX-2` | [Lightricks/LTX-2](https://github.com/Lightricks/LTX-2) | `main` |
| `pinned/free-resources/free-for-dev` | [ripienaar/free-for-dev](https://github.com/ripienaar/free-for-dev) | `master` |

---

## Licensing & Attribution

- The curation scripts, metadata catalog, and web dashboard in this repository are MIT-licensed (`LICENSE`).
- Every linked or pinned upstream repository remains under its **own original open-source license** (shown in every table and in `data/catalog.json`).
- No proprietary software, cracks, or paid API keys are hosted here.
