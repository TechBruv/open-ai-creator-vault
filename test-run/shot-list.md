# Production Shot List & Director's Bible — *Madam Snow* (Scenes 2–4)

- **Source Screenplay:** [`test-run/script.txt`](./script.txt)
- **Machine-Readable Storyboard & Prompts:** [`test-run/storyboard-and-prompts.json`](./storyboard-and-prompts.json)
- **Format:** `9:16` (`720x1280`, `24 fps`)
- **Total Shots:** `14` shots across **3 Present Scenes** + **2 Flashbacks**
- **Estimated Total Runtime:** `124 seconds` (`2m 04s`)
- **Prompt Architecture References (from `data/catalog.json`):** `Wan-Video/Wan2.2`, `deepbeepmeep/WanGP`, `Lightricks/LTX-2`, `gnipbao/happywan-45s-prompt-skill`, `SuncNoob/happywan-auteur`

---

## 1. Character Bible (Locked Visual Anchors)

> Consistent face, hairstyle, wardrobe, and voice cues locked across all 14 shots to prevent drift in I2V / T2V generations.

| Character | Timeline / Age | Visual Anchors & Wardrobe | Vocal / Behavioral Cadence |
| :--- | :--- | :--- | :--- |
| **Tosin Damilare ("Madam Snow")** | Present (Late 30s–Early 40s) | Contemporary upscale Nigerian billionaire-executive aesthetic; rich dark brown skin, high cheekbones, sleek sculpted low chignon bun, refined natural-glam makeup; impeccably tailored floor-length black architectural evening gown with structured satin lapels, understated diamond studs, thin platinum wristwatch, structured black leather handbag. | Measured, calm, low-register Nigerian-English executive cadence; restrained gestures; maternal warmth buried under poise. |
| **Tosin Damilare** | Flashback (3–4 yrs earlier, Mid 30s) | Visibly softer, unguarded, bright genuine laugh; loose soft natural curls/twist-out, minimal bare-skin glow. **Kitchen (3 yrs ago):** warm cream cotton shirt under mustard-ochre linen apron dusted with flour. **Living Room (4 yrs ago):** soft dusty-rose breathable cotton house dress. | Playful, lyrical, deeply affectionate maternal warmth. |
| **Amii Damilare** | Present (Age 12) | Naturally matured Nigerian pre-teen boy, expressive thoughtful eyes, neat well-moisturized short curly fade; tailored private-academy attire (deep navy blazer/polo over crisp white shirt, charcoal trousers, dark leather-trimmed school bag slung over one shoulder). | Polite, softly spoken, observant, quietly missing closeness. |
| **Amii Damilare** | Flashback (Age 8–9) | Rounder childhood cheeks, soft bouncy tight curls, bright carefree smile. **Kitchen (Age 9):** casual striped cotton t-shirt, white flour smeared playfully on cheek & nose. **Living Room (Age 8):** soft sky-blue home t-shirt & shorts. | Bright, eager, affectionate child's voice. |
| **Gorge Damilare** | Flashback (3 yrs earlier, Late 30s) | Warm handsome Nigerian man, neatly trimmed short beard, close-cropped hair, gentle laugh lines; relaxed light-blue rolled-sleeve cotton button-down shirt and casual dark trousers. | Warm baritone, playful, reassuring family anchor. |
| **Housekeeper** | Present (Mid 40s) | Poised Nigerian woman, neat braided bun, immaculate charcoal-grey domestic tunic with crisp white piping. | Deferential, hushed, formal household etiquette. |
| **Executive Assistant** | Present (Late 20s) | Sharp young Nigerian professional woman, sleek braided ponytail, tailored charcoal blazer over ivory silk blouse, subtle earpiece. | Crisp, brisk, respectful executive tone. |
| **Presenter (MC)** | Present (40s) | Polished corporate announcer heard over grand ballroom PA (classic black tuxedo if seen wide). | Resonant broadcast baritone with light grand-hall reverb. |
| **Gala Guests (Guest 1, Guest 2 & VIPs)** | Present (30s–60s) | Affluent Nigerian & international executives, investors, and government dignitaries in bespoke tuxedos, tailored dark suits, structured contemporary agbada, and silk evening gowns. **Guest 1:** Distinguished Nigerian male investor (50s, midnight-blue tuxedo). **Guest 2:** Sharp female executive (40s, emerald silk evening gown). | Refined whispered admiration & wary intrigue. |

---

## 2. Visual Style Guide

### Present Timeline — *Architectural Luxury & Quiet Distance*
- **Setting Tone:** Contemporary upscale Nigerian elite architecture (Ikoyi / Banana Island / Victoria Island & Eko Atlantic Lagos corporate grandeur).
- **Palette:** Cool alabaster & white-veined marble, obsidian black, brushed champagne brass, twilight slate-blue, deep midnight navy, crisp glass reflections.
- **Lighting:** Controlled architectural uplighting, gleaming crystal chandelier speculars, sculpted vanity mirror rim lighting, dramatic high-contrast stage key & rim lights.
- **Camera Language:** Composed, disciplined single-move choreography — sweeping aerial drone, gliding Steadicam tracks, poised tripod/dolly push-ins (`24mm–85mm` anamorphic cinema look).

### Flashback Timeline — *Warm Golden Domestic Intimacy*
- **Setting Tone:** Modest, warm, lived-in Nigerian middle-class family home filled with genuine laughter and closeness.
- **Palette:** Golden amber sunlight, honey ochre, terracotta, soft cream linen, muted dusty rose.
- **Lighting:** Natural diagonal morning/late-afternoon window sunlight, soft glowing dust/flour motes, gently lifted shadows and lower contrast.
- **Camera Language:** Gentle handheld intimacy with subtle breathing movement, shallow `50mm` portrait lenses, warm 35mm organic grain & halation.

### Prompt Engineering Guardrails
- **One dominant camera movement per shot** (prevents Wan 2.2 / HappyWan motion jitter).
- **1–2 physical beats per shot** so actions complete cleanly within duration.
- **Native Audio-Video (LTX-2):** Synchronized visual motion + exact spoken lines + voice timbre + action-bound foley + score cues in a single cohesive paragraph.
- **Global Negative Guardrail:** No subtitles, no captions, no watermarks, no UI overlays, no distorted hands/faces; preserve only scripted diegetic text (`NEXUS GLOBAL HOLDINGS`).

---

## 3. Master Shot Schedule

| Shot ID | Scene | Timeline | Dur | Location | Primary Camera Move | Dialogue Speakers | Transition |
| :--- | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
| **S02-01** | Scene 2 — A Different World | Present | 8s | EXT. Elara Heights — Damilare Residence (6:35 PM) | Wide aerial drone glide descending to mansion | *(none)* | CUT TO |
| **S02-02** | Scene 2 — A Different World | Present | 7s | INT. Damilare Residence — Main Hall (Evening) | Slow Steadicam push-in to family photo | *(none)* | MATCH DISSOLVE |
| **S02-03** | Scene 2 — Flashback (3 Yrs Earlier) | **Flashback** | 10s | INT. Old Family Home — Kitchen (Morning) | Gentle handheld intimate 2-shot | TOSIN, AMII | CONTINUOUS CUT |
| **S02-04** | Scene 2 — Flashback (3 Yrs Earlier) | **Flashback** | 9s | INT. Old Family Home — Kitchen (Morning) | Warm handheld slight pan to Gorge entering | GORGE, AMII | CUT BACK TO PRESENT |
| **S02-05** | Scene 2 — A Different World | Present | 10s | INT. Damilare Residence — Main Hall (Evening) | Photo focus rack + pan to 12yo Amii entering | HOUSEKEEPER, AMII | CONTINUOUS CUT |
| **S02-06** | Scene 2 — A Different World | Present | 6s | INT. Damilare Residence — Main Hall (Evening) | Slow lateral dolly as Amii pauses at photo & climbs | *(none)* | CUT TO |
| **S03-01** | Scene 3 — The Woman They Call Madam Snow | Present | 10s | INT. Tosin's Private Dressing Room (Evening) | Slow composed dolly-in on mirror & assistant | ASSISTANT, TOSIN | CONTINUOUS CUT |
| **S03-02** | Scene 3 — The Woman They Call Madam Snow | Present | 6s | INT. Tosin's Private Dressing Room (Evening) | Intimate push-in as Tosin lifts young Amii photo | *(none)* | SOFT DISSOLVE |
| **S03-03** | Scene 3 — Flashback (4 Yrs Earlier) | **Flashback** | 10s | INT. Old Family Home — Living Room (Afternoon) | Gentle handheld close-medium by sunlit sofa | AMII, TOSIN | CUT BACK TO PRESENT |
| **S03-04** | Scene 3 — The Woman They Call Madam Snow | Present | 8s | INT. Tosin's Private Dressing Room (Evening) | Steady medium shot with crisp rise on phone call | TOSIN, VOICE ON PHONE | CUT TO |
| **S04-01** | Scene 4 — The Price of a Name | Present | 8s | EXT. Nexus Global Holdings — HQ (Night) | Slow majestic crane tilt rising up glass tower | *(none)* | CUT TO |
| **S04-02** | Scene 4 — The Price of a Name | Present | 9s | INT. Nexus Global Holdings — Grand Event Hall | Sweeping Steadicam across gala to stage intro | PRESENTER | CONTINUOUS CUT |
| **S04-03** | Scene 4 — The Price of a Name | Present | 13s | INT. Nexus Global Holdings — Grand Event Hall | Slow commanding push-in on Tosin's keynote | TOSIN | CUT TO |
| **S04-04** | Scene 4 — The Price of a Name | Present | 10s | INT. Nexus Global Holdings — Grand Event Hall | Lateral VIP pan to Guests 1 & 2 → tight CU Tosin | GUEST 1, GUEST 2 | **CUT TO BLACK** |

---

## 4. Detailed Shot-by-Shot Breakdown

### SCENE 2 — A DIFFERENT WORLD

#### `S02-01` — Aerial Arrival over Elara Heights (`Present` | `8s`)
- **Location:** EXT. ELARA HEIGHTS — DAMILARE RESIDENCE — EVENING (6:35 PM)
- **Camera:** Wide aerial drone glide descending smoothly across Elara Heights toward the Damilare mansion entrance.
- **Lighting & Palette:** Cool twilight blue-hour sky (6:35 PM), warm architectural LED uplights, glowing turquoise infinity pool, gate spotlights.
- **Audio Cue:** Slow orchestral composition begins — gentle strings, deep piano notes, distant city twilight ambience.
- **Dialogue:** *(None)*
- **Transition:** `CUT TO`

#### `S02-02` — The Spotless Marble Hall & Framed Memory (`Present` | `7s`)
- **Location:** INT. DAMILARE RESIDENCE — MAIN HALL — EVENING
- **Camera:** Smooth slow Steadicam push-in across the chandelier-lit foyer settling into a close-up on the older framed family photograph (Amii, Tosin, Gorge).
- **Lighting & Palette:** Cool polished veined marble, warm crystal chandelier gleam, deep architectural evening shadows.
- **Audio Cue:** Soft footsteps on marble, faint silver tray clink; orchestral strings soften into a tender solo piano motif.
- **Dialogue:** *(None)*
- **Transition:** `MATCH DISSOLVE TO FLASHBACK (THREE YEARS EARLIER)`

#### `S02-03` — Flashback: Flour on Amii's Cheek (`Flashback` | `10s`)
- **Location:** INT. OLD DAMILARE FAMILY HOME — KITCHEN — MORNING (3 Years Earlier)
- **Camera:** Gentle handheld medium two-shot with subtle intimate breathing motion.
- **Lighting & Palette:** Warm golden morning sunlight streaming through the kitchen window, glowing floating flour particles, amber-cream palette, soft lifted contrast.
- **Audio Cue:** Morning birdsong, soft cloth rustle, light acoustic piano memory motif, genuine joyful laughter.
- **Dialogue:**
  - **TOSIN:** "Look at you. What have you done to yourself?"
  - **AMII:** "I was helping!"
  - **TOSIN:** "Helping me or making more work for me?"
- **Transition:** `CONTINUOUS CUT`

#### `S02-04` — Flashback: Gorge Joins the Little Chef (`Flashback` | `9s`)
- **Location:** INT. OLD DAMILARE FAMILY HOME — KITCHEN — MORNING (3 Years Earlier)
- **Camera:** Warm handheld slight pan from Amii and Tosin to Gorge stepping smiling into the kitchen doorway, holding on all three laughing.
- **Lighting & Palette:** Luminous honey-gold morning backlight, warm natural wood tones, soft shallow depth of field.
- **Audio Cue:** Warm overlapping family laughter, soft nostalgic strings fading out cleanly on return to present.
- **Dialogue:**
  - **GORGE:** "I think we have a little chef in the family."
  - **AMII:** "Dad, look!"
  - **GORGE:** "Very professional."
- **Transition:** `CUT BACK TO PRESENT`

#### `S02-05` — Twelve-Year-Old Amii Returns Home (`Present` | `10s`)
- **Location:** INT. DAMILARE RESIDENCE — MAIN HALL — EVENING
- **Camera:** Starts locked on the framed family photo as the housekeeper passes, then smoothly racks focus and pans to twelve-year-old Amii entering with his school bag over one shoulder.
- **Lighting & Palette:** Cool marble evening tones, crisp chandelier sheen, quiet affluent emptiness.
- **Audio Cue:** Heavy front door closing softly; cool slow orchestral music gradually returns; polite echoing voices in the vast marble hall.
- **Dialogue:**
  - **HOUSEKEEPER:** "Good evening, young master."
  - **AMII:** "Good evening."
  - **AMII:** "Has Ma returned?"
  - **HOUSEKEEPER:** "Madam Snow is upstairs, sir."
- **Transition:** `CONTINUOUS CUT`

#### `S02-06` — Amii's Quiet Pause by the Photograph (`Present` | `6s`)
- **Location:** INT. DAMILARE RESIDENCE — MAIN HALL — EVENING
- **Camera:** Slow lateral dolly tracking beside Amii as he nods, pauses briefly at the photograph with a small smile, and ascends the grand staircase.
- **Lighting & Palette:** Cool alabaster marble foyer with a delicate warm highlight catching Amii's face as he looks at the photo.
- **Audio Cue:** Soft footsteps pausing on marble then continuing upstairs; wistful cello and piano notes lingering.
- **Dialogue:** *(None)*
- **Transition:** `CUT TO`

---

### SCENE 3 — THE WOMAN THEY CALL MADAM SNOW

#### `S03-01` — Madam Snow Prepares (`Present` | `10s`)
- **Location:** INT. DAMILARE RESIDENCE — TOSIN'S PRIVATE DRESSING ROOM — EVENING
- **Camera:** Slow composed dolly-in capturing Tosin and her poised mirror reflection as her assistant makes a final collar adjustment; `NEXUS GLOBAL HOLDINGS` folder and open jewelry box visible on table.
- **Lighting & Palette:** Crisp cool vanity rim lighting, obsidian black fabrics, dark stone, brushed silver and champagne accents.
- **Audio Cue:** Quiet luxury room tone, subtle fabric rustle, smartphone tap, brisk composed dialogue over subdued tense strings.
- **Dialogue:**
  - **ASSISTANT:** "Madam, your car is ready."
  - **TOSIN:** "And the documents?"
  - **ASSISTANT:** "Already sent to the office."
  - **TOSIN:** "Good. Make sure the directors have the revised figures before the meeting."
  - **ASSISTANT:** "Yes, Madam."
- **Transition:** `CONTINUOUS CUT`

#### `S03-02` — A Crack in the Armor (`Present` | `6s`)
- **Location:** INT. DAMILARE RESIDENCE — TOSIN'S PRIVATE DRESSING ROOM — EVENING
- **Camera:** Intimate slow push-in on Tosin alone before the mirror as her expression softens and she gently lifts the small photograph of herself holding young Amii.
- **Lighting & Palette:** Sculpted evening mirror light catching subtle vulnerability in Tosin's eyes against shadowy dark marble.
- **Audio Cue:** Soft retreating assistant footsteps fading to near silence; delicate silver frame lift; single fragile solo piano note.
- **Dialogue:** *(None)*
- **Transition:** `SOFT DISSOLVE TO FLASHBACK (FOUR YEARS EARLIER)`

#### `S03-03` — Flashback: "Stay With Me" (`Flashback` | `10s`)
- **Location:** INT. OLD DAMILARE FAMILY HOME — LIVING ROOM — AFTERNOON (4 Years Earlier)
- **Camera:** Gentle, intimate handheld close-medium shot resting beside the sunlit sofa as Tosin strokes 8-year-old Amii's curls while his head rests on her lap.
- **Lighting & Palette:** Golden late-afternoon sunlight filtering through sheer white curtains, soft dusty-rose and amber tones, dreamy 35mm softness.
- **Audio Cue:** Warm quiet afternoon room tone, gentle breeze, tender whispered voices, lush muted strings and solo piano.
- **Dialogue:**
  - **AMII:** "Ma, are you going somewhere?"
  - **TOSIN:** "Not yet, sweetheart."
  - **AMII:** "Stay with me."
  - **TOSIN:** "I’m right here."
- **Transition:** `CUT BACK TO PRESENT`

#### `S03-04` — Duty Calls Madam Snow (`Present` | `8s`)
- **Location:** INT. DAMILARE RESIDENCE — TOSIN'S PRIVATE DRESSING ROOM — EVENING
- **Camera:** Steady medium shot with subtle crisp rise as Tosin places the photo back down, answers her ringing phone with hardened focus, and picks up her handbag.
- **Lighting & Palette:** Cool evening vanity light returning abruptly, cold screen glow across jawline, sleek black-and-silver contrast.
- **Audio Cue:** Soft frame tap on marble, crisp smartphone ringtone, filtered phone voice, assertive click of handbag clasp, deeper orchestral strings swelling.
- **Dialogue:**
  - **TOSIN:** "Yes?"
  - **VOICE ON PHONE:** "Madam Snow, they’re waiting for you."
  - **TOSIN:** "I’ll be there shortly."
  - **TOSIN:** "Let’s go."
- **Transition:** `CUT TO`

---

### SCENE 4 — THE PRICE OF A NAME

#### `S04-01` — Nexus Global Holdings Tower (`Present` | `8s`)
- **Location:** EXT. NEXUS GLOBAL HOLDINGS — CORPORATE HEADQUARTERS — NIGHT
- **Camera:** Slow majestic crane tilt rising from the bustling illuminated valet entrance (`NEXUS GLOBAL HOLDINGS` metallic sign, luxury arrivals, photographer flashes) up the gleaming glass skyscraper.
- **Lighting & Palette:** Deep cobalt night sky, glowing metropolitan reflections across glass facade, warm lobby spill, crisp white camera flashes.
- **Audio Cue:** Orchestral music grows deeper and grander with low cellos and brass; car doors, muffled red-carpet murmur, rapid camera shutter flashes.
- **Dialogue:** *(None)*
- **Transition:** `CUT TO`

#### `S04-02` — Grand Event Hall Entrance (`Present` | `9s`)
- **Location:** INT. NEXUS GLOBAL HOLDINGS — GRAND EVENT HALL — NIGHT
- **Camera:** Sweeping Steadicam gliding past candlelit VIP tables, waiters, and giant `NEXUS GLOBAL HOLDINGS` presentation screens (engineering, infrastructure, technology, international trade), tracking Tosin walking onto the lit stage to the microphone.
- **Lighting & Palette:** Midnight navy architectural hall, warm gold chandelier accents, glowing cyan-and-gold LED backdrop, crisp white stage spotlight.
- **Audio Cue:** Formal gala clinking glassware hushes under resonant PA announcement; thunderous applause; confident heels approaching the mic.
- **Dialogue:**
  - **PRESENTER:** "Ladies and gentlemen, please welcome the founder and chief executive of Nexus Global Holdings, Madam Tosin Damilare."
- **Transition:** `CONTINUOUS CUT`

#### `S04-03` — Building a Future (`Present` | `13s`)
- **Location:** INT. NEXUS GLOBAL HOLDINGS — GRAND EVENT HALL — NIGHT
- **Camera:** Slow commanding cinematic push-in from medium shot to tight medium close-up on Tosin delivering her keynote address at the stage microphone.
- **Lighting & Palette:** Sculpted warm-white key light and crisp silver rim light separating Tosin's black gown from rich navy-and-gold bokeh.
- **Audio Cue:** Resonant stage microphone vocal with subtle grand-hall acoustics; hushed attention through her deliberate pause; surging applause and deep rising orchestral chords.
- **Dialogue:**
  - **TOSIN:** "Thank you."
  - **TOSIN:** "When I first started building this company, I knew what I wanted. I wanted something that would outlive me. Something that would create opportunities, influence industries and become a name people could recognise across borders."
  - **TOSIN:** "Today, we are not simply expanding a business. We are building a future."
- **Transition:** `CUT TO`

#### `S04-04` — The Price of a Name (`Present` | `10s`)
- **Location:** INT. NEXUS GLOBAL HOLDINGS — GRAND EVENT HALL — NIGHT
- **Camera:** Smooth lateral glide across VIP faces (investors, executives, government officials — admiring and quietly observing), settling on Guest 1 leaning toward Guest 2 near the front, then cutting cleanly to a tight final close-up holding on Tosin's public smile and piercingly focused eyes before hard cut to black.
- **Lighting & Palette:** Warm candlelit gold vs cool navy shadows at VIP tables; crisp high-contrast 85mm close-up eye-light catching the resolve in Tosin's gaze.
- **Audio Cue:** Sustained applause dipping under front-row whisper; final deep orchestral piano chord and dark sustained strings cutting abruptly to silence on black.
- **Dialogue:**
  - **GUEST 1:** "She’s come a long way."
  - **GUEST 2:** "And she’s not finished."
- **Transition:** `CUT TO BLACK`
