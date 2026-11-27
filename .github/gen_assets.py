"""Generates the profile assets: particle-sphere banner, project cards, divider.

Everything is pure SVG (no JS) so GitHub renders it through <img>.
Dots are batched into one <path> per (size, opacity) bucket to keep files small.
"""
import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
FONT_DIR = Path("C:/Windows/Fonts")
MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, 'Liberation Mono', monospace"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Helvetica Neue', Arial, sans-serif"
BG = "#000000"


# ---------------------------------------------------------------- dots ----
def dots_to_paths(xs, ys, sizes, alphas, size_steps=(0.9, 1.3, 1.8, 2.4), alpha_steps=8):
    """Bucket dots and emit one stroked path per bucket (round caps = circles)."""
    buckets = {}
    for x, y, s, a in zip(xs, ys, sizes, alphas):
        si = min(range(len(size_steps)), key=lambda i: abs(size_steps[i] - s))
        ai = max(1, min(alpha_steps, round(a * alpha_steps)))
        buckets.setdefault((si, ai), []).append((x, y))
    out = []
    for (si, ai), pts in sorted(buckets.items()):
        d = "".join(f"M{x:.1f} {y:.1f}h0" for x, y in pts)
        out.append(
            f'<path d="{d}" stroke="#fff" stroke-opacity="{ai / alpha_steps:.2f}" '
            f'stroke-width="{size_steps[si]}" stroke-linecap="round"/>'
        )
    return "\n".join(out)


def sphere(n, radius, seed=7, dust=0.18, wobble=0.10):
    """Fibonacci sphere with a wavy radial displacement, orthographic projection.

    Returns 2D coords centred on 0, dot sizes and opacities. The limb ends up
    dense and bright on its own (projection piles points up at the edge),
    which is the look of the reference image.
    """
    rng = np.random.default_rng(seed)
    i = np.arange(n) + 0.5
    phi = np.arccos(1 - 2 * i / n)
    theta = math.pi * (1 + 5 ** 0.5) * i
    p = np.stack([np.cos(theta) * np.sin(phi), np.sin(theta) * np.sin(phi), np.cos(phi)], 1)

    # tilt so the poles don't line up with the viewer
    ax, ay = 0.55, 0.35
    rx = np.array([[1, 0, 0], [0, math.cos(ax), -math.sin(ax)], [0, math.sin(ax), math.cos(ax)]])
    ry = np.array([[math.cos(ay), 0, math.sin(ay)], [0, 1, 0], [-math.sin(ay), 0, math.cos(ay)]])
    p = p @ rx.T @ ry.T

    # smooth "liquid" displacement: a few low-frequency waves
    x, y, z = p.T
    disp = (
        0.55 * np.sin(3.1 * x + 1.7 * y + 0.4)
        + 0.45 * np.sin(2.3 * y - 2.9 * z + 1.1)
        + 0.35 * np.sin(4.7 * z + 1.3 * x + 2.0)
        + 0.25 * np.sin(6.1 * x - 5.3 * y + 0.7)
        + 0.18 * np.sin(11.0 * x + 9.0 * z + 0.3)
    ) / 1.7
    r = 1 + wobble * disp
    # dust: a fraction of points gets pushed outward and jittered
    is_dust = rng.random(n) < dust
    r = r + is_dust * np.abs(rng.normal(0, 0.06, n))
    jitter = rng.normal(0, 0.012, (n, 3)) * (1 + 3 * is_dust[:, None])
    q = p * r[:, None] + jitter

    px, py, pz = q[:, 0] * radius, q[:, 1] * radius, q[:, 2]
    limb = 1 - np.clip(np.abs(p[:, 2]), 0, 1)          # 0 facing us, 1 at the edge
    front = (p[:, 2] > 0).astype(float)
    alpha = 0.13 + 0.75 * limb ** 2.0 + 0.10 * front
    alpha = alpha * (0.75 + 0.5 * rng.random(n))
    alpha = np.where(is_dust, alpha * 0.8, alpha)
    size = 0.9 + 1.4 * limb ** 3 + 0.3 * rng.random(n)
    # a handful of bright sparks inside, like the reference
    spark = rng.random(n) < 0.006
    alpha = np.where(spark, 1.0, alpha)
    size = np.where(spark, 2.2, size)
    return px, py, np.clip(size, 0.8, 2.6), np.clip(alpha, 0.06, 1.0)


def dot_text(text, font_file, px, step, dot, origin, alpha=1.0):
    """Rasterise text then resample it as a dot matrix (no glyph outlines shipped)."""
    font = ImageFont.truetype(str(FONT_DIR / font_file), px)
    l, t, r, b = font.getbbox(text)
    img = Image.new("L", (r - l + 4, b - t + 4), 0)
    ImageDraw.Draw(img).text((2 - l, 2 - t), text, font=font, fill=255)
    a = np.asarray(img)
    xs, ys, ss, al = [], [], [], []
    for yy in range(0, a.shape[0], step):
        for xx in range(0, a.shape[1], step):
            v = a[yy : yy + step, xx : xx + step].mean() / 255
            if v > 0.35:
                xs.append(origin[0] + xx)
                ys.append(origin[1] + yy)
                ss.append(dot)
                al.append(alpha * min(1, 0.5 + v))
    return xs, ys, ss, al, a.shape[1]


def svg(w, h, body, extra_defs=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        f'fill="none" role="img">\n<defs>{extra_defs}</defs>\n{body}\n</svg>\n'
    )


def spin(cx, cy, dur, reverse=False):
    to = -360 if reverse else 360
    return (
        f'<animateTransform attributeName="transform" type="rotate" '
        f'from="0 {cx} {cy}" to="{to} {cx} {cy}" dur="{dur}s" repeatCount="indefinite"/>'
    )


# -------------------------------------------------------------- banner ----
def banner():
    W, H = 1280, 440
    cx, cy, R = 1000, H / 2, 168
    glow = (
        '<radialGradient id="g" cx="50%" cy="50%" r="50%">'
        '<stop offset="0" stop-color="#fff" stop-opacity=".05"/>'
        '<stop offset=".7" stop-color="#fff" stop-opacity=".015"/>'
        '<stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
    )
    xs, ys, ss, al = sphere(8000, R, seed=11, dust=0.22, wobble=0.12)
    core = dots_to_paths(cx + xs, cy + ys, ss, al)
    # loose outer dust ring on its own layer, counter-rotating
    rng = np.random.default_rng(3)
    n = 420
    ang = rng.random(n) * 2 * math.pi
    rad = R * (1.08 + np.abs(rng.normal(0, 0.09, n)))
    dust = dots_to_paths(cx + rad * np.cos(ang), cy + rad * np.sin(ang),
                         0.8 + 0.6 * rng.random(n), 0.08 + 0.3 * rng.random(n) ** 2)

    tx, ty, ts, ta, tw = dot_text("ghosty", "segoeui.ttf", 132, 4, 2.4, (92, 104))
    word = dots_to_paths(tx, ty, ts, ta, size_steps=(2.4,), alpha_steps=4)

    body = f"""
<rect width="{W}" height="{H}" rx="16" fill="{BG}"/>
<circle cx="{cx}" cy="{cy}" r="{R * 1.6:.0f}" fill="url(#g)"/>
<g>{spin(cx, cy, 240)}
{core}
</g>
<g>{spin(cx, cy, 420, reverse=True)}
{dust}
</g>
{word}
<g font-family="{MONO}" fill="#fff">
  <text x="98" y="300" font-size="22" fill-opacity=".86" letter-spacing=".5">runtimes · shader translation · reverse engineering</text>
  <text x="98" y="336" font-size="20" fill-opacity=".42" letter-spacing=".5">rust · c++ · c# · security</text>
</g>
<g stroke="#fff" stroke-opacity=".14"><path d="M98 96h40M98 372h560"/></g>
<text x="98" y="402" font-family="{MONO}" font-size="14" fill="#fff" fill-opacity=".3" letter-spacing="2.5">GITHUB.COM/DOUBLEGHOSTY</text>
"""
    (OUT / "banner.svg").write_text(svg(W, H, body, glow), encoding="utf-8")


# --------------------------------------------------------------- cards ----
def wrap(text, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + (1 if cur else 0) > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}" if cur else w
    if cur:
        lines.append(cur)
    return lines


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def card(slug, name, desc, tags, seed):
    W, H = 420, 184
    xs, ys, ss, al = sphere(700, 26, seed=seed, dust=0.12, wobble=0.14)
    orb = dots_to_paths(W - 50 + xs, 50 + ys, ss * 0.8, al, size_steps=(0.8, 1.1, 1.5))
    lines = wrap(desc, 46)[:3]
    desc_svg = "".join(
        f'<text x="26" y="{90 + i * 20}">{esc(l)}</text>' for i, l in enumerate(lines)
    )
    body = f"""
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="12" fill="{BG}" stroke="#fff" stroke-opacity=".12"/>
<g>{spin(W - 50, 50, 90)}{orb}</g>
<text x="26" y="48" font-family="{MONO}" font-size="19" fill="#fff" letter-spacing=".3">{esc(name)}</text>
<g font-family="{SANS}" font-size="13.5" fill="#fff" fill-opacity=".56">{desc_svg}</g>
<text x="26" y="{H - 22}" font-family="{MONO}" font-size="11.5" fill="#fff" fill-opacity=".34" letter-spacing="1">{esc(tags.upper())}</text>
"""
    (OUT / f"card-{slug}.svg").write_text(svg(W, H, body), encoding="utf-8")


def hero():
    """Wide feature card for cool_fox."""
    W, H = 860, 250
    cx, cy, R = 720, H / 2, 82
    xs, ys, ss, al = sphere(4200, R, seed=5, wobble=0.12)
    orb = dots_to_paths(cx + xs, cy + ys, ss, al)
    body = f"""
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="14" fill="{BG}" stroke="#fff" stroke-opacity=".14"/>
<g>{spin(cx, cy, 160)}{orb}</g>
<text x="36" y="52" font-family="{MONO}" font-size="12" fill="#fff" fill-opacity=".4" letter-spacing="2.5">FEATURED</text>
<text x="34" y="100" font-family="{MONO}" font-size="40" fill="#fff" letter-spacing="-.5">cool_fox</text>
<g font-family="{SANS}" font-size="16" fill="#fff" fill-opacity=".62">
  <text x="36" y="140">Compatibility layer and shader translation runtime that runs</text>
  <text x="36" y="163">Xbox Series (GDK) x64 executables natively on Windows D3D12.</text>
</g>
<text x="36" y="214" font-family="{MONO}" font-size="12" fill="#fff" fill-opacity=".36" letter-spacing="1.2">RUST · D3D12 · DXIL · VULKAN / PROTON · GPL-3.0</text>
"""
    (OUT / "featured-cool_fox.svg").write_text(svg(W, H, body), encoding="utf-8")


def divider():
    W, H = 860, 24
    rng = np.random.default_rng(1)
    xs = np.linspace(0, W, 220)
    fall = np.exp(-((xs - W / 2) / (W * 0.28)) ** 2)
    ys = H / 2 + rng.normal(0, 1.4, xs.size) * fall
    body = dots_to_paths(xs, ys, 0.9 + 0.8 * fall, 0.06 + 0.6 * fall)
    (OUT / "divider.svg").write_text(svg(W, H, body), encoding="utf-8")


def button(slug, label, w):
    H = 40
    body = f'''
<rect x=".5" y=".5" width="{w - 1}" height="{H - 1}" rx="20" fill="{BG}" stroke="#fff" stroke-opacity=".22"/>
<circle cx="22" cy="20" r="3" fill="#fff"/>
<text x="36" y="25" font-family="{MONO}" font-size="14" fill="#fff" letter-spacing="1">{label}</text>
<path d="M{w - 30} 25l8-8m-6 0h6v6" stroke="#fff" stroke-opacity=".6" stroke-width="1.4"/>
'''
    (OUT / f"btn-{slug}.svg").write_text(svg(w, H, body), encoding="utf-8")


banner()
hero()
button("linkedin", "linkedin", 170)
button("repos", "repositories", 206)
button("certs", "certifications", 222)
divider()
CARDS = [
    ("anyandroid", "AnyAndroid",
     "Runs Android apps (DEX bytecode) as native Windows processes. No VM, no hypervisor, no guest Linux kernel.",
     "c++ · dalvik · win32 · aosp libcore", 27),
    ("rayman", "rayman-adventures-offline",
     "A mobile game revived after its 2023 server shutdown: patched ARM64 native library and an embedded, rewritten game server.",
     "java · arm64 · reverse engineering", 21),
    ("secretmanager", "SecretManager",
     "Hardened local vault for secrets and credentials. Argon2id key derivation, DPAPI protection, local-only encryption.",
     "c# · .net 8 · wpf · crypto", 22),
    ("killalive", "KillAlive",
     "Chrome MV3 extension with a configurable rotating proxy and a local relay forcing a fresh TCP connection per request.",
     "javascript · mv3 · networking", 23),
    ("resellos", "ResellOs",
     "Automation SaaS platform with Postgres row-level security, Stripe billing and a Claude API integration.",
     "next.js · typescript · supabase", 24),
    ("datavortex", "DataVortex-2",
     "High-throughput ingestion and archiving pipeline over Telegram MTProto, with DPAPI-protected sessions.",
     "c# · .net 8 · mtproto", 25),
]
for c in CARDS:
    card(*c)

for f in sorted(OUT.iterdir()):
    print(f"{f.name:32} {f.stat().st_size / 1024:7.1f} KB")
