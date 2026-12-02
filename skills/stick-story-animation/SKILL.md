---
name: stick-story-animation
description: Make a long-form 16:9 stick-figure story video (business, tech, history, "what if", "how X became Y") with the Lumenstick Stick Story plugin — bean-shaped stick figures (big round heads, dot eyes, outfits drawn on) in detailed flat sets, a new shot every ~3 s with slow push-ins, props and labels that tell the story, word-pop title cards, generated music + SFX, two thumbnails and post text. Use when the user asks for a stick story / stick figure story video, a faceless YouTube story video in this style, or wants to continue a Stick Story project. Not for Lemo-Opuscar styles (use lemo-opuscar) and not for vertical stick-figure village stories in the Pak Karta / Capsule Village style.
---

# Stick Story Animation (Lumenstick plugin)

The plugin is **Lumenstick Stick Story v1.0.0** ("lumenstick-stick-story", MIT, Lumenstick Studio), installed by the user on 2026-11-24 from `Stick-Story-Animation__1_1_nijo.plugin`. It is a Remotion (React/TypeScript) production kit plus Python audio/timing tools — characters, sets and props are drawn in code (`Bean.tsx` / `sets.tsx` / `props.tsx`), there are no image assets to generate.

## Library

- **Plugin root (library): `~/lumenstick-stick-story/`** — keep its structure intact; the kit inside is read-only, productions happen in project copies.
- **Contract first (mandatory, like the Lemo pipeline rule):** before any production, read IN FULL:
  - `~/lumenstick-stick-story/skills/stick-story-animation/SKILL.md` — the workflow (intake → project → voice/timing → shots_spec → QA sampler → sound → render → thumbnails/post text).
  - `~/lumenstick-stick-story/tools/STANDARDS.md` — finishing rules (voice follows picture timing, mix at −14 LUFS / −1 dBFS, no burned captions on 16:9 — SRT for YouTube CC instead, two thumbnails, content rules: original stories only, no real living people as characters, no brand logos, fact-check true claims).
  - `~/lumenstick-stick-story/skills/animation-setup/SKILL.md` when setting up or repairing the environment.
- **New project:** `python3 ~/lumenstick-stick-story/tools/new_project.py story <project-dir>` then `npm install` inside it. The whole video is `work/shots_spec.py`; `work/build_shots.py` turns it + `work/words.json` into `src/bean/shots.json`.
- **Verified demo project:** `~/workspace/stick-story-demo/` — the kit's own 30 s "Maya" toy-company demo, fully rendered (see its `out/`). Use it as the reference for a working pipeline before starting a new story.

## Environment notes (this VM, verified 2026-11-24)

- Node v24.22.1, npm 10.9.4, Python 3.12.3, ffmpeg 8.1.2 — `tools/doctor.py` passes except `edge-tts` and `faster-whisper` (pip requirements; only needed for script-only TTS intake / Whisper word timing — NOT needed when a voice + words.json are supplied). Installing them via pip hits the Debian-numpy conflict; use `--break-system-packages --ignore-installed` if ever needed.
- **Google Fonts do NOT load in Remotion's headless Chrome on this VM** (`ERR_SSL_PROTOCOL_ERROR` to fonts.gstatic.com — Chromium ignores the proxy env vars; curl/node fetch work fine). Workaround, already applied in the demo project and REQUIRED in every new project: download Fredoka 500/600/700 + Lilita One 400 woff2 (latin) into `public/fonts/`, add `src/bean/fonts.ts` (FontFace + `staticFile` + delayRender loader exporting `HAND`/`TITLE`), and patch `src/bean/sets.tsx` to import `HAND, TITLE` from `./fonts` instead of `@remotion/google-fonts`. Copy both from `~/workspace/stick-story-demo/` (sets.tsx there is CRLF — patch with python, not exact-text edit).
- `work/sheet.py` (QA contact sheets) needs `cv2`: installed system-wide via `pip3 install --break-system-packages --ignore-installed opencv-python-headless` (this also upgraded system numpy → 2.5.5 and scipy → 1.18.1; the pair is consistent and the audio engine runs on it). Its output is `<prefix>_00.jpg`, `<prefix>_01.jpg`, … (the second argument is a prefix, not a folder).
- **Render concurrency max is 4** on this VM (Remotion validates against reported cores; the plugin SKILL.md's `--concurrency=8` fails here). Use `--concurrency=4`.
- First render in a project downloads Remotion's headless Chrome (~1 min); stills then render in ~10 s.
- Demo timings (30.24 s video, 907 frames): npm install ~66 s, CastSheet still ~11 s, StorySampler (33 frames @0.4 scale) ~9 s, audio.py ~10 s, **full 1080p render 4 min 52 s at `--concurrency=4`** (≈10 s of finished video per minute of rendering — a 5-minute film would take roughly 50 min here). Final demo loudness measured −14.2 LUFS / −0.9 dBTP.
- The SKILL.md final-sheet one-liner (`-ss 3` + `fps=1/11` + `tile=4x6`) yields only ~2 frames on a 30 s video; for a real final contact sheet use `fps=1/3, tile=5x2` (10 frames) on short videos.

## Rules carried from the user's standing orders

- Sample first for the user's verdict on new stories/styles; don't build a full long-form film before approval.
- Verify with ffprobe + view the QA/final contact sheets yourself before calling anything done; report failures honestly.
- Post nothing anywhere unless the user orders it.

## Motion Studio Pro upgrade (2026-11-27, from @okapi_fukugyo's 20-repo list)
Apply ~/workspace/custom-skills/motion-studio-pro/SKILL.md on top of this skill: Remotion best-practices sub-skills (remotion-dev/skills, cloned at ~/workspace/custom-skills/_upstream-motion/skills/) for markup/render/captions, motion-design choreography (hierarchy → stagger → overlap, anticipation, follow-through) for shot entrances, librosa beat-sync for music/SFX accents, Openverse for free SFX, WhisperX-grade word timing for captions where needed, FFmpeg/ffprobe verification before delivery.
