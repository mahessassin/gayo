# Membuat font "Lut Tawar" untuk aksara Gayo (Rasi Gayo / tulisen Rasi Gayo) dari Aceh Tengah.
# Aksara ini belum ada di Unicode. Huruf disimpan di Private Use Area U+E140–U+E15F (tidak bertabrakan dengan
# Tambo Alam di U+E000 dan Adil Talino di U+E100–U+E12F). Bentuknya digambar ulang dengan goresan bulat dari
# tabel "Huruf Vokal" dan "Huruf Konsonan" dalam buku seminar Tulisen Rasi Gayo (Dinas Perpustakaan dan
# Kearsipan Aceh Tengah, 2017), difoto di Wikimedia Commons (File:IMG_20171101_143219_HDR_02.jpg, Win RB, CC BY-SA 4.0).
# Rasi Gayo adalah alfabet: 9 huruf vokal (a i u è é e ê o ö, semuanya garis miring dengan pembeda di ujung atas),
# 2 huruf sengau (ng, ny) dan 16 huruf konsonan.
# Jalankan: fontforge -lang=py -script _alat/buat-font.py
import fontforge, os, math

AKAR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
TEBAL = 58
SISI = 60

f = fontforge.font()
f.encoding = 'UnicodeFull'
f.fontname, f.familyname, f.fullname = 'LutTawar-Regular', 'Lut Tawar', 'Lut Tawar Regular'
f.copyright = 'Copyright 2026 Mahesa Muhammad Elba. Licensed under the SIL Open Font License 1.1.'
f.version = '0.1'
f.em = 1000
f.ascent, f.descent = 900, 300
f.os2_winascent, f.os2_windescent = 960, 320
f.hhea_ascent, f.hhea_descent = 960, -320
f.os2_typoascent, f.os2_typodescent, f.os2_typolinegap = 900, -300, 0


def O(cx, cy, rx, ry=None):
    ry = ry or rx
    k = 0.5523
    return [(cx, cy + ry), ('c', cx + k * rx, cy + ry, cx + rx, cy + k * ry, cx + rx, cy), ('c', cx + rx, cy - k * ry, cx + k * rx, cy - ry, cx, cy - ry),
            ('c', cx - k * rx, cy - ry, cx - rx, cy - k * ry, cx - rx, cy), ('c', cx - rx, cy + k * ry, cx - k * rx, cy + ry, cx, cy + ry)]


def spiral(cx, cy, r0, r1, a0, putaran, n=80):
    """Spiral dari jari-jari r0 ke r1, mulai sudut a0 (radian), berputar berlawanan arah jarum jam."""
    return [(cx + math.cos(a0 + i / n * putaran * 2 * math.pi) * (r0 + (r1 - r0) * i / n),
             cy + math.sin(a0 + i / n * putaran * 2 * math.pi) * (r0 + (r1 - r0) * i / n)) for i in range(n + 1)]


MIRING = [(40, 0), (230, 500)]        # garis miring dasar semua huruf vokal
HURUF = {
    # nama: (kode, goresan, titik [(x, y, r)])
    # Huruf vokal
    'a':  (0xE140, [MIRING], []),
    'i':  (0xE141, [[(70, 500), (230, 500), (40, 0)]], []),
    'u':  (0xE142, [[(40, 0), (205, 430)], O(250, 455, 58)], []),
    'è':  (0xE143, [[(140, 420), (230, 500), (40, 0)]], []),
    'é':  (0xE144, [MIRING, [(100, 380), (290, 380)]], []),
    'e':  (0xE145, [[(40, 0), (230, 500), (285, 380)]], []),
    'ê':  (0xE146, [MIRING, [(140, 440), (230, 500), (270, 395), (140, 440)]], []),
    'o':  (0xE147, [O(165, 420, 82, 78), [(247, 420), (60, 0)]], []),
    'ö':  (0xE148, [[(40, 0), (200, 330)], [(90, 470), (200, 330), (300, 500)]], []),
    # Huruf sengau
    'ng': (0xE149, [O(170, 190, 150)], []),
    'ny': (0xE14A, [O(170, 190, 150)], [(170, 190, 46)]),
    # Huruf konsonan
    'b':  (0xE150, [[(50, 330), ('c', 170, 370, 300, 300, 300, 190), ('c', 300, 80, 170, 10, 50, 50)]], []),
    'c':  (0xE151, [[(290, 320), ('c', 200, 380, 40, 340, 40, 190), ('c', 40, 40, 200, 0, 290, 60)]], [(290, 320, 42)]),
    'd':  (0xE152, [O(140, 130, 115, 120), [(255, 130), (255, 330), ('c', 255, 450, 180, 480, 90, 440)]], []),
    'g':  (0xE153, [[(300, 470), ('c', 160, 470, 30, 360, 30, 190)] + spiral(170, 165, 140, 62, math.pi * 0.95, 1.25)[1:]], []),
    'h':  (0xE154, [[(160, 0), (160, 430), ('c', 160, 500, 120, 520, 80, 500)]], []),
    'j':  (0xE155, [O(140, 130, 115, 120), [(255, 500), (255, 60), ('c', 255, 10, 280, 0, 320, 10)]], []),
    'k':  (0xE156, [[(300, 400), (40, 200), (300, 0)]], []),
    'l':  (0xE157, [[(30, 300), ('c', 50, 370, 110, 380, 110, 300), (110, 0)],
                    [(110, 230), ('c', 120, 360, 300, 380, 300, 230), (300, -110), ('c', 300, -190, 230, -200, 200, -150)]], []),
    'm':  (0xE158, [[(40, 0), (175, 470), (310, 0), (40, 0)], [(175, 0), (175, 150), (230, 60)]], []),
    'n':  (0xE159, [[(40, 0), (175, 470), (310, 0)]], []),
    'p':  (0xE15A, [O(150, 170, 110, 160), [(270, 330), (270, 60), ('c', 270, 15, 290, 0, 320, 10)]], []),
    'r':  (0xE15B, [[(70, 270), (300, 270)], [(30, 110), (330, 110)]], []),
    's':  (0xE15C, [[(60, 320), ('c', 80, 430, 290, 440, 290, 320), ('c', 290, 220, 150, 140, 50, 30), (290, 30)]], []),
    't':  (0xE15D, [[(175, 0), (175, 440)], [(30, 280), (320, 280)]], []),
    'w':  (0xE15E, [O(130, 290, 95, 100), [(130, 390), (310, 400), (310, -170)]], []),
    'y':  (0xE15F, [[(20, 340), (120, 60), (230, 340)], O(120, 40, 34),
                    [(260, 170), (420, 170), ('c', 420, 300, 260, 310, 260, 170), ('c', 260, 50, 360, 10, 430, 50)]], []),
}


def gambar(g, jalur):
    pen = g.glyphPen()
    for gores in jalur:
        x0, y0 = gores[0]; pen.moveTo((x0, y0))
        for t in gores[1:]:
            if t[0] == 'c': pen.curveTo((t[1], t[2]), (t[3], t[4]), (t[5], t[6]))
            else: pen.lineTo(t)
        pen.endPath()
    pen = None
    g.stroke('circular', TEBAL, 'round', 'round')
    g.removeOverlap()


def titik(g, x, y, r):
    pen = g.glyphPen(replace=False); k = r * 0.5523
    pen.moveTo((x, y + r)); pen.curveTo((x + k, y + r), (x + r, y + k), (x + r, y)); pen.curveTo((x + r, y - k), (x + k, y - r), (x, y - r))
    pen.curveTo((x - k, y - r), (x - r, y - k), (x - r, y)); pen.curveTo((x - r, y + k), (x - k, y + r), (x, y + r)); pen.closePath()
    pen = None


NAMA_GLIF = {'è': 'egrave', 'é': 'eacute', 'ê': 'ecirc', 'ö': 'odieresis'}
for nama, (kode, jalur, titik_) in HURUF.items():
    g = f.createChar(kode, 'gy.' + NAMA_GLIF.get(nama, nama))
    gambar(g, jalur)
    for x, y, r in titik_:
        titik(g, x, y, r)
    if titik_: g.removeOverlap()
    g.left_side_bearing = SISI; g.right_side_bearing = SISI

sp = f.createChar(0x20, 'space'); sp.width = 300
nb = f.createChar(0xA0, 'nbspace'); nb.width = 300

import json
json.dump({'%04X' % g.unicode: g.width for g in f.glyphs() if g.unicode > 0}, open(os.path.join(AKAR, '_alat', 'lebar.json'), 'w'))
os.makedirs(os.path.join(AKAR, 'fonts'), exist_ok=True)
f.generate(os.path.join(AKAR, 'fonts', 'LutTawar-Regular.ttf'))
f.generate(os.path.join(AKAR, 'fonts', 'LutTawar-Regular.woff2'))
print('selesai', len([g for g in f.glyphs() if g.isWorthOutputting()]), 'glif')
