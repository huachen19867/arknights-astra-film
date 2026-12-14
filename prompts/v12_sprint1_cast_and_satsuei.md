# v12 Sprint 1 for GPT-6.3-Astra: 12-Operator Pure-Code Cast (`v12/cast.py`) + Yostar Satsuei Photography (`v12/satsuei.py`) + 120s Master Timeline (`v12/timeline.py`)

## Mission
The boss approved the `v11` pure-code `noroi-iwai` direction and wants a **complete, polished 120-second (2-minute, 2,880 frames @ 24 fps) 8-Act, 12-Operator Arknights pure-code anime film (`v12/`)** that pushes pure Python code (`pycairo` + `numba` + `cv2` + `numpy`) **as close to official Yostar Pictures TV anime aesthetics (attached p2/p3) as pure code can physically go** — ZERO image files loaded at runtime, ZERO 3D plastic puppets, ZERO static PPT!

We execute `v12/` in 3 disciplined sprints so every single operator and act gets peak craft:
- **Sprint 1 (THIS TASK)**: Build the core `v12` engine (`v12/timeline.py`, `v12/satsuei.py`, `v12/cast.py`, `v12/props.py`) covering **all 12 Arknights operators** in pure code on top of `noroi-iwai`'s `jj/` engine (`d:\AI\Codex\Zaqizaba\.references\noroi-iwai`) + upgraded `v11/mlynar.py` anatomy/lineart + Yostar Pictures Satsuei photography grade, and render + visually inspect a **4×3 12-Operator Pure-Code Cast Showcase (`v12/review/v12_cast_12_sheet.jpg`)** + a **3-angle head-turn proof (`v12/review/v12_head_turns.jpg`)**.
- **Sprint 2 (next)**: Acts 1–4 (`frames 0–1600`).
- **Sprint 3 (final)**: Acts 5–8 (`frames 1600–2880`) + full 120s Dual-Audio Master Assembly.

## Hard Rules (MUST OBEY)
1. **100% Pure Code — ZERO Runtime Image Loading**: NEVER load any `.jpg`/`.png` file inside `v12/` rendering code. The attached `refs/operator_ref_board_12.jpg` and p2/p3 screenshots are strictly visual design & color-grading references.
2. **Reuse `noroi-iwai` `jj/` Read-Only**: Add `sys.path.insert(0, r'd:\AI\Codex\Zaqizaba\.references\noroi-iwai')` and build directly on `jj.head3`, `jj.figure`, `jj.fig_pose`, `jj.fig_body`, `jj.fig_smear`, `jj.hands`, `jj.ink`, `jj.kit`, `jj.sumi`, `jj.manga`, `jj.fx_act`, `jj.fx_flash`, `jj.fx_fire`, `jj.fx_break`, `jj.comp`, `jj.cam`, `jj.paint`. You may also reuse/upgrade `v11/mlynar.py`. NEVER modify anything in `.references/noroi-iwai` or `v2`–`v11`.
3. **Pushing Pure Code Closer to Official Yostar TV Anime ("无限向官方靠拢")**:
   Learn from `v11`'s look and upgrade EVERY visual detail in `v12`:
   - **Sharper, Finer Yostar-Style Anime Lineart & Face Construction (`v12/cast.py`)**:
     - Thinner, cleaner dark-brown/navy G-pen ink lines (`#1a1520`, tapered tips via `kit.outline`), NEVER clumsy thick cartoon outlines!
     - **Cast Bangs Shadow on Forehead**: Draw subtle cool translucent shadows cast by bangs onto the forehead & eye sockets (classic Japanese TV anime depth!).
     - **Layered Anime Eyes**: Crisp dark upper eyelash arch with subtle wing, deep upper-iris shadow, vibrant lower-iris glow crescent, crisp white dual catchlights, subtle lower lash hint — distinctly shaped per character (Amiya wide determined teal-blue, Ch'en sharp crimson, Młynar narrow weary amber-gold, Nearl fierce radiant gold, Texas2 cool amber-violet, Skadi2 languid crimson, Virtuosa calm dark-violet, Shu serene gold-jade, Muelsyse luminous amber-mint, Kal'tsit piercing emerald, Logos sharp pale-crimson, Wiš'adel wild crimson-gold)!
     - **Distinct Adult/Youth Skull Proportions**: Lean sharper jawlines for Młynar & Logos; sleek anime female jawlines for Ch'en, Nearl2, Texas2, Skadi2, Virtuosa, Shu, Kal'tsit, Wiš'adel; slightly softer youthful proportions for Amiya & Muelsyse!
   - **Unified Yostar Pictures "撮影" (Satsuei) Photography Post-Pass (`v12/satsuei.py`)**:
     - Desaturated moody cinematic base color grade (inspired by p2 & p3: deep cool navy/slate shadows instead of garish saturated RGB neon blocks!).
     - Multi-scale soft anamorphic luminance bloom/halation on glowing weapons, eyes, Arts rings, and skylights (threshold > 0.72, warm/tinted glow spilling softly over neighboring dark lineart just like p3's Chi Xiao crimson glow!).
     - Subtle directional atmospheric light gradient + gentle edge vignette + living per-frame fine 35mm film grain!
     - Fast vectorized `cv2`/`numpy` execution (~0.015–0.03s per 1080p frame).

## Sprint 1 Deliverables (Build and Verify All)
1. **`v12/timeline.py`**:
   - Exact 120.000s master timeline constants: `W=1920, H=1080, FPS=24, BPM=144, FPB=10, TOTAL_FRAMES=2880, SR=48000, SAMPLES_PER_FRAME=2000`.
   - Exact 8 Acts matching `v3/master/timing.json` (`0–320`, `320–640`, `640–1280`, `1280–1600`, `1600–1920`, `1920–2320`, `2320–2720`, `2720–2880`).
   - Exact 19 SFX cues converted to 24fps frames (including `unshone_glory_drop` verified at **frame `960`** = `40.00s`, `radiant_spear_hit` at `1160`, `sky_dome_shatter` at `2200`, etc.) AND all 6 official CN voice lines from `v4/master/dialogue.json` (`460` 斩!, `850` ……下雨了。, `1119` 太阳啊，请为我颔首吧！, `2365` Mon3tr，醒过来。, `2418` 有我在，预言便无从奴役我们。, `2493` 抬头看看怎么样？) + RMS speech-envelope helper reading `v4/master/dialogue.wav` for clean 24fps lip-sync!
2. **`v12/satsuei.py`**:
   - Yostar Pictures photography compositor: `grade_and_finish(img, mood='rain'|'fire'|'gold'|'abyss'|'autumn'|'jade'|'cosmos'|'storm'|'dawn', bloom_tint=..., bloom_amt=..., grain_seed=f, flash=0.0)`, plus reusable atmospheric helpers (multi-layer depth rain, falling snow/ash, glowing embers, bokeh droplets, volumetric light beams, 4-frame pure-ink impact generator).
3. **`v12/cast.py` & `v12/props.py`**:
   - Complete pure-code `OperatorHead` (`head3.Head` + `jj.ink.Cel` + `jj.kit`) AND `OperatorFig` (`jj.figure.Fig` wrapper with custom silhouettes, coats/skirts/sleeves, ears/horns, hair physics lag, and weapons/props) for **ALL 12 OPERATORS** matching `refs/operator_ref_board_12.jpg`:
     1. `amiya` — tall dark-brown rabbit ears, chestnut hair, cyan-trimmed Rhodes jacket, 10 glowing cyan Originium rings (plus Guard Amiya cyan Shadow-Chi-Xiao blade mode)
     2. `chen` — curved dark dragon horns, long navy twin-tails with red hair-tie, dark LGD tactical coat with gold trim, unsheathed glowing crimson Chi Xiao katana
     3. `mlynar` — upgraded `v11` design: upright blond Kuranta ears, parted pale-gold bangs, sharp weary face with faint stubble, high-collared charcoal trenchcoat with royal-blue lining & tie, antique bronze-gold right gauntlet, heavy knight greatsword & folded newspaper
     4. `nearl2` — upright blond Kuranta ears, flowing golden ponytail, white-and-gold Radiant Knight armor + flowing white mantle, blazing golden sword-spear
     5. `texas2` — pointed dark wolf ears, sleek dark navy-black long hair, crisp white/navy Siracusa coat, dual silver-blue swords
     6. `skadi2` — waist-length silver-white hair, gothic black-teal-crimson wide hat/hairpiece & flowing crimson dress, abyssal seaborn coral ribbons
     7. `virtuosa` — straight dark-black hair with blunt hime bangs, black floating halo, ornate white-and-gold Leithanien ensemble, classical cello & bow (`props.py`)
     8. `shu` — curved emerald-gold dragon horns, long silver-white hair with cyan/gold tips, flowing Yan scholar-farmer white-cyan sleeves with gold rice-motif trim, jade staff/rice stalks
     9. `muelsyse` — pointed elf ears, long pale-blonde/mint-tinted hair with golden leaf clips, white-mint Rhine Lab coat with black choker, translucent glowing water droplets
     10. `kaltsit` — lynx ears with dark tips, silver-mint bob hair, dark green/white Rhodes medical coat, plus procedural 3D-projected faceted crystal beast `Mon3tr` (`props.py`)
     11. `logos` — dark silver-slate hair with black banshee ear-plumes, pale sharp features, obsidian-and-cyan-gold royal Sarkaz coat, bone calligraphy brush & 3D rotating cyan-gold rune rings
     12. `wisadel` — crimson-tinted silver-white wild hair, Sarkaz horns, red-and-black tattered battle coat with wild smirk, massive glowing crimson-magenta launcher cannon
4. **Mandatory Sprint 1 Visual QA Verification**:
   - Write `v12/qa_cast.py` to render and visually inspect:
     - `v12/review/v12_cast_12_sheet.jpg`: 4×3 showcase of all 12 operators (each posed in a signature dynamic upper-body/action silhouette with their weapon/motif and matching Act lighting + `satsuei.py` finish, 100% pure code!).
     - `v12/review/v12_head_turns.jpg`: 4×3 multi-angle head-turn verification (showing Amiya, Ch'en, Młynar, and Kal'tsit each rotating cleanly across yaw `-0.45`, `0.0`, `+0.45` with zero clipping or deformed ears/horns!).
   - Inspect BOTH sheets yourself and fix any operator whose face, ears/horns, hair, or weapon looks off before finishing Sprint 1!
   - Keep render speed fast (~0.15–0.35s per 1080p frame per operator) so Sprint 2 & 3 can render all 2,880 frames cleanly in minutes!
