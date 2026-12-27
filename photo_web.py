"""Turn a photo into an animated ASCII picture that opens in your web browser.

Usage:  python photo_web.py photo.jpg
        python photo_web.py photo.jpg --cols 320 --seconds 8
"""
import argparse
import base64
import json
import os
import webbrowser
from pathlib import Path

from PIL import Image, ImageEnhance, ImageFilter, ImageOps

CHARS = " .:-=+*oxOX#%MW@"   # dark to bright
CELL_W, CELL_H = 8, 14       # size of one character in pixels

PAGE = """<!doctype html>
<html>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ASCII Photo</title>
<style>
  body { margin: 0; background: #000; text-align: center; font-family: sans-serif; }
  button { margin: 10px; padding: 8px 20px; background: #000; color: #3f6;
           border: 1px solid #3f6; border-radius: 6px; cursor: pointer; font-size: 15px; }
  canvas { display: block; margin: 0 auto; max-width: 96vw; max-height: 88vh; cursor: zoom-in; }
  canvas.full { max-width: none; max-height: none; cursor: zoom-out; }
</style>
</head>
<body>
<button id="replay">Replay</button>
<canvas id="art"></canvas>
<script>
const D = __DATA__;
const rgb = Uint8Array.from(atob(D.rgb), c => c.charCodeAt(0));
const canvas = document.getElementById("art");
const ctx = canvas.getContext("2d");
canvas.width = D.cols * D.cw;
canvas.height = D.rows * D.ch;

const RAIN = "01#%&@$*+=<>";
const TAIL = 7;
let frame = 0;

function cell(x, y) {             // draw one finished character
  const i = (y * D.cols + x) * 3;
  const r = rgb[i], g = rgb[i + 1], b = rgb[i + 2];
  const bg = v => Math.round(v * 0.7);
  const fg = v => Math.min(255, Math.round(v * 1.18 + 18));
  ctx.fillStyle = `rgb(${bg(r)},${bg(g)},${bg(b)})`;
  ctx.fillRect(x * D.cw, y * D.ch, D.cw, D.ch);
  ctx.fillStyle = `rgb(${fg(r)},${fg(g)},${fg(b)})`;
  ctx.fillText(D.text[y * D.cols + x], x * D.cw, y * D.ch);
}

function rain(x, y, head) {       // draw one falling green character
  ctx.fillStyle = "#000";
  ctx.fillRect(x * D.cw, y * D.ch, D.cw, D.ch);
  ctx.fillStyle = head ? "#eaffea" : "#22c755";
  ctx.fillText(RAIN[Math.floor(Math.random() * RAIN.length)], x * D.cw, y * D.ch);
}

function play() {
  cancelAnimationFrame(frame);
  ctx.font = "bold 13px Consolas, monospace";
  ctx.textBaseline = "top";
  ctx.fillStyle = "#000";
  ctx.fillRect(0, 0, canvas.width, canvas.height);
  const columns = Array.from({ length: D.cols }, () => ({
    delay: Math.random() * 0.35,           // share of the total time
    time: 0.4 + Math.random() * 0.25,
    done: 0
  }));
  const start = performance.now();

  function step(now) {
    const t = (now - start) / 1000 / D.seconds;
    let busy = false;
    columns.forEach((col, x) => {
      if (col.done >= D.rows) return;
      busy = true;
      const head = Math.floor((t - col.delay) / col.time * (D.rows + TAIL));
      if (head < 0) return;
      const settled = Math.min(D.rows, Math.max(0, head - TAIL));
      for (let y = col.done; y < settled; y++) cell(x, y);
      col.done = settled;
      for (let y = settled; y <= Math.min(head, D.rows - 1); y++) rain(x, y, y === head);
    });
    if (busy) frame = requestAnimationFrame(step);
  }
  frame = requestAnimationFrame(step);
}

document.getElementById("replay").onclick = play;
canvas.onclick = () => canvas.classList.toggle("full");
play();
</script>
</body>
</html>
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("photo")
    parser.add_argument("--cols", type=int, default=240, help="characters across (more = sharper)")
    parser.add_argument("--seconds", type=float, default=6, help="length of the animation")
    args = parser.parse_args()
    if args.cols < 1 or not args.seconds > 0:
        parser.error("--cols and --seconds must be more than zero.")

    img = ImageOps.exif_transpose(Image.open(args.photo)).convert("RGB")
    img = ImageOps.autocontrast(img, cutoff=1, preserve_tone=True)
    cols = args.cols
    rows = max(1, round(img.height / img.width * cols * CELL_W / CELL_H))
    small = img.resize((cols, rows), Image.LANCZOS)
    small = small.filter(ImageFilter.UnsharpMask(radius=1, percent=120))
    small = ImageEnhance.Color(small).enhance(1.1)

    data = {
        "cols": cols, "rows": rows, "cw": CELL_W, "ch": CELL_H, "seconds": args.seconds,
        "text": "".join(CHARS[v * (len(CHARS) - 1) // 255] for v in small.convert("L").tobytes()),
        "rgb": base64.b64encode(small.tobytes()).decode("ascii"),
    }
    out = Path(os.path.splitext(args.photo)[0] + "_ascii.html").resolve()
    out.write_text(PAGE.replace("__DATA__", json.dumps(data)), encoding="utf-8")
    print("Saved", out)
    webbrowser.open(out.as_uri())


if __name__ == "__main__":
    main()
