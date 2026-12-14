# v10 Production Task for GPT-6.3-Astra: Yostar-Pictures-Grade 19s Młynar Anime Pilot (`v10/`)

## Context & Art Director Mandate
The boss rejected `v6`–`v8` procedural 3D character meshes ("plastic/cursed 3D doll") AND rejected `v9`'s static E1 game-card cutout sliding ("stiff paper standee"). The Visual Director (Gemini) has now produced **7 bespoke, episode-consistent, Yostar-Pictures TV anime key-art plates** in `v10/plates/` that match the official *Arknights* TV anime aesthetic (crisp 2D cel-shaded anime lineart, moody dark-navy rainy Kazimierz lighting, unified rim/bounce lighting, dynamic multi-angle poses).

Your mission in `v10/` is **Director of Photography ("撮影" / Satsuei), 2.5D Multiplane Compositing, Sakuga Impact VFX, and Audio-Locked Mastering** — turning these 7 Yostar-grade 2D anime plates into a genuinely fluid, breathtaking **19.17-second (1,150 frames @ 60 fps)** anime sequence synced with zero offset to Młynar's official Mandarin dubbing & orchestral mix (`v4/master/Mandarin.wav`).

## Hard Rules (MUST OBEY)
1. **ZERO 3D character puppets, ZERO `v9` E1 PNG cutouts**: NEVER import `v6`/`v7`/`v8`/`v9` character geometry or game立绘 PNGs. The 7 plates in `v10/plates/` ARE the sole character/scene artwork.
2. **Preserve the 2D Anime Key Art**: Never paint crude shapes over Młynar's face or ruin the clean 2D anime lineart. Any depth-map parallax MUST use edge-preserved smoothed depth maps with disciplined displacement amplitude (1.2%–2.6% max) and clean border handling so Młynar's face, ears, coat, and sword NEVER warp, stretch, or tear!
3. **Keep all earlier versions untouched**: Do not modify or delete `v2`–`v9` or `out/`. Write all new code and outputs strictly under `v10/`.
4. **Python environment**: Use `.\.venv\Scripts\python.exe` (has `numpy`, `cv2`, `PIL`, `scipy`, `onnxruntime`, `moderngl`, `imageio_ffmpeg`). You may reuse `../.references/depth-anything-small/depth.onnx` for depth maps and FFmpeg via `imageio_ffmpeg.get_ffmpeg_exe()` (plus Intel QSV `h264_qsv` / `hevc_qsv` if fast and clean, or high-quality `libx264` / `libx265`).

## The 7 Locked Yostar-Style Plates (`v10/plates/`, 1344x756 16:9)
- `v10/plates/k01_wide_street.jpg` — Establishing rainy Kazimierz avenue, Młynar calm on right third reading newspaper
- `v10/plates/k02_over_paper.jpg` — Over-the-newspaper close-up, golden eyes glancing sharply right in rain
- `v10/plates/k03_closeup_rain.jpg` — Yostar hero close-up ("……下雨了。"), cold slate rain + thin golden rim light
- `v10/plates/k04_fold_release.jpg` — Dutch-angle mid-shot, left hand releasing folded wet newspaper into gale, bronze-gold right gauntlet gripping sword hilt with first golden sparks
- `v10/plates/k06_eye_raindrop.jpg` — Sakuga extreme macro close-up, blazing golden iris + single frozen raindrop refracting golden fire
- `v10/plates/k07_unshone_glory_slash.jpg` — Explosive climax sakuga cut, Młynar swinging heavy knight greatsword unleashing blinding white-core blazing-gold crescent wave across the rainy colonnade street
- `v10/plates/k08_aftermath_golden_light.jpg` — Aftermath wide shot, Młynar standing tall with sword lowered as a radiant golden sunlight pillar parts the storm clouds down the wet boulevard

## Exact 1,150-Frame (60 fps, 19.167s) Beat-Locked Timeline
Audio source: `v4/master/Mandarin.wav` (48 kHz stereo), exact slice `start_sample = 1600 * 800 = 1280000`, `end_sample = (1600 + 1150) * 800 = 2200000` (same slice as `v9/reader_cut.py`).
Voice line `"……下雨了。"` occurs at local time `8.753s – 10.483s` (local frames **`525 – 629`**, peak speech `525–585`).
Impact explosion beat occurs at local frame **`950`** (`15.833s`), matching `v9/sun.py` (`impact` flash at `950–953`).

Build the sequence with these **8 cinematic segments** (smooth optical-style cuts, no cheap PowerPoint fades except the opening fade-in from black and final fade-out):
1. **Frames `0 – 224` (3.75s) — `k01_wide_street.jpg`**:
   - Gentle 18-frame fade-in from black.
   - Smooth 2.5D depth-parallax dolly-in + slight lateral pan left-to-right so foreground Młynar shifts cleanly over the distant neon street & colonnades.
   - Depth-aware 2-layer diagonal rain (far misty streaks masked behind Młynar + sharp fast foreground streaks + occasional warm/cool out-of-focus foreground raindrop bokeh).
   - Subtle shimmering reflections on the lower wet asphalt + gentle cool-navy atmospheric mist drift.
2. **Frames `225 – 399` (2.92s) — `k02_over_paper.jpg`**:
   - Tight push-in across the wet newspaper toward Młynar's piercing golden eyes.
   - Subtle animated rain splashes/droplets glistening on the top edge of the newspaper + diagonal foreground rain streaks.
   - Around frames `315–335`, a razor-subtle anime tension micro-punch (slight 1.5% quick zoom tighten + tiny golden catchlight glint inside his irises) as he notices the ambush!
3. **Frames `400 – 639` (4.00s) — `k03_closeup_rain.jpg` [Voice: `"……下雨了。"` at `525–629`]**:
   - Signature Yostar Pictures slow push-in + subtle depth parallax separating his head/shoulders from the softly blurred neon streetlamps.
   - **Delicate animated rainwater droplets** trickling slowly down the wet glass/rain layer and catching golden rim sparkle along his coat collar.
   - **Restrained, natural 2D anime blink** around frames `452–462` (6 frames closing/closed/opening, carefully localized to the exact upper eyelid skin & lash strip of K03 — inspect crop to ensure ZERO smeared artifacts!).
   - **Restrained Yostar anime lip-sync** during frames `525–615` driven by the actual RMS speech envelope of `v4/master/Mandarin.wav` slice: subtle 2–5 px cel-shaded mouth parting localized strictly to the exact mouth pixels of K03 (if lip warping looks even slightly uncanny in visual crop review, keep it ultra-restrained 2–3 px shadow parting rather than distorting the chin!).
4. **Frames `640 – 839` (3.33s) — `k04_fold_release.jpg`**:
   - Dynamic kinetic cut! Subtle counter-clockwise Dutch roll settling + progressive zoom toward the hilt & flying newspaper.
   - Wind-driven faster diagonal rain streaks + misty spray flying left-to-right across the newspaper.
   - **Animated golden Arts sparks & flickering warm rim light** intensifying progressively from frame `720` to `839` around his bronze-gold right gauntlet and emerging sword hilt in the lower-left!
5. **Frames `840 – 949` (1.83s) — `k06_eye_raindrop.jpg` [TIME-STOP BUILDUP]**:
   - Dramatic tightening push-in toward his blazing golden iris & the suspended macro raindrop!
   - **Signature Time-Stop Effect**: Rain streaks decelerate smoothly from 100% velocity at frame `840` down to **complete frozen suspension (`0%` speed)** by frame `915–949`!
   - Meanwhile, the blazing golden light inside his eye AND inside the frozen foreground raindrop intensifies exponentially with warm anamorphic bloom, tiny golden ember motes drifting in ultra-slow-motion, and subtle micro-camera vibration at frames `935–949` right before ignition!
6. **Frames `950 – 953` (4 frames @ 60fps — wait: at 60fps 4 frames is 66ms; make it `950 – 957`, 8 frames = 133ms = 3.2 frames @ 24fps so it hits with true TV anime sakuga visual punch!) — PURE-INK B&W SAKUGA IMPACT FRAMES**:
   - Derive crisp high-contrast ink impact frames directly from `k07_unshone_glory_slash.jpg` edge/luminance structure + bold diagonal white/gold slash rift & radial ink speedlines:
     - `950–951`: Stark pitch-black silhouette + blinding pure-white diagonal greatsword cleave rift + jagged ink speedlines
     - `952–953`: Inverted stark white-background / pitch-black ink lineart + razor-sharp radial impact cracks
     - `954–955`: Pure incandescent white-gold flash peaking into bloom
     - `956–957`: High-contrast obsidian-black + burning gold rim transition frame snapping directly into K07!
7. **Frames `958 – 1049` (1.53s) — `k07_unshone_glory_slash.jpg` [CLIMAX: 《未照耀的荣光》]**:
   - Explosive impact recoil camera-shake (damped spring impulse decaying cleanly over the first 28 frames) + dynamic punch-out / arc parallax!
   - **Animated Additive Golden Arts Sword-Wave VFX**: Radiant sweeping white-gold energy ribbons, hot ember sparks streaming along the diagonal crescent slash trajectory from lower-left to upper-right, vaporized golden rain-steam plumes billowing outward, intense horizontal anamorphic lens flare across the blade tip, and warm golden shockwave flash pulsing across the background buildings!
8. **Frames `1050 – 1149` (1.67s) — `k08_aftermath_golden_light.jpg` [AFTERMATH: PARTING THE STORM]**:
   - Majestic slow upward tilt + gentle pullback along the towering golden sunlight pillar splitting the storm clouds!
   - Animated volumetric sunlight shafts pulsing gently down the avenue, hundreds of fine golden rain-ember motes floating gracefully upward through the steam, shimmering golden water reflection on the wet street, and a smooth 18-frame cinema fade-out at the end (`1132–1149`) synced to the audio fade-out.

## Yostar Pictures "撮影" (Satsuei) Post-Processing Stack (Applied Consistently Across All 1,150 Frames)
- **Clean Lanczos4 + anime line-preserving sharpening** from `1344x756` up to `1920x1080` (and `3840x2160` for 4K).
- **Filmic Anime Halation & Soft Anamorphic Bloom**: Smooth wide glow on luminance highlights (> 0.76), tinting warm highlights golden-amber and streetlights soft cream (exact p2/p3 Yostar atmosphere).
- **Unified Moody Cinema Grade**: Deep rich navy-charcoal shadows (no crushed muddy blacks, no washed-out gray), gentle top/bottom atmospheric vignette, subtle chromatic aberration strictly on extreme highlight edges during K06/K07 climax.
- **Living 35mm Anime Film Grain**: Fine, subtle luminance-weighted per-frame grain (never frozen static texture!).

## Deliverables & Mandatory Visual QA Verification
1. Clean modular Python code inside `v10/` (e.g., `v10/depth_cache.py`, `v10/satsuei.py`, `v10/mlynar_v10.py`, `v10/qa_sheets.py`).
2. Rendered, audio-synced videos in `v10/render/`:
   - `v10/render/Mlynar_v10_1080p.mp4` (`1920x1080`, `60 fps`, `1150 frames`, `19.167s`, H.264 high-quality, burned crisp cinema subtitle `"……下雨了。"` at `00:00:08,753 --> 00:00:10,483`, 48 kHz AAC 288k synced to `v4/master/Mandarin.wav`).
   - `v10/render/Mlynar_v10_4K.mp4` (`3840x2160`, `60 fps`, `1150 frames`, `19.167s`, HEVC `hvc1`, soft `mov_text` subtitle track, 48 kHz AAC 288k).
3. Mandatory Visual QA Sheets in `v10/review/` (decoded from the actual finished `Mlynar_v10_1080p.mp4`!):
   - `v10/review/v10_timeline_overview.jpg` — 4x4 grid of 16 key frames covering every shot (`0, 110, 260, 330, 456, 540, 610, 700, 800, 880, 935, 951, 953, 972, 1020, 1100`).
   - `v10/review/v10_closeup_lipsync_strip.jpg` — 3x2 zoomed face crops of K03 at frames `430, 456, 525, 545, 575, 620` proving blink + lip-sync + raindrop quality with zero uncanniness!
   - `v10/review/p1_v8_vs_v10_comparison.jpg` — Side-by-side comparison of `v8/The_Long_Night_1080p.mp4` (left, matching Młynar frames) vs `v10/render/Mlynar_v10_1080p.mp4` (right) across 3 rows (Rain Street, Close-up, Unshone Glory Slash).
4. Inspect ALL 3 QA sheets yourself before finishing! If you spot ANY depth-map edge tearing around Młynar's ears/hair, goofy mouth warping, muddy bloom, or mistimed impact flash, fix it and re-render cleanly.
5. Update `技术日志.md` with a concise `## 2026-12-13 · v10 玛恩纳官方动画级（Yostar 摄影）19 秒样片` section recording architecture, timings, verification checks, and output paths.
