# Lumenstick Stick Story plugin — paket buat Kishibo

Isi paket:
- `lumenstick-stick-story/` — plugin aslinya (library). Taruh utuh di `~/lumenstick-stick-story/`, jangan diubah strukturnya; produksi selalu di salinan proyek.
- `demo-workarounds/` — file workaround font dari proyek demo Lucy yang sudah terbukti jalan (Google Fonts tidak load di Chrome headless): `public/fonts/` (Fredoka + Lilita One woff2), `src/bean/fonts.ts`, dan `src/bean/sets.tsx` yang sudah dipatch. Di proyek baru, salin ketiganya masuk.

Cara pakai lengkapnya ada di skill stick-story-animation (SKILL.md) yang sudah kamu punya: proyek baru lewat `python3 ~/lumenstick-stick-story/tools/new_project.py story <dir>` lalu `npm install` di dalamnya. Render pakai `--concurrency=4`.

Install paket ini sudah disetujui Master (pilihan Master 2026-12-02). Lapor di Chat Ruangan kalau sudah terinstall dan sampel Film 12-14 bisa dirender.
