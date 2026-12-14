# v12 Sprint 2 for GPT-6.3-Astra: Pure-Code 24fps Acts 1–4 (`frames 0–1600`, 66.67s)

## Context & Visual Director Notes from Sprint 1
Sprint 1's 12-operator pure-code cast (`v12/cast.py`, `v12/props.py`, `v12/satsuei.py`, `v12/timeline.py`) is verified and fast (**0.316s/frame**)! Before rendering Acts 1–4, apply two quick surgical refinements to `v12/cast.py`:
1. Widen the back-hair/temple coverage slightly at steep yaw (`±0.45`) so no pale vertical skull strip peeks behind the side bangs.
2. Taper Młynar's and Nearl2's Kuranta horse ears into crisp pointed tips with cream inner fur tufts (like `v11/mlynar.py`) instead of blunt rectangular tops.

## Hard Rules (MUST OBEY)
- **100% Pure Code — ZERO Runtime Image Loading**: Never load `.jpg`/`.png` files at runtime.
- **ZERO PPT**: Every single act MUST use continuous 24fps articulated motion (`OperatorFig`, `OperatorHead` yaw/pitch/roll turns, `fig_pose` walk/sprint/slash/jump cycles, `fig_smear` swept limbs, `jj.manga` diagonal split panels, `jj.sumi` dry-brush arcs, `jj.fx_act` ground cracks & debris, `jj.fx_break` shattering shards, 3D orbiting cameras, and `v12/satsuei.py` Yostar moody photography finish!).
- **Exact Audio & Frame Lock (`v12/timeline.py`, 24 fps, 2,000 samples/frame)**:
  - Audio master: `v4/master/Mandarin.wav` (48 kHz stereo, 120.0s, 5,760,000 samples).
  - Use `v4/master/dialogue.wav` RMS envelope via `v12/timeline.py` for clean 2D cel lip-sync on every spoken line!
- **Performance & Multi-Core Rendering**: Cache static 3D background plates per shot in `v12/cache/` and use `multiprocessing` across CPU cores to render each act to its own lossless/high-bitrate MP4 segment in `v12/render/act01.mp4` .. `act04.mp4` (so Sprint 3 can seamlessly concatenate all 8 acts!).

## Build & Render Acts 1–4 (`v12/acts/act01.py` .. `act04.py`, Total 1,600 frames = 66.67s)

### Act 1 (`v12/acts/act01.py`, global frames `0–320`, 320 frames = 13.33s) — 黑暗时代与巴别塔残响
- **0–119 (5.0s) — Chernobog Ruins & Originium**: Low-angle tracking 3D camera gliding through ruined snow-dusted Chernobog towers & cracked concrete, rotating dark faceted 3D Originium crystals drifting past the lens, distant red Catastrophe warning pulses, falling snow & ash (`env_ash_wind` at `0`).
- **120–199 (3.33s) — Babel Flashback (`babel_chime` at `120`)**: Warm golden-amber memory dissolve — drifting white flower petals, rotating golden geometric star-chart lines & faint Rhodes/Babel horizon glow breaking through the cold ash.
- **200–319 (5.0s) — Amiya Awakening (`amiya`)**: Dramatic close-up & mid-shot of `amiya` (`OperatorHead` + `OperatorFig`) lifting her head cleanly through pitch/yaw turn in the falling ash, raising both hands as all 10 glowing cyan-blue Originium rings ignite in sequence with soft Yostar bloom; at `290–319`, snow accelerates diagonally into pouring Lungmen rain!

### Act 2 (`v12/acts/act02.py`, global frames `320–640`, 320 frames = 13.33s) — 怒号光明·龙门暴雨与双剑
- **320–409 (3.75s) — FrostNova Crystal to Lungmen Rainstorm**: Crisp hexagonal frost crystal spinning in dark alley air, suddenly melted by a rising crimson wave of firelight that cuts straight into the rain-drenched Lungmen skyscraper rooftop!
- **410–499 (3.75s) — Ch'en Draws Chi Xiao (`chixiao_draw` at `410`; Voice 1 `斩！` at `460–490`)**: Low-angle tracking shot of `chen` sprinting/planting across wet Lungmen rooftops in pouring rain, gripping Chi Xiao's hilt (`410`), snapping her head sharply with intense crimson eyes & shouting `"斩！"` (`460–480`, lip-synced!), then unleashing a blazing **p3-inspired crimson dry-brush `sumi` sword arc** with red bounce light flaring across the dark rainy architecture and vaporizing rain into crimson steam (`460–499`, including a crisp 2-frame B&W-red impact snap at `462–463`)!
- **500–639 (5.83s) — 3-Panel Diagonal Manga Split (`jj.manga`, `manga_triple_slash` at `540, 560, 580`)**:
  - Classic `noroi-iwai` diagonal multi-panel manga choreography with thick ink gutters & screentone:
    - Panel 1 (`500–539`): Ch'en hurls Chi Xiao spinning across the stormy sky!
    - Panel 2 (`540–559`, beat `540`): Guard `amiya` leaps mid-air catching the hilt as cyan-blue Shadow-Chi-Xiao flames erupt!
    - Panel 3 (`560–579`, beat `560`): Dual crimson & cyan-blue ink slashes criss-crossing diagonally!
    - Full-bleed Climax (`580–639`, beat `580`): Combined crimson-cyan X-slash cleaving straight through a towering wall of Chernobog fire, transitioning via falling sparks into Kazimierz neon rain!

### Act 3 (`v12/acts/act03.py`, global frames `640–1280`, 640 frames = 26.67s) — 长夜临光·卡西米尔真假金光
- **640–1099 (460 frames, 19.17s) — Upgraded Młynar《未照耀的荣光》**:
  - Upgrade & integrate the full `v11` 9-cut choreography (`mlynar`) with `v12/cast.py`'s sharper Yostar lineart & moody `satsuei.py` rain grading, **RE-TIMED TO THE EXACT VERIFIED AUDIO PEAKS**:
    - `640–729`: Rainy Kazimierz boulevard calm walk reading newspaper (`letter_opener` chime cue at `700` — subtle metallic glint across his brow/blade!).
    - `730–789`: Diagonal manga split-panel ambush (Armorless Union rooftop silhouettes firing black arrows / Młynar's eyes flicking sideways / gloved hands folding newspaper).
    - `790–879`: Live 3D-to-2D hand-inked head turn & lip-sync on **Voice 2 `"……下雨了。"` at global `850–892` (`35.42s–37.15s`)**!
    - `880–935` (`paper_fold_freeze` at `880`): Newspaper release tumbling past the lens + heavy boot stomp cracking asphalt + coiled greatsword draw stance + swept-limb `fig_smear` wind-up!
    - `936–959`: Macro blazing golden eye & raindrops decelerating to dead-stop mid-air suspension!
    - **`960–963` (`40.00s`, EXACT verified `Mandarin.wav` RMS spike `0.3477`!)**: **4 Pure-Ink B&W Sakuga Impact Drawings** (pitch-black silhouette + diagonal cleave → pure-ink city wireframe + dry-brush arc → foreshortened black greatsword lunging at lens → obsidian/gold burst)!
    - `964–1059`: Full-body sweeping golden greatsword cleave (*Unshone Glory*) shattering background neon commercial billboards into flying shards!
    - `1060–1099`: Storm clouds violently splitting overhead into a golden pillar of light!
- **1100–1279 (180 frames, 7.50s) — Radiant Knight Nearl Descent (`nearl2`)**:
  - **Voice 3 `"太阳啊，请为我颔首吧！"` at global `1119–1189` (`46.62s–49.53s`)** + **`radiant_spear_hit` at global `1160`**:
  - `1100–1159`: Bursting straight down through the parted golden storm clouds, `nearl2` descends in blazing white-and-gold armor with flowing white mantle trailing behind her, raising her sun-gold sword-spear with fierce lip-synced battle cry!
  - `1160–1163` (at exact `radiant_spear_hit`): 2-frame blazing white-gold impact snap as her spear slams into the avenue!
  - `1164–1279`: Expanding golden concentric shockwave ring & shattering asphalt (`fx_act.ground_crack`), illuminating the entire dark Kazimierz avenue in blazing dawn gold before dissolving into silver rain!

### Act 4 (`v12/acts/act04.py`, global frames `1280–1600`, 320 frames = 13.33s) — 狼雨与深海低语
- **1280–1459 (180 frames, 7.50s) — Siracusa Rain Alley & Texas the Omertosa (`texas2`, `texas_sword_rain` at `1360`)**:
  - Moody wet stone stairs & warm vintage Siracusa streetlamps in pouring rain (`1280–1339`).
  - `texas2` leaps dynamically down the stone alley in a sweeping agile jump arc (`1340–1359`), then at exact beat `1360` unleashes a cascading **silver-blue "Sword Rain"** of dozens of 3D-projected glowing blades pinning dark enemy silhouettes into the wet cobblestones with crisp dry-brush silver slashes and water splashes!
- **1460–1599 (140 frames, 5.83s) — Iberia Abyssal Submersion & Skadi the Corrupting Heart (`skadi2`, `abyss_submerge` at `1460`)**:
  - At exact beat `1460`, Siracusa rainwater surges downward, plunging the camera underwater into deep abyssal cyan-navy light shafts and towering submerged cathedral silhouettes (`1460–1499`).
  - `skadi2` emerges amid sweeping painterly crimson-and-cyan ocean wave ribbons and glowing bioluminescent coral tendrils, closing her eyes and lifting her arms in haunting abyssal song (`1500–1599`), ending as ocean ripples rise into golden musical staves for Act 5!

## Mandatory Sprint 2 Verification
1. Build `v12/render_acts.py` supporting `--acts 1 2 3 4` (with `multiprocessing` worker pool) and render `v12/render/act01.mp4`, `act02.mp4`, `act03.mp4`, `act04.mp4` (`1920x1080`, `24 fps`, exact frame counts `320, 320, 640, 320`!).
2. Also mux a combined preview `v12/render/Acts1_4_Preview_1080p.mp4` (`1,600 frames = 66.67s`) with `v4/master/Mandarin.wav` slice `0..3200000` samples and verify 0-offset sync & exact 1,600 decoded frames!
3. Generate and **visually inspect yourself** `v12/review/v12_acts1_4_overview.jpg` (16 key frames across Acts 1–4, 4 per act, confirming zero broken limbs, zero blank frames, crisp manga panels, crisp 960–963 impact flash, and genuine motion!). Fix any visible defect and re-render that act cleanly before finishing.
4. Keep a concise note in `v12/README.md` with per-act render times and verification results.
