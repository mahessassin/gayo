# Bangun ~/alih-aksara-gayo/dokumen/index.html dari halaman Dokumen Kawi
# Aksara Gayo (Rasi Gayo) ditulis di Area Penggunaan Pribadi U+E140–U+E15F dan ditampilkan dengan font Lut Tawar
import os, re
SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-kawi', 'dokumen', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'dokumen', 'index.html')
s = open(SUMBER, encoding='utf-8').read()
# Buang bagian khusus Kawi (pilihan ejaan dan koreksi ketikan) yang ditandai KAWI-EJAAN
s = re.sub(r'[ \t]*<!-- KAWI-EJAAN -->.*?<!-- /KAWI-EJAAN -->\n|[ \t]*/\* KAWI-EJAAN \*/.*?/\* /KAWI-EJAAN \*/\n', '', s, flags=re.S)

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

def potong(awal, akhir, baru):
    global s
    a = s.index(awal); z = s.index(akhir, a)
    s = s[:a] + baru + s[z:]

# ---------- Kepala ----------
rep('<title>Dokumen Aksara Kawi: Tulis dalam Latin, Jadi Aksara Kawi, Sisipkan Gambar, lalu Cetak</title>',
    '<title>Dokumen Aksara Gayo: Tulis dalam Latin, Jadi Rasi Gayo, Sisipkan Gambar, lalu Cetak</title>')
rep('<meta name="description" content="Buat dokumen dalam aksara Kawi (aksara Jawa Kuno) langsung di browser. Ketik huruf Latin dengan ejaan ilmiah atau ketikan mudah, aksaranya muncul otomatis lengkap dengan pasangan dan layar. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">',
    '<meta name="description" content="Buat dokumen dalam aksara Gayo (Rasi Gayo) langsung di browser. Ketik huruf Latin, aksaranya muncul otomatis lengkap dengan sembilan huruf vokal dan huruf sengau ng dan ny. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">')
rep('content="#ece4dc" media="(prefers-color-scheme: light)"', 'content="#ecebe3" media="(prefers-color-scheme: light)"')
rep('content="#1b1513" media="(prefers-color-scheme: dark)"', 'content="#13100e" media="(prefers-color-scheme: dark)"')
rep('<link rel="preload" href="../fonts/NotoSansKawi-VF.woff2" as="font" type="font/woff2" crossorigin>',
    '<link rel="preload" href="../fonts/LutTawar-Regular.woff2" as="font" type="font/woff2" crossorigin>')
rep("@font-face{font-family:'Aksara Kawi';src:url('../fonts/NotoSansKawi-VF.woff2') format('woff2');font-weight:100 900;font-display:swap;unicode-range:U+20,U+A0,U+200B-200D,U+25CC,U+11F00-11F5F}",
    "@font-face{font-family:'Aksara Gayo';src:url('../fonts/LutTawar-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;size-adjust:145%;unicode-range:U+E140-E15F}")
# Palet merah kerawang dari halaman alih aksara Gayo
for a, b in [('--hero:light-dark(#ece4dc,#1b1513);--g1:light-dark(#cfa48a,#7d5444);', '--hero:light-dark(#ecebe3,#13100e);--g1:light-dark(#9fb79a,#34503a);'),
             ('--aksen:light-dark(#a24e2a,#eaa27c);--aksen-ink:light-dark(#ffffff,#1d110c);', '--aksen:light-dark(#a8381c,#f2a080);--aksen-ink:light-dark(#ffffff,#1d0b06);'),
             ('--bg:light-dark(#f8f3ef,#15100e);--card:light-dark(#fffcf9,#1e1714);--ink:light-dark(#33231b,#f1e6df);', '--bg:light-dark(#f7f6f2,#0f0c0b);--card:light-dark(#ffffff,#1a1513);--ink:light-dark(#1f1a17,#f0e9e4);'),
             ('--soft:light-dark(#7a6458,#bba297);--line:light-dark(#ead9cf,#3b2c25);--hover:light-dark(#f5e9e1,#2b201b);', '--soft:light-dark(#655d57,#b3a8a0);--line:light-dark(#e6e1da,#332a26);--hover:light-dark(#f3eee8,#231c19);'),
             ('--aks:light-dark(#33231b,#f6ece6);', '--aks:light-dark(#1f1a17,#f5eee9);'),
             ('.hasil{overflow:auto;background:light-dark(#ebe3dc,#0d0907);', '.hasil{overflow:auto;background:light-dark(#ebe7e1,#090706);')]:
    rep(a, b)
s = s.replace('#2a1d16', '#1f1a17').replace('#c98a66', '#d07a5e').replace('#d9bba8', '#e3c2b5').replace('#f6ede6', '#f3eee8').replace('#55443a', '#5a4a40')
# Glif Lut Tawar pendek: baris kertas bisa lebih rapat daripada Kawi
for a, b in [('.kertas p.aks-teks{font-size:var(--ukuran);line-height:2.25;', '.kertas p.aks-teks{font-size:var(--ukuran);line-height:2;'),
             ('.kertas .aks-daftar{font-size:var(--ukuran);line-height:2.25;', '.kertas .aks-daftar{font-size:var(--ukuran);line-height:2;')]:
    rep(a, b)

# ---------- Bilah dan alat tulis ----------
rep('<span class="aks" aria-hidden="true">𑼒</span><h1>Dokumen aksara Kawi</h1>', '<span class="aks" aria-hidden="true">\uE156</span><h1>Dokumen aksara Gayo</h1>')
rep('title="Tulisan baku seperti di prasasti: kata disambung tanpa spasi"', 'title="Kata disambung tanpa spasi"')
rep('<div class="seg seg-mati" role="group" aria-label="Spasi antarkata">', '<div class="seg seg-mati" role="group" aria-label="Spasi antarkata" style="display:none">')
potong('      <div class="papan" id="papan"', '      <p class="catat">',
       '      <div class="papan" id="papan" role="group" aria-label="Sisipkan tanda"><button type="button" data-h="^" title="Pemisah, misalnya n^g untuk n dan g" aria-label="Sisipkan pemisah">^</button>'
       + ''.join(f'<button type="button" data-h="{v}" title="Sisipkan {v}" aria-label="Sisipkan {v}">{v}</button>' for v in 'èéêö')
       + '</div>\n')
potong('      <p class="catat">', '</p>',
       '      <p class="catat"><b>è</b>, <b>é</b>, dan <b>e</b> berbeda hurufnya; <b>ng</b> dan <b>ny</b> punya huruf sendiri, ketik <b>n^g</b> untuk n dan g terpisah. Pilih kata lalu klik <b>B</b>, <i>I</i>, atau 🔗.')
rep('.papan button:hover{border-color:var(--aksen)}', '.papan button:hover{border-color:var(--aksen)}\n.papan button.tanda{font:500 13px var(--sans);padding:0 10px}')
rep('placeholder="Misalnya: Prasasti Canggal"', 'placeholder="Misalnya: Kopi Gayo"')

# ---------- Bantuan ----------
potong('    <h3>Menulis</h3>', '    <h3>Tebal, miring, ukuran, dan tautan</h3>', '''    <h3>Menulis</h3>
    <p>Ketik dalam huruf Latin di kolom <b>Tulis</b>. Hasilnya langsung tampil dalam Rasi Gayo di kertas. Klik bagian mana pun di kertas untuk menyuntingnya.</p>
    <ul>
      <li>Rasi Gayo adalah alfabet: satu huruf Latin menjadi satu huruf Gayo, dan vokal ditulis sesudah konsonan: <i>Takengon</i> → <span class="aks" data-aks="Takengon"></span>.</li>
      <li><b>è</b> (e terbuka), <b>é</b> (e taling), dan <b>e</b> (pepet) berbeda hurufnya: <span class="aks" data-aks="è é e"></span>. Pakai tombol di atas kolom tulis untuk è, é, ê, dan ö.</li>
      <li><b>ng</b> dan <b>ny</b> punya huruf sendiri: <i>nyanyi</i> → <span class="aks" data-aks="nyanyi"></span>. Huruf f, v, q, x, z ditulis ph, p, k, ks, j. Angka dan tanda baca tetap.</li>
    </ul>
''')
potong('    <h3>Menempel ke Word atau aplikasi lain</h3>', '  </div>\n</dialog>', '''    <h3>Menempel ke Word atau aplikasi lain</h3>
    <p><b>Dokumen → Salin teks aksara</b> menyalin teksnya dengan kode Area Penggunaan Pribadi, karena Rasi Gayo belum ada di Unicode. Di Word, pasang font <a href="../fonts/LutTawar-Regular.ttf" download>Lut Tawar</a> agar tampil sebagai Rasi Gayo; dengan font lain, teksnya tampil sebagai kotak. Untuk dikirim ke orang lain, PDF lebih aman.</p>
''')
rep('Nomornya otomatis ditulis dengan angka Kawi, misalnya <span class="aks" data-aks="1"></span>, <span class="aks" data-aks="2"></span>.',
    'Nomornya ditulis dengan angka biasa, misalnya 1, 2.')

# ---------- Skrip ----------
rep("  const { alihAksara, latinRapi } = window.AksaraKawi;", "  const { alihAksara, latinRapi } = window.AksaraGayo;")
rep("""  // tanpa memisahkan pasangan (sesudah penyambung U+11F42) atau layar (U+11F02) dari konsonannya
  const putus = t => t.replace(/(?<=[^\\s\\u{11F42}\\u{11F02}\\p{Nd}])(?=[\\p{Lo}\\p{Nd}])/gu, '\\u200B');""",
    """  // di antara huruf Gayo (Area Penggunaan Pribadi)
  const putus = t => t.replace(/(?<=[^\\s])(?=\\p{Co})/gu, '\\u200B');""")
rep("  const SETELAN = { spasi: false, ukuran: 18, rata: 'kiri', latin: false };", "  const SETELAN = { spasi: true, ukuran: 18, rata: 'kiri', latin: false };")
rep("  const aks = t => { const h = alihAksara(t, { pasangan: true, spasi: !!dok.setelan.spasi }); return garis(dok.setelan.spasi ? h : putus(h)); };",
    "  const aks = t => { const h = alihAksara(t, { spasi: !!dok.setelan.spasi }); return garis(dok.setelan.spasi ? h : putus(h)); };")
rep("""      { id: idBaru(), jenis: 'judul', teks: 'Swasti śrī' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Bhinnêka tunggal ika tan hana dharma mangrwa.' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ini contoh dokumen dalam aksara Kawi. Tulis dengan huruf Latin, aksaranya langsung muncul. Angka juga otomatis, misalnya tahun 1948 Śaka.' },""",
    """      { id: idBaru(), jenis: 'judul', teks: 'Peri sara patah' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Cerak sara kelimah. Rasa mujadi basa.' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ini contoh dokumen dalam aksara Gayo. Tulis dengan huruf Latin, aksaranya langsung muncul huruf demi huruf.' },""")
rep("pesan('Teks aksara disalin. Di Word, pakai font Noto Sans Kawi agar tampil benar.');", "pesan('Teks aksara disalin. Di Word, pakai font Lut Tawar agar tampil sebagai Rasi Gayo.');")
rep("const A = window.AksaraKawi;", "const A = window.AksaraGayo;")
rep("el.textContent = A.alihAksara(el.dataset.aks, { pasangan: true, spasi: false }); el.lang = 'kaw-Kawi';",
    "el.textContent = A.alihAksara(el.dataset.aks); el.lang = 'gay';")

rep("    const A = x => alihAksara(x, { pasangan: true, spasi: !!dok.setelan.spasi });", "    const A = x => alihAksara(x, { spasi: !!dok.setelan.spasi });")

# ---------- Penggantian umum ----------
s = s.replace("'Aksara Kawi','Noto Sans Kawi'", "'Aksara Gayo'")
s = s.replace(' (aksara Jawa Kuno)', '')
s = s.replace('beraksara Kawi', 'beraksara Gayo').replace('angka Kawi', 'angka biasa')
s = s.replace('Alih aksara Kawi', 'Alih aksara Gayo').replace('aksara Kawi', 'aksara Gayo').replace('Aksara Kawi', 'Aksara Gayo')
s = s.replace('/kawi/', '/gayo/').replace('aksara-kawi', 'aksara-gayo').replace('dokumen-kawi', 'dokumen-gayo')
s = s.replace('kaw-Kawi', 'gay').replace('kaw-Latn', 'gay-Latn').replace('"inLanguage": ["id", "kaw"]', '"inLanguage": ["id", "gay"]')

sisa = re.findall(r'.{0,50}(?:Kawi|kawi|[\U00011F00-\U00011F5F]|prasasti|Śaka|ejaan ilmiah|pasangan).{0,30}', s)
assert not sisa, sisa
os.makedirs(os.path.dirname(TUJUAN), exist_ok=True)
open(TUJUAN, 'w', encoding='utf-8').write(s)
print('selesai', len(s))

# Fitur bersama (urungkan, pengaturan halaman, seret blok, cari, tanpa internet): berkas yang sama dengan Dokumen Kawi
import shutil
for nama in ('fitur.js', 'sw.js'):
    shutil.copy(os.path.join(os.path.dirname(SUMBER), nama), os.path.join(os.path.dirname(TUJUAN), nama))
import versi
versi.pasang()
