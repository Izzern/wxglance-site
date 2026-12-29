"""Builds the website's "Your art, the real sky" picture: one continuous desktop, left third clear, middle cloudy,
right snow. Each shot is lined up on the clear one first (screenshots can differ by a few pixels in width).

    python three_skies.py CLEAR.png CLOUDY.png SNOW.png OUT.webp

Then copy OUT.webp to site/assets/shots/2-three-skies.webp and bump the ?v= tag in index.html."""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 2468, 1388            # 16:9, taskbar cut off at the bottom; desktop icons on the left are kept


def offset(ref, img):
    """How many pixels img is shifted against ref (img x = ref x - dx), found on the forest and shoreline."""
    a = np.asarray(ref.convert("L"), dtype=np.float32)
    b = np.asarray(img.convert("L"), dtype=np.float32)
    best = None
    for dx in range(-8, 9):
        for dy in range(-4, 5):
            e = np.abs(a[900 + dy:1150 + dy, 200 + dx:2300 + dx] - b[900:1150, 200:2300]).mean()
            if best is None or e < best[0]:
                best = (e, dx, dy)
    return best[1], best[2]


def main(clear, cloudy, snow, out):
    ref = Image.open(clear).convert("RGB")
    shots = [ref]
    for p in (cloudy, snow):
        im = Image.open(p).convert("RGB")
        dx, dy = offset(ref, im)
        canvas = Image.new("RGB", ref.size)
        canvas.paste(im, (dx, dy))          # move it onto the clear shot's pixel grid
        shots.append(canvas)
    pic = Image.new("RGB", (W, H))
    cuts = [0, W // 3, 2 * W // 3, W]
    for i, im in enumerate(shots):
        pic.paste(im.crop((cuts[i], 0, cuts[i + 1], H)), (cuts[i], 0))
    d = ImageDraw.Draw(pic)
    for x in cuts[1:3]:
        d.rectangle((x - 1, 0, x + 1, H), fill=(255, 255, 255))
    try:
        f = ImageFont.truetype("DejaVuSans-Bold.ttf", 44)
    except OSError:
        f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 44)
    for i, lab in enumerate(("Clear", "Cloudy", "Snow")):
        tw = d.textlength(lab, font=f)
        x, y = (cuts[i] + cuts[i + 1]) / 2 - tw / 2, H - 100   # centred, clear of the desktop icons in the corner
        tb = d.textbbox((x, y), lab, font=f)
        d.rounded_rectangle((tb[0] - 18, tb[1] - 12, tb[2] + 18, tb[3] + 12), radius=12, fill=(13, 22, 40))
        d.text((x, y), lab, font=f, fill=(255, 255, 255))
    pic.resize((1600, round(H * 1600 / W)), Image.LANCZOS).save(out, "WEBP", quality=80, method=4)


if __name__ == "__main__":
    main(*sys.argv[1:5])
