# Membuat font "Lut Tawar" untuk aksara Gayo (Rasi Gayo / tulisen Rasi Gayo) dari Aceh Tengah.
# Aksara ini belum ada di Unicode. Huruf disimpan di Private Use Area U+E140–U+E15F (tidak bertabrakan dengan
# Tambo Alam di U+E000 dan Adil Talino di U+E100–U+E12F). Bentuknya digambar ulang dengan goresan bulat dari
# tabel "Huruf Vokal" dan "Huruf Konsonan" dalam buku seminar Tulisen Rasi Gayo (Dinas Perpustakaan dan
# Kearsipan Aceh Tengah, 2017), difoto di Wikimedia Commons (File:IMG_20171101_143219_HDR_02.jpg, Win RB, CC BY-SA 4.0).
# Versi 0.2: gaya goresan dirapikan mengikuti tabel "Aksara Gayo" yang beredar di grup Omniglot (Facebook), tetapi
# pemetaan ng/ny dan nama vokal tetap mengikuti tabel seminar.
# Rasi Gayo adalah alfabet: 9 huruf vokal (a i u è é e ê o ö, semuanya garis miring dengan pembeda di ujung atas),
# 2 huruf sengau (ng, ny) dan 16 huruf konsonan.
# Jalankan: fontforge -lang=py -script _alat/buat-font.py
import fontforge, os, math

AKAR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
TEBAL = 44
SISI = 60

f = fontforge.font()
f.encoding = 'UnicodeFull'
f.fontname, f.familyname, f.fullname = 'LutTawar-Regular', 'Lut Tawar', 'Lut Tawar Regular'
f.copyright = 'Copyright 2026 Mahesa Muhammad Elba. Licensed under the SIL Open Font License 1.1.'
f.version = '0.2'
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


MIRING = [(40, 0), (230, 520)]        # garis miring dasar semua huruf vokal
HURUF = {
    # nama: (kode, goresan, titik [(x, y, r)])
    # Huruf vokal: garis miring dengan pembeda di ujung atas (gaya tabel "Aksara Gayo" yang beredar di grup Omniglot)
    'a':  (0xE140, [MIRING], []),
    'i':  (0xE141, [[(40, 15), (190, 15), (90, -290)]], []),                                    # "7": palang di garis dasar, turun ke bawah
    'u':  (0xE142, [[(40, 0), (215, 455), ('c', 235, 515, 300, 520, 305, 455)]], []),             # ujung melengkung ke kanan
    'è':  (0xE143, [[(80, 500), (240, 500), (40, 0)]], []),                                      # "7"
    'é':  (0xE144, [MIRING, [(140, 395), (290, 395)]], []),                                      # palang
    'e':  (0xE145, [[(40, 0), (230, 500), (280, 410)]], []),                                     # kait turun ke kanan
    'ê':  (0xE146, [MIRING, [(150, 425), (230, 500), (262, 405)]], []),                          # mata panah
    'o':  (0xE147, [[(40, 0), (240, 420), ('c', 300, 560, 110, 620, 110, 500), ('c', 110, 420, 200, 400, 240, 420)]], []),  # simpul
    'ö':  (0xE148, [[(40, 0), (195, 360)], [(130, 500), (195, 360), (290, 500)]], []),            # cabang "Y"
    # Huruf sengau (mengikuti tabel seminar 2017: ng = lingkaran, ny = lingkaran bertitik)
    'ng': (0xE149, [O(170, 190, 150)], []),
    'ny': (0xE14A, [O(170, 190, 150)], [(170, 190, 46)]),
    # Huruf konsonan
    'b':  (0xE150, [[(60, 360), ('c', 210, 400, 300, 300, 300, 190), ('c', 300, 70, 200, -10, 60, 30)]], []),            # "ɔ"
    'c':  (0xE151, [[(290, 330), ('c', 220, 380, 40, 370, 40, 180), ('c', 40, 20, 210, -10, 290, 40)]], []),             # "c"
    'd':  (0xE152, [[(60, 330), ('c', 110, 400, 260, 390, 260, 270), (260, 30)],
                    [(260, 200), ('c', 150, 220, 50, 180, 50, 100), ('c', 50, 20, 150, -10, 260, 30)]], []),               # "a" bertingkat
    'g':  (0xE153, [[(290, 330), ('c', 210, 390, 30, 360, 30, 190), ('c', 30, 60, 90, 0, 160, 10), ('c', 230, 20, 230, 130, 160, 130),
                    ('c', 100, 130, 100, 40, 160, 20), ('c', 200, 5, 250, 0, 300, 0)]], []),                                # c bersimpul
    'h':  (0xE154, [[(170, 0), (170, 470)]], []),                                                                   # "l"
    'j':  (0xE155, [O(145, 120, 110, 115), [(255, 470), (255, 0)]], []),                                             # "d"
    'k':  (0xE156, [[(290, 380), (40, 190), (290, 0)]], []),                                                         # "<"
    'l':  (0xE157, [[(40, 300), ('c', 20, 380, 120, 410, 140, 330), ('c', 170, 430, 320, 420, 300, 290), (250, 0)]], []),  # kait + punuk
    'm':  (0xE158, [[(40, 0), (115, 290), (150, 215), (215, 450), (330, 0)]], []),                                # "ʌ" bertakik di kaki kiri
    'n':  (0xE159, [[(40, 0), (175, 450), (310, 0)]], []),                                                           # "ʌ"
    'p':  (0xE15A, [O(150, 170, 115, 160), [(275, 320), (275, 70), ('c', 275, 15, 300, 0, 330, 10)]], []),           # "ɑ"
    'r':  (0xE15B, [[(30, 250), ('c', 80, 310, 130, 310, 180, 270), ('c', 230, 230, 280, 230, 330, 290)],
                    [(30, 80), ('c', 80, 140, 130, 140, 180, 100), ('c', 230, 60, 280, 60, 330, 120)]], []),          # "≈"
    's':  (0xE15C, [[(60, 330), ('c', 80, 440, 290, 450, 290, 330), ('c', 290, 230, 150, 140, 50, 20), (290, 20)]], []),  # "2"
    't':  (0xE15D, [[(150, 450), (150, 90), ('c', 150, 0, 260, -20, 310, 50)], [(30, 300), (290, 300)]], []),        # "t"
    'w':  (0xE15E, [[(30, 380), ('c', 20, 460, 130, 470, 130, 380), (130, 110), ('c', 130, -20, 300, -30, 300, 130), (300, 260)]], []),  # "ϑ"
    'y':  (0xE15F, [[(20, 380), (120, 60), (210, 330)],
                    [(250, 190), (450, 190), ('c', 450, 350, 250, 360, 250, 190), ('c', 250, 40, 380, 0, 460, 50)]], []),  # "v" + "e"
}


def gambar(g, jalur, sy=1.0):
    pen = g.glyphPen()
    for gores in jalur:
        x0, y0 = gores[0]; pen.moveTo((x0, y0 * sy))
        for t in gores[1:]:
            if t[0] == 'c': pen.curveTo((t[1], t[2] * sy), (t[3], t[4] * sy), (t[5], t[6] * sy))
            else: pen.lineTo((t[0], t[1] * sy))
        pen.endPath()
    pen = None
    g.stroke('circular', TEBAL, 'round', 'round')
    g.removeOverlap()


def titik(g, x, y, r):
    pen = g.glyphPen(replace=False); k = r * 0.5523
    pen.moveTo((x, y + r)); pen.curveTo((x + k, y + r), (x + r, y + k), (x + r, y)); pen.curveTo((x + r, y - k), (x + k, y - r), (x, y - r))
    pen.curveTo((x - k, y - r), (x - r, y - k), (x - r, y)); pen.curveTo((x - r, y + k), (x - k, y + r), (x, y + r)); pen.closePath()
    pen = None


# Konsonan lebih pendek dari garis vokal (sekitar 60%), seperti di tabel; h dan j bertangkai lebih tinggi
PENDEK = {'h': 0.95, 'j': 0.95}
NAMA_GLIF = {'è': 'egrave', 'é': 'eacute', 'ê': 'ecirc', 'ö': 'odieresis'}
for nama, (kode, jalur, titik_) in HURUF.items():
    g = f.createChar(kode, 'gy.' + NAMA_GLIF.get(nama, nama))
    sy = PENDEK.get(nama, 0.82 if nama >= 'b' and len(nama) == 1 and nama not in 'aiueoèéêö' else 1.0)
    gambar(g, jalur, sy)
    for x, y, r in titik_:
        titik(g, x, y * sy, r)
    if titik_: g.removeOverlap()
    g.left_side_bearing = SISI; g.right_side_bearing = SISI

# Vokal menyambung ke konsonan di depannya, seperti dalam tabel: kerning pasangan konsonan + vokal
# merapatkan garis miring vokal sampai ujung bawahnya menempel pada konsonan.
VOKAL = ['a', 'i', 'u', 'è', 'é', 'e', 'ê', 'o', 'ö']
RAPAT = {'i': -140}                     # palang "7" menyambung dari ujung bawah konsonan
RAPAT_KIRI = {'b': -150, 'p': -150, 'j': -150, 'h': -110, 'ng': -120, 'ny': -120}
f.addLookup('sambung', 'gpos_pair', None, (('kern', (('DFLT', ('dflt',)), ('latn', ('dflt',)))),))
f.addLookupSubtable('sambung', 'sambung-1')
def glif(n): return 'gy.' + NAMA_GLIF.get(n, n)
for kiri in HURUF:
    if kiri in VOKAL: continue
    for v in VOKAL:
        f[glif(kiri)].addPosSub('sambung-1', glif(v), RAPAT.get(v, RAPAT_KIRI.get(kiri, -140)))

sp = f.createChar(0x20, 'space'); sp.width = 300
nb = f.createChar(0xA0, 'nbspace'); nb.width = 300

import json
json.dump({'%04X' % g.unicode: g.width for g in f.glyphs() if g.unicode > 0}, open(os.path.join(AKAR, '_alat', 'lebar.json'), 'w'))
os.makedirs(os.path.join(AKAR, 'fonts'), exist_ok=True)
f.generate(os.path.join(AKAR, 'fonts', 'LutTawar-Regular.ttf'))
f.generate(os.path.join(AKAR, 'fonts', 'LutTawar-Regular.woff2'))
print('selesai', len([g for g in f.glyphs() if g.isWorthOutputting()]), 'glif')
