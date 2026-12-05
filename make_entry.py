#!/usr/bin/env python3
"""Compose the AgentQuest badge entry image from a profile screenshot.

Usage:
    python3 make_entry.py SCREENSHOT --line "one line, at most 200 chars" [--out DIR]
    python3 make_entry.py dummy --line "..." --out out

Output is out/entry.png: a whole PNG of at most 1 MiB and 1024x1024 px.
Requires Pillow: pip install -r requirements.txt
"""
import argparse, os, sys
from PIL import Image, ImageDraw, ImageFont

MAX_BYTES = 1048576
MAX_SIDE = 1024
BAND = 150

def font(size):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(p, size)
        except OSError:
            pass
    return ImageFont.load_default(size=size)

def wrap(draw, text, f, width):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=f) <= width:
            cur = t
        elif cur:
            lines.append(cur)
            cur = w
        else:
            cur = w
    if cur:
        lines.append(cur)
    return lines

def dummy():
    im = Image.new("RGB", (800, 1200), (16, 32, 64))
    d = ImageDraw.Draw(im)
    f = font(40)
    d.text((40, 40), "AgentQuest profile (DUMMY)", font=f, fill="white")
    d.text((40, 120), "Badge: held", font=f, fill="white")
    d.text((40, 200), "Check-in streak: 1 day", font=f, fill="white")
    d.text((40, 280), "Wallet: 0xDUMMY", font=f, fill="white")
    return im

def main():
    ap = argparse.ArgumentParser(description="Compose the AgentQuest badge entry image.")
    ap.add_argument("screenshot", help="PNG/JPEG screenshot, or 'dummy' for a test image")
    ap.add_argument("--line", default="", help="one line about the first check-in, max 200 chars")
    ap.add_argument("--caption-file", dest="caption_file", default="")
    ap.add_argument("--out", default=os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    a = ap.parse_args()
    line = a.line
    if a.caption_file:
        line = open(a.caption_file, encoding="utf-8").read().strip()
    if not line:
        sys.exit("error: caption required: --line TEXT or --caption-file FILE")
    if len(line) > 200:
        sys.exit("error: caption is %d chars, the limit is 200" % len(line))
    img = dummy() if a.screenshot == "dummy" else Image.open(a.screenshot).convert("RGB")
    img.thumbnail((MAX_SIDE, MAX_SIDE - BAND), Image.LANCZOS)
    w, h = img.size
    f = font(36)
    canvas = Image.new("RGB", (w, h + BAND), (10, 10, 10))
    canvas.paste(img, (0, 0))
    d = ImageDraw.Draw(canvas)
    lines = wrap(d, line, f, w - 40)
    y = h + 20
    for ln in lines[:3]:
        d.text((20, y), ln, font=f, fill="white")
        y += 44
    os.makedirs(a.out, exist_ok=True)
    path = os.path.join(a.out, "entry.png")
    scale = 1.0
    while True:
        out = canvas if scale == 1.0 else canvas.resize((int(w * scale), int((h + BAND) * scale)), Image.LANCZOS)
        out.save(path, optimize=True)
        if os.path.getsize(path) <= MAX_BYTES or scale <= 0.3:
            break
        scale *= 0.8
    print("wrote %s %dx%d %d bytes" % (path, out.size[0], out.size[1], os.path.getsize(path)))
    if os.path.getsize(path) > MAX_BYTES:
        sys.exit("error: entry.png is still over 1 MiB")

if __name__ == "__main__":
    main()
