#!/usr/bin/env python3
"""Obsidian assembler v2 — Christopher's Astra-style editor.

Takes a package directory in the Monday-tutorial format and renders a
preview MP4 + chapters + QC report, following OBSIDIAN-EDITING-PLAYBOOK.md
(design tokens, geometry scaled 2/3 to 1280x720, prompt panels with
accumulating highlight, pacing cue changes, loudness, QC checks).

Usage:
  python3 assembler.py PACKAGE_DIR --out OUT_DIR [--title "Video Title"]

Package format (see README.md):
  narration/*.wav + manifest.json   avatar/a1_intro.mp4 a2_secret a3_close
  fight-clips/doom-clip1..5.mp4     promos/promo-*.mp4
  refs/*.jpg                        original-reference.mp4 (optional)
  astra-brief-v2.md / script*.md / description-draft.md (reference)
"""
import argparse, json, math, os, re, subprocess, sys, textwrap
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1280, 720, 30
# Playbook design tokens (section 3)
BASE = (8, 13, 22); RAISED = (13, 21, 32); DOCK = (7, 11, 19)
PRIMARY = (244, 247, 255); SECONDARY = (186, 202, 218); MUTED = (139, 169, 194)
CYAN = (99, 227, 255); BLUE = (45, 126, 255); RULE = (49, 68, 90)
GREEN = (117, 243, 202); AMBER = (255, 210, 131); CORAL = (255, 135, 116)
ACCENTS = [CYAN] * 8  # v2 fix 7: teal-only highlight discipline
# v2 fix 1: real playbook fonts (OFL, in assembler/fonts/)
_FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
FONT_BOLD = f"{_FD}/BarlowCondensed-Bold.ttf"      # headlines / stamps
TITLE_FONT = f"{_FD}/SpaceGrotesk-Variable.ttf"    # titles
FONT = f"{_FD}/DMSans-Variable.ttf"                # body
MONO = f"{_FD}/DMMono-Medium.ttf"                  # prompt lines / counters
TEMPO = 1.04            # brief: slightly faster pace, max 1.04
LOUD = -19              # segment target; mono->stereo duplication lands final ~-16 LUFS (playbook fresh-mix target)
FOOTER = "Prompt structure used for this recreation"

def run(cmd, quiet=True):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-3000:], file=sys.stderr); raise SystemExit(r.returncode)
    return r

def dur(p):
    return float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(p)]))

def esc(t):
    return t.replace("'", "").replace(":", "\\:").replace(",", "\\,").replace("%", "percent")

def font(path, size):
    f = ImageFont.truetype(path, size)
    try:  # variable fonts: pick a bold-ish weight
        f.set_variation_by_axes([700])
    except Exception:
        pass
    return f

# ---------------------------------------------------------------- panels
def dock_png(path, title, lines, active, label, accent=CYAN):
    """v2 fix 2: teaching dock. Framed visual window left (transparent hole),
    prompt column right, 3-line window, counter, progress bar, caption."""
    if os.path.exists(path):
        return path
    im = Image.new("RGBA", (W, H), DOCK + (255,)); d = ImageDraw.Draw(im)
    for yy in range(H):
        m = math.exp(-((yy / H - 0.12) ** 2) * 4)
        d.line([(0, yy), (W, yy)], fill=(int(7 + 6 * m), int(11 + 20 * m), int(19 + 38 * m), 255))
    d.text((36, 34), "OBSIDIAN", font=font(TITLE_FONT, 30), fill=MUTED + (255,))
    d.text((812, 30), title, font=font(TITLE_FONT, 32), fill=PRIMARY + (255,))
    d.text((812, 72), f"PROMPT {active + 1:02d} OF {len(lines):02d}",
           font=font(MONO, 24), fill=accent + (255,))
    # prompt column: 3-line window, active teal-filled
    start = 0
    if len(lines) > 3:
        start = min(max(active - 1, 0), len(lines) - 3)
    y = 116
    for i, ln in enumerate(lines[start:start + 3]):
        wrapped = "\n".join(textwrap.wrap(ln, 25))
        if start + i == active:
            d.rounded_rectangle([800, y - 8, 1252, y + 128], radius=10, fill=accent + (255,))
            d.multiline_text((820, y), wrapped, font=font(MONO, 27),
                             fill=(4, 9, 17, 255), spacing=5)
        elif start + i < active:
            d.multiline_text((820, y), wrapped, font=font(MONO, 27),
                             fill=SECONDARY + (255,), spacing=5)
        else:
            d.multiline_text((820, y), wrapped, font=font(MONO, 27),
                             fill=MUTED + (190,), spacing=5)
        y += 148
    d.text((812, 648), FOOTER, font=font(FONT, 21), fill=MUTED + (255,))
    # caption + progress under visual window
    d.text((36, 540), label, font=font(FONT_BOLD, 52), fill=PRIMARY + (255,))
    d.rectangle([36, 622, 780, 628], fill=RULE + (255,))
    d.rectangle([36, 622, 36 + int(744 * (active + 1) / max(len(lines), 1)), 628],
                fill=accent + (255,))
    d.rectangle([33, 101, 783, 525], outline=RULE + (255,), width=3)
    # punch transparent hole for the visual (36,104,744,418)
    hole = Image.new("RGBA", (744, 418), (0, 0, 0, 0))
    im.paste(hole, (36, 104))
    im.save(path); return path

def title_card(path, kicker, headline, sub="", accent=CYAN, align="right"):
    """v2 fix 3: headline right (avatar occupies left), or left for full cards."""
    if os.path.exists(path):
        return path
    im = Image.new("RGBA", (W, H), BASE + (255,)); d = ImageDraw.Draw(im)
    for yy in range(H):
        m = math.exp(-((yy / H - 0.15) ** 2) * 4)
        d.line([(0, yy), (W, yy)], fill=(int(7 + 7 * m), int(11 + 25 * m), int(20 + 47 * m), 255))
    x = 524 if align == "right" else 72
    maxw = 700 if align == "right" else 1080
    d.text((x, 150), kicker, font=font(MONO, 27), fill=accent + (255,))
    y = 210
    for ln in headline.split("\n"):
        f = font(FONT_BOLD, 110)
        while d.textlength(ln, font=f) > maxw and f.size > 44:
            f = font(FONT_BOLD, f.size - 4)
        d.text((x - 4, y), ln, font=f, fill=PRIMARY + (255,)); y += 118
    if sub:
        for ln in textwrap.wrap(sub, 34):
            d.text((x, y + 20), ln, font=font(FONT, 34), fill=SECONDARY + (255,)); y += 46
    d.rectangle([x, 620, x + 180, 626], fill=accent + (255,))
    d.text((x, 644), "OBSIDIAN", font=font(TITLE_FONT, 26), fill=MUTED + (255,))
    im.save(path); return path

def correction_card(path):
    """v2 fix 5: dedicated correction card (right side, avatar stays left)."""
    if os.path.exists(path):
        return path
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([461, 0, W, H], fill=BASE + (255,))
    d.rectangle([461, 0, 469, H], fill=CYAN + (255,))
    d.text((524, 150), "FRAME CHAINING", font=font(MONO, 27), fill=CYAN + (255,))
    y = 210
    for ln in ["CORRECTION:", "CHAIN YOUR", "FRAMES"]:
        d.text((520, y), ln, font=font(FONT_BOLD, 96), fill=PRIMARY + (255,)); y += 102
    for ln in ["Last frame of each clip becomes",
               "the start frame of the next."]:
        d.text((524, y + 20), ln, font=font(FONT, 34), fill=SECONDARY + (255,)); y += 46
    d.rectangle([524, 642, 704, 648], fill=CYAN + (255,))
    d.text((524, 656), "OBSIDIAN", font=font(TITLE_FONT, 22), fill=MUTED + (255,))
    im.save(path); return path

# ---------------------------------------------------------------- visuals
class Pkg:
    def __init__(self, root):
        self.root = root
        self.clip = lambda i: f"{root}/fight-clips/doom-clip{i}.mp4"
        r = f"{root}/refs"
        self.ref = {
            "start": f"{r}/f11-start-frame-w34th-sixth.jpg",
            "end": f"{r}/f9-clean-end-frame.jpg",
            "face": f"{r}/f10-face-off-w34th.jpg",
            "obsidian": f"{r}/f7-obsidian-reference-sheet.jpg",
            "doom": f"{r}/f2-gear-monk-reference-sheet.jpg",
            "claw": f"{r}/f6-clawed-berserker-reference-sheet.jpg",
            "shield": f"{r}/f4-shield-fighter-reference-sheet.jpg",
            "thunder": f"{r}/f5-thunder-hammer-reference-sheet.jpg",
            "c4start": f"{r}/clip4-start-frame.jpg",
            "c5start": f"{r}/clip5-start-frame.jpg",
        }
        self.original = f"{root}/original-reference.mp4"

# Panel copy from the brief (honest prompt structure, not original text)
CONTRACT = ["1. EXTREME, UNINTERRUPTED COMBAT - continuous motion",
            "2. NO pauses / posing / freezes, NO resets / waiting turns",
            "3. EVERY BEAT continues the momentum of the last beat",
            "4. EXACTLY ONE of each fighter, NO duplicates / clones",
            "5. IDENTITY LOCKS: helmet, eyes, cape / teal robe, mask, gears",
            "6. HARD RULES: no extra arms, no morphing, no 360 orbit"]
BEATS = ["BEAT 1 coordinated attack lands -> pulse launches everybody away",
         "BEAT 2 shield fighter intercepts debris midair -> answers",
         "BEAT 3 Doom turns on scaffolding -> brings it down",
         "BEAT 4 thunder warrior smashes through -> golden circles close",
         "RULE: one instruction per beat + one transition handoff",
         "CHAIN: shockwave > wreckage > shield > scaffolding > lightning"]
CAMERA = ["BEAT 1 track attackers through strike -> widen for pulse",
          "BEAT 2 follow shield fighter sideways -> tight impact insert",
          "BEAT 3 over Doom shoulder -> track beam into scaffolding",
          "BEAT 4 whip up / track hammer down -> rise, tilt to trap",
          "BANS: no 360 orbit, no random spinning",
          "CUT ON ACTION: mid-swing / mid-flight, never restart scene"]
DESTRUCT = ["Pavement fractures. Cars rock. Debris explodes outward.",
            "Civilians stumble, flee, film on their phones.",
            "Sparks on shield. Armor recoil on contact.",
            "Scaffolding bends first, then falls. Dust stays.",
            "DAMAGE CONTINUITY: fallen stays fallen, cracked stays cracked.",
            "Write it in the prompt or the model resets the street."]
GEN = ["ENGINE HappyWan STANDARD (not Prime), my Studio",
       "480p / 16:9, same settings every clip",
       "THE CHAIN: clip 1 starts from the start image",
       "screenshot the LAST frame of each clip",
       "that screenshot is the NEXT clip's start frame",
       "character sheets stay as references every clip",
       "end frame = destination for the final clip",
       "EACH CLIP: contract + 4 beats, chained frame to frame"]
BAD = ["Poses. Resets. Waits its turn.", "Camera spins for no reason.",
       "Helmet / robe change shape.", "Somebody duplicates."]
GOOD = ["Never stops moving.", "Every hit starts the next attack.",
        "Camera tracks the contact.", "Name everyone in the last frame."]

def cue_plan(pkg):
    """section -> list of (visual, panel_title, panel_lines, active, label)
    visual: ('clip', n, start_s) | ('img', path) | ('compare',)"""
    R = pkg.ref
    return {
      "01_hook": [
        (("clip", 5, 2), None, None, 0, "STOP FAKE FIGHTS"),
        (("clip", 1, 3), None, None, 0, "FIVE CHARACTERS. ONE SCENE."),
        (("clip", 4, 6), None, None, 0, "HERE IS EXACTLY HOW")],
      "03_bad_vs_good": [
        (("img", R["start"]), "BAD GENERATION", BAD, 0, "SPOT THE FAKE"),
        (("clip", 2, 1), "BAD GENERATION", BAD, 2, "IDENTITY DRIFTS"),
        (("clip", 3, 4), "GOOD GENERATION", GOOD, 1, "MOMENTUM + IDENTITY"),
        (("clip", 5, 5), "GOOD GENERATION", GOOD, 3, "PROTECT BOTH")],
      "04_references_frames": [
        (("img", R["obsidian"]), "SHEET: OBSIDIAN",
         ["Helmeted, black segmented armor", "Glowing blue eyes", "Cape whole - never ripped"], 0, "ONE SHEET EACH"),
        (("img", R["doom"]), "SHEET: GEAR DOOM",
         ["Dark TEAL robe - never green", "Mechanical mask, orange eyes", "Gold gear medallions"], 0, "LOCK THE DETAILS"),
        (("img", R["claw"]), "SHEET: CLAW FIGHTER",
         ["Wild hair, scarred face", "Two curved blades per fist", "No mask"], 0, "ONE CHARACTER PER SHEET"),
        (("img", R["shield"]), "SHEET: SHIELD FIGHTER",
         ["Navy and white", "Angular shield", "No star"], 0, "CHECKLIST, NOT VIBES"),
        (("img", R["thunder"]), "SHEET: THUNDER WARRIOR",
         ["Dreadlocks, storm maul", "Crimson cape"], 0, "IF SHEET WRONG, SCENE WRONG"),
        (("img", R["start"]), "THE CHAIN",
         ["Start image starts clip 1", "Screenshot the LAST frame", "That starts the NEXT clip"], 0, "START IMAGE FIRST"),
        (("img", R["c4start"]), "THE CHAIN",
         ["Last frame of clip 3", "becomes start frame of clip 4", "Clip to clip, all the way"], 1, "SCREENSHOT THE LAST FRAME"),
        (("img", R["c5start"]), "THE CHAIN",
         ["Sheets stay as references", "Start frame moves with the fight", "Team stays a team vs Doom"], 2, "NEVER THE SAME START TWICE"),
        (("img", R["end"]), "END FRAME",
         ["Trapped in golden circles", "Doom above, cloak back bare", "Destination for final clip"], 0, "THE DESTINATION")],
      "05_motion_contract": [
        (("clip", 1, 0), "GLOBAL MOTION CONTRACT", CONTRACT, 0, "THE CONTRACT RULES THE CLIP"),
        (("clip", 2, 5), "GLOBAL MOTION CONTRACT", CONTRACT, 1, "BAN THE FAKE LOOK"),
        (("clip", 3, 0), "GLOBAL MOTION CONTRACT", CONTRACT, 2, "MOMENTUM CHAIN RULE"),
        (("clip", 4, 3), "GLOBAL MOTION CONTRACT", CONTRACT, 3, "ONE OF EACH"),
        (("img", R["obsidian"]), "GLOBAL MOTION CONTRACT", CONTRACT, 4, "IDENTITY LOCKS"),
        (("clip", 5, 0), "GLOBAL MOTION CONTRACT", CONTRACT, 5, "HARD NEGATIVES LAST")],
      "07_four_beats": [
        (("clip", 1, 2), "FOUR BEATS", BEATS, 0, "ONE INSTRUCTION PER BEAT"),
        (("clip", 3, 2), "FOUR BEATS", BEATS, 1, "CAUSE, THEN EFFECT"),
        (("clip", 4, 2), "FOUR BEATS", BEATS, 2, "ATTACK THE STREET"),
        (("clip", 5, 3), "FOUR BEATS", BEATS, 3, "THE TRAP CLOSES"),
        (("clip", 2, 8), "FOUR BEATS", BEATS, 4, "DO NOT STACK ACTIONS"),
        (("clip", 5, 6), "FOUR BEATS", BEATS, 5, "ONE JOB, ONE HANDOFF")],
      "08_camera": [
        (("clip", 1, 5), "CAMERA RULES", CAMERA, 0, "TRACK, THEN WIDEN"),
        (("clip", 4, 0), "CAMERA RULES", CAMERA, 1, "FOLLOW CONTACT"),
        (("clip", 2, 3), "CAMERA RULES", CAMERA, 2, "CAUSE + DAMAGE, ONE MOVE"),
        (("clip", 5, 4), "CAMERA RULES", CAMERA, 3, "REVEAL THE TRAP"),
        (("clip", 3, 8), "CAMERA RULES", CAMERA, 4, "NO SPINNING"),
        (("clip", 4, 9), "CAMERA RULES", CAMERA, 5, "CUT ON ACTION")],
      "09_destruction": [
        (("clip", 1, 8), "THE CITY REACTS", DESTRUCT, 0, "WEIGHT SELLS THE HIT"),
        (("clip", 2, 10), "THE CITY REACTS", DESTRUCT, 1, "PEOPLE REACT TOO"),
        (("clip", 4, 6), "THE CITY REACTS", DESTRUCT, 2, "CONTACT HAS CONSEQUENCE"),
        (("clip", 3, 10), "THE CITY REACTS", DESTRUCT, 3, "BEND, THEN FALL"),
        (("clip", 5, 2), "THE CITY REACTS", DESTRUCT, 4, "DAMAGE STAYS"),
        (("img", R["end"]), "THE CITY REACTS", DESTRUCT, 5, "SAY IT IN THE PROMPT")],
      "10_generation_speedup": [
        (("img", R["start"]), "GENERATING - SPED UP", GEN, 0, "SPED UP - LABELED"),
        (("img", R["face"]), "GENERATING - SPED UP", GEN, 1, "REAL SETTINGS"),
        (("img", R["obsidian"]), "GENERATING - SPED UP", GEN, 2, "CLIP 1: START IMAGE"),
        (("img", R["c4start"]), "GENERATING - SPED UP", GEN, 3, "SCREENSHOT LAST FRAME"),
        (("img", R["c5start"]), "GENERATING - SPED UP", GEN, 4, "NEXT CLIP STARTS THERE"),
        (("img", R["doom"]), "GENERATING - SPED UP", GEN, 5, "SHEETS EVERY CLIP"),
        (("img", R["end"]), "GENERATING - SPED UP", GEN, 6, "NO FAKE SCREEN RECORDING"),
        (("clip", 1, 0), "GENERATING - SPED UP", GEN, 7, "CHAINED FRAME TO FRAME")],
      "12_reveal": [
        (("clip", 5, 6), None, None, 0, "WHAT HELD?"),
        (("compare",), None, None, 0, "ORIGINAL OR NEW?"),
        (("compare",), None, None, 0, "CHAINED FRAME TO FRAME"),
        (("img", R["end"]), None, None, 0, "DROP IT IN THE COMMENTS")],
    }

CHAPTERS = [("01_hook", "The promise"), ("02_avatar_intro", "Intro"),
            ("03_bad_vs_good", "Spot the fake"), ("04_references_frames", "Sheets and the chain"),
            ("05_motion_contract", "Global motion contract"), ("06_avatar_secret", "The secret"),
            ("07_four_beats", "Four beats"), ("08_camera", "Camera rules"),
            ("09_destruction", "The city reacts"), ("10_generation_speedup", "Generating, sped up"),
            ("11_fight", "Finished fight"), ("12_reveal", "The reveal"),
            ("13_avatar_close", "Try it yourself"), ("14_transition", "AI Unfiltered"),
            ("15_discord_promo", "Discord"), ("16_patreon_promo", "Patreon")]

class Assembler:
    def __init__(self, pkg_dir, out_dir, title):
        self.pkg = Pkg(pkg_dir); self.out = out_dir; self.title = title
        self.work = os.path.join(out_dir, "work")
        self.panels = os.path.join(self.work, "panels")
        os.makedirs(self.panels, exist_ok=True)
        man = json.load(open(f"{pkg_dir}/narration/manifest.json"))
        self.narration = {os.path.basename(m["file"])[:-4]: m for m in man}
        self.plan = cue_plan(self.pkg)
        self.segments = []   # (name, path, duration)

    # ---- segment builders ----
    def cue_video(self, visual, panel, label, cdur, out, idx, accent, stamp=False):
        inputs = []
        if panel:
            # v2 fix 2: teaching dock - visual framed in window, prompt column right
            title, lines, active = panel
            if visual[0] == "clip":
                inputs += ["-stream_loop", "-1", "-ss", str(visual[2]), "-i", self.pkg.clip(visual[1])]
                vis = (f"[0:v]scale=744:418:force_original_aspect_ratio=increase,crop=744:418,"
                       f"trim=0:{cdur},setpts=PTS-STARTPTS,fps={FPS}[vis]")
            else:
                inputs += ["-loop", "1", "-t", str(cdur), "-i", visual[1]]
                z = "min(zoom+0.0012,1.14)" if idx % 2 == 0 else "max(1.14-0.0012*on,1.02)"
                vis = (f"[0:v]scale=1490:838:force_original_aspect_ratio=increase,crop=1490:838,"
                       f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
                       f"d={int(cdur*FPS)}:s=744x418:fps={FPS},setsar=1[vis]")
            png = dock_png(f"{self.panels}/{os.path.basename(out)}_{idx}.png",
                           title, lines, active, label, accent)
            inputs += ["-loop", "1", "-t", str(cdur), "-i", png]
            fc = (f"color=c=0x070b13:s={W}x{H}:r={FPS}:d={cdur}[plate];" + vis +
                  f";[plate][vis]overlay=36:104[p1];[1:v]format=rgba[dk];"
                  f"[p1][dk]overlay=x='-26*(1-min(t/0.27,1))':y=0,format=yuv420p,setsar=1[v]")
        else:
            if visual[0] == "clip":
                inputs += ["-stream_loop", "-1", "-ss", str(visual[2]), "-i", self.pkg.clip(visual[1])]
                base = (f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
                        f"trim=0:{cdur},setpts=PTS-STARTPTS,fps={FPS},format=yuv420p[bg]")
            elif visual[0] == "compare":
                # v2 fix 6: keep true side-by-side reveal + counter/progress chrome
                inputs += ["-stream_loop", "-1", "-ss", "55", "-i", self.pkg.original,
                           "-stream_loop", "-1", "-ss", "0", "-i", self.pkg.clip(5)]
                prog = int(744 * (idx + 1) / 4)
                base = (f"color=c=0x080d16:s={W}x{H}:r={FPS}:d={cdur}[plate];"
                        f"[0:v]scale=561:373:force_original_aspect_ratio=increase,crop=561:373,"
                        f"trim=0:{cdur},setpts=PTS-STARTPTS,fps={FPS}[L];"
                        f"[1:v]scale=561:373:force_original_aspect_ratio=increase,crop=561:373,"
                        f"trim=0:{cdur},setpts=PTS-STARTPTS,fps={FPS}[R];"
                        f"[plate][L]overlay=68:150[p1];[p1][R]overlay=648:150,"
                        f"drawtext=fontfile={TITLE_FONT}:text='REVEAL':fontsize=30:fontcolor=0x8ba9c2:x=68:y=64,"
                        f"drawtext=fontfile={MONO}:text='COMPARE {idx+1:02d} OF 04':fontsize=26:fontcolor=0x63e3ff:x=1010:y=64,"
                        f"drawtext=fontfile={FONT_BOLD}:text='ORIGINAL':fontsize=44:fontcolor=white:x=68:y=545,"
                        f"drawtext=fontfile={FONT_BOLD}:text='RECREATION - HappyWan 4.0':fontsize=44:fontcolor=0x63e3ff:x=648:y=545,"
                        f"drawbox=x=68:y=640:w=744:h=6:color=0x31445a:t=fill,"
                        f"drawbox=x=68:y=640:w={prog}:h=6:color=0x63e3ff:t=fill,"
                        f"format=yuv420p[bg]")
            else:
                inputs += ["-loop", "1", "-t", str(cdur), "-i", visual[1]]
                z = "min(zoom+0.0012,1.14)" if idx % 2 == 0 else "max(1.14-0.0012*on,1.02)"
                base = (f"[0:v]scale=1600:900:force_original_aspect_ratio=increase,crop=1600:900,"
                        f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
                        f"d={int(cdur*FPS)}:s={W}x{H}:fps={FPS},setsar=1,format=yuv420p[bg]")
            if stamp:
                # v2 fix 7: hook lower-third stamp, clean footage
                label_f = (f"drawtext=fontfile={MONO}:text='OBSIDIAN':fontsize=26:"
                           f"fontcolor=0x63e3ff:box=1:boxcolor=0x040911@0.75:boxborderw=12:x=64:y=556,"
                           f"drawtext=fontfile={FONT_BOLD}:text='{esc(label)}':fontsize=64:"
                           f"fontcolor=white:box=1:boxcolor=0x040911@0.75:boxborderw=14:x=64:y=600")
            else:
                label_f = (f"drawtext=fontfile={FONT_BOLD}:text='{esc(label)}':fontsize=52:"
                           f"fontcolor=white:borderw=4:bordercolor=black@0.7:x=(w-text_w)/2:y=18")
            fc = base + f";[bg]{label_f},setsar=1[v]"
        run(["ffmpeg", "-y", "-v", "error"] + inputs +
            ["-filter_complex", fc, "-map", "[v]", "-an", "-t", str(cdur),
             "-c:v", "libx264", "-preset", "superfast", "-crf", "19", "-r", str(FPS), out])

    def vo_section(self, name, accent):
        _out = f"{self.work}/{name}.mp4"
        if os.path.exists(_out) and os.path.getsize(_out) > 100000:
            print(f"{name} cached", flush=True); return _out
        meta = self.narration[name]
        wav = f"{self.pkg.root}/narration/{name}.wav"
        total = dur(wav) / TEMPO
        cues = self.plan[name]
        # cue lengths proportional to passage word counts when counts match
        passages = meta.get("passages", [])
        if len(passages) >= len(cues):
            weights = [max(len(p.split()), 1) for p in passages[:len(cues)]]
            if len(passages) > len(cues):
                weights[-1] += sum(len(p.split()) for p in passages[len(cues):])
        else:
            weights = [1] * len(cues)
        parts = []; cdurs = []
        for i, (visual, ptitle, plines, active, label) in enumerate(cues):
            cdur = total * weights[i] / sum(weights); cdurs.append(cdur)
            # extend all but last by transition length so xfade preserves total
            ext = cdur + (0.3 if i < len(cues) - 1 else 0)
            p = f"{self.work}/{name}_cue{i}.mp4"; parts.append(p)
            panel = (ptitle, plines, active) if ptitle else None
            if not (os.path.exists(p) and os.path.getsize(p) > 100000):
                self.cue_video(visual, panel, label, ext, p, i, accent,
                               stamp=(name == "01_hook"))
        silent = f"{self.work}/{name}_silent.mp4"
        if len(parts) == 1:
            run(["ffmpeg", "-y", "-v", "error", "-i", parts[0], "-c", "copy", silent])
        else:
            # v2 fix 4: dissolve/wipe between cues instead of hard cuts
            ins = []
            for p in parts: ins += ["-i", p]
            fc = "".join(f"[{i}:v]fps={FPS},format=yuv420p,setsar=1,setpts=PTS-STARTPTS[c{i}];"
                         for i in range(len(parts)))
            prev = "c0"; off = 0.0
            for i in range(1, len(parts)):
                off += cdurs[i - 1]
                tr = "wipeleft" if i % 3 == 0 else "fade"
                fc += f"[{prev}][c{i}]xfade=transition={tr}:duration=0.3:offset={off:.3f}[x{i}];"
                prev = f"x{i}"
            run(["ffmpeg", "-y", "-v", "error"] + ins +
                ["-filter_complex", fc.rstrip(";"), "-map", f"[{prev}]", "-an",
                 "-t", str(total), "-c:v", "libx264", "-preset", "superfast",
                 "-crf", "19", "-r", str(FPS), silent])
        out = f"{self.work}/{name}.mp4"
        run(["ffmpeg", "-y", "-v", "error", "-i", silent, "-i", wav, "-filter_complex",
             f"[1:a]atempo={TEMPO},aresample=48000,highpass=f=70,"
             f"loudnorm=I={LOUD}:TP=-1.5:LRA=11,alimiter=limit=0.89,aresample=48000,"
             f"pan=stereo|c0=c0|c1=c0[a]",
             "-map", "0:v", "-map", "[a]", "-t", str(total), "-c:v", "copy",
             "-c:a", "aac", "-b:a", "192k", "-ar", "48000", out])
        print(f"{name} {total:.1f}s {len(cues)} cues", flush=True)
        return out

    def avatar(self, name, clip, headline, correction=False):
        _out = f"{self.work}/{name}.mp4"
        if os.path.exists(_out) and os.path.getsize(_out) > 100000:
            print(f"{name} cached", flush=True); return _out
        src = f"{self.pkg.root}/avatar/{clip}"; total = dur(src)
        card = title_card(f"{self.panels}/{name}_card.png", "OBSIDIAN CREATIVE STUDIO",
                          headline)
        out = f"{self.work}/{name}.mp4"
        # v2 fix 3: avatar left full-height (~36% width), headline right, no box
        fc = (f"[1:v]scale={W}:{H}[plate];"
              f"[0:v]scale=-2:{H},crop=461:{H}:57:0,fps={FPS}[host];"
              f"[plate][host]overlay=0:0,drawbox=x=461:y=0:w=4:h={H}:color=0x63e3ff:t=fill")
        inputs = ["-i", src, "-loop", "1", "-t", str(total), "-i", card]
        if correction:
            # v2 fix 5: dedicated correction card for final 8s of close
            corr = correction_card(f"{self.panels}/correction_card.png")
            inputs += ["-loop", "1", "-t", str(total), "-i", corr]
            fc += (f"[b];[2:v]format=rgba[cc];"
                   f"[b][cc]overlay=0:0:enable='gte(t,{max(total-8,0):.2f})',format=yuv420p,setsar=1[v];")
        else:
            fc += ",format=yuv420p,setsar=1[v];"
        fc += (f"[0:a]aresample=48000,loudnorm=I={LOUD}:TP=-1.5:LRA=11,alimiter=limit=0.89,"
               f"aresample=48000,pan=stereo|c0=c0|c1=c0[a]")
        run(["ffmpeg", "-y", "-v", "error"] + inputs +
            ["-filter_complex", fc, "-map", "[v]", "-map", "[a]",
             "-t", str(total), "-c:v", "libx264", "-preset", "superfast", "-crf", "19",
             "-c:a", "aac", "-b:a", "192k", "-ar", "48000", out])
        print(f"{name} {total:.1f}s avatar", flush=True)
        return out

    def fight(self):
        _out = f"{self.work}/11_fight.mp4"
        if os.path.exists(_out) and os.path.getsize(_out) > 100000:
            print("11_fight cached", flush=True); return _out
        parts = []
        for i in range(1, 6):
            p = f"{self.work}/fight{i}.mp4"; parts.append(p)
            total = dur(self.pkg.clip(i))
            fc = (f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
                  f"fps={FPS},format=yuv420p,"
                  f"drawtext=fontfile={FONT_BOLD}:text='FINISHED FIGHT':fontsize=52:"
                  f"fontcolor=white:borderw=4:bordercolor=black@0.7:x=(w-text_w)/2:y=20[v];"
                  f"[0:a]aresample=48000,loudnorm=I={LOUD-3}:TP=-1.5:LRA=11,alimiter=limit=0.89,"
                  f"aresample=48000,pan=stereo|c0=c0|c1=c0[a]")
            run(["ffmpeg", "-y", "-v", "error", "-i", self.pkg.clip(i),
                 "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-t", str(total),
                 "-c:v", "libx264", "-preset", "superfast", "-crf", "19",
                 "-c:a", "aac", "-b:a", "192k", "-ar", "48000", p])
        lst = f"{self.work}/fight.txt"
        open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
        out = f"{self.work}/11_fight.mp4"
        run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst,
             "-c", "copy", out])
        print(f"11_fight {dur(out):.1f}s", flush=True)
        return out

    def promo(self, name, src, label):
        out = f"{self.work}/{name}.mp4"
        if os.path.exists(out) and os.path.getsize(out) > 100000:
            print(f"{name} cached", flush=True); return out
        total = dur(src)
        if "discord" in name:
            card = title_card(f"{self.panels}/{name}_card.png", "AI UNFILTERED",
                              "JOIN US ON\nDISCORD", "Link in description")
        else:
            card = title_card(f"{self.panels}/{name}_card.png", "PATREON",
                              "SUPPORT THE\nCHANNEL", "patreon.com/the1obsidian")
        fc = (f"[1:v]scale={W}:{H}[plate];"
              f"[0:v]scale=-2:{H},crop=461:{H}:57:0,fps={FPS}[host];"
              f"[plate][host]overlay=0:0,drawbox=x=461:y=0:w=4:h={H}:color=0x63e3ff:t=fill,"
              f"format=yuv420p,setsar=1[v];"
              f"[0:a]aresample=48000,loudnorm=I={LOUD}:TP=-1.5:LRA=11,alimiter=limit=0.89,"
              f"aresample=48000,pan=stereo|c0=c0|c1=c0[a]")
        run(["ffmpeg", "-y", "-v", "error", "-i", src, "-loop", "1", "-t", str(total),
             "-i", card, "-filter_complex", fc,
             "-map", "[v]", "-map", "[a]", "-t", str(total), "-c:v", "libx264",
             "-preset", "superfast", "-crf", "19", "-c:a", "aac", "-b:a", "192k",
             "-ar", "48000", out])
        print(f"{name} {total:.1f}s promo", flush=True)
        return out

    def transition(self):
        out = f"{self.work}/14_transition.mp4"
        card = title_card(f"{self.panels}/transition_card.png", "JOIN THE COMMUNITY",
                          "AI UNFILTERED", "on Discord - link in description", align="left")
        run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-t", "1.2", "-i", card,
             "-f", "lavfi", "-t", "1.2", "-i", "anullsrc=r=48000:cl=stereo",
             "-filter_complex",
             f"[0:v]scale={W}:{H},fps={FPS},fade=t=in:st=0:d=0.25,"
             f"fade=t=out:st=0.95:d=0.25,format=yuv420p[v]",
             "-map", "[v]", "-map", "1:a", "-c:v", "libx264", "-preset", "superfast",
             "-crf", "19", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", out])
        return out

    def build(self):
        order = [
            ("01_hook", lambda a: self.vo_section("01_hook", a)),
            ("02_avatar_intro", lambda a: self.avatar("02_avatar_intro", "a1_intro.mp4",
                                                      "HOW I MAKE AI\nANIME FIGHTS")),
            ("03_bad_vs_good", lambda a: self.vo_section("03_bad_vs_good", a)),
            ("04_references_frames", lambda a: self.vo_section("04_references_frames", a)),
            ("05_motion_contract", lambda a: self.vo_section("05_motion_contract", a)),
            ("06_avatar_secret", lambda a: self.avatar("06_avatar_secret", "a2_secret.mp4",
                                                       "THE SECRET")),
            ("07_four_beats", lambda a: self.vo_section("07_four_beats", a)),
            ("08_camera", lambda a: self.vo_section("08_camera", a)),
            ("09_destruction", lambda a: self.vo_section("09_destruction", a)),
            ("10_generation_speedup", lambda a: self.vo_section("10_generation_speedup", a)),
            ("11_fight", lambda a: self.fight()),
            ("12_reveal", lambda a: self.vo_section("12_reveal", a)),
            ("13_avatar_close", lambda a: self.avatar("13_avatar_close", "a3_close.mp4",
                                                      "TRY IT YOURSELF", correction=True)),
            ("14_transition", lambda a: self.transition()),
            ("15_discord_promo", lambda a: self.promo(
                "15_discord_promo", f"{self.pkg.root}/promos/promo-discord-clip.mp4",
                "AI UNFILTERED - DISCORD")),
            ("16_patreon_promo", lambda a: self.promo(
                "16_patreon_promo", f"{self.pkg.root}/promos/promo-patreon-clip.mp4",
                "PATREON")),
        ]
        for i, (name, fn) in enumerate(order):
            path = fn(ACCENTS[i % len(ACCENTS)])
            self.segments.append((name, path, dur(path)))
        final = os.path.join(self.out, f"{self.title}.mp4")
        # v2 fix 4: wipe/dissolve joins between segments (0.35s overlap)
        TD = 0.35
        ins = []
        for _, pth, _ in self.segments: ins += ["-i", pth]
        n = len(self.segments)
        fc = "".join(f"[{i}:v]fps={FPS},format=yuv420p,setsar=1,setpts=PTS-STARTPTS[v{i}];"
                     f"[{i}:a]aresample=48000,asetpts=PTS-STARTPTS[a{i}];" for i in range(n))
        pv, pa, off = "v0", "a0", 0.0
        for i in range(1, n):
            off += self.segments[i - 1][2] - TD
            tr = "wipeleft" if i % 3 == 0 else "fade"
            fc += (f"[{pv}][v{i}]xfade=transition={tr}:duration={TD}:offset={off:.3f}[vx{i}];"
                   f"[{pa}][a{i}]acrossfade=d={TD}[ax{i}];")
            pv, pa = f"vx{i}", f"ax{i}"
        # final loudness trim: segments land ~-13.7 LUFS, target ~-15/-16
        fc += f"[{pa}]volume=0dB[aout]"
        run(["ffmpeg", "-y", "-v", "error"] + ins +
            ["-filter_complex", fc, "-map", f"[{pv}]", "-map", "[aout]",
             "-c:v", "libx264", "-profile:v", "high", "-level", "4.0",
             "-pix_fmt", "yuv420p", "-preset", "veryfast", "-crf", "21", "-r", str(FPS),
             "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
             "-movflags", "+faststart", final])
        # chapters
        t = 0.0; chapters = []
        names = dict(CHAPTERS)
        for j, (name, _, d) in enumerate(self.segments):
            chapters.append((t, names.get(name, name)))
            t += d - (0.35 if j < len(self.segments) - 1 else 0)
        ch_path = os.path.join(self.out, "chapters.txt")
        with open(ch_path, "w") as f:
            for start, label in chapters:
                f.write(f"{int(start//60):02d}:{int(start%60):02d} {label}\n")
        json.dump([{"segment": n, "start_s": round(s, 2), "duration_s": round(d, 2)}
                   for (n, _, d), (s, _) in zip(self.segments, chapters)],
                  open(os.path.join(self.out, "segments.json"), "w"), indent=2)
        return final, chapters

def qc(final, out_dir):
    probe = json.loads(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries",
         "stream=codec_name,width,height,r_frame_rate,sample_rate,channels:"
         "format=duration,size", "-of", "json", final]))
    sil = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", final, "-vn",
                          "-af", "silencedetect=n=-45dB:d=1.0", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    silences = re.findall(r"silence_start: ([\d.]+).*?silence_duration: ([\d.]+)",
                          sil, re.S)
    loud = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", final, "-vn",
                           "-af", "ebur128=peak=true", "-f", "null", "-"],
                          capture_output=True, text=True).stderr
    m = re.search(r"Integrated loudness:\s+I:\s+(-?[\d.]+) LUFS.*?True peak:\s+Peak:\s+(-?[\d.]+) dBFS", loud, re.S)
    # contact sheet: 12 frames across the video
    total = float(probe["format"]["duration"])
    sheet = os.path.join(out_dir, "contact-sheet.jpg")
    frames = []
    for i in range(12):
        fp = os.path.join(out_dir, f".qcframe{i}.jpg")
        run(["ffmpeg", "-y", "-v", "error", "-ss", str(total * (i + 0.5) / 12),
             "-i", final, "-frames:v", "1", "-vf", "scale=426:240", fp])
        frames.append(fp)
    montage = Image.new("RGB", (426 * 4, 240 * 3), (0, 0, 0))
    for i, fp in enumerate(frames):
        montage.paste(Image.open(fp), ((i % 4) * 426, (i // 4) * 240))
        os.remove(fp)
    montage.save(sheet, quality=88)
    report = {
        "file": final, "duration_s": total,
        "size_bytes": int(probe["format"]["size"]),
        "streams": probe["streams"],
        "integrated_lufs": float(m.group(1)) if m else None,
        "true_peak_dbfs": float(m.group(2)) if m else None,
        "silences_over_1s_at_-45db": [{"start": float(a), "duration": float(b)}
                                      for a, b in silences],
        "contact_sheet": sheet,
    }
    with open(os.path.join(out_dir, "qc-report.json"), "w") as f:
        json.dump(report, f, indent=2)
    with open(os.path.join(out_dir, "qc-report.md"), "w") as f:
        f.write(f"# QC report\n\n- File: `{final}`\n- Duration: {total:.2f}s "
                f"({int(total//60)}:{int(total%60):02d})\n"
                f"- Size: {report['size_bytes']/1e6:.1f} MB\n"
                f"- Streams: {json.dumps(probe['streams'])}\n"
                f"- Integrated loudness: {report['integrated_lufs']} LUFS, "
                f"peak {report['true_peak_dbfs']} dBFS\n"
                f"- Silences >1s at -45dB: {report['silences_over_1s_at_-45db']}\n"
                f"- Contact sheet: `{sheet}`\n")
    return report

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("package"); ap.add_argument("--out", required=True)
    ap.add_argument("--title", default="How I Make AI Anime Fights That Actually Look Real")
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    asm = Assembler(args.package, args.out, args.title)
    final, chapters = asm.build()
    report = qc(final, args.out)
    print("FINAL", final, f"{report['duration_s']:.1f}s",
          f"{report['size_bytes']/1e6:.1f}MB", report["integrated_lufs"], "LUFS")
    for start, label in chapters:
        print(f"{int(start//60):02d}:{int(start%60):02d} {label}")

if __name__ == "__main__":
    main()
