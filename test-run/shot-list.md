# Madam Snow (Scenes 2–4) — 9:16 Vertical Director's Cut Shot List

- **Format:** `9:16 Vertical` (`720×1280 @ 24fps` — Shorts / Reels / TikTok ready)
- **Total Shots:** `15` (including 4s Cold Open Action Hook) · Nominal Runtime: `128s`
- **Audio Engine:** **Google `gemini-3.8-flash-tts`** — **3 Locked Studio Voices** (`Kore`, `Puck`, `Charon`) with per-line acting style annotations + isolated per-speaker WAV stems for lip-sync
- **Talking + Gesturing Video Engines:**
  - **Primary (Direct API, if Paid Tier):** `gemini-omni-1.2-flash` (9:16 first-frame-to-video, full motion + gestures + dialogue)
  - **\$0 Open-Weights Lip-Sync + Body Gestures (Free Colab T4):** `MeiGen-AI/InfiniteTalk` (Single & Multi-Speaker) + `Wan 2.2 MultiTalk 14B` inside `deepbeepmeep/WanGP`, driven directly by the locked Google TTS WAV stems (+ optional `bytedance/LatentSync` polish)

## Locked 3-Voice Google Studio Cast (`gemini-3.8-flash-tts`)

| Voice Slot | Google Studio Voice | Assigned Characters | Vocal Direction |
|---|---|---|---|
| **Voice 1** | **`Kore`** (Firm Alto) | Tosin / Madam Snow, Housekeeper, Assistant | Warm playful mom in flashbacks -> regal icy CEO in present; distinct acting styles for staff |
| **Voice 2** | **`Puck`** (Bright Youth) | Amii (Ages 8–9 & 12) | Energetic laughing kid in hook/kitchen -> sleepy tender boy on sofa -> quiet composed 12yo in present |
| **Voice 3** | **`Charon`** (Deep Baritone) | Gorge, Presenter, Voice on Phone, Gala Guests | Loving dad in flashback -> booming gala MC -> hushed impressed guests |

## Shot-by-Shot Breakdown (Hook-First Retention Edit)

### `S00-HOOK` — COLD OPEN HOOK — ACTION TEASE (3 YEARS EARLIER) (4s · `flashback` · `i2v_action_only`)
- **Location:** INT. OLD DAMILARE FAMILY HOME — KITCHEN — MORNING (COLD OPEN)
- **Movement & Gestures:** 9-year-old Amii runs excitedly around the kitchen holding a mixing bowl, stumbles playfully against the stool, knocking over a bag of flour and wooden spoons that scatter across the wooden table in a swirling cloud of white dust while he laughs and Tosin reaches out laughing to catch him.
- **Dialogue:**
  - **AMII** (`AMII_hook`): *"Whoa—! Watch out, Ma!"*
- **Gemini Omni 1.2 Flash Prompt:** Use this image as the starting frame. Continuous 4-second high-energy vertical 9:16 handheld action shot: the 9-year-old boy darts excitedly beside the wooden kitchen counter, stumbles playfully, and accidentally knocks a bowl and bag of flour so a bright cloud of white baking flour puffs into the golden sunbeams and utensils scatter as he bursts out laughing and his mother reaches out smiling to steady him. Warm morning sunlight, cinematic motion blur, realistic physics. Sound: bright child laughter, clattering bowl, dramatic low orchestral sting at 3.5 seconds.
- **Transition:** HARD FLASH CUT TO PRESENT (SUPER: THREE YEARS LATER...)

### `S02-01` — SCENE 2 — A DIFFERENT WORLD (8s · `present` · `i2v_action_only`)
- **Location:** EXT. ELARA HEIGHTS — DAMILARE RESIDENCE — EVENING (6:35 PM)
- **Movement & Gestures:** Wide sweeping vertical drone glide descending smoothly across Elara Heights mansions, glistening infinity pool, uniformed guards shifting posture at the gate, and black luxury SUVs lined along the forecourt.
- **Gemini Omni 1.2 Flash Prompt:** Use this image as the starting frame. Single unbroken 8-second vertical 9:16 cinematic aerial drone shot descending smoothly over Elara Heights luxury mansions toward the grand Damilare residence, sweeping past palm trees swaying in the 6:35 PM breeze, shimmering swimming pool water, uniformed guards standing watch at the gate, and gleaming black luxury SUVs parked outside. Audio: slow melancholic orchestral strings and deep piano notes with distant twilight city ambience. No dialogue.
- **Transition:** CUT TO

### `S02-02` — SCENE 2 — A DIFFERENT WORLD (7s · `present` · `i2v_action_only`)
- **Location:** INT. DAMILARE RESIDENCE — MAIN HALL — EVENING
- **Movement & Gestures:** Housekeeper walks gracefully across the polished marble floor carrying a silver tray while a second staff member adjusts white orchids; camera glides smoothly down to linger on the old framed family photo on the console table.
- **Gemini Omni 1.2 Flash Prompt:** Use this image as the starting frame. Single unbroken 7-second vertical 9:16 cinema dolly shot inside the marble chandelier foyer: the uniformed housekeeper walks smoothly across the polished floor holding a silver tray while the employee adjusts tall white orchids in the background; the camera smoothly descends and pushes in toward the brushed-brass framed family photograph in the foreground. Audio: quiet footsteps on marble, gentle orchestral strings softening to a single tender piano note. No dialogue.
- **Transition:** MATCH DISSOLVE TO FLASHBACK (THREE YEARS EARLIER)

### `S02-03` — SCENE 2 — FLASHBACK (THREE YEARS EARLIER) (10s · `flashback` · `infinitetalk_multi`)
- **Location:** INT. OLD DAMILARE FAMILY HOME — KITCHEN — MORNING
- **Movement & Gestures:** Tosin laughs warmly, leaning in and gesturing affectionately as she dabs flour off 9-year-old Amii's cheek with a folded kitchen towel; Amii grins wide, raising both flour-dusted hands defensively as he speaks with lively head tilts and shoulder shrugs.
- **Dialogue:**
  - **TOSIN** (`TOSIN_flashback`): *"Look at you. What have you done to yourself?"*
  - **AMII** (`AMII_flashback`): *"I was helping!"*
  - **TOSIN** (`TOSIN_flashback`): *"Helping me or making more work for me?"*
- **Gemini Omni 1.2 Flash Prompt:** Use this image as the starting frame. Single unbroken 10-second vertical 9:16 sunlit flashback shot: the laughing mother leans closer and wipes white flour off her smiling 9-year-old son's cheek with a towel, speaking teasingly with warm expressive facial gestures while the boy grins, waves his flour-dusted hands defensively, and laughs back. Floating flour dust glows in warm morning sunlight. Natural head motion, animated hand gestures, accurate lip movement.
- **Transition:** CONTINUOUS CUT

### `S02-04` — SCENE 2 — FLASHBACK (THREE YEARS EARLIER) (9s · `flashback` · `infinitetalk_multi`)
- **Location:** INT. OLD DAMILARE FAMILY HOME — KITCHEN — MORNING
- **Movement & Gestures:** Gorge strides warmly into the kitchen doorway with an amused smile, gesturing proudly toward Amii; Amii twists eagerly toward his father pointing at his own flour-covered cheek with both hands; Tosin chuckles beside him and all three share warm laughter.
- **Dialogue:**
  - **GORGE** (`GORGE`): *"I think we have a little chef in the family."*
  - **AMII** (`AMII_flashback`): *"Dad, look!"*
  - **GORGE** (`GORGE`): *"Very professional."*
- **Gemini Omni 1.2 Flash Prompt:** Use this image as the starting frame. Single unbroken 9-second vertical 9:16 warm sunlit flashback: the father steps forward from the doorway smiling and gesturing warmly toward the boy; the 9-year-old boy turns eagerly toward his father pointing playfully at the flour on his own cheek while the mother laughs beside them and all three break into natural family laughter. Lively gestures, natural eye contact, warm golden film lighting.
- **Transition:** CUT BACK TO PRESENT

### `S02-05` — SCENE 2 — A DIFFERENT WORLD (10s · `present` · `infinitetalk_multi`)
- **Location:** INT. DAMILARE RESIDENCE — MAIN HALL — EVENING
- **Movement & Gestures:** 12-year-old Amii walks briskly into the foyer adjusting the strap of his school backpack over his shoulder; the Housekeeper bows her head respectfully and speaks; Amii pauses, looks up toward the sweeping staircase with a subtle questioning tilt of his head as they converse.
- **Dialogue:**
  - **HOUSEKEEPER** (`HOUSEKEEPER`): *"Good evening, young master."*
  - **AMII** (`AMII_present`): *"Good evening."*
  - **AMII** (`AMII_present`): *"Has Ma returned?"*
  - **HOUSEKEEPER** (`HOUSEKEEPER`): *"Madam Snow is upstairs, sir."*
- **Gemini Omni 1.2 Flash Prompt:** Use this image as the starting frame. Single unbroken 10-second vertical 9:16 prestige drama shot: the 12-year-old boy walks steadily across the marble hall adjusting his school bag strap; the housekeeper inclines her head politely and speaks to him; the boy stops, responds politely, and glances up toward the grand marble staircase as she replies. Natural subtle posture, realistic walking motion, expressive eyes and lip sync.
- **Transition:** CONTINUOUS CUT

### `S02-06` — SCENE 2 — A DIFFERENT WORLD (6s · `present` · `i2v_action_only`)
- **Location:** INT. DAMILARE RESIDENCE — MAIN HALL — EVENING
- **Movement & Gestures:** Amii walks toward the curved staircase, slows down beside the framed family photograph, pauses to gaze down at it with a quiet bittersweet smile, then turns and begins climbing the marble stairs.
- **Gemini Omni 1.2 Flash Prompt:** Use this image as the starting frame. Single unbroken 6-second vertical 9:16 emotional shot: the 12-year-old boy walks past the dark marble console table, pauses beside the framed family photograph, gazes softly down at it as a gentle bittersweet smile touches his lips, then turns and walks up the marble staircase. Audio: quiet footsteps and warm returning orchestral strings. No dialogue.
- **Transition:** CUT TO

### `S03-01` — SCENE 3 — THE WOMAN THEY CALL MADAM SNOW (10s · `present` · `infinitetalk_multi`)
- **Location:** INT. DAMILARE RESIDENCE — TOSIN'S PRIVATE DRESSING ROOM — EVENING
- **Movement & Gestures:** Tosin stands regal before the illuminated mirror scrolling her phone with composed precision while her Assistant delicately adjusts her black satin lapel and steps back attentively as they exchange crisp business dialogue; Tosin lifts her chin, gesturing subtly with one hand as she gives instructions.
- **Dialogue:**
  - **ASSISTANT** (`ASSISTANT`): *"Madam, your car is ready."*
  - **TOSIN** (`TOSIN_present`): *"And the documents?"*
  - **ASSISTANT** (`ASSISTANT`): *"Already sent to the office."*
  - **TOSIN** (`TOSIN_present`): *"Good. Make sure the directors have the revised figures before the meeting."*
  - **ASSISTANT** (`ASSISTANT`): *"Yes, Madam."*
- **Gemini Omni 1.2 Flash Prompt:** Use this image as the starting frame. Single unbroken 12-second vertical 9:16 luxury drama shot: the executive woman checks her smartphone calmly while her assistant adjusts the shoulder of her black evening gown and steps back respectfully; they speak briskly back and forth as the executive gives crisp instructions with poised micro-gestures and composed authority. Cool architectural vanity lighting, natural hand and head motion, crisp lip-sync.
- **Transition:** CONTINUOUS CUT

### `S03-02` — SCENE 3 — THE WOMAN THEY CALL MADAM SNOW (6s · `present` · `i2v_action_only`)
- **Location:** INT. DAMILARE RESIDENCE — TOSIN'S PRIVATE DRESSING ROOM — EVENING
- **Movement & Gestures:** Left alone after the assistant steps back, Tosin's cold executive expression softens as her eyes drop to the small framed photograph beside the jewelry box; she slowly reaches down and picks up the frame with gentle fingers.
- **Gemini Omni 1.2 Flash Prompt:** Use this image as the starting frame. Single unbroken 6-second vertical 9:16 intimate character shot: standing alone before the mirror, the woman's poised gaze softens as she notices the small framed photograph of her and her young son beside the jewelry box; she slowly reaches down, picks up the frame tenderly, and studies it in quiet stillness. Audio: soft subdued piano chord. No dialogue.
- **Transition:** SOFT DISSOLVE TO FLASHBACK (FOUR YEARS EARLIER)

### `S03-03` — SCENE 3 — FLASHBACK (FOUR YEARS EARLIER) (10s · `flashback` · `infinitetalk_multi`)
- **Location:** INT. OLD DAMILARE FAMILY HOME — LIVING ROOM — AFTERNOON
- **Movement & Gestures:** On the warm sunlit sofa, Tosin gently threads her fingers through young Amii's curls while gazing down tenderly; young Amii looks up softly from her lap as he whispers, then gently closes his eyes with a peaceful sigh as she smiles down affectionately.
- **Dialogue:**
  - **AMII** (`AMII_sofa`): *"Ma, are you going somewhere?"*
  - **TOSIN** (`TOSIN_flashback`): *"Not yet, sweetheart."*
  - **AMII** (`AMII_sofa`): *"Stay with me."*
  - **TOSIN** (`TOSIN_flashback`): *"I’m right here."*
- **Gemini Omni 1.2 Flash Prompt:** Use this image as the starting frame. Single unbroken 10-second vertical 9:16 tender golden-afternoon flashback: seated on the cozy sofa, the mother gently strokes her 8-year-old son's curly hair with slow affectionate fingers; the boy looks up softly from her lap as they whisper gently to each other, then peacefully closes his eyes while she smiles warmly down at him. Sunbeams drift through sheer curtains, tender realistic motion and lip-sync.
- **Transition:** CUT BACK TO PRESENT

### `S03-04` — SCENE 3 — THE WOMAN THEY CALL MADAM SNOW (8s · `present` · `infinitetalk_single`)
- **Location:** INT. DAMILARE RESIDENCE — TOSIN'S PRIVATE DRESSING ROOM — EVENING
- **Movement & Gestures:** Back in the dressing room, Tosin sets the photograph gently down as her phone vibrates; her face instantly hardens back into Madam Snow; she raises the phone to her ear, speaks crisply, hangs up, gathers her handbag with decisive energy, and turns toward the door.
- **Dialogue:**
  - **TOSIN** (`TOSIN_present`): *"Yes?"*
  - **VOICE ON PHONE** (`VOICE ON PHONE`): *"Madam Snow, they’re waiting for you."*
  - **TOSIN** (`TOSIN_present`): *"I’ll be there shortly."*
  - **TOSIN** (`TOSIN_present`): *"Let’s go."*
- **Gemini Omni 1.2 Flash Prompt:** Use this image as the starting frame. Single unbroken 8-second vertical 9:16 dramatic transition shot: the executive woman sets the photograph gently back onto the marble console as her smartphone lights up; her expression shifts immediately from warmth to cool resolve as she answers the call, speaks two crisp lines, ends the call, picks up her handbag decisively, and strides toward the exit. Sharp posture shift, crisp lip-sync.
- **Transition:** CUT TO

### `S04-01` — SCENE 4 — THE PRICE OF A NAME (8s · `present` · `i2v_action_only`)
- **Location:** EXT. NEXUS GLOBAL HOLDINGS — CORPORATE HEADQUARTERS — NIGHT
- **Movement & Gestures:** Luxury sedans glide up to the glowing corporate plaza as executives and gala guests walk through the revolving doors beneath flashing press cameras while the camera tilts majestically upward along the towering glass facade of Nexus Global Holdings.
- **Gemini Omni 1.2 Flash Prompt:** Use this image as the starting frame. Single unbroken 8-second vertical 9:16 architectural night shot: black luxury sedans pull along the entrance plaza as sharply dressed guests stream into the glowing lobby beneath rapid white camera flashes from photographers; the camera rises smoothly along the gleaming glass corporate tower bearing the metallic NEXUS GLOBAL HOLDINGS sign. Audio: deep swelling orchestral cellos, camera shutters, night city buzz. No dialogue.
- **Transition:** CUT TO

### `S04-02` — SCENE 4 — THE PRICE OF A NAME (9s · `present` · `infinitetalk_single`)
- **Location:** INT. NEXUS GLOBAL HOLDINGS — GRAND EVENT HALL — NIGHT
- **Movement & Gestures:** Applause erupts across the candlelit gala tables as guests turn and clap; Madam Tosin Damilare strides confidently up to the illuminated glass podium, adjusts her stance with regal composure, and surveys the entire grand hall as stage spotlights frame her.
- **Dialogue:**
  - **PRESENTER** (`PRESENTER`): *"Ladies and gentlemen, please welcome the founder and chief executive of Nexus Global Holdings, Madam Tosin Damilare."*
- **Gemini Omni 1.2 Flash Prompt:** Use this image as the starting frame. Single unbroken 9-second vertical 9:16 gala stage shot: under warm gold spotlights and massive NEXUS GLOBAL HOLDINGS screens, Madam Tosin Damilare steps poised behind the glass podium microphone as the seated gala audience applauds enthusiastically, nodding slightly with serene executive confidence as she takes command of the room. Audio: resonant PA announcement and warm rising gala applause.
- **Transition:** CONTINUOUS CUT

### `S04-03` — SCENE 4 — THE PRICE OF A NAME (13s · `present` · `infinitetalk_single`)
- **Location:** INT. NEXUS GLOBAL HOLDINGS — GRAND EVENT HALL — NIGHT
- **Movement & Gestures:** Commanding the stage behind the glass podium, Madam Tosin sweeps her gaze across the hall, lifting one open hand in a measured authoritative gesture as she delivers her keynote speech, pausing deliberately before her defining final line as applause swells.
- **Dialogue:**
  - **TOSIN** (`TOSIN_stage`): *"Thank you."*
  - **TOSIN** (`TOSIN_stage`): *"When I first started building this company, I knew what I wanted. I wanted something that would outlive me. Something that would create opportunities, influence industries and become a name people could recognise across borders."*
  - **TOSIN** (`TOSIN_stage`): *"Today, we are not simply expanding a business. We are building a future."*
- **Gemini Omni 1.2 Flash Prompt:** Use this image as the starting frame. Single unbroken 15-second vertical 9:16 keynote speech shot: Madam Tosin Damilare speaks directly into the podium microphone with calm unshakable charisma, sweeping her gaze across the audience, gesturing smoothly and deliberately with her hands to emphasize building an international legacy, pausing for dramatic weight before delivering her closing line as applause rises. Expressive facial animation, authoritative hand gestures, accurate lip-sync.
- **Transition:** CUT TO

### `S04-04` — SCENE 4 — THE PRICE OF A NAME (10s · `present` · `infinitetalk_multi`)
- **Location:** INT. NEXUS GLOBAL HOLDINGS — GRAND EVENT HALL — NIGHT
- **Movement & Gestures:** Two gala guests in the foreground lean close together, gesturing subtly toward the stage as they whisper impressed remarks; the shot settles back onto Madam Tosin on stage smiling graciously for the applauding crowd while her eyes narrow slightly with sharp, relentless focus -> CUT TO BLACK.
- **Dialogue:**
  - **GUEST 1** (`GUEST 1`): *"She’s come a long way."*
  - **GUEST 2** (`GUEST 2`): *"And she’s not finished."*
- **Gemini Omni 1.2 Flash Prompt:** Use this image as the starting frame. Single unbroken 10-second vertical 9:16 closing shot: in the foreground, two tuxedoed gala guests lean toward each other whispering softly with impressed nods toward the stage; focus tightens onto Madam Tosin standing tall at the podium, offering a poised public smile while her eyes remain intensely focused and calculating, ending on a sudden cut to black. Audio: hushed gala whispers, receding applause, deep resonant final cello note cutting sharply to silence.
- **Transition:** CUT TO BLACK
