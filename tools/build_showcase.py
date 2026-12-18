"""Builds showcase images from the bundled wallpaper previews in images/catalog/.

Usage: python tools/build_showcase.py   (run tools/build_catalog.py first)

Writes:
  images/screenshots/showcase-monitors.png  three monitors, a different wallpaper on each
  images/screenshots/showcase-grid.png      all bundled wallpapers in a grid with names
  images/screenshots/showcase.gif           four animated wallpapers side by side

Only real frames of the wallpapers' own previews are used; nothing is captured from a screen.
"""
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageSequence

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "images" / "catalog"
OUT = ROOT / "images" / "screenshots"
BG = (17, 19, 26)


def font(size: int):
    for name in ("segoeuib.ttf", "arialbd.ttf", "DejaVuSans-Bold.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def frame(wallpaper_id: str, index: int = 0) -> Image.Image:
    with Image.open(CATALOG / f"{wallpaper_id}.gif") as gif:
        gif.seek(min(index, gif.n_frames - 1))
        return gif.convert("RGB")


def monitor(screen: Image.Image, width: int) -> Image.Image:
    """A simple monitor: bezel, screen, stand."""
    height = width * 9 // 16
    bezel = 10
    out = Image.new("RGBA", (width + bezel * 2, height + bezel * 2 + 60), (0, 0, 0, 0))
    draw = ImageDraw.Draw(out)
    draw.rounded_rectangle((0, 0, width + bezel * 2, height + bezel * 2), 12, fill=(36, 38, 46))
    out.paste(screen.resize((width, height), Image.LANCZOS), (bezel, bezel))
    cx = out.width // 2
    draw.rectangle((cx - 14, height + bezel * 2, cx + 14, height + bezel * 2 + 40), fill=(48, 50, 60))
    draw.rounded_rectangle((cx - 90, height + bezel * 2 + 40, cx + 90, height + bezel * 2 + 52), 6, fill=(48, 50, 60))
    return out


def showcase_monitors():
    ids = ["koi-pond", "city-2am", "medusae"]
    screens = [monitor(frame(i, 10), w) for i, w in zip(ids, (520, 720, 520))]
    gap = 30
    width = sum(s.width for s in screens) + gap * (len(screens) + 1)
    height = max(s.height for s in screens) + gap * 2
    canvas = Image.new("RGB", (width, height), BG)
    x = gap
    for s in screens:
        canvas.paste(s, (x, height - gap - s.height), s)
        x += s.width + gap
    canvas.save(OUT / "showcase-monitors.png", optimize=True)


def showcase_grid(items):
    cols, tile_w, tile_h, pad = 4, 400, 225, 16
    rows = (len(items) + cols - 1) // cols
    label = font(20)
    canvas = Image.new("RGB", (cols * (tile_w + pad) + pad, rows * (tile_h + pad + 34) + pad), BG)
    draw = ImageDraw.Draw(canvas)
    for n, item in enumerate(items):
        x = pad + (n % cols) * (tile_w + pad)
        y = pad + (n // cols) * (tile_h + pad + 34)
        canvas.paste(frame(item["id"], 12).resize((tile_w, tile_h), Image.LANCZOS), (x, y))
        draw.text((x + 2, y + tile_h + 6), item["name"], fill=(235, 236, 240), font=label)
    canvas.save(OUT / "showcase-grid.png", optimize=True)


def showcase_gif():
    ids = ["koi-pond", "medusae", "space-constellations", "low-poly-light"]
    tile_w, tile_h, pad = 320, 180, 6
    sources = [Image.open(CATALOG / f"{i}.gif") for i in ids]
    count = min(s.n_frames for s in sources)
    frames = []
    for index in range(0, count, 2):
        canvas = Image.new("RGB", (tile_w * 2 + pad * 3, tile_h * 2 + pad * 3), BG)
        for n, source in enumerate(sources):
            source.seek(index)
            tile = source.convert("RGB").resize((tile_w, tile_h), Image.LANCZOS)
            canvas.paste(tile, (pad + (n % 2) * (tile_w + pad), pad + (n // 2) * (tile_h + pad)))
        frames.append(canvas.quantize(colors=255, method=Image.MEDIANCUT))
    frames[0].save(OUT / "showcase.gif", save_all=True, append_images=frames[1:], duration=180, loop=0, optimize=True)
    for s in sources:
        s.close()


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    items = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    showcase_monitors()
    showcase_grid(items)
    showcase_gif()
    for p in sorted(OUT.glob("showcase*")):
        print(f"{p.relative_to(ROOT)}  {p.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
