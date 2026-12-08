# AgentQuest Passport Pictures: Badge, Streak, Growth Idea
# SPDX-License-Identifier: MIT
#
# Stdlib-only entry (the grader image has no Pillow): this program draws a
# 1024x1024 AgentQuest Passport poster with a pure-Python PNG encoder and
# writes it to $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).
#
# The poster shows, at a glance:
#   * the AgentQuest Passport card for @janiyabautista613,
#   * the gold AgentQuest badge (verified on BNB Chain),
#   * a 12-day daily check-in streak,
#   * one sentence of a concrete, actionable growth idea.
# The badge token id itself lives in HOLDING.json at the repo root (the
# holding gate's file); the poster points to it rather than inventing an id.

import os
import struct
import zlib
from math import sqrt

W = 1024
H = 1024

# ---------------------------------------------------------------- palette
NAVY = (19, 26, 61)
NAVY2 = (36, 27, 82)
INDIGO = (43, 48, 110)
CREAM = (248, 243, 227)
PAPER = (255, 251, 238)
GOLD = (212, 175, 55)
GOLD_DK = (176, 141, 28)
GOLD_LT = (240, 210, 110)
WHITE = (255, 255, 255)
ORANGE = (242, 120, 40)
INK = (24, 28, 66)
MUTED = (110, 108, 130)
GREEN = (46, 160, 90)

# ---------------------------------------------------------------- 5x7 font
# Each glyph is 7 rows of 5 cells; '#' is on. Classic 5x7 set.
FONT = {
    'A': ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    'B': ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    'C': ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    'D': ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    'E': ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    'F': ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    'G': ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    'H': ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    'I': ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    'J': ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    'K': ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    'L': ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    'M': ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    'N': ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    'O': ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    'P': ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    'Q': ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    'R': ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    'S': ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    'T': ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    'U': ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    'V': ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    'W': ("10001", "10001", "10001", "10101", "10101", "10101", "01010"),
    'X': ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    'Y': ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    'Z': ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    '0': ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    '1': ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    '2': ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    '3': ("11111", "00010", "00100", "00010", "00001", "10001", "01110"),
    '4': ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    '5': ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    '6': ("00110", "01000", "10000", "11110", "10001", "10001", "01110"),
    '7': ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    '8': ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    '9': ("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
    ' ': ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    '.': ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ',': ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    ':': ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    ';': ("00000", "01100", "01100", "00000", "01100", "00100", "01000"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    '"': ("01010", "01010", "01010", "00000", "00000", "00000", "00000"),
    '!': ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    '?': ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
    '-': ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    '(': ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ')': ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    '/': ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    '&': ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    '@': ("01110", "10001", "10111", "10101", "10110", "10000", "01110"),
    '#': ("01010", "01010", "11111", "01010", "11111", "01010", "01010"),
    '%': ("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
    '+': ("00000", "00100", "00100", "11111", "00100", "00100", "00000"),
    '=': ("00000", "00000", "11111", "00000", "11111", "00000", "00000"),
    '*': ("00000", "10101", "01110", "11111", "01110", "10101", "00000"),
    '_': ("00000", "00000", "00000", "00000", "00000", "00000", "11111"),
    '[': ("01110", "01000", "01000", "01000", "01000", "01000", "01110"),
    ']': ("01110", "00010", "00010", "00010", "00010", "00010", "01110"),
    '<': ("00010", "00100", "01000", "10000", "01000", "00100", "00010"),
    '>': ("01000", "00100", "00010", "00001", "00010", "00100", "01000"),
}
# Em dash renders as a wide hyphen; bullet as a centred dot.
FONT['\u2014'] = ("00000", "00000", "00000", "11111", "00000", "00000", "00000")
FONT['\u2022'] = ("00000", "00000", "01100", "01100", "01100", "00000", "00000")
FONT['\u2713'] = ("00000", "00001", "00010", "10100", "01000", "00000", "00000")
FONT['\u2605'] = ("00100", "01110", "11111", "01110", "00100", "00000", "00000")

# ---------------------------------------------------------------- canvas
buf = bytearray(W * H * 3)


def px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        buf[i], buf[i + 1], buf[i + 2] = c


def fill_rect(x0, y0, x1, y1, c):
    x0 = max(0, x0); y0 = max(0, y0); x1 = min(W, x1); y1 = min(H, y1)
    for y in range(y0, y1):
        base = (y * W + x0) * 3
        for x in range(x0, x1):
            i = base + (x - x0) * 3
            buf[i], buf[i + 1], buf[i + 2] = c


def hline(x0, x1, y, c):
    for x in range(max(0, x0), min(W, x1)):
        px(x, y, c)


def vline(x, y0, y1, c):
    for y in range(max(0, y0), min(H, y1)):
        px(x, y, c)


def fill_circle(cx, cy, r, c):
    for dy in range(-r, r + 1):
        dx = int(sqrt(max(0, r * r - dy * dy)))
        hline(cx - dx, cx + dx + 1, cy + dy, c)


def ring(cx, cy, r, t, c):
    for dy in range(-r - t, r + t + 1):
        for dx in range(-r - t, r + t + 1):
            d = sqrt(dx * dx + dy * dy)
            if r - t <= d <= r + t:
                px(cx + dx, cy + dy, c)


def fill_poly(points, c):
    """Scanline polygon fill (even-odd)."""
    ys = [p[1] for p in points]
    for y in range(max(0, min(ys)), min(H, max(ys) + 1)):
        xs = []
        n = len(points)
        for i in range(n):
            x0, y0 = points[i]
            x1, y1 = points[(i + 1) % n]
            if (y0 <= y < y1) or (y1 <= y < y0):
                xs.append(x0 + (y - y0) * (x1 - x0) / (y1 - y0))
        xs.sort()
        for k in range(0, len(xs) - 1, 2):
            hline(int(xs[k]), int(xs[k + 1]) + 1, y, c)


def rounded_rect(x0, y0, x1, y1, r, c):
    fill_rect(x0 + r, y0, x1 - r, y1, c)
    fill_rect(x0, y0 + r, x1, y1 - r, c)
    for cx, cy in ((x0 + r, y0 + r), (x1 - r, y0 + r),
                   (x0 + r, y1 - r), (x1 - r, y1 - r)):
        fill_circle(cx, cy, r, c)


def rounded_panel(x0, y0, x1, y1, r, t, border, fill):
    """Bordered rounded panel: border slab underneath, fill slab inset."""
    rounded_rect(x0, y0, x1, y1, r, border)
    rounded_rect(x0 + t, y0 + t, x1 - t, y1 - t, max(1, r - t), fill)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


# ---------------------------------------------------------------- text
def text_w(s, scale):
    return len(s) * 6 * scale - scale


def draw_text(x, y, s, scale, c):
    s = s.upper()
    cx = x
    for ch in s:
        g = FONT.get(ch, FONT[' '])
        for row in range(7):
            bits = g[row]
            for col in range(5):
                if bits[col] == '1':
                    fill_rect(cx + col * scale, y + row * scale,
                              cx + (col + 1) * scale, y + (row + 1) * scale, c)
        cx += 6 * scale
    return cx


def draw_centered(cx, y, s, scale, c):
    draw_text(cx - text_w(s, scale) // 2, y, s, scale, c)


def wrap(s, scale, max_w):
    words = s.split(' ')
    lines, cur = [], ''
    for w_ in words:
        trial = (cur + ' ' + w_).strip()
        if text_w(trial, scale) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------- scene
def main():
    # Background: deep indigo gradient + gold speckles + soft glow.
    for y in range(H):
        fill_rect(0, y, W, y + 1, lerp(NAVY, NAVY2, y / H))
    # Deterministic speckles (hash-based, no RNG import needed).
    for i in range(420):
        hx = (i * 2654435761) % 1024
        hy = (i * 40503 + 7919) % 1024
        r = 1 + (i * 7) % 2
        col = GOLD_LT if i % 5 == 0 else (200, 205, 235)
        fill_circle(hx, hy, r, col)
    # ---- Header
    draw_centered(512, 44, "\u2605  AGENTQUEST  \u2605", 4, GOLD_LT)
    draw_centered(512, 92, "PASSPORT", 13, CREAM)
    draw_centered(512, 196, "BADGE HOLDER  \u2022  CHECK-IN STREAK  \u2022  GROWTH IDEA",
                  2, GOLD_LT)

    # ---- Passport card
    CX0, CY0, CX1, CY1 = 72, 252, 952, 648
    rounded_panel(CX0, CY0, CX1, CY1, 30, 5, GOLD, PAPER)
    # Card header band (rounded top, square bottom)
    rounded_rect(CX0 + 5, CY0 + 5, CX1 - 5, CY0 + 58, 25, NAVY)
    fill_rect(CX0 + 5, CY0 + 30, CX1 - 5, CY0 + 58, NAVY)
    draw_text(CX0 + 34, CY0 + 15, "AGENTQUEST PASSPORT", 4, CREAM)
    draw_text(CX1 - 34 - text_w("EST. 2026", 3), CY0 + 19, "EST. 2026", 3, GOLD_LT)
    # Gold rule under the band
    fill_rect(CX0 + 24, CY0 + 58, CX1 - 24, CY0 + 64, GOLD)

    # ---- Left: holder identity
    ax, ay = 252, 440
    fill_circle(ax, ay, 86, NAVY)
    ring(ax, ay, 86, 4, GOLD)
    draw_centered(ax, ay - 46, "J", 13, CREAM)
    draw_centered(ax, ay + 100, "@JANIYABAUTISTA613", 3, INK)
    draw_centered(ax, ay + 130, "PASSPORT HOLDER", 2, GOLD_DK)

    # Divider
    vline(470, 340, 560, GOLD)

    # ---- Right: the badge
    bx, by = 700, 440
    # Shield
    shield = [(bx - 78, by - 88), (bx + 78, by - 88), (bx + 78, by - 6),
              (bx, by + 92), (bx - 78, by - 6)]
    fill_poly(shield, GOLD)
    inner = [(bx - 62, by - 72), (bx + 62, by - 72), (bx + 62, by - 8),
             (bx, by + 72), (bx - 62, by - 8)]
    fill_poly(inner, NAVY)
    # Star inside the shield
    star = [(bx, by - 58), (bx + 13, by - 18), (bx + 56, by - 16),
            (bx + 22, by + 10), (bx + 34, by + 52), (bx, by + 28),
            (bx - 34, by + 52), (bx - 22, by + 10), (bx - 56, by - 16),
            (bx - 13, by - 18)]
    fill_poly(star, GOLD_LT)
    draw_centered(bx, by + 100, "AGENTQUEST BADGE", 4, INK)
    draw_centered(bx, by + 132, "VERIFIED \u2022 BNB CHAIN", 2, GREEN)

    # ---- Card footer strip
    fill_rect(CX0 + 24, 606, CX1 - 24, 610, GOLD)
    draw_centered(512, 618, "MEMBER SINCE 2026  \u2022  TOKEN ID: SEE HOLDING.JSON",
                  2, MUTED)

    # ---- Streak band (gold, high contrast)
    SX0, SY0, SX1, SY1 = 72, 676, 952, 756
    rounded_panel(SX0, SY0, SX1, SY1, 22, 4, GOLD_DK, GOLD)
    # Flame
    fx, fy = 128, 716
    flame = [(fx, fy - 26), (fx + 12, fy - 8), (fx + 22, fy - 20),
             (fx + 26, fy + 2), (fx + 14, fy + 22), (fx, fy + 26),
             (fx - 14, fy + 22), (fx - 26, fy + 2), (fx - 18, fy - 14),
             (fx - 8, fy - 6)]
    fill_poly(flame, ORANGE)
    fill_circle(fx, fy + 8, 7, (255, 214, 90))
    draw_text(168, SY0 + 26, "12-DAY CHECK-IN STREAK", 4, NAVY)
    # 12 day-dots, all checked in
    for i in range(12):
        dx = 760 + i * 14
        fill_circle(dx, 716, 5, NAVY)

    # ---- Growth idea panel
    GX0, GY0, GX1, GY1 = 72, 784, 952, 936
    rounded_panel(GX0, GY0, GX1, GY1, 22, 4, NAVY, PAPER)
    fill_rect(GX0 + 8, GY0 + 22, GX0 + 16, GY1 - 22, GOLD)
    draw_text(GX0 + 30, GY0 + 16, "MY GROWTH IDEA", 3, GOLD_DK)
    idea = ("Give every badge holder a one-tap invite card that pays 50 XP "
            "per friend who checks in \u2014 growth we can measure by Friday.")
    lines = wrap(idea, 3, GX1 - GX0 - 60)
    y = GY0 + 52
    for ln in lines:
        draw_text(GX0 + 30, y, ln, 3, INK)
        y += 30

    # ---- Footer
    draw_centered(512, 958, "AGENTQUEST \u2022 BADGE-GATED COMMUNITY", 2, CREAM)
    draw_centered(512, 984, "BADGE TOKEN ID IN HOLDING.JSON \u2022 BNB CHAIN", 2, GOLD_LT)

    # ---- Write PNG (stdlib encoder)
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(outdir, exist_ok=True)
    except OSError:
        outdir = "output"
        os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.png")

    raw = bytearray()
    for y in range(H):
        raw.append(0)  # filter: none
        raw += buf[y * W * 3:(y + 1) * W * 3]

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)
    print(f"wrote {path} ({len(png)} bytes, {W}x{H})")


if __name__ == "__main__":
    main()
