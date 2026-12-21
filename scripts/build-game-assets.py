#!/usr/bin/env python3
"""
Builds high-craft game visual assets directly from the repository's real
watercolor illustrations in public/assets/:
  - Seamless equirectangular planet textures -> public/games/assets/textures/planet_<story_id>.jpg
  - Soft atmospheric 2D parallax backdrops  -> public/games/assets/backdrops/act_<story_id>.jpg
  - Crisp Arcade Hub showcase cards         -> public/games/assets/cards/<story_id>_card.jpg

Usage:
  python3 scripts/build-game-assets.py
"""
from pathlib import Path
from PIL import Image, ImageEnhance, ImageFilter, ImageOps

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "public" / "assets"
OUT_TEX = ROOT / "public" / "games" / "assets" / "textures"
OUT_BG = ROOT / "public" / "games" / "assets" / "backdrops"
OUT_CARDS = ROOT / "public" / "games" / "assets" / "cards"

for d in (OUT_TEX, OUT_BG, OUT_CARDS):
    d.mkdir(parents=True, exist_ok=True)


def make_seamless_planet_texture(sources: list[Path], tint: tuple[int, int, int], out_path: Path):
    """Creates a 1024x512 horizontally seamless equirectangular watercolor wrap."""
    w, h = 1024, 512
    panel_w = w // 2
    canvas = Image.new("RGB", (w, h), tint)

    imgs = [Image.open(p).convert("RGB") for p in sources if p.exists()]
    if not imgs:
        canvas.save(out_path, quality=88, optimize=True, progressive=True)
        return

    # Crop central illustrated strip from each source and place in left/right halves
    left_src = ImageOps.fit(imgs[0], (panel_w, int(h * 0.88)), method=Image.Resampling.LANCZOS)
    right_src = ImageOps.fit(
        imgs[1] if len(imgs) > 1 else ImageOps.mirror(imgs[0]),
        (panel_w, int(h * 0.88)),
        method=Image.Resampling.LANCZOS,
    )

    # Mirror edge blending so left/right seam wraps invisibly around the 3D sphere
    y_off = int(h * 0.06)
    canvas.paste(left_src, (0, y_off))
    canvas.paste(right_src, (panel_w, y_off))

    # Gentle horizontal mirror seam smoothing at x=0/w and x=panel_w
    blend_w = 48
    px = canvas.load()
    for x in range(blend_w):
        t = x / float(blend_w)
        # Smooth center seam
        x_l = panel_w - blend_w + x
        x_r = panel_w + x
        for y in range(h):
            rl, gl, bl = px[x_l, y]
            rr, gr, br = px[x_r, y]
            m = (
                int(rl * (1 - t) + rr * t),
                int(gl * (1 - t) + gr * t),
                int(bl * (1 - t) + br * t),
            )
            px[x_l, y] = m
            px[x_r, y] = m
        # Smooth outer wrap seam (0 and w-1)
        xo_l = x
        xo_r = w - 1 - x
        for y in range(h):
            r1, g1, b1 = px[xo_l, y]
            r2, g2, b2 = px[xo_r, y]
            m = (
                int((r1 + r2) * 0.5),
                int((g1 + g2) * 0.5),
                int((b1 + b2) * 0.5),
            )
            a = (1 - t) * 0.65
            px[xo_l, y] = (
                int(r1 * (1 - a) + m[0] * a),
                int(g1 * (1 - a) + m[1] * a),
                int(b1 * (1 - a) + m[2] * a),
            )
            px[xo_r, y] = (
                int(r2 * (1 - a) + m[0] * a),
                int(g2 * (1 - a) + m[1] * a),
                int(b2 * (1 - a) + m[2] * a),
            )

    # Soft polar fade toward tint so poles never pinch harshly
    tint_layer = Image.new("RGB", (w, h), tint)
    mask = Image.new("L", (w, h), 0)
    mpx = mask.load()
    pole_h = int(h * 0.24)
    for y in range(h):
        if y < pole_h:
            val = int(255 * ((1 - y / pole_h) ** 1.6))
        elif y > h - pole_h:
            val = int(255 * (((y - (h - pole_h)) / pole_h) ** 1.6))
        else:
            val = 0
        for x in range(w):
            mpx[x, y] = val

    canvas = Image.composite(tint_layer, canvas, mask)
    canvas = ImageEnhance.Color(canvas).enhance(1.12)
    canvas = ImageEnhance.Contrast(canvas).enhance(1.06)
    canvas.save(out_path, format="JPEG", quality=88, optimize=True, progressive=True)
    print(f"[TEX] {out_path.relative_to(ROOT)} ({out_path.stat().st_size // 1024} KB)")


def make_backdrop(src: Path, tint: tuple[int, int, int], out_path: Path):
    """Creates a dreamy wide 1280x720 atmospheric watercolor backdrop for the 2D game."""
    if not src.exists():
        return
    im = Image.open(src).convert("RGB")
    im = ImageOps.fit(im, (1280, 720), method=Image.Resampling.LANCZOS)
    im = im.filter(ImageFilter.GaussianBlur(radius=3.2))
    im = ImageEnhance.Color(im).enhance(0.88)
    wash = Image.new("RGB", (1280, 720), tint)
    im = Image.blend(im, wash, alpha=0.42)
    im.save(out_path, format="JPEG", quality=82, optimize=True, progressive=True)
    print(f"[BG ] {out_path.relative_to(ROOT)} ({out_path.stat().st_size // 1024} KB)")


def make_card(src: Path, out_path: Path):
    if not src.exists():
        return
    im = Image.open(src).convert("RGB")
    im = ImageOps.fit(im, (960, 600), method=Image.Resampling.LANCZOS)
    im = ImageEnhance.Color(im).enhance(1.08)
    im.save(out_path, format="JPEG", quality=86, optimize=True, progressive=True)
    print(f"[CRD] {out_path.relative_to(ROOT)} ({out_path.stat().st_size // 1024} KB)")


def main():
    specs = [
        ("story_01", [ASSETS / "story_01" / "spread_01.jpg", ASSETS / "story_01" / "spread_07.jpg"], (235, 198, 168)),
        ("story_02", [ASSETS / "story_02" / "spread_03.jpg", ASSETS / "story_02" / "spread_08.jpg"], (202, 192, 224)),
        ("story_03", [ASSETS / "story_03" / "spread_01.jpg", ASSETS / "story_03" / "spread_08.jpg"], (185, 214, 182)),
        ("story_04", [ASSETS / "story_04" / "spread_01.jpg", ASSETS / "story_04" / "spread_08.jpg"], (228, 200, 172)),
        ("story_05", [ASSETS / "story_05" / "spread_01.jpg", ASSETS / "covers" / "story_05_cover.jpg"], (58, 76, 118)),
        ("story_07", [ASSETS / "turnarounds" / "gigi_giraffe_turnaround_sheet.jpg", ASSETS / "cast" / "gigi.jpg"], (236, 224, 178)),
    ]
    for sid, srcs, tint in specs:
        make_seamless_planet_texture(srcs, tint, OUT_TEX / f"planet_{sid}.jpg")
        make_backdrop(srcs[0], tint, OUT_BG / f"act_{sid}.jpg")
        make_card(srcs[0], OUT_CARDS / f"{sid}_card.jpg")

    print("Done building all game visual assets!")


if __name__ == "__main__":
    main()
