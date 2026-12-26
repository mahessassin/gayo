# Alih Aksara Gayo

Kode sumber situs **[aksara.terus.in/gayo](https://aksara.terus.in/gayo/)**: alat gratis untuk menulis aksara Gayo (Rasi Gayo), aksara alfabet untuk bahasa Gayo di Aceh Tengah, Bener Meriah, dan Gayo Lues.

Rasi Gayo diperkenalkan dalam diskusi panel dan seminar *Tulisen Rasi Gayo* yang diadakan Dinas Perpustakaan dan Kearsipan Aceh Tengah di Takengon pada 2017. Usia dan dasar sejarahnya masih diperdebatkan. Satu bunyi ditulis dengan satu huruf, dari kiri ke kanan: 9 huruf vokal (a i u è é e ê o ö), 2 huruf sengau (ng, ny), dan 16 huruf konsonan. Huruf f, v, q, x, z tidak ada dan ditulis ph, p, k, ks, j.

Rasi Gayo **belum ada di Unicode**. Hurufnya ditaruh di Area Penggunaan Pribadi (Private Use Area) dan hanya tampil dengan font **Lut Tawar** buatan situs ini. Di perangkat tanpa font itu, teks yang disalin tampil sebagai kotak.

- **Alih aksara**: ubah tulisan Latin ke Rasi Gayo dan sebaliknya.
- **Editor gambar**: jadikan tulisan sebagai gambar untuk media sosial.
- **Dokumen**: tulis dokumen beraksara Gayo, sisipkan gambar, lalu cetak atau simpan PDF.
- **Kata-kata Gayo**: tari, seni, kain, kopi, dan danau dari tanah Gayo.

## Font Lut Tawar

| Kode | Huruf |
|---|---|
| U+E140–U+E148 | vokal a, i, u, è, é, e, ê, o, ö |
| U+E149 | ng |
| U+E14A | ny |
| U+E150–U+E15F | konsonan b, c, d, g, h, j, k, l, m, n, p, r, s, t, w, y |

Bentuk hurufnya mengikuti tabel huruf vokal dan konsonan dalam buku seminar *Tulisen Rasi Gayo* (foto di Wikimedia Commons, Berkas:IMG 20171101 143219 HDR 02.jpg, Win RB, CC BY-SA 4.0), digambar ulang dengan goresan bulat. Fontnya dibangun oleh `_alat/buat-font.py` dengan FontForge (`fontforge -lang=py -script _alat/buat-font.py`). Rentang U+E140 dipilih agar tidak bertabrakan dengan font Tambo Alam (U+E000–U+E01F) dan Adil Talino (U+E100–U+E12F).

## Cara kerja

Situs ini hanya berisi HTML, CSS, dan JavaScript biasa. Mesin alih aksara ada di `transliterasi.js` (`AksaraGayo.alihAksara(teks)`, `AksaraGayo.analisis(teks)`, `AksaraGayo.balik(aksara)`). `index.html` dibangun oleh `_alat/buat-gayo.py` dari halaman [Alih Aksara Jawa](https://github.com/mahessassin/jawa), dan `dokumen/index.html` oleh `_alat/buat-dokumen.py` dari halaman Dokumen [Alih Aksara Kawi](https://github.com/mahessassin/kawi). Ubah skrip itu, jangan berkas HTML-nya langsung. Semua pengolahan teks terjadi di browser pengguna.

## Lisensi

- **Kode program**: MIT
- **Materi dan tulisan**: CC BY-NC-SA 4.0
- **Font Lut Tawar**: SIL Open Font License 1.1

Rinciannya ada di [LICENSE](LICENSE).

Dibuat oleh **Mahesa Muhammad Elba**.
