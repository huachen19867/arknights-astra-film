# Phase 1 Task for GPT-6.3-Astra: Core Procedural Anime Engine (`eng/`, `film.py`, `tools/still.py`) & 6 Look-Dev Hero Stills

You are building a 100% pure-code procedural anime short film in Python (`arknights-astra-film`), modeled on the artistic ambition and engineering discipline of `noroi-iwai` (`d:\AI\Codex\Zaqizaba\.references\noroi-iwai`), for the 4-minute Arknights epic described in `docs/director-bible.md` and `docs/music-and-sound-guide.md`.

## Environment & Constraints
- Working directory: `d:\AI\Codex\Zaqizaba\arknights-astra-film`
- Python interpreter: `.\.venv\Scripts\python.exe` (Python 3.12 with `numpy`, `cv2` / `opencv-python-headless`, `PIL`, `scipy`, `imageio_ffmpeg`).
- **Pure-code visual rule**: Do NOT load or blit any `.jpg`/`.png` reference images into rendered frames. The attached `refs/operator_ref_board_12.jpg` (and `refs/operators/*.jpg`) are strictly visual design references for silhouette proportions, hair/outfit geometry, weapon shapes, and color palettes. Every pixel of every frame must be procedurally synthesized in code.
- **Anime Key-Art Craftsmanship**: This is a benchmark of your visual & procedural art direction. Avoid crude geometric placeholders, stick figures, or flat MS-Paint shapes. Use multi-layered cel shading (base fill, directional core shadow, crisp colored rim light, specular highlight), tapered ink outlines, atmospheric depth haze, volumetric light shafts, 3D-projected architecture/particles, painterly dry-brush sumi-e strokes, and cinematic post-processing (bloom, halation, chromatic edge accent, subtle film grain).
- **Performance Budget**: The full film is 5,760 frames (1920x1080, 24 fps). Keep rendering vectorized with `numpy` and `cv2` so each 1920x1080 frame renders in ~0.1–0.4 seconds (never use nested per-pixel Python loops).

## Phase 1 Deliverables (Build and Verify All)
1. **`film.py`**:
   - Master constants: `W=1920, H=1080, FPS=24, BPM=144, FPB=10, BAR_FRAMES=40, TOTAL_BARS=144, TOTAL_FRAMES=5760`.
   - Full `SHOTS` registry for all 28 shots (`S01` through `S28`) matching `docs/director-bible.md` frame ranges exactly (`0..5760`), with shot metadata (act, title, start, end, operators, palette key).
   - Dynamic loader for `shots.s01` .. `shots.s28` (gracefully supporting unimplemented shots during early phases).
   - CLI entry point to render a shot or frame range to MP4 using `imageio_ffmpeg.get_ffmpeg_exe()`.
2. **`eng/` shared procedural engine**:
   - `eng/__init__.py`
   - `eng/palette.py`: Exact color palettes for all 8 Acts and all 12 Operators calibrated against `refs/operator_ref_board_12.jpg`.
   - `eng/camera.py`: `Camera3D` (position, target, fov, roll, shake, 3D->2D projection with depth sorting), easing curves, deterministic RNG helpers.
   - `eng/draw.py`: Vectorized OpenCV/NumPy anime drawing toolkit — anti-aliased polygons (`cv2.LINE_AA`), cel-shaded layered shapes with rim light & hard anime shadow masks, tapered calligraphic / dry-brush ink strokes (`draw_tapered_stroke`, `draw_ink_slash`), diagonal manga split-panel compositor (`MangaLayout`), procedural rain/snow/embers/petals/water-ripples/starfields/originium-crystals.
   - `eng/fx.py`: Multi-scale bloom (`bloom`), volumetric god-rays (`god_rays`), anime impact-frame processor (`impact_frame` for 4-frame B&W/inverted hit-stop), radial speedlines (`speedlines`), filmic finish (`finish`: subtle vignette, halation, gentle chromatic fringe, film grain, sRGB tone curve).
   - `eng/characters.py`: High-craft procedural anime character bust/full-body & signature weapon/arts renderers for the 6 Phase-1 heroes:
     - **Amiya** (rabbit ears, dark jacket, glowing cyan-blue Originium rings, expressive anime eyes reflecting firelight)
     - **Ch'en** (dragon horns, twin-tail navy hair, LGD coat, unsheathed crimson Chi Xiao blade with burning ink arc)
     - **Młynar** (tired aristocratic golden-blond hair, long trenchcoat over suit, newspaper/briefcase motif, blinding white-core golden broadsword wave *Unshone Glory*)
     - **Skadi the Corrupting Heart** (flowing waist-length silver-white hair, crimson-black gothic gown, glowing bioluminescent red/cyan abyssal sea-born aura & coral silhouettes)
     - **Shu** (emerald-jade hair with dragon horns, traditional Yan scholar-farmer flowing cyan-white sleeves, golden rice stalks & dry-brush ink landscape ripples)
     - **Muelsyse** (long pale-blonde/mint-tinted hair, translucent water-clone refraction silhouettes, rainbow prism droplets)
3. **`tools/still.py`**:
   - CLI QA tool (`--shot S03 --t 0.5 --out ...`, `--strip S07 --n 6 --out ...`, `--lookdev` to render all 6 Phase-1 hero frames + a 3x2 labeled contact sheet `out/lookdev/lookdev_6_sheet.jpg`).
4. **6 Hero Look-Dev Shots** (full animated `render(f, n)` implementations, ready for both stills and motion):
   - `shots/s03.py` (Act 1, `320–480`): Amiya lifting her gaze in Chernobog embers, cyan-blue Originium rings igniting, fiery city reflected in her eyes.
   - `shots/s07.py` (Act 2, `960–1120`): Ch'en dashing through Lungmen rainstorm with a blazing crimson dry-brush Chi Xiao ink slash steaming the rain.
   - `shots/s12.py` (Act 3, `1760–1920`): Młynar's 4-frame B&W impact flash (frames 0–3 of shot) bursting into a sweeping low-angle 3D golden sword-wave *Unshone Glory* parting the Kazimierz rain and shattering neon billboards.
   - `shots/s17.py` (Act 4, `2560–2880`): Skadi the Corrupting Heart singing amid bioluminescent abyssal blue tides and crimson painterly fluid waves.
   - `shots/s19.py` (Act 5, `3120–3440`): Shu standing on the Yan rice-field ridge as dry-brush cyan-green sumi-e ink & golden wheat waves sweep life across parched earth.
   - `shots/s22.py` (Act 6, `3920–4320`): *Lone Trail* — a pure-white orbital pillar piercing Terra's false sky dome, shattering it into thousands of 3D glass shards to reveal the real starry cosmos.

## Verification Before Finishing
- Run `.\.venv\Scripts\python.exe tools\still.py --lookdev` to render all 6 hero stills (`out/lookdev/s03.png`, `s07.png`, `s12.png`, `s17.png`, `s19.png`, `s22.png`) and `out/lookdev/lookdev_6_sheet.jpg`.
- Print the render time per 1080p frame for each of the 6 shots.
- Do NOT leave broken imports or syntax errors. Report a concise summary of files created and frame render times.
