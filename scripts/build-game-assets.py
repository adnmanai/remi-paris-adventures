#!/usr/bin/env python3
"""
High-craft procedural + curated watercolor asset generator for:
  - Seamless painterly 3D spherical planet textures (1024x512, zero stretched faces)
    -> public/games/assets/textures/planet_<story_id>.jpg
  - Soft-focus atmospheric 2D parallax matte-painting backdrops (1280x720)
    -> public/games/assets/backdrops/act_<story_id>.jpg
  - Crisp color-graded Arcade showcase cards (1280x800)
    -> public/games/assets/cards/<story_id>_card.jpg

Usage:
  python3 scripts/build-game-assets.py
"""
import math
import random
from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "public" / "assets"
OUT_TEX = ROOT / "public" / "games" / "assets" / "textures"
OUT_BG = ROOT / "public" / "games" / "assets" / "backdrops"
OUT_CARDS = ROOT / "public" / "games" / "assets" / "cards"

for d in (OUT_TEX, OUT_BG, OUT_CARDS):
    d.mkdir(parents=True, exist_ok=True)


def lerp(a, b, t):
    return a + (b - a) * t


def lerp_rgb(c1, c2, t):
    t = max(0.0, min(1.0, t))
    return (
        int(lerp(c1[0], c2[0], t)),
        int(lerp(c1[1], c2[1], t)),
        int(lerp(c1[2], c2[2], t)),
    )


def build_painterly_planet_texture(c_base, c_mid, c_hi, c_pole, seed, out_path, mode="hills"):
    """
    Generates a truly seamless 1024x512 equirectangular painterly watercolor terrain
    texture using spherical-coordinate trigonometry so poles & seams NEVER pinch or tear.
    """
    w, h = 1024, 512
    rng = random.Random(seed)
    # Random harmonic phases for organic brush-painted continents / cloud bands
    phases = [rng.uniform(0, math.tau) for _ in range(8)]
    im = Image.new("RGB", (w, h), c_base)
    px = im.load()

    for y in range(h):
        lat = (y / (h - 1) - 0.5) * math.pi  # -pi/2 .. pi/2
        clat = math.cos(lat)
        slat = math.sin(lat)
        pole_t = abs(slat) ** 2.6

        for x in range(w):
            lon = (x / w) * math.tau
            sx = clat * math.cos(lon)
            sz = clat * math.sin(lon)
            sy = slat

            # 3D seamless spherical noise (no UV seam anywhere!)
            n1 = math.sin(sx * 3.1 + phases[0]) * math.cos(sz * 2.9 + phases[1]) * math.cos(sy * 2.4 + phases[2])
            n2 = math.sin((sx + sz) * 5.2 + phases[3]) * math.cos((sy - sz) * 4.8 + phases[4]) * 0.5
            n3 = math.cos(sx * 9.5 + phases[5]) * math.sin(sy * 8.8 + phases[6]) * 0.22
            val = (n1 + n2 + n3) * 0.5 + 0.5

            if mode == "swirls":
                val = 0.5 + 0.5 * math.sin(sy * 9.0 + n1 * 2.6 + phases[7])
            elif mode == "cobble":
                val = 0.5 + 0.5 * (n1 * 0.75 + math.sin(sx * 14.0) * math.sin(sz * 14.0) * 0.25)

            if val < 0.48:
                col = lerp_rgb(c_base, c_mid, val / 0.48)
            else:
                col = lerp_rgb(c_mid, c_hi, (val - 0.48) / 0.52)

            # Blend softly toward polar snow/cream/sky tint
            col = lerp_rgb(col, c_pole, pole_t * 0.78)
            px[x, y] = col

    # Subtle watercolor brush softening + delicate paper grain speckles
    im = im.filter(ImageFilter.GaussianBlur(radius=1.2))
    draw = ImageDraw.Draw(im, "RGBA")
    for _ in range(900):
        rx = rng.randint(0, w - 1)
        ry = rng.randint(0, h - 1)
        rr = rng.randint(3, 18)
        alpha = rng.randint(8, 22)
        c = c_hi if rng.random() > 0.45 else c_pole
        draw.ellipse((rx - rr, ry - rr // 2, rx + rr, ry + rr // 2), fill=(*c, alpha))

    im = im.filter(ImageFilter.GaussianBlur(radius=0.8))
    im.save(out_path, format="JPEG", quality=92, optimize=True, progressive=True)
    print(f"[TEX] {out_path.relative_to(ROOT)} ({out_path.stat().st_size // 1024} KB)")


def build_atmospheric_backdrop(c_top, c_mid, c_bot, glow_rgb, seed, out_path, src_hint=None):
    """
    Creates a studio-grade 1280x720 atmospheric matte-painting backdrop with
    soft watercolor washes, distant rolling Parisian horizon, and optional dreamy
    low-opacity motif tint — zero sharp overlaps behind foreground Rayman gameplay.
    """
    w, h = 1280, 720
    im = Image.new("RGB", (w, h), c_mid)
    px = im.load()
    for y in range(h):
        t = y / (h - 1)
        if t < 0.55:
            col = lerp_rgb(c_top, c_mid, t / 0.55)
        else:
            col = lerp_rgb(c_mid, c_bot, (t - 0.55) / 0.45)
        for x in range(w):
            px[x, y] = col

    # Soft radial golden/pastel sun bloom
    bloom = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    bd = ImageDraw.Draw(bloom)
    bx, by = int(w * 0.72), int(h * 0.28)
    for r in range(280, 20, -24):
        alpha = int(14 * (1 - r / 300) ** 1.3)
        bd.ellipse((bx - r, by - r, bx + r, by + r), fill=(*glow_rgb, alpha))
    im = Image.alpha_composite(im.convert("RGBA"), bloom)

    # Blend subtle dreamy texture wash from the story's real hero illustration if present
    if src_hint and src_hint.exists():
        art = Image.open(src_hint).convert("RGB")
        art = ImageOps.fit(art, (w, h), method=Image.Resampling.LANCZOS)
        art = art.filter(ImageFilter.GaussianBlur(radius=18))
        art = ImageEnhance.Color(art).enhance(0.65)
        im = Image.blend(im.convert("RGB"), art, alpha=0.14).convert("RGBA")

    # Distant watercolor cloud puffs
    rng = random.Random(seed)
    clouds = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    cd = ImageDraw.Draw(clouds)
    for _ in range(14):
        cx = rng.randint(-60, w + 60)
        cy = rng.randint(int(h * 0.12), int(h * 0.62))
        rw = rng.randint(90, 210)
        rh = rng.randint(36, 78)
        cd.ellipse((cx - rw, cy - rh, cx + rw, cy + rh), fill=(250, 246, 238, rng.randint(24, 52)))
    clouds = clouds.filter(ImageFilter.GaussianBlur(radius=12))
    im = Image.alpha_composite(im, clouds).convert("RGB")

    # Delicate watercolor paper texture grain
    draw = ImageDraw.Draw(im, "RGBA")
    for _ in range(2400):
        rx = rng.randint(0, w - 1)
        ry = rng.randint(0, h - 1)
        a = rng.randint(4, 12)
        c = (250, 246, 238, a) if rng.random() > 0.5 else (46, 41, 37, a // 2)
        draw.point((rx, ry), fill=c)

    im.save(out_path, format="JPEG", quality=90, optimize=True, progressive=True)
    print(f"[BG ] {out_path.relative_to(ROOT)} ({out_path.stat().st_size // 1024} KB)")


def build_showcase_card(src: Path, out_path: Path):
    if not src.exists():
        return
    im = Image.open(src).convert("RGB")
    im = ImageOps.fit(im, (1280, 800), method=Image.Resampling.LANCZOS)
    im = ImageEnhance.Color(im).enhance(1.10)
    im = ImageEnhance.Contrast(im).enhance(1.06)
    im = ImageEnhance.Sharpness(im).enhance(1.08)
    im.save(out_path, format="JPEG", quality=92, optimize=True, progressive=True)
    print(f"[CRD] {out_path.relative_to(ROOT)} ({out_path.stat().st_size // 1024} KB)")


def main():
    planet_specs = [
        # (story_id, base, mid, hi, pole, seed, mode, sky_top, sky_mid, sky_bot, glow, card_src)
        (
            "story_01",
            (184, 98, 54), (217, 134, 72), (247, 201, 122), (250, 240, 224), 101, "cobble",
            (242, 202, 178), (250, 238, 220), (228, 192, 168), (255, 228, 160),
            ASSETS / "story_01" / "spread_07.jpg",
        ),
        (
            "story_02",
            (116, 102, 152), (155, 134, 184), (192, 224, 244), (244, 246, 252), 202, "swirls",
            (196, 188, 224), (234, 230, 244), (178, 204, 226), (225, 242, 255),
            ASSETS / "story_02" / "spread_08.jpg",
        ),
        (
            "story_03",
            (72, 128, 86), (91, 154, 104), (156, 198, 132), (242, 246, 228), 303, "hills",
            (194, 224, 196), (244, 246, 232), (192, 218, 184), (255, 240, 184),
            ASSETS / "story_03" / "spread_08.jpg",
        ),
        (
            "story_04",
            (168, 84, 72), (214, 132, 92), (247, 201, 104), (248, 238, 222), 404, "cobble",
            (172, 198, 220), (242, 220, 188), (224, 176, 140), (255, 222, 148),
            ASSETS / "story_04" / "spread_03.jpg",
        ),
        (
            "story_05",
            (36, 56, 84), (59, 122, 140), (140, 168, 198), (236, 232, 218), 505, "swirls",
            (30, 40, 78), (58, 78, 124), (108, 92, 142), (247, 212, 122),
            ASSETS / "story_05" / "spread_01.jpg",
        ),
        (
            "story_07",
            (198, 152, 74), (247, 201, 72), (250, 242, 214), (252, 250, 244), 707, "swirls",
            (168, 218, 244), (248, 244, 234), (212, 232, 244), (255, 242, 192),
            ASSETS / "turnarounds" / "gigi_giraffe_turnaround_sheet.jpg",
        ),
    ]

    for sid, cb, cm, ch, cp, seed, mode, st, sm, sb, glow, csrc in planet_specs:
        build_painterly_planet_texture(cb, cm, ch, cp, seed, OUT_TEX / f"planet_{sid}.jpg", mode=mode)
        build_atmospheric_backdrop(st, sm, sb, glow, seed + 50, OUT_BG / f"act_{sid}.jpg", src_hint=csrc)
        build_showcase_card(csrc, OUT_CARDS / f"{sid}_card.jpg")

    print("All high-craft painterly game assets built successfully!")


if __name__ == "__main__":
    main()
