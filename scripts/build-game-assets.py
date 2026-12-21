#!/usr/bin/env python3
"""
High-craft 2K procedural + watercolor asset generator for:
  - Crisp 2048x1024 seamless spherical painterly planet terrain textures
    with Parisian cobblestone paths, Seine river ribbons, flowerbeds & cloud bands
    (using NumPy 3D spherical vector math — zero stretched faces, zero UV seams!)
    -> public/games/assets/textures/planet_<story_id>.jpg
  - Soft-focus atmospheric 2D parallax matte-painting backdrops (1440x810)
    -> public/games/assets/backdrops/act_<story_id>.jpg
  - Crisp color-graded Arcade showcase cards (1280x800)
    -> public/games/assets/cards/<story_id>_card.jpg

Usage:
  python3 scripts/build-game-assets.py
"""
import math
import random
from pathlib import Path
import numpy as np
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


def build_painterly_planet_texture(c_base, c_mid, c_hi, c_path, c_pole, seed, out_path, mode="cobble"):
    """
    Generates a crisp 2048x1024 equirectangular storybook planet terrain texture
    using vectorized 3D unit-sphere coordinates (sx, sy, sz) so poles & wrap-around
    seams are 100% seamless while providing rich ground detail under Rémi's feet!
    """
    w, h = 2048, 1024
    rng = random.Random(seed)
    ph = [rng.uniform(0, math.tau) for _ in range(10)]

    lat = np.linspace(-math.pi / 2, math.pi / 2, h, dtype=np.float32)[:, None]
    lon = np.linspace(0.0, math.tau, w, endpoint=False, dtype=np.float32)[None, :]

    clat = np.cos(lat)
    sy = np.broadcast_to(np.sin(lat), (h, w))
    sx = clat * np.cos(lon)
    sz = clat * np.sin(lon)

    # Multi-octave seamless 3D watercolor terrain noise
    n1 = np.sin(sx * 3.2 + ph[0]) * np.cos(sz * 3.0 + ph[1]) * np.cos(sy * 2.6 + ph[2])
    n2 = np.sin((sx + sz) * 6.4 + ph[3]) * np.cos((sy - sz) * 5.8 + ph[4]) * 0.5
    n3 = np.cos(sx * 13.0 + ph[5]) * np.sin(sy * 12.0 + sz * 9.0 + ph[6]) * 0.25
    n4 = np.sin(sx * 28.0 + sz * 24.0 + ph[7]) * np.cos(sy * 26.0 + ph[8]) * 0.12
    val = np.clip((n1 + n2 + n3 + n4) * 0.45 + 0.5, 0.0, 1.0)

    if mode == "swirls":
        val = 0.5 + 0.5 * np.sin(sy * 8.5 + n1 * 2.8 + n2 * 1.4 + ph[9])
    elif mode == "cobble":
        # Subtle Parisian cobblestone cellular pattern in 3D space
        stones = np.abs(np.sin(sx * 38.0 + n2 * 2.0) * np.sin(sz * 38.0 + n1 * 2.0) * np.cos(sy * 34.0))
        val = np.clip(val * 0.78 + stones * 0.28, 0.0, 1.0)
    elif mode == "hills":
        meadow = np.sin(sx * 18.0 + ph[8]) * np.cos(sz * 18.0 + ph[9]) * 0.12
        val = np.clip(val + meadow, 0.0, 1.0)

    c_base_a = np.array(c_base, dtype=np.float32)
    c_mid_a = np.array(c_mid, dtype=np.float32)
    c_hi_a = np.array(c_hi, dtype=np.float32)
    c_path_a = np.array(c_path, dtype=np.float32)
    c_pole_a = np.array(c_pole, dtype=np.float32)

    t1 = np.clip(val / 0.5, 0.0, 1.0)[..., None]
    t2 = np.clip((val - 0.5) / 0.5, 0.0, 1.0)[..., None]
    rgb = np.where(val[..., None] < 0.5, c_base_a + (c_mid_a - c_base_a) * t1, c_mid_a + (c_hi_a - c_mid_a) * t2)

    # Winding Great-Circle Storybook Path / Seine River Ribbon around the planet!
    path_wave = sy - 0.24 * np.sin(lon * 2.0 + ph[0]) - 0.12 * np.cos(lon * 3.0 + ph[3])
    path_mask = np.exp(-((path_wave / 0.095) ** 2))[..., None]
    border_mask = np.clip(np.exp(-((path_wave / 0.125) ** 2)) - np.exp(-((path_wave / 0.095) ** 2)), 0.0, 1.0)[..., None]
    rgb = rgb * (1.0 - border_mask * 0.35) + c_pole_a * (border_mask * 0.35)
    rgb = rgb * (1.0 - path_mask * 0.86) + c_path_a * (path_mask * 0.86)

    # Secondary crossing garden promenade path
    cross_wave = sx * math.cos(ph[2]) + sz * math.sin(ph[2]) - 0.16 * np.sin(sy * 4.0)
    cross_mask = (np.exp(-((cross_wave / 0.075) ** 2)) * (1.0 - np.abs(sy) ** 2))[..., None]
    rgb = rgb * (1.0 - cross_mask * 0.72) + c_path_a * (cross_mask * 0.72)

    # Gentle polar crown tint (soft pastel plaza at north & south poles)
    pole_t = (np.abs(sy) ** 3.6)[..., None] * 0.55
    rgb = rgb * (1.0 - pole_t) + c_pole_a * pole_t

    # Fine cold-press watercolor paper grain
    grain = np.random.default_rng(seed).normal(0.0, 4.2, size=(h, w, 1)).astype(np.float32)
    rgb = np.clip(rgb + grain, 0, 255).astype(np.uint8)

    im = Image.fromarray(rgb, mode="RGB")
    draw = ImageDraw.Draw(im, "RGBA")
    # Hand-dabbed watercolor blossoms / stars / foam flecks away from poles
    for _ in range(1400):
        ry = rng.randint(int(h * 0.12), int(h * 0.88))
        rx = rng.randint(0, w - 1)
        rr = rng.randint(2, 9)
        alpha = rng.randint(18, 52)
        c = c_hi if rng.random() > 0.4 else c_pole
        if rx > r_safe(rr, w):
            continue
        draw.ellipse((rx - rr, ry - max(1, rr // 2), rx + rr, ry + max(1, rr // 2)), fill=(*c, alpha))

    im.save(out_path, format="JPEG", quality=93, optimize=True, progressive=True)
    print(f"[TEX 2K] {out_path.relative_to(ROOT)} ({out_path.stat().st_size // 1024} KB)")


def r_safe(rr, w):
    return w - rr - 2


def build_atmospheric_backdrop(c_top, c_mid, c_bot, glow_rgb, seed, out_path, src_hint=None):
    w, h = 1440, 810
    y_t = np.linspace(0.0, 1.0, h, dtype=np.float32)[:, None, None]
    c_top_a = np.array(c_top, dtype=np.float32)
    c_mid_a = np.array(c_mid, dtype=np.float32)
    c_bot_a = np.array(c_bot, dtype=np.float32)

    t1 = np.clip(y_t / 0.55, 0.0, 1.0)
    t2 = np.clip((y_t - 0.55) / 0.45, 0.0, 1.0)
    grad = np.where(y_t < 0.55, c_top_a + (c_mid_a - c_top_a) * t1, c_mid_a + (c_bot_a - c_mid_a) * t2)
    grad = np.broadcast_to(grad, (h, w, 3)).copy()
    im = Image.fromarray(np.clip(grad, 0, 255).astype(np.uint8), mode="RGB")

    bloom = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    bd = ImageDraw.Draw(bloom)
    bx, by = int(w * 0.74), int(h * 0.26)
    for r in range(340, 20, -24):
        alpha = int(16 * (1 - r / 360) ** 1.3)
        bd.ellipse((bx - r, by - r, bx + r, by + r), fill=(*glow_rgb, alpha))
    im = Image.alpha_composite(im.convert("RGBA"), bloom)

    if src_hint and src_hint.exists():
        art = Image.open(src_hint).convert("RGB")
        art = ImageOps.fit(art, (w, h), method=Image.Resampling.LANCZOS)
        art = art.filter(ImageFilter.GaussianBlur(radius=20))
        art = ImageEnhance.Color(art).enhance(0.70)
        im = Image.blend(im.convert("RGB"), art, alpha=0.15).convert("RGBA")

    rng = random.Random(seed)
    clouds = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    cd = ImageDraw.Draw(clouds)
    for _ in range(16):
        cx = rng.randint(-60, w + 60)
        cy = rng.randint(int(h * 0.10), int(h * 0.58))
        rw = rng.randint(100, 240)
        rh = rng.randint(38, 86)
        cd.ellipse((cx - rw, cy - rh, cx + rw, cy + rh), fill=(250, 246, 238, rng.randint(28, 58)))
    clouds = clouds.filter(ImageFilter.GaussianBlur(radius=14))
    im = Image.alpha_composite(im, clouds).convert("RGB")

    im.save(out_path, format="JPEG", quality=91, optimize=True, progressive=True)
    print(f"[BG    ] {out_path.relative_to(ROOT)} ({out_path.stat().st_size // 1024} KB)")


def build_showcase_card(src: Path, out_path: Path):
    if not src.exists():
        return
    im = Image.open(src).convert("RGB")
    im = ImageOps.fit(im, (1280, 800), method=Image.Resampling.LANCZOS)
    im = ImageEnhance.Color(im).enhance(1.10)
    im = ImageEnhance.Contrast(im).enhance(1.06)
    im = ImageEnhance.Sharpness(im).enhance(1.08)
    im.save(out_path, format="JPEG", quality=92, optimize=True, progressive=True)
    print(f"[CRD   ] {out_path.relative_to(ROOT)} ({out_path.stat().st_size // 1024} KB)")


def main():
    planet_specs = [
        # (story_id, base, mid, hi, path_ribbon, pole, seed, mode, sky_top, sky_mid, sky_bot, glow, card_src)
        (
            "story_01",
            (176, 118, 76), (214, 156, 102), (244, 206, 138), (235, 222, 202), (248, 238, 220), 101, "cobble",
            (242, 202, 178), (250, 238, 220), (228, 192, 168), (255, 228, 160),
            ASSETS / "story_01" / "spread_07.jpg",
        ),
        (
            "story_02",
            (108, 126, 174), (155, 140, 192), (196, 232, 250), (124, 196, 232), (242, 248, 255), 202, "swirls",
            (196, 188, 224), (234, 230, 244), (178, 204, 226), (225, 242, 255),
            ASSETS / "story_02" / "spread_08.jpg",
        ),
        (
            "story_03",
            (74, 138, 88), (104, 172, 112), (168, 212, 140), (238, 216, 176), (236, 244, 218), 303, "hills",
            (194, 224, 196), (244, 246, 232), (192, 218, 184), (255, 240, 184),
            ASSETS / "story_03" / "spread_08.jpg",
        ),
        (
            "story_04",
            (172, 124, 98), (212, 164, 126), (244, 212, 158), (88, 156, 184), (246, 236, 218), 404, "cobble",
            (172, 198, 220), (242, 220, 188), (224, 176, 140), (255, 222, 148),
            ASSETS / "story_04" / "spread_03.jpg",
        ),
        (
            "story_05",
            (46, 68, 98), (74, 112, 138), (132, 164, 192), (196, 178, 132), (218, 224, 236), 505, "cobble",
            (30, 40, 78), (58, 78, 124), (108, 92, 142), (247, 212, 122),
            ASSETS / "story_05" / "spread_01.jpg",
        ),
        (
            "story_07",
            (212, 174, 96), (247, 210, 108), (252, 244, 220), (255, 252, 246), (254, 252, 248), 707, "swirls",
            (168, 218, 244), (248, 244, 234), (212, 232, 244), (255, 242, 192),
            ASSETS / "story_07" / "spread_01.jpg",
        ),
    ]

    for sid, cb, cm, ch, cpath, cp, seed, mode, st, sm, sb, glow, csrc in planet_specs:
        build_painterly_planet_texture(cb, cm, ch, cpath, cp, seed, OUT_TEX / f"planet_{sid}.jpg", mode=mode)
        build_atmospheric_backdrop(st, sm, sb, glow, seed + 50, OUT_BG / f"act_{sid}.jpg", src_hint=csrc)
        build_showcase_card(csrc, OUT_CARDS / f"{sid}_card.jpg")

    print("All 2K painterly planet terrains, backdrops & cards built successfully!")


if __name__ == "__main__":
    main()
