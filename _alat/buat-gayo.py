# Bangun ~/alih-aksara-gayo/index.html dari halaman Jawa (mengikuti buat-kanayatn.py)
# Aksara Gayo (Rasi Gayo) belum ada di Unicode: ditulis di Area Penggunaan Pribadi U+E140–U+E15F
# dan ditampilkan dengan font Lut Tawar.
import json, re, subprocess, html, os, math

SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-jawa', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'index.html')
MESIN = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'transliterasi.js'))
LEBAR = json.load(open(os.path.join(os.path.dirname(__file__), 'lebar.json')))
s = open(SUMBER).read()
s = re.sub(r'((?:fonts/[\w.-]+\.woff2|transliterasi\.js))\?v=[0-9a-f]+', r'\1', s)
# Buang bagian khusus Jawa (pangrangkep, tanda hiasan) yang ditandai JAWA-SAJA
s = re.sub(r'(?m)^[ \t]*(?:<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/)\n|<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/', '', s, flags=re.S)

def gy(*teks):
    js = 'const K=require(%s);console.log(JSON.stringify(%s.map(t=>K.alihAksara(t))))' % (json.dumps(MESIN), json.dumps(list(teks)))
    return json.loads(subprocess.check_output(['node', '-e', js]))

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:120])
    s = s.replace(a, b)

def potong(awal, akhir, baru, ikut_akhir=True):
    """Ganti dari awal sampai akhir (akhir ikut diganti bila ikut_akhir)."""
    global s
    i = s.index(awal); j = s.index(akhir, i)
    if ikut_akhir: j += len(akhir)
    s = s[:i] + baru + s[j:]

def lebar_em(t):
    return sum(LEBAR.get('%04X' % ord(c), 600) for c in t) / 1000

(SALAM, JUDUL, TERIMA, KATA_A, VOKAL_A, SENGAU_A, KONSONAN_A, TANYA_A, GAMBAR_A) = gy(
    'Assalamualaikum', 'Rasi Gayo', 'Terima kasih', 'Gayo', 'Vokal', 'Sengau', 'Konsonan', 'Tanya jawab', 'Gambar')
C_GAYO, C_TAKENGON, C_NGAH, C_NYANYI, C_E3, C_KOPI, C_FIKIR, C_NG_PISAH, C_PERI = gy(
    'Gayo', 'Takengon', 'ngah', 'nyanyi', 'è é e', 'Kopi', 'fikir', "pan'gan", 'Peri sara patah')
KA = '\uE156'   # huruf k, ikon merek
LANG = 'gay'
AKSEN, AKSEN_GELAP = '#a8381c', '#f2a080'

# ---------------- Kepala dokumen ----------------
DESK = 'Ubah tulisan Latin ke aksara Gayo (Rasi Gayo) secara langsung, lengkap dengan 9 huruf vokal, huruf sengau ng dan ny, dan uraian tiap huruf. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
DESK_LAMA = 'Ubah tulisan Latin ke aksara Jawa (hanacaraka) secara langsung, lengkap dengan pasangan, sandhangan, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
s = s.replace(DESK_LAMA, DESK)
s = s.replace('Alih aksara Jawa · © 2026', 'Alih aksara Gayo · © 2026')
rep('<title>Alih Aksara Jawa Online: Latin ke Aksara Jawa (Hanacaraka) dan Sebaliknya</title>',
    '<title>Alih Aksara Gayo Online: Latin ke Aksara Gayo (Rasi Gayo) dan Sebaliknya</title>')
s = s.replace('Alih Aksara Jawa: Latin ⇄ aksara Jawa dengan pasangan', 'Alih Aksara Gayo: Latin ⇄ aksara Gayo (Rasi Gayo)')
s = s.replace('https://aksara.terus.in/jawa', 'https://aksara.terus.in/gayo')
s = s.replace("'aksara.terus.in/jawa'", "'aksara.terus.in/gayo'")
s = s.replace('aksara-jawa.png', 'aksara-gayo.png')
rep('content="#efe5d6" media', 'content="#ecebe3" media')
rep('content="#1e1712" media', 'content="#13100e" media')
rep('content="Alih aksara Jawa: tulisan ꦲꦏ꧀ꦱꦫ ꦗꦮ dan gambar keris"', 'content="Alih aksara Gayo: tulisan Rasi Gayo pada kain kerawang Gayo"')
rep('<link rel="preload" href="fonts/NotoSansJavanese-Regular.woff2"', '<link rel="preload" href="fonts/LutTawar-Regular.woff2"')
potong('<meta name="claude:search" content="', '">',
       '<meta name="claude:search" content="Alat alih aksara Latin ke aksara Gayo (Rasi Gayo), aksara alfabet untuk bahasa Gayo di Aceh Tengah, Bener Meriah, dan Gayo Lues, dan sebaliknya. Rasi Gayo belum ada di Unicode, jadi ditulis di Area Penggunaan Pribadi dan ditampilkan dengan font Lut Tawar buatan sendiri. Ada 9 huruf vokal, huruf sengau ng dan ny, 16 huruf konsonan, uraian tiap huruf, editor gambar, serta kata-kata budaya Gayo. Tampilannya berwarna merah kerawang, dengan kain kerawang hitam bertulis Rasi Gayo yang bergoyang mengikuti tetikus.">')
potong("@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Regular.woff2')", "U+A980-A9DF}\n@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Bold.woff2') format('woff2');font-weight:551 700;font-display:swap;unicode-range:U+20,U+A0,U+200C,U+200D,U+25CC,U+A980-A9DF}",
       "@font-face{font-family:'Aksara Gayo';src:url('fonts/LutTawar-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;size-adjust:145%;unicode-range:U+E140-E15F}")
s = s.replace("'Aksara Jawa','Noto Sans Javanese'", "'Aksara Gayo'")
s = s.replace('"Aksara Jawa"', '"Aksara Gayo"')

# Palet: hijau dataran tinggi Gayo, hitam kain kerawang, dan merah benang kerawang
potong(' --hero:light-dark(#efe5d6,#1e1712);', ' --aks:light-dark(#3a2717,#f5ede3);',
       ' --hero:light-dark(#ecebe3,#13100e);--g1:light-dark(#9fb79a,#34503a);--g2:light-dark(#b7cab1,#2a4230);--g3:light-dark(#cddbc8,#213426);--g4:light-dark(#e0e7da,#1a271d);\n'
       f' --aksen:light-dark({AKSEN},{AKSEN_GELAP});\n'
       ' --lempeng-garis:light-dark(#17120f,#6a5a50);--lempeng-isi:light-dark(#17120f,#0b0908);--kilau:light-dark(#ffffff,#f7ecd2);--bulan:light-dark(#f6f5ef,#1c1815);--aksen-ink:light-dark(#ffffff,#1d0b06);\n'
       ' --kayu:light-dark(#7a4f2a,#8a6038);--kain-tinta:#f3e9d6;\n'
       ' --bg:light-dark(#f7f6f2,#0f0c0b);--card:light-dark(#ffffff,#1a1513);--ink:light-dark(#1f1a17,#f0e9e4);\n'
       ' --soft:light-dark(#655d57,#b3a8a0);--line:light-dark(#e6e1da,#332a26);--hover:light-dark(#f3eee8,#231c19);\n'
       ' --aks:light-dark(#1f1a17,#f5eee9);')
for a, b in [('#3a2717', '#1f1a17'), ('%233a2717', '%231f1a17'), ('#8b5a2b', AKSEN), ('#e0b787', AKSEN_GELAP),
             ('#6e4520', '#17120f'), ('#f8f1e6', '#f6f2ec')]:
    s = s.replace(a, b)
rep("soga: ['#ecd7b8', '#cfa676']", "kopi: ['#e9dcc8', '#c4a47c']")
rep("sogan: ['#5a3518', '#26140a']", "kerawang: ['#2a211c', '#0b0908']")
s = s.replace(f"['{AKSEN}', 'soga']", f"['{AKSEN}', 'merah kerawang']").replace("['#1f1a17', 'cokelat sogan']", "['#1f1a17', 'hitam kerawang']")

# ---------------- Hero: kain kerawang bertulis Rasi Gayo ----------------
BILAH = re.search(r'<path id="bilah" d="([^"]+)"', s).group(1)
s = s.replace('.keris-svg', '.lempeng-svg').replace('--keris-garis', '--lempeng-garis').replace('--keris-isi', '--lempeng-isi')
rep('#keris{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 570px}',
    '#lempeng{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 46px}\n'
    '.lempeng-svg text{font-family:\'Aksara Gayo\',sans-serif;fill:var(--kain-tinta)}')
rep('.lempeng-svg{right:max(4vw,8px);top:clamp(90px,10vw,120px);height:calc(100% - clamp(210px,20vw,240px));width:auto;max-width:48vw}',
    '.lempeng-svg{right:max(3vw,8px);top:clamp(90px,10vw,120px);height:calc(100% - clamp(210px,20vw,240px));width:auto;max-width:50vw}')
rep('  .lempeng-svg{display:block;opacity:1;top:54px;right:-4px;height:196px;width:auto;max-width:none}',
    '  .lempeng-svg{display:block;opacity:1;top:52px;right:-18px;height:200px;width:auto;max-width:none}')

# Tulisan di kain, dari atas ke bawah. Ukuran huruf dihitung dari lebar glif agar pas di dalam kain.
TEKS_KAIN = ['Peri sara patah', 'Cerak sara kelimah', 'Rasa mujadi basa', 'Mahesa Muhammad Elba', 'Allah subhanahu wa taala']
BARIS = gy(*TEKS_KAIN)
KAIN_Y = [240, 302, 364, 426, 488]
X0, X1, Y0, Y1 = 140, 384, 96, 650
KAIN = f'M{X0},{Y0} L{X1},{Y0} L{X1},{Y1} L{X0},{Y1} Z'
LEBAR_TEKS = 206 * 125 / 145   # font memakai size-adjust 145%
MERAH, KUNING, HIJAU, PUTIH = '#d2452c', '#e8b830', '#5a9d4c', '#f4efe6'
tulisan = ''.join(
    f'<text x="262" y="{y+8}" text-anchor="middle" font-size="{min(30, LEBAR_TEKS / lebar_em(BARIS[k])):.1f}">{BARIS[k]}</text>'
    for k, y in enumerate(KAIN_Y))
def rebung(y_alas, tinggi, ke_atas, warna, lebar=1.8):
    """Deretan pucuk rebung (segitiga bersusun) selebar kain."""
    d = ''
    n = 8; w = (X1 - X0 - 20) / n
    for i in range(n):
        x = X0 + 10 + i * w
        puncak = y_alas - tinggi if ke_atas else y_alas + tinggi
        d += f'M{x:.1f},{y_alas} L{x + w / 2:.1f},{puncak} L{x + w:.1f},{y_alas} '
    return f'<path d="{d}" fill="none" stroke="{warna}" stroke-width="{lebar}" stroke-linejoin="round"/>'
def garis(y, warna, lebar=2.2):
    return f'<path d="M{X0 + 8},{y} L{X1 - 8},{y}" stroke="{warna}" stroke-width="{lebar}"/>'
def emun(cx, cy, r, warna):
    """Emun berangkat: sepasang sulur awan."""
    out = ''
    for arah in (-1, 1):
        pts = []
        for i in range(0, 41):
            a = math.pi + i / 40 * math.pi * 2.2; rr = r * (1 - i / 50)
            pts.append(f'{cx + arah * (r + math.cos(a) * rr):.1f},{cy + math.sin(a) * rr * arah:.1f}')
        out += f'<polyline points="{" ".join(pts)}" fill="none" stroke="{warna}" stroke-width="2" stroke-linecap="round"/>'
    return out
pita_atas = (garis(Y0 + 14, MERAH) + rebung(Y0 + 22, 26, False, KUNING) + rebung(Y0 + 22, 13, False, HIJAU, 1.4)
             + garis(Y0 + 54, PUTIH, 1.4) + garis(Y0 + 62, MERAH))
pita_bawah = (garis(Y1 - 62, MERAH) + garis(Y1 - 54, PUTIH, 1.4) + rebung(Y1 - 22, 26, True, KUNING)
              + rebung(Y1 - 22, 13, True, HIJAU, 1.4) + garis(Y1 - 14, MERAH))
awan = emun(262, Y0 + 96, 13, PUTIH) + emun(262, Y1 - 96, 13, PUTIH)
rumbai = ''.join(f'<path d="M{x},{Y1} L{x},{Y1 + 26}" stroke="{MERAH if i % 2 else KUNING}" stroke-width="3" stroke-linecap="round"/>'
                 for i, x in enumerate(range(X0 + 6, X1 - 2, 12)))
PUSTAKA = f'''  <svg class="lempeng-svg" viewBox="0 0 520 780" aria-hidden="true">
    <defs>
      <linearGradient id="kilau" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="140" y2="70" gradientTransform="translate(230 80)">
        <stop offset="0" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".42" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".5" style="stop-color:var(--kilau)" stop-opacity=".35"/>
        <stop offset=".58" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset="1" style="stop-color:var(--kilau)" stop-opacity="0"/>
      </linearGradient>
      <clipPath id="atap-klip"><path d="{KAIN}"/></clipPath>
      <!-- Bilah keris, dipakai pola "Keris" di editor gambar -->
      <path id="bilah" d="{BILAH}"/>
    </defs>
    <g class="lapis" data-d=".25"><circle cx="262" cy="360" r="236" fill="var(--bulan)"/></g>
    <g class="lapis" data-d=".6" fill="none" stroke="var(--g1)" stroke-width="1.5" stroke-linecap="round" opacity=".8">
      <!-- Danau Lut Tawar: riak air di kaki kain -->
      <path d="M-40,700 C40,690 90,712 160,700 S280,688 340,700 S460,712 560,700"/>
      <path d="M20,730 C90,722 140,740 210,730 S330,720 400,730 S500,740 580,730"/>
      <path d="M-40,180 C40,166 90,192 160,180 S280,166 340,180"/>
    </g>
    <g class="lapis" data-d="1">
      <!-- Kain kerawang Gayo (upuh ulen-ulen) tergantung pada sebatang kayu. Tulisannya dalam Rasi Gayo:
           "Peri sara patah, Cerak sara kelimah, Rasa mujadi basa" dari contoh kalimat buku Tulisen Rasi Gayo,
           nama pembuat "Mahesa Muhammad Elba", dan nama Allah Subhanahu wa Ta'ala. -->
      <g id="lempeng" role="presentation">
        <path d="M262,46 L170,90 M262,46 L354,90" stroke="var(--kayu)" stroke-width="3" fill="none" stroke-linecap="round"/>
        <circle cx="262" cy="44" r="6" fill="none" stroke="var(--kayu)" stroke-width="3"/>
        {rumbai}
        <path d="{KAIN}" fill="var(--lempeng-isi)" stroke="var(--lempeng-garis)" stroke-width="2"/>
        {pita_atas}{pita_bawah}{awan}
        <path d="M{X0 + 8},{Y0 + 70} L{X0 + 8},{Y1 - 70} M{X1 - 8},{Y0 + 70} L{X1 - 8},{Y1 - 70}" stroke="{KUNING}" stroke-width="1.4" stroke-dasharray="6 5" opacity=".8"/>
        <g clip-path="url(#atap-klip)">{tulisan}
          <rect x="{X0 - 10}" y="{Y0 - 10}" width="{X1 - X0 + 20}" height="{Y1 - Y0 + 20}" fill="url(#kilau)" opacity=".9"/>
        </g>
        <path d="M{X0 - 22},{Y0 - 4} L{X1 + 22},{Y0 - 4}" stroke="var(--kayu)" stroke-width="11" stroke-linecap="round"/>
      </g>
    </g>
  </svg>
'''
potong('  <svg class="keris-svg" viewBox="0 0 520 820" aria-hidden="true">', '  <svg class="gunung"', PUSTAKA + '  <svg class="gunung"')

# Interaksi hero
rep("  // Hero: keris memiring dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)",
    "  // Hero: kain kerawang berayun dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)")
rep("  const keris = document.getElementById('keris');", "  const keris = document.getElementById('lempeng');")
rep("  // Klik keris: kilau menyapu bilah dari pangkal ke ujung", "  // Klik kain: kilau menyapu dari atas ke bawah")
rep("keris.style.transform = `rotate(${(cx * 6).toFixed(2)}deg)`;", "keris.style.transform = `rotate(${(cx * -3).toFixed(2)}deg)`;")
rep("sapu = (1 - (1 - p) ** 3) * 460;", "sapu = -60 + (1 - (1 - p) ** 3) * 680;")
rep("    l.value = 'Aksara Jawa';", "    l.value = 'Rasi Gayo';")

# Nav dan judul
rep('<li class="basa"><a href="../sunda/" title="Alih aksara Sunda">Aksara Sunda</a></li>',
    '<li class="basa"><a href="../jawi/" title="Alih aksara Jawi">Aksara Jawi</a></li>')
rep('<a class="merek" href="#alat"><span class="aks" aria-hidden="true">ꦗ</span>Alih aksara Jawa</a>',
    f'<a class="merek" href="#alat"><span class="aks" aria-hidden="true">{KA}</span>Alih aksara Gayo</a>')
rep('<li class="teks"><a href="#paribasan">Paribasan</a></li>', '<li class="teks"><a href="#kata-gayo">Kata Gayo</a></li>')
rep('<p class="salam"><span class="aks" lang="jv-Java">ꦱꦸꦒꦼꦁ ꦫꦮꦸꦃ</span> Sugeng rawuh</p>',
    f'<p class="salam"><span class="aks" lang="{LANG}">{SALAM}</span> Assalamualaikum</p>')
rep('<h1>Alih aksara <i>Jawa</i></h1>', '<h1>Alih aksara <i>Gayo</i></h1>')
rep('<a href="#paribasan">Paribasan</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../sunda/">Aksara Sunda</a>',
    '<a href="#kata-gayo">Kata Gayo</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../jawi/">Aksara Jawi</a>')
rep('<p class="lead">Ketik dalam huruf Latin, aksara Jawa langsung muncul, lengkap dengan pasangan dan sandhangan. Bisa juga sebaliknya, dari aksara ke Latin.</p>',
    '<p class="lead">Rasi Gayo, aksara untuk bahasa Gayo dari dataran tinggi Aceh. Ketik dalam huruf Latin, aksara Gayo langsung muncul, huruf demi huruf. <a href="#belum-unicode">Belum ada di Unicode</a>, jadi tulisannya hanya tampil dengan font Lut Tawar buatan situs ini.</p>')
seg = json.loads(subprocess.check_output(['node', '-e', 'const K=require(%s);console.log(JSON.stringify(K.analisis("Rasi Gayo").map(s=>[s.a,s.l])))' % json.dumps(MESIN)]))
# Vokal menempel pada konsonan di depannya (kerning font), jadi keduanya disatukan dalam satu span agar tetap tersambung
gabung = []
for a_, l_ in seg:
    if gabung and l_.strip() and a_ and 0xE140 <= ord(a_[0]) <= 0xE148 and gabung[-1][1].strip() and not (0xE140 <= ord(gabung[-1][0][-1]) <= 0xE148):
        gabung[-1] = [gabung[-1][0] + a_, gabung[-1][1] + l_]
    else:
        gabung.append([a_, l_])
spans = ''.join(f'<span data-l="{l}">{a}</span>' if l.strip() else ' ' for a, l in gabung)
potong('<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Aksara Jawa di kotak Latin">', '</button>',
       f'<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Rasi Gayo di kotak Latin">{spans}</button>')

# ---------------- Alat ----------------
potong('<button type="button" id="tik-swara-hp"', '</button>', '')
potong('        <button type="button" id="tik-swara"', '</button>\n', '')
# Tombol sisip huruf vokal è, ê, ö di samping tombol é (desktop dan ponsel)
rep('<button type="button" id="tik-e" class="hanya-maju">Sisipkan é</button>',
    '<button type="button" id="tik-e" class="hanya-maju">Sisipkan é</button>'
    + ''.join(f'<button type="button" class="hanya-maju tik-v" data-v="{v}" aria-label="Sisipkan {v}" title="Sisipkan {v}">{v}</button>' for v in 'èêö'))
rep('<button type="button" id="tik-e-hp" class="e-cepat hanya-maju" aria-label="Sisipkan é">é</button>',
    '<button type="button" id="tik-e-hp" class="e-cepat hanya-maju" aria-label="Sisipkan é">é</button>'
    + ''.join(f'<button type="button" class="e-cepat hanya-maju tik-v" data-v="{v}" aria-label="Sisipkan {v}">{v}</button>' for v in 'èö'))
rep('''<textarea id="latin" spellcheck="false" autocomplete="off">Sugeng rawuh ing tanah Jawa.
Alon-alon waton kelakon.</textarea>''',
    '''<textarea id="latin" spellcheck="false" autocomplete="off">Peri sara patah,
Cerak sara kelimah.
Rasa mujadi basa.</textarea>''')
rep('<button type="button" id="pb-acak" class="hanya-maju">Paribasan acak</button>', '<button type="button" id="pb-acak" class="hanya-maju">Kata acak</button>')
potong('      <p class="cat hanya-balik">Tempel tulisan aksara Jawa di sini.', '</p>\n      <p class="cat hanya-maju">',
       '      <p class="cat hanya-balik">Tempel tulisan Rasi Gayo yang disalin dari situs ini. Awal kalimat otomatis diberi huruf kapital. Huruf n yang diikuti g atau y diberi tanda petik, misalnya <b>pan\'gan</b>, agar tidak terbaca ng atau ny.</p>\n      <p class="cat hanya-maju">')
potong('<p class="cat hanya-maju">e = pepet', '</p>',
       f'<p class="cat hanya-maju">Rasi Gayo adalah alfabet: satu bunyi, satu huruf, dan vokal ditulis sesudah konsonan seperti huruf Latin. Ada sembilan huruf vokal: '
       f'<b>è</b> (e terbuka), <b>é</b> (e taling), dan <b>e</b> (pepet) berbeda hurufnya: <b>è é e</b> → <span class="aks">{C_E3}</span>; ketik dengan tombol di atas atau <b>.e</b> untuk é. '
       f'<b>ng</b> dan <b>ny</b> punya huruf sendiri: <b>nyanyi</b> → <span class="aks">{C_NYANYI}</span>. '
       f'Huruf f, v, q, x, z tidak ada dan ditulis ph, p, k, ks, j: <b>fikir</b> → <span class="aks">{C_FIKIR}</span>. Ketik <b>^</b> atau tanda petik untuk memisahkan, misalnya <b>pan\'gan</b>. '
       f'Angka dan tanda baca tetap.</p>')
rep('<span id="lbl-kanan">Aksara Jawa</span> <span class="aks hanya-maju" aria-hidden="true">ꦲꦏ꧀ꦱꦫ ꦗꦮ</span>',
    f'<span id="lbl-kanan">Aksara Gayo</span> <span class="aks hanya-maju" aria-hidden="true">{JUDUL}</span>')
rep('<div class="seg hanya-maju" role="group" aria-label="Spasi antarkata">', '<div class="seg hanya-maju" role="group" aria-label="Spasi antarkata" style="display:none">')
rep('<div class="seg" role="group" aria-label="Spasi antarkata" id="g-spasi-baris">', '<div class="seg" role="group" aria-label="Spasi antarkata" id="g-spasi-baris" style="display:none">')
rep('<div id="hasil" class="aks" lang="jv-Java" aria-live="polite"></div>', f'<div id="hasil" class="aks" lang="{LANG}" aria-live="polite"></div>')
rep('<p><b>Mau menulis aksara Jawa di aplikasi lain?</b> Pasang font aksara Jawa, misalnya Noto Sans Javanese, agar pasangannya tampil seperti di sini. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Font Noto</a>',
    '<p><b>Mau menulis Rasi Gayo di aplikasi lain?</b> Rasi Gayo belum ada di Unicode, jadi teks yang disalin hanya tampil bila font Lut Tawar terpasang; tanpa font itu tampil kotak-kotak. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="fonts/LutTawar-Regular.ttf" download>Unduh font Lut Tawar</a>')
rep("#tik-swara .aks{font-size:18px;line-height:1;margin-left:2px;color:var(--aksen)}\n", '')
rep(".swara-cepat{font-family:'Aksara Gayo',sans-serif!important}\n", '')
rep('  #tik-e,#tik-swara,#hapus{display:none}\n  .swara-cepat{min-width:44px;padding:0 8px;font-size:18px}\n', '  #tik-e,#hapus,.tik-v:not(.e-cepat){display:none}\n')
s = s.replace('Sorot atau sentuh suku kata untuk melihat cara membacanya.', 'Sorot atau sentuh huruf untuk melihat cara membacanya.')

# Skrip alat
rep("  const { alihAksara, analisis, balik, NGLEGENA } = window.AksaraJawa;",
    "  const { alihAksara, analisis, balik, HURUF, VOKAL, KONSONAN } = window.AksaraGayo;")
s = s.replace("'aksj-'", "'aksgy-'")
rep("encodeURIComponent('Alih aksara Jawa')", "encodeURIComponent('Alih aksara Gayo')")
rep("$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Jawa';", "$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Gayo';")
rep("$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Jawa' : 'Tulisan Latin';", "$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Gayo' : 'Tulisan Latin';")
rep("    hasil.lang = a === 'maju' ? 'jv-Java' : 'jv';\n    latin.lang = a === 'maju' ? 'jv' : 'jv-Java';",
    "    hasil.lang = a === 'maju' ? 'gay' : 'gay-Latn';\n    latin.lang = a === 'maju' ? 'gay-Latn' : 'gay';")
rep("  const CONTOH = ['Sugeng énjing', 'Yogyakarta', 'Surakarta', 'Semarang', 'sastra', 'kraton', 'Indonésia', 'Ajining dhiri dumunung ana ing lathi'];",
    "  const CONTOH = ['Takengon', 'Bener Meriah', 'Gayo Lues', 'Blangkejeren', 'Lut Tawar', 'Kopi Gayo', 'Saman', 'Didong', 'Kerawang', 'Linge', 'Isaq'];")
rep("  setSpasi(ambil('spasi') === 'ya');", "  setSpasi(true);")
# è adalah huruf tersendiri dalam Rasi Gayo: hanya .e yang otomatis menjadi é
rep("  // è dan .e otomatis menjadi é, kursor tetap di tempatnya", "  // .e otomatis menjadi é, kursor tetap di tempatnya (è tetap è: hurufnya berbeda dalam Rasi Gayo)")
rep("const v = el.value; if (!/[èÈ]|\\.[eE]/.test(v)) return;", "const v = el.value; if (!/\\.[eE]/.test(v)) return;")
rep("const f = t => t.replace(/è/g, 'é').replace(/È/g, 'É').replace(", "const f = t => t.replace(")
rep("  $('tik-e-hp').addEventListener('click', () => sisip('é'));",
    "  $('tik-e-hp').addEventListener('click', () => sisip('é'));\n"
    "  document.querySelectorAll('.tik-v').forEach(b => { b.addEventListener('pointerdown', e => e.preventDefault()); b.addEventListener('click', () => sisip(b.dataset.v)); });")

HURUF_JS = r'''  const tile = (aks, lat, nama, sisipan = lat) =>
    `<button type="button" class="tile" data-s="${sisipan}"><span class="aks">${aks}</span><b>${lat}</b>${nama ? `<small>${nama}</small>` : ''}</button>`;
  const KET = { 'è': 'e terbuka', 'é': 'e taling', e: 'pepet' };
  $('g-wyanjana').innerHTML = VOKAL.map(l => tile(HURUF[l], l, KET[l] || '')).join('');
  $('g-ngimbang').innerHTML = ['ng', 'ny'].map(l => tile(HURUF[l], l, '')).join('');
  $('g-sandhangan').innerHTML = KONSONAN.map(l => tile(HURUF[l], l, '')).join('');
  document.querySelector('.ref').addEventListener('click', e => {
    const b = e.target.closest('.tile'); if (!b || !b.dataset.s) return;
    sisip(b.dataset.s);
  });
'''
potong("  const SANDHANGAN = [['ꦏꦶ', 'ki', 'wulu']", "    sisip((b.closest('#g-swara, #g-murda') ? '^' : '') + b.dataset.s);\n  });\n", HURUF_JS)
rep("$('status').textContent = arah === 'maju' ? 'Tersalin. Pasang font aksara Jawa agar pasangan tampil, atau pakai Buat gambar.' : 'Tersalin';",
    "$('status').textContent = arah === 'maju' ? 'Tersalin. Teks tampil sebagai Rasi Gayo hanya bila font Lut Tawar terpasang, atau pakai Buat gambar.' : 'Tersalin';")
potong("  // Aksara gedhé:", "  // Tombol é di atas kotak", "  // Tombol é di atas kotak")

# ---------------- Kata-kata Gayo (pengganti paribasan) ----------------
KATA_DATA = [
    {'l': 'Peri sara patah, cerak sara kelimah',
     'a': 'Salah satu contoh kalimat dalam buku seminar Tulisen Rasi Gayo (2017). Peri berarti ucapan dan cerak berarti bicara: kata yang diucapkan dipegang teguh.',
     's': 'Contoh kalimat Rasi Gayo'},
    {'l': 'Saman', 'a': 'Tari duduk dari Gayo Lues: penari berbaris rapat, bertepuk dada dan paha, dan bergerak serempak makin lama makin cepat sambil bersyair. UNESCO mencatatnya sebagai warisan budaya takbenda pada 2011.',
     's': 'Tari'},
    {'l': 'Didong', 'a': 'Seni bertutur Gayo: sekelompok penyair dan penepuk duduk melingkar, melantunkan syair sambil bertepuk tangan. Dalam didong jalu, dua kelompok berbalas syair semalam suntuk.',
     's': 'Seni pertunjukan'},
    {'l': 'Kerawang Gayo', 'a': 'Sulaman khas Gayo pada kain hitam dengan benang merah, kuning, hijau, dan putih. Motifnya antara lain emun berangkat (awan beriring) dan pucuk rebung.',
     's': 'Kain dan sulaman'},
    {'l': 'Kopi Gayo', 'a': 'Kopi arabika dari dataran tinggi Gayo di Aceh Tengah, Bener Meriah, dan Gayo Lues, terdaftar sebagai indikasi geografis sejak 2010.',
     's': 'Hasil bumi'},
    {'l': 'Lut Tawar', 'a': 'Danau di Takengon, dikelilingi pegunungan. Ikan depik yang kecil hanya hidup di danau ini. Font aksara Gayo di situs ini dinamai dari danau ini.',
     's': 'Danau'},
]
for k in KATA_DATA:
    k['x'] = gy(k['l'])[0]
kartu = '\n'.join(
    f'''    <figure class="kutip" data-i="{i}">
      <blockquote><p class="aks" lang="{LANG}">{html.escape(k['x'])}</p><p class="l" lang="gay-Latn">{html.escape(k['l'])}</p></blockquote>
      <p class="arti">{html.escape(k['a'])}</p>
      <figcaption>{html.escape(k['s'])}</figcaption>
      <div class="row"><button type="button" data-aksi="tulis">Tulis di alat</button><button type="button" data-aksi="gambar">Jadikan gambar</button></div>
    </figure>''' for i, k in enumerate(KATA_DATA))
KATA_HTML = f'''<section class="kt" id="kata-gayo"><div class="wrap">
  <div class="pb-kepala">
    <p class="kicker"><span class="aks" aria-hidden="true">{KATA_A}</span> Tanoh Gayo</p>
    <h2>Kata-kata Gayo</h2>
    <p class="isi">Tari, seni, kain, kopi, dan danau dari tanah Gayo, ditulis dalam Rasi Gayo. Klik <b>Tulis di alat</b> untuk melihat uraian tiap hurufnya.</p>
  </div>
  <div class="kutip-daftar">
{kartu}
  </div>
</div></section>'''
potong('<section class="pb" id="paribasan"><div class="wrap">', '</div></section>', KATA_HTML)

KATA_CSS = '''
/* Kata-kata Gayo */
.kt{padding:clamp(56px,8vw,96px) 0 clamp(24px,4vw,40px)}
.kutip-daftar{columns:3 300px;column-gap:16px;margin-top:28px}
.kutip{margin:0 0 16px;break-inside:avoid;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px 22px 18px;display:flex;flex-direction:column;gap:10px}
.kutip blockquote{margin:0}
.kutip .aks{font-size:30px;line-height:1.6;color:var(--aks);margin:0;overflow-wrap:anywhere}
.kutip .l{font:italic 400 19px/1.45 var(--serif);color:var(--ink);margin:6px 0 0}
.kutip .arti{margin:0;color:var(--soft);font-size:15px}
.kutip figcaption{font-size:13px;color:var(--aksen);font-weight:600}
.kutip .row{margin-top:auto;padding-top:6px}
'''
rep('/* Arah & uraian */', KATA_CSS + '\n/* Arah & uraian */')

KATA_JS = '''<script>
{
  // Kata-kata Gayo: tulis ke alat atau jadikan gambar
  const $ = id => document.getElementById(id);
  const DATA = %s;
  const isi = t => { const l = $('latin'); if ($('arah-balik').getAttribute('aria-pressed') === 'true') $('arah-maju').click(); l.value = t; l.dispatchEvent(new Event('input', { bubbles: true })); };
  document.querySelector('.kutip-daftar').addEventListener('click', e => {
    const b = e.target.closest('button[data-aksi]'); if (!b) return;
    const t = DATA[b.closest('.kutip').dataset.i];
    if (b.dataset.aksi === 'tulis') { isi(t); $('alat').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
    else { window.editorAksara?.muat(t, { pasangan: true, spasi: true }); $('gambar').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  });
  // Tombol "Kata acak" di alat alih aksara
  $('pb-acak').addEventListener('click', () => isi(DATA[Math.floor(Math.random() * DATA.length)]));
}
</script>''' % json.dumps([k['l'] for k in KATA_DATA], ensure_ascii=False)
potong('<script>\n{\n  // Lorem ipsum paribasan Jawa', '</script>', KATA_JS)

# ---------------- Huruf ----------------
HURUF_HTML = f'''<section class="ref" id="huruf"><div class="wrap">
  <div class="judul">
    <h2>Huruf aksara Gayo</h2>
    <span class="aks" aria-hidden="true">{JUDUL}</span>
    <p class="cat">Klik huruf untuk menambahkannya ke kotak Latin.</p>
    <p class="cat">Bentuk huruf mengikuti tabel huruf vokal dan konsonan dalam buku seminar Tulisen Rasi Gayo (2017). Gaya goresannya dirapikan mengikuti tabel Aksara Gayo yang beredar di grup Omniglot. Kodenya di Area Penggunaan Pribadi Unicode, karena Rasi Gayo belum ada di Unicode.</p>
  </div>
  <h3>Huruf vokal <span class="aks" aria-hidden="true">{VOKAL_A}</span><small>9 vokal, semuanya garis miring dengan pembeda di ujung atas</small></h3>
  <div class="grid" id="g-wyanjana"></div>
  <h3>Huruf sengau <span class="aks" aria-hidden="true">{SENGAU_A}</span><small>ng dan ny</small></h3>
  <div class="grid" id="g-ngimbang"></div>
  <h3>Huruf konsonan <span class="aks" aria-hidden="true">{KONSONAN_A}</span><small>16 konsonan; f, v, q, x, z ditulis ph, p, k, ks, j</small></h3>
  <div class="grid" id="g-sandhangan"></div>
</div></section>'''
potong('<section class="ref" id="huruf"><div class="wrap">', '</div></section>', HURUF_HTML)

# ---------------- Tanya jawab ----------------
A_ = lambda t: f'<span class="aks" lang="{LANG}">{t}</span>'
SUMBER_HTML = ('Sumber: tabel huruf dan contoh kalimat dari buku seminar Tulisen Rasi Gayo, difoto oleh Win RB di Wikimedia Commons '
               '(<a href="https://commons.wikimedia.org/wiki/File:IMG_20171101_143219_HDR_02.jpg">tabel huruf</a>, CC BY-SA 4.0); '
               '<a href="https://lintasgayo.co/2017/10/25/aksara-gayo-aksara-tertua-di-dunia/">LintasGAYO, 25 Oktober 2017</a>; '
               '<a href="https://lintasgayo.co/2025/10/24/aksara-gayo-kurang-didukung-data-ilmiah/">LintasGAYO, 24 Oktober 2025</a>.')
FAQ = [
    ('Apa itu aksara Gayo atau Rasi Gayo?',
     'Rasi Gayo atau tulisen Rasi Gayo adalah aksara untuk menulis bahasa Gayo, bahasa orang Gayo di dataran tinggi Aceh: Aceh Tengah, Bener Meriah, Gayo Lues, dan sebagian Aceh Tenggara. Aksara ini diperkenalkan dalam diskusi panel dan seminar yang diadakan Dinas Perpustakaan dan Kearsipan Aceh Tengah di Takengon pada 2017, lalu dipamerkan pada Pekan Kebudayaan Aceh (PKA) VII tahun 2018. Rasi Gayo adalah alfabet: setiap bunyi ditulis dengan satu huruf, dari kiri ke kanan, dan vokal ditulis sesudah konsonan seperti huruf Latin.',
     'Rasi Gayo atau <b>tulisen Rasi Gayo</b> adalah aksara untuk menulis bahasa Gayo, bahasa orang Gayo di dataran tinggi Aceh: Aceh Tengah, Bener Meriah, Gayo Lues, dan sebagian Aceh Tenggara. Aksara ini diperkenalkan dalam diskusi panel dan seminar yang diadakan Dinas Perpustakaan dan Kearsipan Aceh Tengah di Takengon pada 2017, lalu dipamerkan pada Pekan Kebudayaan Aceh (PKA) VII tahun 2018. Rasi Gayo adalah <b>alfabet</b>: setiap bunyi ditulis dengan satu huruf, dari kiri ke kanan, dan vokal ditulis sesudah konsonan seperti huruf Latin.'),
    ('Kenapa teks yang disalin tampil kotak-kotak?',
     'Rasi Gayo belum ada di Unicode, standar huruf komputer, dan sejauh yang kami ketahui belum pernah diusulkan. Hurufnya ditaruh di Area Penggunaan Pribadi (Private Use Area) U+E140–U+E15F dan hanya tampil dengan font Lut Tawar buatan situs ini. Di perangkat lain teksnya tampil sebagai kotak. Untuk dibagikan ke WhatsApp atau Instagram, jadikan gambar dengan editor gambar. Fontnya bisa diunduh gratis dengan lisensi SIL Open Font License 1.1.',
     'Rasi Gayo belum ada di <b>Unicode</b>, standar huruf komputer, dan sejauh yang kami ketahui belum pernah diusulkan. Hurufnya ditaruh di Area Penggunaan Pribadi (<i>Private Use Area</i>) U+E140–U+E15F dan hanya tampil dengan font <b>Lut Tawar</b> buatan situs ini. Di perangkat lain teksnya tampil sebagai kotak. Untuk dibagikan ke WhatsApp atau Instagram, jadikan gambar dengan <a href="#gambar">editor gambar</a>. Fontnya bisa <a href="fonts/LutTawar-Regular.ttf" download>diunduh gratis</a> dengan lisensi SIL Open Font License 1.1.'),
    ('Apakah Rasi Gayo aksara kuno?',
     'Belum bisa dipastikan. Penyusunnya menyebut aksara ini berasal dari naskah lama, antara lain salinan kitab yang ditulis ulang sejak 1929, dan sebagian pendukungnya menyebutnya sangat tua. Namun sampai sekarang belum ada prasasti atau naskah kuno yang diteliti secara ilmiah dan memakai aksara ini. Budayawan dan akademisi Gayo, misalnya dalam tulisan di LintasGAYO tahun 2025, menyebut klaim tersebut belum didukung data ilmiah dan perlu penelitian lebih lanjut. Situs ini menyajikan Rasi Gayo seperti yang diperkenalkan pada 2017, tanpa mengambil sikap soal usianya.',
     'Belum bisa dipastikan. Penyusunnya menyebut aksara ini berasal dari naskah lama, antara lain salinan kitab yang ditulis ulang sejak 1929, dan sebagian pendukungnya menyebutnya sangat tua. Namun sampai sekarang belum ada prasasti atau naskah kuno yang diteliti secara ilmiah dan memakai aksara ini. Budayawan dan akademisi Gayo, misalnya dalam tulisan di <a href="https://lintasgayo.co/2025/10/24/aksara-gayo-kurang-didukung-data-ilmiah/">LintasGAYO tahun 2025</a>, menyebut klaim tersebut belum didukung data ilmiah dan perlu penelitian lebih lanjut. Situs ini menyajikan Rasi Gayo seperti yang diperkenalkan pada 2017, tanpa mengambil sikap soal usianya.'),
    ('Bagaimana cara mengubah tulisan Latin ke aksara Gayo?',
     'Ketik atau tempel tulisan Latin di kotak alih aksara. Rasi Gayo langsung muncul di sebelahnya. Sorot atau sentuh huruf untuk melihat uraiannya. Bedakan è (e terbuka), é (e taling), dan e (pepet), karena masing-masing punya huruf sendiri; tombol di atas kotak membantu mengetiknya. Untuk arah sebaliknya, pilih Aksara → Latin.',
     f'Ketik atau tempel tulisan Latin di <a href="#alat">kotak alih aksara</a>. Rasi Gayo langsung muncul di sebelahnya. Sorot atau sentuh huruf untuk melihat uraiannya. Bedakan <b>è</b> (e terbuka), <b>é</b> (e taling), dan <b>e</b> (pepet), karena masing-masing punya huruf sendiri {A_(C_E3)}; tombol di atas kotak membantu mengetiknya. Untuk arah sebaliknya, pilih <b>Aksara → Latin</b>.'),
    ('Apa yang khas dari huruf Gayo?',
     'Kesembilan huruf vokal berbentuk garis miring ke kanan atas, dan dibedakan oleh ujung atasnya: polos untuk a, bergaris mendatar untuk i, berlingkar kecil untuk u, berlingkar ke kiri untuk o, bercabang untuk ö, dan seterusnya. Bunyi sengau ng berupa lingkaran dan ny lingkaran bertitik. Konsonannya sederhana: t seperti tanda tambah, k seperti tanda kurang dari, r dua garis mendatar, n seperti atap, m segitiga. Tabel aslinya mencatat huruf f, v, q, x, z tidak ditemukan dan menyarankan ph, p, k, ks, dan j.',
     f'Kesembilan huruf vokal berbentuk garis miring ke kanan atas, dan dibedakan oleh ujung atasnya: polos untuk a, bergaris mendatar untuk i, berlingkar kecil untuk u, berlingkar ke kiri untuk o, bercabang untuk ö, dan seterusnya. Bunyi sengau <b>ng</b> berupa lingkaran dan <b>ny</b> lingkaran bertitik: <i>nyanyi</i> {A_(C_NYANYI)}. Konsonannya sederhana: t seperti tanda tambah, k seperti tanda kurang dari, r dua garis mendatar, n seperti atap, m segitiga: <i>Takengon</i> {A_(C_TAKENGON)}. Tabel aslinya mencatat huruf f, v, q, x, z tidak ditemukan dan menyarankan ph, p, k, ks, dan j: <i>fikir</i> {A_(C_FIKIR)}.'),
    ('Dari mana bentuk huruf di situs ini?',
     'Font Lut Tawar digambar oleh Mahesa Muhammad Elba dengan goresan bulat, mengikuti tabel huruf vokal dan konsonan serta contoh kalimat dalam buku seminar Tulisen Rasi Gayo yang difoto di Wikimedia Commons. Gaya goresannya dirapikan mengikuti tabel Aksara Gayo yang beredar di grup Omniglot. Di tabel itu ng dan ny tertukar; di sini ng tetap lingkaran dan ny lingkaran bertitik, sesuai tabel seminar. Nama font diambil dari Danau Lut Tawar di Takengon. Font ini berlisensi SIL Open Font License 1.1.',
     'Font <b>Lut Tawar</b> digambar oleh Mahesa Muhammad Elba dengan goresan bulat, mengikuti tabel huruf vokal dan konsonan serta contoh kalimat dalam buku seminar <i>Tulisen Rasi Gayo</i> yang difoto di Wikimedia Commons. Gaya goresannya dirapikan mengikuti tabel <i>Aksara Gayo</i> yang beredar di grup Omniglot. Di tabel itu ng dan ny tertukar; di sini ng tetap lingkaran dan ny lingkaran bertitik, sesuai tabel seminar. Nama font diambil dari Danau Lut Tawar di Takengon. Font ini berlisensi SIL Open Font License 1.1.<br><small>' + SUMBER_HTML + '</small>'),
    ('Apakah Rasi Gayo punya angka dan tanda baca?',
     'Tabel Rasi Gayo yang kami temukan tidak memuat angka maupun tanda baca. Di situs ini angka dan tanda baca Latin dibiarkan apa adanya.',
     'Tabel Rasi Gayo yang kami temukan tidak memuat angka maupun tanda baca. Di situs ini angka dan tanda baca Latin dibiarkan apa adanya.'),
    ('Apakah alih aksara Gayo ini gratis dan aman?',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.'),
]
PEMBUAT_TANYA = 'Siapa yang membuat alih aksara Gayo ini?'
PEMBUAT_TEKS = ('Situs ini dibuat oleh Mahesa Muhammad Elba, yang juga membuat alih aksara Sunda, Jawa, Kawi, Bali, Batak, Rejang, Lontara, Burung, Jawi, Minangkabau, Pallawa, Incung, Bima, Kanayatn, Bilang-bilang, Sumbawa, Sunda Kuno, dan Lota, '
                'serta font Sunda Pasangan, Tambo Alam, Yupa, Tanjung Tanah, Sangaji Kai, Adil Talino, Elong Maliung, Lawas, Pakuan, Kelimutu, dan Lut Tawar.')

daftar = []
for i, (q, _, h) in enumerate(FAQ):
    idnya = ' id="belum-unicode"' if i == 1 else ''
    daftar.append(f'''    <details{idnya}{' open' if i in (0, 1, 2) else ''}>
      <summary><h3>{q}</h3></summary>
      <p>{h}</p>
    </details>''')
lama_pembuat = re.search(r'    <details>\n      <summary><h3>Siapa yang membuat alih aksara Jawa ini\?</h3></summary>.*?</details>', s, re.S).group(0)
baru_pembuat = lama_pembuat.replace('Siapa yang membuat alih aksara Jawa ini?', PEMBUAT_TANYA).replace(
    'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di',
    'yang juga membuat alih aksara ' + ', '.join(f'<a href="../{k}/">{n}</a>' for k, n in [
        ('sunda', 'Sunda'), ('jawa', 'Jawa'), ('kawi', 'Kawi'), ('bali', 'Bali'), ('batak', 'Batak'), ('rejang', 'Rejang'), ('lontara', 'Lontara'),
        ('burung', 'Burung'), ('jawi', 'Jawi'), ('minang', 'Minangkabau'), ('pallawa', 'Pallawa'), ('incung', 'Incung'), ('bima', 'Bima'),
        ('kanayatn', 'Kanayatn'), ('bilang', 'Bilang-bilang'), ('sumbawa', 'Sumbawa'), ('sunda-kuno', 'Sunda Kuno')]) + ', dan <a href="../lota/">Lota</a>, serta font')
assert baru_pembuat != lama_pembuat
TANYA_HTML = f'''<section class="tanya" id="tanya"><div class="wrap">
  <div class="judul">
    <h2>Tanya jawab seputar aksara Gayo</h2>
    <span class="aks" aria-hidden="true">{TANYA_A}</span>
  </div>
  <div class="daftar-tanya">
{chr(10).join(daftar)}
{baru_pembuat}
  </div>
</div></section>'''
potong('<section class="tanya" id="tanya"><div class="wrap">', '</div></section>', TANYA_HTML)
rep('</body>', '''<script>
{
  const buka = () => { if (location.hash === '#belum-unicode') document.getElementById('belum-unicode').open = true; };
  addEventListener('hashchange', buka); buka();
  document.addEventListener('click', e => { if (e.target.closest('a[href="#belum-unicode"]')) document.getElementById('belum-unicode').open = true; });
}
</script>
</body>''')

# JSON-LD
ld_awal = s.index('<script type="application/ld+json">') + len('<script type="application/ld+json">')
ld_akhir = s.index('</script>', ld_awal)
ld = json.loads(s[ld_awal:ld_akhir])
for node in ld['@graph']:
    if node['@type'] == 'Person':
        node['url'] = 'https://aksara.terus.in/gayo/'; node['image'] = 'https://aksara.terus.in/gayo/ikon/mahesa.jpg'
    if node['@type'] == 'WebApplication':
        node['@id'] = 'https://aksara.terus.in/gayo/#aplikasi'; node['name'] = 'Alih Aksara Gayo'
        node['url'] = 'https://aksara.terus.in/gayo/'; node['description'] = DESK; node['image'] = 'https://aksara.terus.in/gayo/og.png'
        node['featureList'] = ['Alih aksara Latin ke aksara Gayo (Rasi Gayo)', 'Alih aksara Rasi Gayo ke Latin', 'Sembilan huruf vokal termasuk è, é, e, ê, ö',
                               'Huruf sengau ng dan ny', 'Uraian tiap huruf', 'Editor gambar aksara Gayo', 'Kata-kata budaya Gayo', 'Font Lut Tawar']
    if node['@type'] == 'FAQPage':
        node['@id'] = 'https://aksara.terus.in/gayo/#tanya'
        node['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': t}} for q, t, _ in FAQ] + [
            {'@type': 'Question', 'name': PEMBUAT_TANYA, 'acceptedAnswer': {'@type': 'Answer', 'text': PEMBUAT_TEKS}}]
s = s[:ld_awal] + '\n' + json.dumps(ld, ensure_ascii=False, indent=1) + '\n' + s[ld_akhir:]

# ---------------- Footer ----------------
rep('<div class="pamit aks" lang="jv-Java">ꦩꦠꦸꦂ ꦤꦸꦮꦸꦤ꧀<small>Matur nuwun</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>',
    f'<div class="pamit aks" lang="{LANG}">{TERIMA}<small>Terima kasih</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>')
rep('Aksara Jawa di halaman ini ditampilkan dengan font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Noto Sans Javanese</a> (SIL Open Font License 1.1).\n    Ingin menulis aksara lain? Buka <a href="../sunda/">alih aksara Sunda</a>, <a href="../kawi/">alih aksara Kawi</a>, <a href="../bali/">alih aksara Bali</a>, <a href="../batak/">alih aksara Batak</a>, <a href="../rejang/">alih aksara Rejang</a>, <a href="../lontara/">alih aksara Lontara</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.',
    'Rasi Gayo di halaman ini ditampilkan dengan font <a href="fonts/LutTawar-Regular.ttf" download>Lut Tawar</a> (SIL Open Font License 1.1) di Area Penggunaan Pribadi Unicode.\n    Ingin menulis aksara lain? Buka alih aksara <a href="../jawi/">Jawi</a>, <a href="../batak/">Batak</a>, <a href="../minang/">Minangkabau</a>, <a href="../incung/">Incung</a>, <a href="../sunda/">Sunda</a>, <a href="../jawa/">Jawa</a>, <a href="../kawi/">Kawi</a>, <a href="../bali/">Bali</a>, <a href="../lontara/">Lontara</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.')
rep('<small class="kredit">Font Noto Sans Javanese © The Noto Project Authors, SIL Open Font License 1.1.</small>',
    '<small class="kredit">Font Lut Tawar © 2026 Mahesa Muhammad Elba, SIL Open Font License 1.1.</small>')
s = s.replace('Tulis%20aksara%20Jawa%20lengkap%20dengan%20pasangannya', 'Tulis%20aksara%20Gayo%20(Rasi%20Gayo)')
s = s.replace('aksara.terus.in%2Fjawa%2F', 'aksara.terus.in%2Fgayo%2F')

# ---------------- Editor gambar ----------------
s = s.replace('AksaraJawa', 'AksaraGayo')
rep('<p class="isi">Teks yang disalin ke WhatsApp atau Instagram biasanya kehilangan pasangannya.', '<p class="isi">Rasi Gayo belum ada di Unicode, jadi teks yang disalin ke WhatsApp atau Instagram tampil kotak-kotak. Agar tetap berbentuk aksara Gayo,')
rep('Agar tetap berbentuk aksara Gayo, Jadikan gambar saja:', 'Agar tetap berbentuk aksara Gayo, jadikan gambar:')
rep("garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: r.t.replace(/\\^/g, ''), font: huruf(r) })),",
    "garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: AksaraGayo.latinRapi(r.t), font: huruf(r) })),")
rep("src: 'Sugeng rawuh', jenis: 'aksara'", "src: 'Gayo', jenis: 'aksara'")
rep("st.lapis.push(lapisBaru({ src: 'Sugeng rawuh',", "st.lapis.push(lapisBaru({ src: 'Kopi Gayo',")
rep("lapisBaru({ src: 'Alon-alon\\nwaton kelakon.', jenis: 'dua', ukuran: 96, ukuranLatin: 34, y: .46 })",
    "lapisBaru({ src: 'Rasa mujadi basa', jenis: 'dua', ukuran: 80, ukuranLatin: 32, y: .46 })")
rep("pasangan: true, spasi: false, manual: false", "pasangan: true, spasi: true, manual: false")
rep("  const HURUF_POLA = 'ꦲꦤꦕꦫꦏꦢꦠꦱꦮꦭꦥꦝꦗꦪꦚꦩꦒꦧꦛꦔ';", "  const HURUF_POLA = '" + ''.join('\\u%04X' % c for c in list(range(0xE140, 0xE14B)) + list(range(0xE150, 0xE160))) + "';")
s = s.replace("measureText('ꦗ')", f"measureText('{KA}')").replace("ctx.fillText('ꦗ',", f"ctx.fillText('{KA}',")
rep("const KETERANGAN = 'Ditulis dengan aksara Jawa di aksara.terus.in/jawa';", "const KETERANGAN = 'Ditulis dengan aksara Gayo di aksara.terus.in/gayo';")
rep("document.fonts.load('400 100px \"Aksara Gayo\"', 'ꦗꦮ'),", f"document.fonts.load('400 100px \"Aksara Gayo\"', '{KA}'),")
rep("document.fonts.load('700 100px \"Aksara Gayo\"', 'ꦗ'),", f"document.fonts.load('700 100px \"Aksara Gayo\"', '{KA}'),")
rep('<button type="button" id="g-tik-swara" class="aks" title="Aksara murda/swara untuk kata ini" aria-label="Tulis kata ini dengan aksara murda atau swara">ꦄ</button>', '')
potong("  $('g-tik-swara').addEventListener('click',", "\n", '')

# Sisa: judul, teks umum
s = s.replace('Alih aksara Jawa', 'Alih aksara Gayo').replace('alih aksara Jawa ini', 'alih aksara Gayo ini')
s = s.replace('* https://aksara.terus.in/jawa', '* https://aksara.terus.in/gayo')
s = s.replace('aksara Jawa', 'aksara Gayo').replace('Aksara Jawa', 'Aksara Gayo')
s = s.replace('aksara <a href="../jawa/">Gayo</a>', 'aksara <a href="../jawa/">Jawa</a>')
s = s.replace('lang="jv-Java"', f'lang="{LANG}"')

# Pemenggalan baris di editor (tulisan selalu berspasi, jadi aturan suku kata tidak terpakai)
rep('const LEKAT = /[\\uA9C0\\u{11F42}\\u{11F02}]/u;', 'const LEKAT = /\\uE13F/u;')
rep('&& !LEKAT.test(akhir)) kata.push(', '&& !LEKAT.test(g)) kata.push(')

rep('<span class="aks" aria-hidden="true">ꦒꦩ꧀ꦧꦂ</span> Bagikan ke media sosial', f'<span class="aks" aria-hidden="true">{GAMBAR_A}</span> Bagikan ke media sosial')
rep("'%cꦲꦏ꧀ꦱꦫ ꦗꦮ%c", f"'%c{JUDUL}%c")
rep('/* Paribasan */', '/* Kepala bagian kata Gayo */')
sisa = re.findall('[ꦀ-꧟]+', s)
assert not sisa, ('masih ada aksara Jawa', sisa[:10])
import motif
rep('h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}',
    'h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}\nh3 .aks{flex-shrink:0}\n@media (max-width:640px){h3:has(small){flex-wrap:wrap;row-gap:4px}h3 small{flex-basis:100%;margin-left:0}}')
s = motif.pasang(s, 'gayo', '#1f1a17')
rep('.lead{', '.lead a{color:var(--aksen)}\n.tik-v{min-width:40px;padding:0 10px!important;font-size:17px}\n.lead{')
assert not re.search(r'AksaraKanayatn|AdilTalino|aksara\.terus\.in/kanayatn|\bknx\b|E100-E12F', s), 'sisa Kanayatn'
# Kalimat pembuat diseragamkan: tidak mendaftar aksara satu per satu agar tidak usang setiap ada aksara baru
def _seragam_pembuat(s):
    import re as _re
    return _re.sub(r'yang juga membuat .*?\.(?=[\s"<])', lambda m: ('yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di <a href="/">aksara.terus.in</a>.' if '<' in m.group(0) else 'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di aksara.terus.in.'), s)

s = s.replace('/gayo/og.png"', '/gayo/og.png?v=2"')   # og.png dibuat ulang dengan Lut Tawar 0.2
s = _seragam_pembuat(s)
open(TUJUAN, 'w').write(s)
import versi
versi.pasang()
print('selesai', len(s))
