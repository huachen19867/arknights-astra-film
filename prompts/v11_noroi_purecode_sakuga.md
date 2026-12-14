# v11 Benchmark Task for GPT-6.3-Astra: 100% Pure-Code 24fps Sakuga Anime (`noroi-iwai` Engine Architecture)

## Purpose of This Benchmark
The boss is explicitly benchmarking **GPT-6.3-Astra's true capability ceiling for pure-code anime generation**:
- `v6–v8` proved raw ModernGL 3D-shaded humanoid meshes hit an uncanny "plastic 3D doll" wall.
- `v9–v10` proved static 2D keyframe plates with depth parallax hit a "glorified PPT slideshow" wall.
- Now we test the **true `noroi-iwai` paradigm**: **100% pure Python code (`pycairo` + `numba` + `cv2` + `numpy`), ZERO image files loaded at runtime, ZERO 3D plastic shading, ZERO static PPT!**

The full reference engine `d:\AI\Codex\Zaqizaba\.references\noroi-iwai\jj\` is already installed in this workspace, and `pycairo 1.29.2` + `numba 0.68.1` + `cv2` + `scipy` + `imageio_ffmpeg` are ALREADY installed and verified in `.\.venv\Scripts\python.exe`!

## Hard Rules (MUST OBEY)
1. **100% Pure Code — ZERO Image Blitting**: Do NOT load ANY `.jpg`/`.png` file (`refs/`, `v10/plates/`, `refs/local/`, etc.) inside `v11/` rendering code. The attached `refs/operators/03_mlynar.jpg` is ONLY for your visual reference to design Młynar's proportions, ears, hair spikes, coat, royal-blue tie, ornate bronze-gold right gauntlet, and greatsword in code.
2. **Reuse `noroi-iwai`'s `jj/` Engine Directly (Read-Only)**:
   - Add `sys.path.insert(0, r'd:\AI\Codex\Zaqizaba\.references\noroi-iwai')` and reuse `jj.head3`, `jj.figure`, `jj.fig_pose`, `jj.fig_body`, `jj.fig_smear`, `jj.hands`, `jj.ink`, `jj.kit`, `jj.sumi`, `jj.manga`, `jj.fx_act`, `jj.fx_flash`, `jj.fx_fire`, `jj.fx_break`, `jj.fig_street`, `jj.comp`, `jj.cam`, `jj.paint`.
   - NEVER modify or write inside `d:\AI\Codex\Zaqizaba\.references\noroi-iwai`. Keep all new files strictly inside `d:\AI\Codex\Zaqizaba\arknights-astra-film\v11\`.
   - Study `d:\AI\Codex\Zaqizaba\.references\noroi-iwai\chars\nanami.py` (blond suited anime man with tie & heavy blade!) and `d:\AI\Codex\Zaqizaba\.references\noroi-iwai\shots\d4.py` (Black Flash 24fps sakuga cut!) before writing `v11/` so you inherit the exact crisp G-pen lineart, flat 2-tone cel shading, colored rim light, smear frames, and high-contrast graphic style!
3. **ZERO PPT — Genuine Continuous 24fps Articulated Animation**:
   - Every single cut MUST have real frame-to-frame articulated skeletal/head/cloth/weapon/camera motion (walking stride, head yaw/pitch rotation via `head3.Head`, hands folding & tossing a 3D-projected newspaper, boot stomp + ground cracks, coiled sword-draw stance, swept-limb `fig_smear` slash, shattering neon shards).
   - Never hold a frozen pose with only a 2D zoom for multiple seconds!
4. **Do not modify or delete `v2`–`v10` or `out/`**.

## Target Specification & Audio Lock
- **Resolution & Frame Rate**: `1920x1080`, **`24 fps`**, **`460 frames`** (`19.167 seconds` exact!).
- **Exact Audio Sync**: Slice `v4/master/Mandarin.wav` (48 kHz stereo) from `start_sample = 1600 * 800 = 1280000` to `end_sample = 2750 * 800 = 2200000` (`920,000 samples` = exact `2,000 samples/frame` @ 24 fps!).
- **Exact Beat Landmarks (at 24 fps)**:
  - Voice line `"……下雨了。"` (`8.753s – 10.483s`): frames **`210 – 252`** (burned clean white cinema subtitle with thin dark outline at `00:00:08,753 --> 00:00:10,483`).
  - Raindrop dead-stop silence right before climax: frames **`378 – 379`**.
  - **4-Frame Pure-Ink B&W Sakuga Impact Flash**: frames **`380 – 383`** (`15.833s`, exact 0-offset lock with `v4/master/Mandarin.wav` explosion beat!).

## Architecture to Build in `v11/`
1. **`v11/mlynar.py`** — Pure-code Arknights Młynar character module built on `jj.head3.Head` + `jj.figure.Fig`:
   - **`MlynarHead` (`head3.Head` + `jj.ink.Cel` + `jj.kit`)**:
     - Sharp aristocratic angular jaw profile (`a`, `f`, `b` tuned for lean adult male, NOT chibi/round!).
     - Upright Kuranta horse ears positioned cleanly on the 3D skull with pale inner fur tufts that foreshorten properly with `yaw`/`pitch`/`roll`!
     - Layered pale-gold parted bangs & shoulder-length back hair built with `kit.spike` + `kit.outline` that sway with head angular velocity!
     - Tired, piercing amber-gold anime eyes (crisp dark upper lash line, flat golden iris with hot rim highlight, subtle weary lower eyelid crease) + brows + nose shadow + cel-shaded mouth driven by `open` parameter!
     - High charcoal-black trenchcoat collar with crisp gold trim & royal-blue tie below the neck.
   - **`MlynarFig` (wrapping `jj.figure.Fig`)**:
     - Custom tall lean male proportions + charcoal-black long trenchcoat with fluttering royal-blue inner lining + gold shoulder/collar trim + antique bronze-gold right forearm vambrace + black gloves + dynamic 3D-projected folded newspaper prop & heavy straight silver-gold knight greatsword anchored to his hand/wrist!
     - Rendered purely as crisp **hand-inked 2D cel** (`clean_closed` contours, tapered G-pen `kit.outline`, flat 2-tone cel shadows, sharp colored rim lighting — cool slate-blue rainlight or blazing gold Arts rim!).
2. **`v11/unshone_glory.py`** — 9-Cut Continuous 24fps Sakuga Sequence (`460 frames`):
   - **Cut 1 (`0–89`, 3.75s) — Rainy Kazimierz Avenue Walk**: Adapted `jj.fig_street` dark gothic-modern Kazimierz boulevard with glowing pale-gold/cyan commercial billboards & wet street reflections; full-body `MlynarFig` striding steadily toward a low-angle tracking 3D camera while holding his open newspaper; animated rain streaks, puddle splashes under his boots, coat tails & hair trailing physically behind each step.
   - **Cut 2 (`90–143`, 2.25s) — Diagonal Manga Split-Panel Ambush (`jj.manga`)**: High-style 2-to-3 diagonal manga panels with crisp ink gutters & screentone! Panel 1: dark silhouettes of Armorless Union assassins leaping across rain-slicked rooftops loosing black arrows; Panel 2: razor-sharp close-up strip of Młynar's golden eyes glancing coldly sideways over the damp newspaper edge; Panel 3: `jj.hands` / custom gloved fingers crisply folding the wet newspaper in half!
   - **Cut 3 (`144–259`, 4.83s) [Voice `"……下雨了。"` at `210–252`] — Live 3D-Constructed 2D Inked Head Turn (`MlynarHead`)**: Smooth orbiting camera + continuous real `yaw`/`pitch`/`roll` turn of `MlynarHead` (looking down at paper → reacting to rain/ambush → lifting his chin calmly into the pouring rain), hair clumps lagging behind the turn, rain streaks & cold slate shadow vs sharp warm golden rim light, natural 2D blink, and crisp cel mouth movement locked to the RMS speech envelope of `"……下雨了。"` (`210–252`)!
   - **Cut 4 (`260–307`, 2.00s) — Paper Toss, Boot Stomp & Coiled Stance**: Dynamic Dutch-angle low camera (`d4.py` Cut B energy!). Młynar releases the folded newspaper so it tumbles past the camera in 3D space; his boot slams into the wet asphalt (`fx_act.ground_crack` + radial water splash + damped camera shake!), his entire 3D skeleton twists into a deep coiled greatsword-draw pose (`seq` keyframes on twos), dark coat flaring wide behind him as blazing golden sparks & dry-brush `sumi` energy arcs ignite along his bronze-gold gauntlet!
   - **Cut 5 (`308–351`, 1.83s) — Lunge & Draw Smear**: Explosive low-angle forward lunge drawing the heavy knight greatsword out in a wide foreshortened arc with real `fig_smear.limb_smear` + `after_limb` dry-brush ink ghosts + zooming rain speedlines!
   - **Cut 6 (`352–379`, 1.17s) — Extreme Eye & Frozen Raindrops (Time-Stop)**: Tight sakuga close-up of `MlynarHead`'s left eye igniting with incandescent white-gold Arts light while crisp vector raindrops across foreground and midground physically decelerate to **complete frozen suspension (`368–379`)**, ending in tense silence right at `378–379`!
   - **Cut 7 (`380–383`, 4 frames @ 24 fps) — 4 Pure-Ink B&W Sakuga Impact Drawings**:
     - `380`: Stark white frame + pitch-black full-body Młynar silhouette & colossal diagonal blade wedge!
     - `381`: Pitch-black frame + blinding white & blazing gold dry-brush `sumi` cleave rift + fractured ink city wireframe!
     - `382`: Inverted stark white/gold manga impact drawing with radial ink speedlines & greatsword tip lunging toward lens!
     - `383`: High-contrast obsidian & incandescent gold burst snap!
   - **Cut 8 (`384–425`, 1.75s) — CLIMAX: 《未照耀的荣光》 Full-Body Sweeping Golden Cleave!** Full-body `MlynarFig` executing a massive sweeping diagonal greatsword cleave across a low-angle orbiting 3D camera, unleashing layered pure-white-core + blazing-gold dry-brush `sumi` crescent waves, `fx_break` shattering distant neon commercial billboards into flying shards, shockwave ring passing the lens, and billowing golden steam!
   - **Cut 9 (`426–459`, 1.42s) — Storm-Parted Golden Aftermath**: Low-angle pull-back as Młynar settles into his iconic sword-lowered silhouette with coat & hair gently billowing, dark storm clouds splitting open into a towering cel-shaded golden pillar of sunlight reflected on the wet avenue, fading smoothly to black on frames `450–459`.
3. **`v11/render_v11.py`** — Multi-process / fast renderer + FFmpeg muxer + QA sheet generator:
   - Cache static background plates in `v11/cache/` just like `noroi-iwai` (`d4.py`) so rendering 460 frames finishes quickly (use `multiprocessing` across CPU cores if helpful!).
   - Output `v11/render/Mlynar_v11_purecode_1080p.mp4` (`1920x1080`, `24 fps`, `460 frames`, `19.167s`, H.264 high-quality, synced with 0-sample-offset to `v4/master/Mandarin.wav` slice + burned clean cinema subtitle `"……下雨了。"`).

## Mandatory Visual & Anti-PPT QA (Inspect EVERY Sheet Before Finishing!)
Decode directly from the finished `v11/render/Mlynar_v11_purecode_1080p.mp4` and generate:
1. `v11/review/v11_overview_16.jpg` — 4x4 grid of 16 key frames across all 9 cuts (e.g. `20, 60, 105, 130, 175, 222, 272, 295, 325, 345, 368, 380, 382, 392, 412, 442`).
2. `v11/review/v11_motion_proof_strips.jpg` — **4x4 Anti-PPT Motion Proof Sheet**:
   - Row 1 (Walk stride): frames `20, 26, 32, 38`
   - Row 2 (Live 3D-to-2D head turn & talk): frames `175, 195, 218, 240`
   - Row 3 (Paper toss, stomp coil & draw smear): frames `272, 286, 315, 336`
   - Row 4 (B&W impact & golden greatsword cleave): frames `380, 382, 388, 404`
3. `v11/review/v11_benchmark_quad.jpg` — 2x2 benchmark comparison across all 4 Astra paradigms (`out/lookdev/s12.png`, `v8` p1 Młynar slash, `v10` Yostar plate 2.5D slash, and `v11` pure-code `noroi-iwai` 24fps sakuga slash!).
4. **MANDATORY SELF-CRITIQUE**: Visually inspect `v11_overview_16.jpg` and `v11_motion_proof_strips.jpg`! If Młynar's face/ears look deformed, if any cut looks static, if lines look messy/pixelated, or if the sword/coat clips badly, fix it and re-render until it genuinely stands proud next to `noroi-iwai`!
5. Update `技术日志.md` (and `v11/README.md`) with exact frame count, render time, audio sync verification, and honest assessment of what `v11` achieved vs remaining pure-code limits.
