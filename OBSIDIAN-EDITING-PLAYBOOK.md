# Obsidian Creative Studio | Video editing playbook
Version 1.0 · 14 December 2026 · For an editor or an automated renderer

**Primary reference** — Obsidian_Anime_Tutorial.mp4, 13,695 picture frames. **Action reference** — Obsidian_4v1.mp4, 504 frames. The tutorial teaches a process. The short builds anticipation for a hit. Keep those pacing modes separate.

**Evidence key.** “Reference” means recovered code, output measurements or saved timeline data. “Default” means a proposed rule for new material. Use defaults only where the script, supplied direction or approved recording leaves a choice. “Reconstruction” means the original executable project did not survive. The appendix gives all 99 tutorial boundaries, visual types, source arguments and final transition counts. You can implement these rules without the archive. Matching the original pixels requires the same art and footage.

## 1. Build the story before choosing effects

### Reference cut

Times below are minutes and seconds. Frame numbers in Appendix A are authoritative for picture cuts. The first chapter starts with the answer.

| Start → end | What appears | Editorial reason |
|---|---|---|
| 00:00–00:04.87 | Host right, moving proof left. At frames 0, 60, 100 switch the left source to rain at source frame 253, landing at 106, ruins at 211. Copy reads AI ANIME / SAME CHARACTER / EVERY SCENE. | Three examples explain the promise before any setup. |
| 00:04.87–00:12.60 | Take over the whole screen. Drop at frame 146, ruins at 256, rain at 311. | Let the viewer inspect the same design in motion. |
| 00:12.60–00:19.77 | Present the wrong face. Reveal the discrepancy at 16.47. | Establish the failure the tutorial will fix. |
| 00:19.77–00:38.00 | Host diagnoses the problem. Motion at 22.60, face at 24.93, five-step map at 27.93, mistake at 33.40. | Separate motion quality from character consistency. |
| 00:38–01:26.27 | Text-only generation, retry, comparison and explanation. | Show why adding prose alone fails. |
| 01:26.27–02:29.63 | Step 1. Character sheet, multiple views, reusable description, copy and verification. | Fix identity before paying for animation. |
| 02:29.63–03:28.90 | Step 2. Choose a still, inspect details, reject mismatches, approve a starting frame. | Give a clear acceptance test. |
| 03:28.90–04:47.53 | Step 3. Inputs, reference binding, five prompt fields at 03:51.10, written example at 03:58.23, rules, landing at 04:17.90, retry. | Move from abstraction to a visible result. |
| 04:47.53–05:39.10 | Step 4. Make scene two, compare, repair and replay. | Prove continuity across shots. |
| 05:39.10–06:20.37 | Step 5. Timeline, captions, export and phone inspection at 06:05.13. | Test the actual viewing size. |
| 06:20.37–06:54.73 | Presenter and upload/disclosure examples. | Finish the useful instructions before asking for anything. |
| 06:54.73–07:06.53 | Signature, TikTok identity, three-clip reel, second signature. | Demonstrate what is available on the channel. |
| 07:06.53–07:13.37 | Discord logo and AI Unfiltered with presenter. | Match the spoken invitation. |
| 07:13.37–07:29.63 | Brief signature then recap at 07:14.17. | Restate the process before the paid invitation. |
| 07:29.63–07:33.90 | Patreon wordmark, Obsidian Creative Studio and address. | Keep one paid action visible. |
| 07:33.90–07:36.50 | Host with MAKE YOUR FIRST SCENE. | End on the viewer's next action. |

**Default for a new 6–9 minute tutorial.** Aim for 0–3 s proof, 3–10 s uninterrupted demonstration, 10–20 s failure or contrast, 20–35 s diagnosis and map. Spend 40–85 s per lesson. Start each lesson with a 2–4 s instruction, demonstrate for 6–15 s, explain one variable for 4–8 s, then replay the change for 3–6 s. Repeat that cycle as needed. Reserve the last 8–12% for examples, community, recap and the final ask. These are planning ranges. If the voice is locked, follow the spoken cue even when it falls outside the range. Omit unspoken promotions.

### Working example for the next fight tutorial

Always label the **original Wan 3.0** and the **tutorial recreation Wan 4.0**. For a new intro, if the narration permits, play the strongest Wan 4.0 contact at 0.00–1.80, rewind editorially to the Wan 3.0 original at 1.80–3.60, then put 3.0 left and 4.0 right from 3.60–7.60. Anchor both clips to first contact at 5.00. Show the prompt or start frame at 7.60. Match event timing by choosing source in points. Avoid retiming one model to make it appear faster. Label any slow-motion replay with its speed. If prompt, reference, seed or camera changed, name the change and describe the comparison as a recreation. Never imply a controlled test without matching inputs.

## 2. Pacing and the narration clock

**Reference.** Mean 4.611 s, median 4.467 s, middle half 3.33–5.40 s, shortest 0.80 s, longest 10.97 s. These are 99 authored sections, including presenter layouts with multiple internal cuts. The first section alone contains three moving examples. The actual visual change rate is therefore higher.

**Default rules at 30 fps**

1. Transcribe words against the approved audio. Store start, end, stressed word, referent, step, source ID, source action frame and protected speech ranges. Use zero-based frames and exclusive ends. Round seconds × fps to nearest integer, ties to even. Round absolute boundaries once. Subtract adjacent boundaries to get lengths.
2. Enter the relevant image 2–4 frames before the named object. Have the underline hit on the stressed word, within 2 frames. For an impact, align the first visible contact and transient within 1 frame. An incoming 8-frame animation must start 7 frames early if it must finish on that word.
3. Change the visual question every 3–6 s. During a continuous explanation use a crop, evidence layer or highlight every 1.5–3 s when a new point is spoken. Avoid resetting the whole panel for each word. If the viewer must read, hold for at least max(1.4, words/3.2 + 0.35) seconds after the last reveal. Shorten the wording before speeding up the read.
4. Hold a reveal 8–12 frames after the key action. Give a pair of nearly identical faces 2.5–4 s. Leave 6–12 frames of clean handles on both sides when selecting action shots. Cut on movement with the same screen direction unless a change of direction is the point.
5. Locked avatar or narration means zero removed speech frames. Leave pauses under examples and reaction holds. With permission to tighten speech, retain gaps under 180 ms. Review 180–450 ms in context. For accidental gaps over 450 ms, aim for 180–280 ms between clauses, 300–450 ms between sentences and 450–700 ms at chapter changes. Never run automatic silence removal over a presenter master.
6. When editing an unlocked talking head, cut linked picture and sound by the same amount. Cover visible jumps with the relevant example from 4 frames before the cut through at least 8 frames after. An audio lead of 3–6 frames is allowed over B-roll only. Never displace a visible mouth.

## 3. Canvas, fonts and position

**Reference.** Design at 1920 × 1080, square pixels, top-left origin. Rectangles below use x, y, width, height in pixels. Snap picture geometry to even integers for 4:2:0. Scale all coordinates together by 2/3 for 720p, or downsample the finished master. Use a separate composition for portrait.

| Mode | Geometry and selection |
|---|---|
| Host plus example | Left art (0,0,1134,1080). Presenter (1182,92,700,884), 36.46% canvas width. Leave a 48 px gutter. Crop source (532,0,856,1080), resize Lanczos to 700 × 884. Use frame-for-frame. |
| Promo host | Same x and width, top 184 and height 698. Keep top of resized presenter, discard lower portion. This applies to frames [12796,13001) and [13489,13617). |
| Host corners | Four cyan L marks on rectangle (1178,top−4,708,h+8), 48 px legs, 5 px stroke. Cyan line (1182,top+h+30,59,5). OBSIDIAN at (1265,top+h+19), 28 px, Space Grotesk Bold, tracking 5. |
| Teaching dock | Render the lesson at full size first. Fit it at (40,154,1396,786). Sidebar (1468,153,402,788). Presenter crop from source (1238,676,636,356) to (1468,154,402,226), 20.94% canvas width. Divider at y=380, 7 px high. |
| Dock labels | Header OBSIDIAN (150,88), 38 px, tracking 6. Right header aligned to x=1426 at y=88, 37 px. Label (1498,446), 30 px. Two lines at (1496,538), 68 px, leading 82, width 341. Footer (1499,841), 34 px. Lesson progress (40,960,1396,5). |
| Compare | Panels at x=102 and 972, y=316, size 842 × 560. Gap 28. Zoom 1.00→1.05. Second starts 3 frames later. Entry 11 frames. Rule y=874, height 5. Label y=920, DM Sans Bold 47. Mark errors with coral plus a word or icon. |
| Six-image reference | Three columns at x=711+365j. First row y=188, 355 × 353. Second row y=551, 355 × 355. Entry 9 frames, column delay 3j, bottom row delayed an additional 9. |
| Full picture | Use the entire frame for contact, examples, playback checks and tiny details. If preserving a full uncropped sequence matters, fit over the dark plate instead of cropping. |

**Default collision rule.** Expand the bounding box of eyes, hands, active prompt, cursor, contact point and subtitles by 32 px. If any intersects the presenter, move the presenter into a reserved sidebar. If teaching text falls below 32 px at 1080p after the dock scale, use a full-screen insert, keeping speech continuous. Avoid moving the box in mid-sentence. New compositions reserve 96 px horizontally and 54 px vertically for important copy. The reference has deliberate exceptions for edge accents and promo art. For new 1080 × 1920 shorts, keep critical wording inside x=80–920 and y=180–1550 and check the destination interface. These are house margins.

### Design tokens

| Function | Reference |
|---|---|
| Base / raised / dock | #080D16 / #0D1520 / #070B13 |
| Primary / secondary / muted | #F4F7FF / #BACADA / #8BA9C2 |
| Current action / blue / rules | #63E3FF / #2D7EFF / #31445A |
| Match / warning / mismatch | #75F3CA / #FFD283 / #FF8774 |
| Step accents 1–5 and upload | #63E3FF, #9FF9BD, #FFDA72, #C7B4FF, #7CF1FF, #96C8FF |
| Headlines / large numerals | Barlow Condensed Bold 700 / Bold Italic 700. Bebas Neue Regular 400 for the optional tall style. |
| Titles / body / tags | Space Grotesk Bold 700 / DM Sans Regular 400 and Bold 700 / DM Mono Regular 400 |
| Typical title | (101,159), 94 px via intro(), 103 px base default, maximum width 1720. Body 48 px, default leading round(1.32×size). Rules start x=104 and run 1712 px, height 2. |

Measure actual glyph bounds plus (characters−1)×tracking. Decrease in 1 px steps until it fits. The renderer flags reductions below 84% of requested size. For a new design rewrite or wrap at that warning. Align the visible glyph top left by subtracting font bounding-box offsets. Render accents and text as transparent RGBA. Retain editable text strings as well as PNG results.

## 4. Prompt panels, graphics and transitions

**Reference prompt behavior.** The main lesson uses masked line reveals and accumulating highlights. It does not continuously scroll. The examples below distinguish two layouts.

- At 00:38 use the left prompt field. Title at (104,226), 93 px. PROMPT at (104,362), 30 px mono, tracking 3. Rules at y=416 and 794. Lines at (104,482+86j), 56 px regular, width 928. Start at local frame 32+35j, ease opacity over 5 frames and reveal width over 35 frames. The longer variant starts at 7+13j and writes over 16 frames. Keep the already spoken line visible.
- At 03:51.10 introduce Subject, Place, Action, Camera, Look. Five tiles at x=104+346j, y=339, size 326 × 371. Entry 8 frames, stagger 3j. Label y=770, 58 px bold. Question y=862, 37 px. At seconds 235.10, 235.75, 236.20, 236.72 and 237.46 draw a cyan 326 × 7 rule at y=722. Ease 4 frames, reveal width over 6.
- At 03:58.23 use the five-row written example. Visual occupies (1194,0,726,1080), slope −106, zoom 1→1.051. Title y=168, 89 px. Row top y=312+146j. Rule (105,y−16,1020,2). Uppercase label (105,y+5), 31 px mono, tracking 2. Answer (105,y+53), 48 px bold, max width 1035. Rows enter from −9 px over 7 frames. Each bar at (73,y,7,102) enters over 5 frames. Leave previous bars on.

| Absolute seconds | Field | Copy | Bar |
|---:|---|---|---|
| 238.22 | Subject | Obsidian in black segmented armor. | #63E3FF |
| 239.21 | Place | A neon rooftop above the city at night. | #75F3CA |
| 240.65 | Action | He turns. His cape follows. | #FFD283 |
| 242.19 | Camera | Push in slowly toward his helmet. | #FF8774 |
| 243.91 | Look | Cinematic anime with fine film grain. | #C2ADFF |

**Default overflow behavior.** For more than five rows, paginate after a complete thought. If continuous context matters, clip to x=64–1164, y=288–1040. Scroll exactly 146 px per row over 10 frames using smoothstep. Start 10 frames before the next cue. Freeze on the cue and reveal its highlight. Keep one preceding row visible. Never scroll while typing a line. For fight prompts use the creator's sections in order: character/reference lock, start frame, global motion, timed beats, end frame if supplied, hard rules. A 15 s four-beat example can use boundaries 0, 3, 7, 11, 15 s. Give each beat one primary action and show how its momentum enters the next.

### Graphic recipes

- **Hook.** Gradient across left width 1134, y=460–1079. Color RGB(4,9,17), alpha round(247 × smoothstep((y−460)/532)). Stamp at (74,742). Headline at (70,815), 159 px, max 1001. First phrase visible immediately, next two enter from −44 px over 5 frames. The last turns cyan.
- **Host caption.** Set y=620 with supporting copy, otherwise 745. Stamp at (72,y), horizontal offset −38, duration 5 frames. Headline (68,y+74), 139 px, width 1024, offset −52, duration 6. Supporting line (74,904), 53 px bold, delayed 9 frames, duration 8. The stamp uses three slashes, each 20 × 30, spaced 18 px, then 32 px mono at x+79,y+2, tracking 3.
- **Action lower third.** Default (104,878), height 112, width min(1650,round(text advance)+58). Background RGBA(3,9,19,233). Left stripe 9 px cyan. Space Grotesk Bold 69 at (+32,+24). Enter from −26 px in 5 frames. Remove at the next conflicting instruction.
- **Chapter.** Image (770,0,1150,1080), slope −194, zoom 1.012→1.10. Accent polygon (952,0),(964,0),(770,1080),(758,1080). STEP at (108,87), 37 px mono, tracking 5. Two-digit numeral at (81,157), 282 px italic. Headline x=98, y=429+155j, 156 px. Five 98 × 6 segments at (106+113j,966). Fill through the active step. Enter from −29 px over 11 frames. The card can appear inside the dock.
- **Promo.** Use the actual logo. Top image (0,0,1134,652), zoom 1.045→1.16. Fade to #0F0F11 between y=325 and 650. Enter logo group from −60 px over 7 frames. Discord tile (76,602) through (331,856), radius 67, #5865F2. Glyph at (104,652), name AI Unfiltered at (380,724), 118 px display, secondary #AEB5FF. Replace the benefit with the link cue at 430.70 s. Patreon mark (48,694), divider (475,617,3,224). Obsidian / Creative Studio at (522,642), 78 px, leading 100. patreon.com/the1obsidian at (63,918), 62 px bold #FF656B, delayed 10 frames, ease 6. Verify identifiers before every publication.

### Motion math

One frame is 33.333 ms at 30 fps. The final 99 sections have 83 zero-transition starts including frame zero, 13 cyan wipes and 3 dissolves. Use the final column values in Appendix A over the originally requested effects. At a presenter layout change reset the transition to zero. A wipe uses the **previous last frame** behind the moving incoming picture.

~~~python
def clamp(t):
    return min(1.0, max(0.0, t))

def smooth(t):
    t = clamp(t)
    return t*t*(3-2*t)

def enter(j, delay=0, frames=8):
    if j < delay:
        return 0.0
    if frames == 0:
        return 1.0
    return 1-(1-clamp((j-delay+1)/frames))**3
~~~

Use entry value a as opacity. Place x+dx×(1−a), y+24×direction×(1−a). Default direction 1, horizontal-only 0. For text write, visible width = width × clamp((localFrame−delay+1)/writeFrames). For stills, t=localFrame/max(1,length−1), zoom=z0+(z1−z0)×(0.65t+0.35smooth(t)). Default 1→1.07. Source pixels per destination pixel = min(sourceW/boxW,sourceH/boxH)/zoom. Center on the chosen normalized focal point and clamp to source bounds.

Positive transition count N gives a 7–10 frame wipe. Let p=smooth((j+1)/N). At row y the leading edge is 2450p−90−0.31y. Behind the edge show a 10 px cyan line then 60 px dark, then incoming art. Ahead show outgoing still. Reference YUV values are (186,173,55) and (22,128,128). A negative count uses the same p with abs(N) to mix outgoing and incoming. Do not add a second transition to rendered blocks.

## 5. Sound and speech

### Select the correct mode

**Reference tutorial — preserve.** The uploaded 7:36 program supplies the final narration. Stream-copy the 24 kHz mono AAC, roughly 106 kb/s. Measured −21.0 LUFS integrated and −0.2 dBTP. Both long cuts and the mobile version share those readings. No additional EQ, compressor, trimming, room tone, loudness normalization or music ducking was applied to that stream. The separate 443.92 s narration MP3 belongs to the shorter test. Substituting it will lose sync. Never raise the locked master by 5 dB to reach another target.

**Default for a fresh voice recording, only if mixing is authorized.** Start with 48 kHz 24-bit PCM. These are starting settings, not claims about the archived soundtrack.

| Stage | Setting | Stop condition |
|---|---|---|
| Clip gain | Set normal phrases near −20 to −18 LUFS short-term before processing. Start peaks around −10 to −6 dBFS. | Reduce loud phrases individually if emphasis is lost. |
| High-pass | 70 Hz, 12 dB/octave. For a deep voice try 55–65 Hz. | Bypass if the recording is already filtered and clean. |
| Corrective EQ | Only if muddy, −2 dB at 250 Hz, Q 1.1. Only if masked, +1.5 dB at 3.2 kHz, Q 0.9. | Loudness-match the bypass. Stop if consonants become sharp. |
| Compressor | 2.5:1, initial threshold −20 dBFS, 18 ms attack, 110 ms release, 6 dB soft knee. | Adjust threshold for 2–4 dB normal gain reduction, 6 dB occasional maximum. |
| De-esser | Start 6.5 kHz. Search 5–9 kHz. Reduce only sharp syllables by 2–4 dB. | Back off if S or T disappears. |
| Music, if requested | Aim for the bed 18–22 LU below speech over the same 3 s window. With voice −17 LUFS short-term, start bed near −37. Apply 6–9 dB duck from its between-sentence level. | Listen on a small speaker. Lower the bed another 3 dB before adding vocal EQ. |
| Duck envelope | On dialogue bus activity around −32 dBFS RMS, begin 60 ms early, attack 35 ms, hold 250 ms, release 450 ms. Keep duck engaged across gaps under 700 ms. | Avoid a swell on every breath. Automate by sentence if the sidechain pumps. |
| Effects | Under speech, start UI taps around −26 dBFS peak and transitions at −20. Offset sharp hits 60–100 ms from consonants when no visible impact requires alignment. | Mute decorative effects if they compete with instructions. |
| Final bus | New stereo web mix target −16 LUFS integrated ±1 LU. Set true-peak limiter to −1.5 dBTP. Measure decoded AAC and keep ≤−1.0 dBTP. | If limiting repeatedly exceeds 3 dB, rebalance the stems. |

**Sentence endings.** Capture 2–5 s of matching room tone. Listen to the tail at 0.75× and identify the last audible consonant, including breathy F, S and TH. Leave 80–150 ms after it. If the ending vanishes, ride the last 120–250 ms up 1–2 dB before compression. Start the fade after speech. Use 5–12 ms equal-power crossfades across speech edits, 30–60 ms into room tone and 80–120 ms across room-tone loops. Match the nearby floor to within 3 dB RMS. A clean room might sit around −55 to −45 dBFS RMS. Do not add hiss to clean synthetic silence. Reduce distracting inhalations 3–6 dB. Preserve natural cadence. Never gate the end of a word.

**Reference opening — effects only.** The 32 s opening has both silent and sound-design exports. Its Python sound engine synthesized air, armor, swipes, impacts and debris. It used no song. The stereo bus used a 32 Hz–16.6 kHz band-pass, added 0.112× the 460–3820 Hz filtered signal and subtracted 0.066× the 54–118 Hz band. Linked 160 ms RMS, gain min(1,sqrt(0.154/max(0.001,RMS))), 2700-sample smoothing at 48 kHz, soft clip 1.29×tanh(1.107×sample/1.29), 42 ms peak window, 0.835 linear peak target and 22 ms gain smoothing. Measured delivered AAC −14.9 LUFS, −0.9 dBTP. Keep this treatment off instructional narration.

## 6. QC and rejection criteria

**Reference verification.** The master join checked every block's first frame against the accumulated frame count, 1920×1080, 30 fps video blocks, time base 1/15360 and total 13,695 frames. It compared compressed audio SHA-256 and the sorted presentation timestamps of both audio and video against the uploaded source. Expected timestamp error is zero ticks. Mouth/chin comparison on 3,182 main host frames measured mean absolute luma error 1.01 on a 0–255 scale, maximum 1.44 at frame 13,694. This checks preservation of the input. It cannot diagnose incorrect phonemes already present in the input.

**Default release checklist.** Flag for human review unless explicitly marked fail.

- [ ] Check start, last frame, first/last of every block and frames −2, −1, 0, +1, +2 at each cut. For wipes also inspect halfway, last transition frame and first clean frame. Look for a stale image, double exposure, jump, black line or 1-frame flash.
- [ ] Inspect every title at its largest movement and final position. Fail unintended clipping, overlapping text, broken glyphs and mismatched model labels. Flag text below 84% of requested fit. View a 384 × 216 copy of landscape or 360 × 640 portrait on a phone. Read it once at normal speed with sound off.
- [ ] Compare reference lock, start frame, contact, landing and last frame. Check helmet, eye color, cape, limb count, direction, ground contact, missing effects, duplicated bodies and identity drift. Exclude broken frames from success examples. If teaching the failure, explicitly label it.
- [ ] Compare two frames before and after the avatar changes size. Verify continuous head movement and no mirrored text. For the main crop, compare a 160 × 160 patch starting at (322,274) in the resized source with (1504,366) in the output, or y=458 during promos. For the dock compare (166,30) in the 402 × 226 insert to (1634,184) in output. Downsample each patch to 80 × 80 gray, then calculate mean absolute pixel difference per frame. For the same framing flag a frame above 3.0 or five consecutive above 2.0. Recalibrate for a different crop or grade.
- [ ] Verify P, B and M closures near the first, middle and last spoken lines and on every return to camera. For locked sources require identical frame mapping and audio packets. For fresh sync aim ≤1 frame error, investigate 2 and fail persistent drift over 2 frames. At 30 fps a frame is 33.33 ms. Check headphones and phone speaker.
- [ ] Flag quiet intervals below −45 dBFS for ≥450 ms. Investigate unexplained gaps over 1.2 s or mid-word dropout. Exempt intended silence, suspense, title tails and silent exports. Flag black lasting ≥100 ms at 98% black pixels and freezes ≥0.75 s outside deliberate holds. Distinguish a still prompt from a stuck presenter.
- [ ] Check every spoken product name, handle, room and URL against supplied assets. Confirm original = Wan 3.0 and recreation = Wan 4.0. Check optional subtitles against this cut, ≤2 lines, target ≤42 characters per line and ≤17 characters/s for new captions. Check captions do not sit on prompts.
- [ ] Decode the complete file with errors fatal. Read the actual duration, track count, dimensions, color metadata, audio sample rate and bytes. Test seeking to the first action, lesson three, last invitation and final frame. Check the downloaded copy. Keep a SHA-256 manifest for delivery.

## 7. Export profiles and naming

**Reference.** MP4, H.264, yuv420p. Video bitrates measured from streams in decimal kb/s, not constant quality targets. The tutorial grid is nominally 30 fps. The updated master restores source timestamps, so the average differs slightly. Nominal picture ends at 456.50 s and container duration is 456.521 s.

| File | Geometry / fps | Video kb/s | Encoding and audio |
|---|---|---:|---|
| Obsidian_Anime_Tutorial.mp4 | 1920×1080 / 30 | 4087 | x264 veryfast CRF 17.7, High, no B-frames, GOP 90, AQ mode 3 strength 0.79. Copy AAC, add mov_text and chapters. |
| Obsidian_Anime_Tutorial_720p.mp4 | 1280×720 / 30 | 747 | Lanczos accurate rounding, medium, two-pass 746k target, GOP 180, AQ 3 strength 0.82, lookahead 50. Copy AAC and text. 49,056,077 bytes. |
| Obsidian_Tutorial_Fixed.mp4 | 1920×1080 / 30 | 3035 | Previous revision, 13,695 CFR frames. Separate picture blocks. |
| Obsidian-Tutorial.mp4 | 1920×1080 / 24 | 540 | Shorter test, 443.92 s, AAC 48 kHz, −16.3 LUFS. |
| Obsidian_4v1.mp4 | 1080×1920 / 24 | 15600 | 21 s, BT.709, x264 fast CRF 17, GOP 48, 15,400k maxrate, 15,000k buffer, stereo AAC 48 kHz requested 224k. |
| Obsidian_Opening.mp4 | 1920×1080 / 24 | 15111 | 32 s, High 4.1, BT.709, fast CRF 17.5, GOP 48, 17M max, 24M buffer, stereo AAC. Silent counterpart uses the same picture. |
| Obsidian_Clip_Views.mp4 | 1080×1920 / 30 | 4895 | 20 s, veryfast CRF 17, BT.709, GOP 30, keyframes at 0/5/10/15 seconds, silent. |
| Lip_Sync_Fixed.mp4 | 768×960 / 25 | 3371 | 10 s, fast CRF 13.7, copy AAC mono, −21.8 LUFS. |

**Default filenames.** Use Obsidian_Fight_Wan30_vs_Wan40_v003_MASTER_1080p30.mp4, then the same stem with MOBILE_720p30, SHORT_1080x1920_24, EN.srt and COVER.jpg. Increment version on picture, mix or timing changes. Never overwrite an approved master. Set faststart for phone playback. For a hard byte cap, budget video kb/s = floor(8×byteLimit×0.98/durationSeconds/1000 − audioKbps − otherTrackKbps). Use two passes, inspect actual bytes and reduce 2% if necessary. A 50 MB limit means strictly below 50,000,000 bytes.

## 8. Decision rules for an automated editor

Apply in this order. The highest priority determines the main visual. At most one secondary annotation should demand attention at the same instant.

| Spoken intent or event | Main visual | Duration and fallback |
|---|---|---|
| “Look at the hit” or named action | Full action from just before move through recovery | 1.5–4 s. Show at 1× first. Replay once at 0.5× only if readable. |
| “Original”, “new version” or “both” | Labeled clip or matched left/right | 3–6 s. If exact framing differs, show sequentially, then freeze matched moments. |
| “I changed this line” | Exact prompt and active field | Start 3 frames before the word. Hold ≥1.5 s after highlight. Show the effect next. |
| “Front, side, full body” | Locked reference sheet | Reveal views at the corresponding nouns. Leave all visible 1.5 s. |
| “First, next, step…” | Chapter card unless clearly mid-sentence | 2–4 s. Go straight to the operation if the card would cover it. |
| “Here is why it failed” | Failure crop, annotated discrepancy, corrected result | 2 s per state. Show the defect at the same spatial location when possible. |
| “Join”, “link”, “support” | Exact spoken platform lockup | 4–7 s, one destination. Never show Patreon during Discord. |
| Personal experience or explanation | Host and evidence | 3–6 s. If the next line names a concrete object, replace the example before the host. |

**Long narration.** A 12 s sentence can use 0–3 s full result, 3–6 s marked detail, 6–9 s prompt cause, 9–12 s result replay. Advance only at related words. For a 20 s explanation use two evidence cycles or a continuous screen recording. If a new avatar generation costs money, reuse approved synced footage only where it already matches. Continue the voice over full-screen demonstrations elsewhere. Never loop an unrelated mouth.

**Weak footage.** Score identity, action readability, composition, continuity and relevance 0–2 each. As a proposed default, 8–10 qualifies for full screen, 6–7 for a cropped insert, ≤5 for an explicitly identified failure example or replacement. A zero in identity or relevance disqualifies a success example. Trim at the last good frame. If only 12–24 good frames remain, use that moment as a labeled freeze with 1.00→1.05 zoom for 1.5–2.5 s. If no good frame remains, use the actual reference and show the prompt. Do not present a still as a successful motion render.

**Minimum cue record.** Store a direct path or manifest key for every source. Include a focal point in normalized x,y. Use null for absent fields. Here is an illustrative new comparison, not an archived shot.

~~~json
{
  "fps": 30, "in": 108, "out": 228, "contact": 150,
  "layout": "compare", "voice": "locked", "avatar": false,
  "left": {"key":"original", "label":"Wan 3.0 • Original", "contactFrame":88},
  "right": {"key":"recreation", "label":"Wan 4.0 • Recreation", "contactFrame":74},
  "transitionFrames": 0, "speed": 1.0, "audio": "narration"
}
~~~

For sources conformed to 30 fps, first source frame = source contact − (150−108), giving 46 and 32 respectively. If either is negative, shorten the lead on both sides. Check source tails before accepting the cut. For other rates, match contact in seconds before converting to frames.

## 9. Actual assembly stack and commands

The tutorial used Python, NumPy arrays and memory maps, Pillow text and RGBA drawing, ctypes calling a C++17 compositor, FFmpeg/FFprobe, Bash and x264. SciPy handled signal processing and earlier face tracking. The 20 s phone layout demo used Node.js and @napi-rs/canvas. The viewer used HTML, CSS and JavaScript. Remotion was not used. The native project is code. The XML and EDL are later editorial handoffs with effects baked into linked picture sections.

### Reference implementation order

1. Probe the source. Save exact frame timestamps. Compile film.cpp as a shared library. Decode only necessary presenter and inset frame ranges. Use YUV420p, one full-size frame = 3,110,400 bytes. Keep one index map from timeline frame to each packed source frame.
2. Draw a 1920×1080 plate. Starting from normalized x,y, compute m = exp(−6(x−0.86)²−1.85(y+0.22)²)+0.35exp(−8(x+0.17)²−3.5(y−0.88)²). RGB=(7+7m,11+25m,20+47m). Add 6m to all channels at grid intersections every 7 pixels. Layer images, text, then any teaching dock and progress track.
3. Render picture layers at source frame round(start+rate×localFrame), clamped to available boundaries. Never let clamping silently freeze a presenter. Apply typography overlays, then the outgoing-frame transition. Write raw YUV to the encoder. Hold only the previous section's last frame for the next transition.
4. Assemble blocks in ascending numeric order. Require no gaps or overlaps. Copy source audio, attach chapter metadata and optional subtitles, restore exact source timestamps. Verify stream hashes before generating the smaller copy.

### Tutorial commands, from the extracted Obsidian folder

Run on a working copy. The full build regenerates intermediate blocks. The quick join uses saved blocks. Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, Pillow 13.0.0 and FFmpeg 7.1.6 were available during handoff. Install g++ and FFmpeg with libx264 first.

~~~bash
cd Project
python3 -m venv env
source env/bin/activate
python3 -m pip install -r requirements.txt
bash run.sh join                  # quick 1080p assembly
bash run.sh layers                # export cropped PNGs and timing tables
bash run.sh prepare               # compile and decode for a source edit
(cd cut && python3 main.py 11894/13695)  # re-render the final block
bash run.sh join
bash run.sh mobile                # refuses to overwrite a previous mobile file
~~~

For a complete source render use **bash run.sh tutorial** instead of prepare and the single-block command. The other block edges are 0, 146, 1140, 2588, 6267, 10173, 11411 and 11478. The authority for overlays is cut/feature.py, main.py, script.py, later.py, finish.py and adjustments.py. The actual pixel compositor is clip08/film.cpp. The master join uses cut/join.py. The Python code is the source of truth for animation; editing exported still graphics alone will not alter that render.

### Last action edit — 4 vs 1

The uploaded 752 × 560 action clip supplied 361 frames at 24 fps. Make the 1080 × 1920 short using a 36-frame cold open, frames 36–457 for remapped action and 458–503 for the title. Linearly interpolate between each pair of anchors below and round to nearest integer for picture. Do not apply that nearest-frame rounding to audio.

~~~json
[[36,0],[73,37],[81,42],[90,45],[96,50],[136,90],[145,95],[165,115],[176,121],[227,172],[235,176],[245,179],[253,186],[378,311],[385,315],[402,317],[406,319],[418,331],[432,339],[458,360]]
~~~

- Use half-tone portraits above and below a moving full-color shot. Typical gutters have a 15 px total control width, dark exterior and cream interior. Use slants of about ±90–145 px across 1080 px. For the opening, stack four heroes and one antagonist. At the first frame use boundaries y=282,540,804,1136 at the center, each slanted −116 px across the screen. Increase those y values by 22,35,38,82 times frame/36. Keep the eye line unobstructed.
- Portrait source examples in the original 752 × 560 space, given as frame, center x, center y, crop width: blue helmet (0,494,79,166), claws (94,402,96,252), shield (116,196,272,174), hammer fighter (323,526,210,280), antagonist (317,246,185,179). Limit the crop to valid image bounds. Allow the focus to drift about 16% of the crop width over the shot. Zoom crop width from 110% to 92%. Hold a consistent palette per character.
- Use #04050F shadows, #FFF7DE paper, #FF2A25 red, #2CCFFF blue and #FFA016 gold. Keep the main picture readable. Break into full-height chase shots at source ranges [76,89) and [144,171). At output [394,410) show the villain eye between the hammer and attacker. Give the eye a moment of quiet before the counter.
- Hit frames are 46, 61, 84, 146, 172, 193, 235, 256, 265, 273, 280, 291, 304, 313, 332, 343, 357, 366, 378, 409, 422. Use localized glows with cubic decay over 8 frames and directional sparks fading over 11. At frames 83, 234 and 421 use high-contrast ink in the action panel, then a tinted hit on the next frame. Avoid repeated full-screen flashes. In a reduced-flash version use zoom and line work only.
- Display 4 VS 1 at frames 6–34, fading out through 35, KRAK! at 85–96, BOOM! at 236–247, OBSIDIAN at 458–503. Original letters were drawn polygons. Rotate by 6°, 12°, 12° and 5° respectively. Title brush centered around x=540, y=1332→1375. For replacement lettering use Barlow Condensed Bold Italic, heavy dark outline and a contrasting offset shadow.
- Original soundtrack plus designed rushes, bass impacts, electrical textures, debris and reverb. Under the close-up, base track gain falls from 0.93 at frame 379 to 0.05 at 387, 0 at 398, then 0.13 at 404 and 0.88 at 408. Restore natural-pitch vocal excerpts over slowed picture. Final measured −15.1 LUFS, −1.8 dBTP. The combined mix survives. Independent sound stems and exact original shader scripts were unavailable in the handoff.

**Historical working commands.** These reproduce the original extraction, encoding and mux settings. original.mp4 was a local alias for 1000065361.mp4. The first renderer depended on finish.py, comic.cpp and dub.wav, which are not standalone files in the handoff. The following is a record of the pipeline, not a claim those missing inputs exist.

~~~bash
ffmpeg -v error -i original.mp4 -pix_fmt rgb24 -f rawvideo -y frames.rgb
g++ -std=c++17 -O3 -shared -o libcomic.so -fopenmp -ffast-math -fPIC -march=native comic.cpp
python finish.py | ffmpeg -loglevel error -y -f rawvideo -pix_fmt rgb24 \
  -s 1080x1920 -r 24 -i - \
  -vf 'scale=out_color_matrix=bt709:flags=lanczos+accurate_rnd,format=yuv420p' \
  -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 \
  -crf 17 -maxrate 15400k -bufsize 15000k -threads 6 -preset fast -g 48 \
  -movflags +faststart comic.mp4
ffmpeg -v error -y -i comic.mp4 -i dub.wav -c:v copy -c:a aac -b:a 224k \
  -movflags +faststart -metadata title='Obsidian | 4 vs 1' Obsidian_4v1.mp4
~~~

**Runnable handoff alternative.** From Project, run **bash run.sh comic**. By default the replacement re-encodes the finished picture and copies the mix. To redraw selected frames set REPLACE=[(0,36),(458,504)] in comic/rebuild.py. Set REDRAW=True to make a simplified independent version from the raw clip. The replacement does not reproduce the original custom lettering, particles or sound synthesis exactly.

### Repeatable checks

From the extracted Obsidian folder. Replace the input path to test another master. The last two lines must give identical SHA-256 values for the locked tutorial. Do not expect equality for the remixed action short.

~~~bash
v=Final/Obsidian_Anime_Tutorial.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,pix_fmt,nb_frames,r_frame_rate,avg_frame_rate,sample_rate,bit_rate:format=duration,size -of json "$v"
ffmpeg -v error -xerror -i "$v" -map 0:v:0 -map '0:a:0?' -f null -
ffmpeg -hide_banner -nostats -i "$v" -vn -af ebur128=peak=true -f null -
ffmpeg -hide_banner -nostats -i "$v" -vn -af silencedetect=n=-45dB:d=0.45 -f null -
ffmpeg -hide_banner -nostats -i "$v" -an -vf 'blackdetect=d=0.10:pic_th=0.98:pix_th=0.10,freezedetect=n=-50dB:d=0.75' -f null -
ffmpeg -v error -i Project/upload/1000065308.mp4 -map 0:a:0 -c copy -f hash -hash sha256 -
ffmpeg -v error -i "$v" -map 0:a:0 -c copy -f hash -hash sha256 -
~~~

## Appendix A. Complete picture cue sheet

The following CSV is machine-readable. All ends are exclusive. The last two fields distinguish the main visual from its serialized arguments. For custom graphics without parameters, use the named layout rules above. Transition is the final signed frame count after layout overrides. Source tags rain, drop, ruins, alley and walk correspond to upload suffixes 2000, 5308 frames 146–296, 2931, 2958 and 4169 respectively. The animation inserts are conformed to 30 fps. A “mute” visual label means a viewing test, not an instruction to mute the locked voice.

~~~csv
in_frame,out_frame,duration_s,transition_frames,visual,args_json
0,146,4.867,0,host,"[""drop"",""HOW TO MAKE"",""AI ANIME"","""",""#63e3ff"",0,0.5]"
146,256,3.667,0,full,"[""drop"",0]"
256,311,1.833,0,full,"[""ruins"",322]"
311,378,2.233,0,full,"[""rain"",8]"
378,494,3.867,0,wrong,[]
494,593,3.3,0,reveal,[]
593,678,2.833,0,host,"[""gold"",""THE PROBLEM"",""WHY IT LOOKS FAKE"","""",""#ff8774"",0,0.5]"
678,748,2.333,0,host,"[""drop"",""01    /    MOTION"",""THE MOTION WORKS."","""",""#75f3ca"",0,0.5]"
748,838,3.0,0,host,"[""switch"",""02    /    DESIGN"",""THE FACE CHANGES."","""",""#ff8774"",0,0.5]"
838,1002,5.467,0,host,"[""map"",""THE FIX"",""FIVE STEPS"",""One scene from start to finish."",""#63e3ff"",0,0.5]"
1002,1140,4.6,0,host,"[""editor"",""THE FIRST MISTAKE"",""TEXT ALONE"","""",""#ffd283"",0,0.37]"
1140,1293,5.1,0,prompt,[]
1293,1373,2.667,0,mute,"[""Text only"",""Take 01"",""neon"",[0.5,0.245]]"
1373,1454,2.7,7,redo,[]
1454,1589,4.5,0,pair,"[""Text only"",""One description. Two designs."",""neon"",""gold"",""Black armor"",""Gold trim and a red scarf"",true]"
1589,1689,3.333,0,host,"[""neon"",""WHY IT HAPPENS"",""WORDS LEAVE GAPS."","""",""#63e3ff"",0,0.5]"
1689,1810,4.033,0,host,"[""sun"",""TEXT ONLY"",""STARTING OVER"",""Each take invents a new design."",""#63e3ff"",0,0.5]"
1810,1897,2.9,0,host,"[""switch"",""ONE DESCRIPTION"",""“BLACK ARMOR”"",""Which design did you mean?"",""#ffd283"",0,0.5]"
1897,2056,5.3,0,host,"[""body"",""THE FIX"",""START WITH THE HERO."","""",""#63e3ff"",0,0.5]"
2056,2190,4.467,0,host,"[""typing"",""PROMPT TEST"",""MORE DETAIL?"",""Would a longer prompt help?"",""#63e3ff"",0,0.62]"
2190,2294,3.467,0,host,"[""long"",""PROMPT TEST"",""MORE WORDS"",""A description still leaves choices."",""#ffd283"",0,0.5]"
2294,2417,4.1,0,host,"[""armor2"",""SAME WORDS"",""TWO DESIGNS"","""",""#63e3ff"",0,0.5]"
2417,2588,5.7,0,host,"[""front"",""CHARACTER REFERENCE"",""THAT’S HIM."","""",""#63e3ff"",0,0.5]"
2588,2693,3.5,0,step,"[1,[""Lock the"",""character.""],""roof"",[0.5,0.4]]"
2693,2800,3.567,0,sheet,"[""01    /    Character lock"",""Build a reference sheet."",true]"
2800,3050,8.333,8,views,[]
3050,3196,4.867,0,cast,"[""Cast the same actor."",""mask"",""front""]"
3196,3354,5.267,0,mont,"[""01    /    Character lock"",""Keep the same design."",[""mask"",""roof"",""shot2""],[""Reference"",""Rooftop"",""Cave""]]"
3354,3683,10.967,0,desc,[]
3683,3858,5.833,0,copy,[]
3858,3963,3.5,0,mute,"[""01    /    Character lock"",""Check the silhouette."",""roof"",[0.48,0.272]]"
3963,4114,5.033,0,sheet,"[""01    /    Character lock"",""Save the master sheet."",false]"
4114,4329,7.167,0,mont,"[""01    /    Character lock"",""Reuse it every episode."",[""roof"",""drop"",""shot2""],[""Episode 01"",""Episode 05"",""Episode 20""]]"
4329,4489,5.333,0,play,"[""ruins"",178,0.515,1]"
4489,4623,4.467,0,step,"[2,[""Make the"",""still first.""],""drop"",[0.5,0.39]]"
4623,4784,5.367,0,refmap,[]
4784,5050,8.867,8,review,[]
5050,5204,5.133,0,pair,"[""02    /    Still review"",""Fix the image before you animate."",""gold"",""neon"",""Wrong face and costume"",""Matches the reference"",2]"
5204,5381,5.9,0,hero,"[""02    /    Still review"",[""Catch it"",""early.""],[""Check one image before"",""rendering the whole shot.""],""typing"",[0.622,0.49],""#63e3ff""]"
5381,5536,5.167,0,anchor,[]
5536,5670,4.467,0,play,"[""drop"",0,0.93,1]"
5670,5745,2.5,0,mute,"[""02    /    Start frame"",""One decision at a time."",""drop"",[0.5,0.38]]"
5745,5934,6.3,8,pick,[]
5934,6045,3.7,-7,focus,[]
6045,6150,3.5,0,poster,[]
6150,6267,3.9,0,hero,"[""02    /    Final check"",[""Would you"",""keep it?""],[""Choose the frame you’d use"",""for the poster.""],""roof"",[0.43,0.37],""#63e3ff""]"
6267,6333,2.2,0,step,"[3,[""Animate with"",""references.""],""shot2"",[0.64,0.4]]"
6333,6537,6.8,0,inputs,[]
6537,6813,9.2,9,refs,[]
6813,6933,4.0,-8,binding,[]
6933,7147,7.133,10,formula,[]
7147,7437,9.667,0,formula2,[]
7437,7608,5.7,0,rules,[]
7608,7737,4.3,0,beats,[]
7737,7885,4.933,0,play,"[""drop"",0,1,1]"
7885,8014,4.3,0,clipid,[]
8014,8114,3.333,0,play,"[""ruins"",327,0.93,1]"
8114,8282,5.6,9,reviewtakes,[]
8282,8432,5.0,-7,reroll,[]
8432,8626,6.467,8,pickedit,[]
8626,8712,2.867,10,step,"[4,[""Make"",""scene two.""],""neon"",[0.5,0.375]]"
8712,8874,5.4,0,scene,[]
8874,9053,5.967,8,review2,[]
9053,9212,5.3,9,pair,"[""04    /    Spot the drift"",""Check the armor and the cape."",""mask"",""gold"",""Original reference"",""Color and shape changed"",true]"
9212,9342,4.333,0,repair,[]
9342,9431,2.967,0,mute,"[""04    /    Recheck"",""Back on model."",""mask"",[0.5,0.322]]"
9431,9540,3.633,0,stories,[]
9540,9686,4.867,0,play,"[""rain"",0,0.98,1]"
9686,9888,6.733,0,move,[]
9888,10029,4.7,0,pair,"[""04    /    Story beats"",""The same hero. A new mood."",""roof"",""street"",""01    /    Rooftop, calm"",""02    /    Street, tense"",false]"
10029,10173,4.8,0,play,"[""rain"",221,1,1]"
10173,10232,1.967,0,step,"[5,[""Edit it"",""together.""],""editor"",[0.347,0.47]]"
10232,10522,9.667,0,timeline,[]
10522,10662,4.667,0,captions,[]
10662,10834,5.733,9,export,[]
10834,10954,4.0,0,play,"[""drop"",33,1,1.23]"
10954,11265,10.367,0,phone,[]
11265,11411,4.867,0,phone2,[]
11411,11478,2.233,0,host,"[""roof"",""BEFORE YOU UPLOAD"",""TWO QUICK CHECKS"","""",""#63e3ff"",0,0.5]"
11478,11624,4.867,0,disclose,[]
11624,11731,3.567,0,animated,[]
11731,11894,5.433,0,disclose2,[]
11894,11989,3.167,0,host,"[""mask"",""02    /    ORIGINAL WORK"",""YOUR CHARACTER"","""",""#63e3ff"",0,0.5]"
11989,12030,1.367,0,host,"[""ruins"",""ORIGINAL WORK"",""YOUR STORY"","""",""#63e3ff"",212,0.5]"
12030,12150,4.0,0,host,"[""rain"",""ORIGINAL WORK"",""YOUR EDIT"","""",""#63e3ff"",13,0.5]"
12150,12254,3.467,0,host,"[""roof"",""MONETIZATION"",""NO GUARANTEES"",""YouTube reviews each case."",""#63e3ff"",0,0.5]"
12254,12380,4.2,0,host,"[""drop"",""ORIGINAL WORK"",""MAKE IT YOURS."","""",""#63e3ff"",4,0.5]"
12380,12442,2.067,0,host,"[""mask"",""ORIGINAL WORK"",""HE’S YOURS."","""",""#63e3ff"",0,0.5]"
12442,12466,0.8,0,signature,[]
12466,12615,4.967,0,follow,[]
12615,12772,5.233,7,reel,[]
12772,12796,0.8,0,signature,[]
12796,13001,6.833,0,discord,[]
13001,13025,0.8,0,signature,[]
13025,13318,9.767,0,host,"[""recap"",""RECAP"",""FIVE STEPS"","""",""#63e3ff"",0,0.5]"
13318,13398,2.667,0,host,"[""ruins"",""CONSISTENCY"",""ONE CHARACTER"","""",""#63e3ff"",338,0.5]"
13398,13489,3.033,0,host,"[""drop"",""SCENE AFTER SCENE"",""A REAL SHOW"","""",""#63e3ff"",10,0.5]"
13489,13617,4.267,0,patreon,[]
13617,13695,2.6,0,host,"[""drop"",""YOUR TURN"",""MAKE YOUR FIRST SCENE."","""",""#63e3ff"",8,0.5]"
~~~
