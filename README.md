# Obsidian Assembler v1

Christopher's own video editor, built from Astra's editing playbook
(`OBSIDIAN-EDITING-PLAYBOOK.md`). Takes a package directory, renders a
preview MP4 + chapters + QC report. $0, local, no uploads.

## Run

```bash
python3 ~/workspace/assembler/assembler.py PACKAGE_DIR --out OUT_DIR \
  [--title "How I Make AI Anime Fights That Actually Look Real"]
```

Outputs in OUT_DIR: `<title>.mp4`, `chapters.txt`, `segments.json`,
`qc-report.md/.json`, `contact-sheet.jpg`, `work/` intermediates.

## Package format expected

```
package/
  narration/NN_name.wav + manifest.json   (durations, passages, text)
  avatar/a1_intro.mp4 a2_secret.mp4 a3_close.mp4
  fight-clips/doom-clip1.mp4 ... doom-clip5.mp4
  promos/promo-discord-clip.mp4 promo-patreon-clip.mp4
  refs/f11-start-frame*.jpg f9-clean-end-frame.jpg f10-face-off*.jpg
       f7-obsidian* f2-gear-monk* f6-clawed* f4-shield* f5-thunder*
       clip4-start-frame.jpg clip5-start-frame.jpg
  original-reference.mp4                  (reveal compare, optional)
  script*.md, astra-brief-v2.md, description-draft.md, thumbnail/  (reference)
```

Section order is fixed to the tutorial blueprint (hook → avatar intro →
VO sections → avatar secret → VO → finished fight → reveal → avatar close
with correction → AI Unfiltered transition → Discord promo → Patreon promo).
Cue plans (visual + prompt panel + label per cue) live in `cue_plan()` in
assembler.py; cue lengths are proportional to narration passage word counts,
so narration drives section lengths — no silence padding.

## Playbook rules implemented

- Design tokens: base/raised/dock, primary/secondary/muted, cyan/blue/rules,
  step accents (§3).
- Geometry scaled 2/3 from 1920×1080 design to 1280×720 output (§3):
  host-plus-example presenter right with cyan frame, compare panels
  561×373 with labels, house margins for copy.
- Prompt panels: masked lines, accumulating highlight (spoken lines stay
  visible dimmed, active line highlighted, upcoming muted), 4-line scroll
  window, honest footer "Prompt structure used for this recreation" (§4).
- Pacing: visual cue change every passage (~3–15s), panel ease-in entry,
  narration clock drives cuts, zero removed speech frames (§2).
- Sound: high-pass 70Hz, loudnorm segment target −19 LUFS (lands ~−16 final after stereo duplication) / −1.5 dBTP
  limiter (playbook fresh-mix target §5; brief's ~−21 noted as deviation —
  fight native audio 3 LU under voice), 48kHz stereo AAC 192k.
- Export: H.264 yuv420p CRF19 veryfast, 30fps, faststart (§7 spirit;
  playbook master CRF17.7 — v1 uses 19 for speed).
- QC: ffprobe streams/duration/size, silencedetect −45dB >1s, ebur128
  loudness/peak, 12-frame contact sheet, chapters from actual starts (§6).
- Decision rules: full action for fight, labeled compare for reveal,
  exact prompt + active field for teaching, one promo destination at a
  time, Discord before Patreon with transition card (§8).
- Christopher's rules: chain method taught, heroes vs Doom, avatar seen
  only intro/secret/close, correction lower-third at close, avatar promos
  only, no newsletter promo, no fake UI, reveal wording only in section 12.

## Deferred / gaps vs Astra

- Fonts: playbook Barlow Condensed / Space Grotesk / DM Sans / DM Mono are
  NOT installed locally; v1 substitutes DejaVu Sans / DejaVu Sans Mono.
  Install the real fonts to match Astra typography.
- No word-level transcription/cue timing (cues are passage-proportional,
  not stressed-word aligned §2.1–2.2).
- No cyan wipe/dissolve transitions between sections (hard cuts; playbook
  83 zero / 13 wipe / 3 dissolve §4). Panel entry is a simple ease, no
  masked line-write animation, no underline-on-stressed-word.
- No teaching dock layout, chapter cards, hook gradient stamp, promo logo
  lockups (§3–4 recipes simplified to title cards + labels).
- No music bed/ducking, room-tone handling, de-esser/compressor chain
  beyond high-pass + loudnorm (§5).
- No avatar mouth-preservation QC patch comparison, black/freeze detect
  in QC report yet (§6 partial).
- Cue plans are hand-authored per package format, not inferred from an
  arbitrary script/brief yet.

## v2 (Dec 14, 2026 — side-by-side round 2)
Fixes 1–7 from COMPARISON-ROUND1.md applied: real playbook fonts from
`fonts/` (Barlow Condensed / Space Grotesk / DM Sans / DM Mono), teaching
dock (framed visual + prompt column + counter + progress), avatar-left
full-height + promo cards, xfade wipe/dissolve between cues and segments,
dedicated correction card (final 8s of close), side-by-side reveal kept
with counter chrome, teal-only highlights, hook lower-third stamp.
Final encode veryfast CRF21; loudness lands ~-15.7 LUFS.
Test render: `test-render-v2/` (676.8s, 157.4 MB, hard cuts 31→12).
Report: `side-by-side/COMPARISON-ROUND2.md`. v1 code backed up as
`assembler-v1.py.bak`. Note: segment alimiter auto-levels — final chain
uses plain volume trim only.
