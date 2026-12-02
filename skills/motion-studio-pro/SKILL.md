---
name: motion-studio-pro
description: Professional motion studio upgrade integrating the 20 repos shared by @okapi_fukugyo on X (2026-11-27) — motion design principles, springs, Remotion, Hairline, Anatomy, Anatomy Reveal, Blender, Three.js, physics, post-processing, particles, GSAP, Manim, Lottie, Openverse, librosa, WhisperX and FFmpeg. Use whenever a video, animation, explainer, product reveal, 3D scene or motion graphic needs professional timing/easing, choreography, 3D, effects, beat-sync, subtitles or export — alongside lemo-opuscar and stick-story-animation.
---

# Motion Studio Pro — upgrade from the @okapi_fukugyo 20-repo list

Source: X post by @okapi_fukugyo, pasted by the user 2026-11-27.
Pipeline rule from the post: Skills → Scene → Motion → Sound → Done.

## Upstream agent skills — CLONED 2026-11-27 to ~/workspace/custom-skills/_upstream-motion/
Read the matching upstream SKILL.md IN FULL before using that route (same contract rule as Lemo):
1. /motion-design-skill — LottieFiles/motion-design-skill (256K) — timing, easing, choreography, Disney's 12 principles adapted for screens. WHY/WHAT/HOW first, 8-step motion checklist, personality archetypes (snappy/smooth/bouncy), hierarchy → stagger → overlap.
2. Remotion Skills — remotion-dev/skills (1.9M, 15 sub-skills in skills/skills/) — remotion-best-practices (umbrella), create, markup, studio, render, maps, elements, captions, multimedia, upgrade, etc. Install in a project: `npx skills add remotion-dev/skills` or `npx remotion skills add`.
3. /hairline — lucasmarkes/hairline (12M) — hairline-create (new figure from an idea) + hairline-adopt (existing SVG → figure). Isometric single-stroke SVG figures that answer the pointer, springs not timers, rest pose is the thumbnail. npm: @lucasmarkes/hairline.
4. /anatomy — wheresryan22/anatomy (40M) — a concept explained as a real working machine: detailed interactive isometric SVG/WebGL/3D figures, 40+ parts listed before geometry, four-tone shading, painter's order, live readout from the same model that moves the parts.
5. /anatomy-reveal — annnguyentt/anatomy-reveal-skill (5.7M) — any object from a photo or a name, rebuilt as convex-part geometry, then (1) interactive dissection page and (2) reveal film MP4 30fps, 9:16/4:5/1:1/16:9, 3–60s: tumble-in → macro whip shots → one feature working → explode → snap back, adaptive motion blur. Needs Node 20+, Chrome, ffmpeg, ImageMagick 7.

## Libraries / engines — use per-project, do NOT install globally blind
6. Motion — github.com/motiondivision/motion — spring physics + screen transitions (successor to Framer Motion). npm: motion.
7. Blender — github.com/blender/blender — 3D rigging/character animation. INSTALLED 2026-12-01: Blender 4.2.23 LTS at ~/workspace/tools/blender/blender (official tarball). Verified: headless render produced a 1920×1080 PNG and bpy reports (4, 2, 23). CPU rendering (an EGL_BAD_MATCH warning appears; render still completes). Needs libegl1/libgl1/libgles2 (installed via apt).
8. Three.js — github.com/mrdoob/three.js — 3D scenes + camera techniques (already the Lemo core renderer base).
9. react-three-rapier — github.com/pmndrs/react-three-rapier — real physics in React Three Fiber scenes.
10. react-postprocessing — github.com/pmndrs/react-postprocessing — bloom, bokeh/DOF, film grain/vignette looks.
11. three.quarks — github.com/Alchemist0823/three.quarks — particle trails and effects in Three.js.
12. Tweakpane — github.com/cocopon/tweakpane — live parameter tuning UI while designing a scene.
13. GSAP — github.com/greensock/GSAP — timeline animation, now fully free (incl. plugins). Use for HTML/SVG motion timelines.
14. Remotion — github.com/remotion-dev/remotion — React-to-MP4 video engine (also the Stick Story engine). Free for individuals / teams ≤3.
15. Manim — github.com/ManimCommunity/manim — explainer/math/formula animation. INSTALLED 2026-12-01: Manim Community v0.22.1 in venv ~/workspace/tools/venv-manim (~/workspace/tools/venv-manim/bin/manim). Verified: SquareToCircle rendered at -ql to a valid MP4 (h264, 854×480).
16. Lottie — github.com/airbnb/lottie-web — lightweight vector animation playback (JSON).
17. Openverse API — api.openverse.org/v1/ — free SFX, ambience and music search, no API key. First stop for sound beds before generating audio.
18. librosa — github.com/librosa/librosa — beat detection / onset analysis to sync motion to music. INSTALLED 2026-12-01: librosa 1.0.1 in venv ~/workspace/tools/venv-librosa. Verified: beat_track on the user's DUNE track returned 136.0 BPM (matches the project's measured beat map). The venv carries its own numpy 2.5.5.
19. WhisperX — github.com/m-bain/whisperX — word-level subtitle timing (incl. Japanese). INSTALLED 2026-12-01: whisperx 3.3.1 in venv ~/workspace/tools/venv-whisperx, CPU build (torch 2.8.0+cpu / torchaudio 2.8.0+cpu). Verified: `whisperx --help` runs clean. Version pinned to 3.3.1 on purpose: the latest whisperx pins the CUDA torch 2.8.0 wheel (888 MB), which this VM's egress proxy truncates at ~252 MB, so it cannot be fetched; the 3.3.1 line accepts the CPU torch build. Still prefer existing Kokoro/Whisper timing pipelines for routine subtitles; WhisperX is for word-level alignment. Known wart: pytorch-metric-learning 3.0.4 (metrics-only, unused by transcribe) warns it wants torch>=2.14.
20. FFmpeg — github.com/FFmpeg/FFmpeg — export/convert. INSTALLED: ffmpeg/ffprobe 8.1.2 (verified 2026-11-27).

## VM status (verified 2026-12-01, install run)
- Present: ffmpeg 8.1.2, Node v24.22.1, npm 10.9.4, Python 3.12.3, numpy 1.26.4 (system), git 2.43.
- Blender 4.2.23 LTS: ~/workspace/tools/blender/blender — headless render + bpy verified (CPU only).
- Manim Community v0.22.1: venv ~/workspace/tools/venv-manim — render verified.
- librosa 1.0.1: venv ~/workspace/tools/venv-librosa — beat_track verified (136.0 BPM on the user's DUNE track).
- WhisperX 3.3.1 (CPU torch 2.8.0+cpu): venv ~/workspace/tools/venv-whisperx — CLI verified. See item 19 for why it is pinned.
- ImageMagick 6.9.12-98: installed via apt, `convert` works (verified with `identify`). Ubuntu noble ships NO ImageMagick 7 — there is no `magick` binary; anatomy-reveal asks for IM7, so check before promising that route.
- JS toolkit: ~/workspace/tools/motion-toolkit/ (npm project, all load-verified by node script): motion 14.14.0, three 0.187.0, react/react-dom 19.3.1, @react-three/fiber 9.8.2, @react-three/drei 10.7.9, @react-three/rapier 2.2.0, @react-three/postprocessing 3.2.2, three.quarks 0.18.0, tweakpane 4.0.5, gsap 3.15.1, lottie-web 5.13.0, remotion + @remotion/cli 4.0.548.
- VM quirks learned 2026-12-01: (a) apt only works at usable speed with the egress proxy passed explicitly (-o Acquire::http::Proxy="$http_proxy") and a trimmed source list; the default two-mirror full update stalls. (b) The egress proxy truncates single transfers at ~252 MB — the 888 MB CUDA torch wheel cannot be fetched; use CPU wheels or curl -C - resume loops. (c) /tmp is a 512 MB tmpfs — set TMPDIR to a home-dir path for pip installs with large wheels, or they die with Errno 28.

## Working rules
- Motion first, engine second: decide purpose/emotion/personality + timing/easing (motion-design-skill) BEFORE picking GSAP/Motion/Remotion/Three.
- Springs over timers for interactive/natural motion (Hairline + Motion rule).
- Beat-sync: when music drives cuts, analyse with librosa (or manual beat map) and land cuts/accents on beats.
- Subtitles: word-timed where the format needs it; never guess timing.
- Export is always FFmpeg, verified with ffprobe (duration, resolution, audio) before delivery — same sanity rule as the locked TTS voice.
- Honesty rule: a repo being listed here does not mean its engine runs on this VM. Check the VM status table, test, and report gaps plainly.
