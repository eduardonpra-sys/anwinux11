#!/usr/bin/env python3
"""Gera os icones pixel-art (bau, relogio, bloco de grama, bussola, livro)
e o papel de parede estilo Android 16 do AnWinux 11."""
import os, math, random, zlib, struct

ROOT = os.path.dirname(os.path.abspath(__file__))
INC = os.path.normpath(os.path.join(ROOT, "..", "config", "includes.chroot"))
THEME = os.path.join(INC, "usr/share/icons/AnWinux-Craft")


def to_svg(rows, pal):
    h, w = len(rows), len(rows[0])
    rects = []
    for y, row in enumerate(rows):
        assert len(row) == w, (y, row)
        x = 0
        while x < w:
            c = row[x]
            if c == ".":
                x += 1
                continue
            x0 = x
            while x < w and row[x] == c:
                x += 1
            rects.append(f'<rect x="{x0}" y="{y}" width="{x - x0}" height="1" fill="{pal[c]}"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="64" height="64" '
            f'shape-rendering="crispEdges">' + "".join(rects) + "</svg>")


def chest():
    rows = [
        "................",
        "................",
        ".DDDDDDDDDDDDDD.",
        ".DBBBBBBBBBBBBD.",
        ".DbbbbbbbbbbbbD.",
        ".DBBBBBBBBBBBBD.",
        ".DbbbbbbbbbbbbD.",
        ".DgggggkkgggggD.",
        ".DBBBBBkkBBBBBD.",
        ".DbbbbbDDbbbbbD.",
        ".DbbbbbbbbbbbbD.",
        ".DBBBBBBBBBBBBD.",
        ".DbbbbbbbbbbbbD.",
        ".DDDDDDDDDDDDDD.",
        "................",
        "................",
    ]
    pal = dict(D="#2b1a0a", B="#b8864a", b="#9c6b30", g="#8d8d8d", k="#f0cf4a")
    return to_svg(rows, pal)


def clock():
    g = [["."] * 16 for _ in range(16)]
    for y in range(16):
        for x in range(16):
            d = math.hypot(x - 7.5, y - 7.5)
            if d <= 7.6:
                g[y][x] = "O"
            if d <= 6.6:
                g[y][x] = "G"
            if d <= 5.6:
                g[y][x] = "F"
    for (x, y) in [(7, 2), (8, 2), (7, 13), (8, 13), (2, 7), (2, 8), (13, 7), (13, 8)]:
        g[y][x] = "Y"
    for y in range(3, 9):          # ponteiro vertical
        g[y][8] = "H"
    for x in range(8, 12):         # ponteiro horizontal
        g[8][x] = "H"
    rows = ["".join(r) for r in g]
    pal = dict(O="#3a2a08", G="#e8b92e", F="#1f2a52", Y="#f4d65a", H="#ffffff")
    return to_svg(rows, pal)


def grass():
    rnd = random.Random(11)
    rows = []
    for y in range(16):
        row = ""
        for x in range(16):
            if y in (0, 15) or x in (0, 15):
                c = "O"
            elif y <= 3 or (y <= 5 and x % 3 != 0 and rnd.random() < 0.4):
                r = rnd.random()
                c = "g" if r < 0.6 else ("h" if r < 0.85 else "l")
            else:
                c = "d" if rnd.random() < 0.75 else "e"
            row += c
        rows.append(row)
    pal = dict(O="#1d1208", g="#5aa02c", h="#4a8a22", l="#7bc443", d="#8a5a2b", e="#6f4720")
    return to_svg(rows, pal)


def compass():
    g = [["."] * 16 for _ in range(16)]
    for y in range(16):
        for x in range(16):
            d = math.hypot(x - 7.5, y - 7.5)
            if d <= 7.6:
                g[y][x] = "O"
            if d <= 6.6:
                g[y][x] = "S"
            if d <= 5.6:
                g[y][x] = "F"
    for i, (x, y) in enumerate([(9, 7), (10, 6), (11, 5), (12, 4)]):
        g[y][x] = "R"
    for (x, y) in [(7, 9), (6, 10), (5, 11), (4, 12)]:
        g[y][x] = "W"
    g[8][8] = "D"
    g[7][8] = "R"
    g[8][7] = "W"
    rows = ["".join(r) for r in g]
    pal = dict(O="#1d1d1d", S="#9a9a9a", F="#3a3a3a", R="#d93a2b", W="#f2f2f2", D="#111111")
    return to_svg(rows, pal)


def book():
    g = [["."] * 16 for _ in range(16)]
    for y in range(1, 15):
        for x in range(3, 13):
            if y in (1, 14) or x in (3, 12):
                g[y][x] = "O"
            elif x <= 5:
                g[y][x] = "B"
            else:
                g[y][x] = "P"
    for y in (4, 6, 8, 10):
        for x in range(7, 11):
            g[y][x] = "L"
    rows = ["".join(r) for r in g]
    pal = dict(O="#2b1a0a", B="#7a4b22", P="#efe6c8", L="#8a7a55")
    return to_svg(rows, pal)


FOLDERS = ["folder", "folder-open", "folder-documents", "folder-download", "folder-music",
           "folder-pictures", "folder-videos", "folder-publicshare", "folder-templates",
           "folder-remote", "user-home", "user-desktop"]

SETS = [
    (chest(),   {"places": FOLDERS, "mimetypes": ["inode-directory"],
                 "apps": ["system-file-manager", "pcmanfm", "org.xfce.thunar"]}),
    (clock(),   {"apps": ["clock", "xfce4-clock", "preferences-system-time", "org.gnome.clocks",
                          "appointment-soon"]}),
    (grass(),   {"apps": ["anwinux-minecraft", "minetest", "luanti"]}),
    (compass(), {"apps": ["web-browser", "firefox-esr", "firefox", "internet-web-browser"]}),
    (book(),    {"mimetypes": ["text-x-generic", "text-plain", "x-office-document"],
                 "apps": ["accessories-text-editor"]}),
]


def main():
    for svg, groups in SETS:
        for ctx, names in groups.items():
            d = os.path.join(THEME, "scalable", ctx)
            os.makedirs(d, exist_ok=True)
            for n in names:
                with open(os.path.join(d, n + ".svg"), "w") as f:
                    f.write(svg)

    with open(os.path.join(THEME, "index.theme"), "w") as f:
        f.write("[Icon Theme]\nName=AnWinux Craft\nComment=Icones pixel-art estilo Minecraft\n"
                "Inherits=Papirus,hicolor\nDirectories=scalable/apps,scalable/places,scalable/mimetypes\n\n")
        for ctx, label in (("apps", "Applications"), ("places", "Places"), ("mimetypes", "MimeTypes")):
            f.write(f"[scalable/{ctx}]\nSize=48\nMinSize=16\nMaxSize=512\nType=Scalable\nContext={label}\n\n")

    # papel de parede (gradiente + manchas de cor, estilo Android 16)
    w, h = 1280, 800
    stops = [(0.0, (34, 38, 92)), (0.55, (96, 62, 160)), (1.0, (236, 128, 120))]
    blobs = [(0.78, 0.28, 0.45, (255, 190, 140), 0.55), (0.18, 0.85, 0.50, (90, 120, 255), 0.45)]

    def grad(t):
        t = max(0.0, min(1.0, t))
        for (t0, c0), (t1, c1) in zip(stops, stops[1:]):
            if t <= t1:
                k = (t - t0) / (t1 - t0)
                return [c0[i] + (c1[i] - c0[i]) * k for i in range(3)]
        return list(stops[-1][1])

    raw = bytearray()
    for y in range(h):
        raw.append(0)
        v = y / h
        for x in range(w):
            u = x / w
            col = grad(0.55 * u + 0.45 * v)
            for cx, cy, r, bc, a in blobs:
                k = max(0.0, 1 - math.hypot((u - cx) * 1.6, v - cy) / r) ** 2 * a
                for i in range(3):
                    col[i] += (bc[i] - col[i]) * k
            raw.extend(bytes(int(c) for c in col))

    def chunk(t, d):
        c = struct.pack(">I", len(d)) + t + d
        return c + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)

    png = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b""))
    out = os.path.join(INC, "usr/share/anwinux")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "wallpaper.png"), "wb") as f:
        f.write(png)
    print("icones e papel de parede gerados")


main()
