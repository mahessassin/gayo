/*!
 * Alih aksara Gayo: mesin alih aksara Latin ⇄ aksara Gayo (Rasi Gayo)
 * © 2026 Mahesa Muhammad Elba
 * https://aksara.terus.in/gayo
 */
// Rasi Gayo adalah aksara alfabet untuk bahasa Gayo (Aceh Tengah, Bener Meriah, Gayo Lues) yang diperkenalkan dalam
// seminar "Tulisen Rasi Gayo" di Takengon tahun 2017. Satu bunyi = satu huruf, ditulis dari kiri ke kanan; huruf vokal
// ditulis sesudah konsonan seperti huruf Latin. Ada 9 huruf vokal (a i u è é e ê o ö), 2 huruf sengau (ng, ny) dan
// 16 huruf konsonan. Huruf f, v, q, x, z tidak ada: ditulis ph, p, k, ks, j seperti saran tabel aslinya.
// Aksara ini BELUM ada di Unicode: hurufnya ditaruh di Area Penggunaan Pribadi U+E140–U+E15F dan hanya tampil
// dengan font Lut Tawar. Angka dan tanda baca tetap Latin. Ketik ^ (atau ') untuk memisahkan, misalnya n^g = n + g.
(function (root) {
  const VOKAL = ['a', 'i', 'u', 'è', 'é', 'e', 'ê', 'o', 'ö'];
  const KONSONAN = ['b', 'c', 'd', 'g', 'h', 'j', 'k', 'l', 'm', 'n', 'p', 'r', 's', 't', 'w', 'y'];
  const HURUF = {};
  VOKAL.forEach((l, i) => { HURUF[l] = String.fromCharCode(0xE140 + i); });
  HURUF.ng = '\uE149'; HURUF.ny = '\uE14A';
  KONSONAN.forEach((l, i) => { HURUF[l] = String.fromCharCode(0xE150 + i); });
  const SERAPAN = { f: 'ph', v: 'p', q: 'k', x: 'ks', z: 'j' };
  const NAMA_VOKAL = { a: 'a', i: 'i', u: 'u', 'è': 'è (e terbuka)', 'é': 'é (e taling)', e: 'e (pepet)', 'ê': 'ê', o: 'o', 'ö': 'ö' };

  const TOKEN = /\^|ng|ny|[a-zèéêö]|[\s\S]/gi;

  function siapkan(teks) {
    return String(teks).normalize('NFC')
      .replace(/[ŋŊ]/g, m => m === 'Ŋ' ? 'Ng' : 'ng').replace(/[ɲƝñÑ]/g, m => /[ƝÑ]/.test(m) ? 'Ny' : 'ny')
      .replace(/[əĕë]/g, 'e').replace(/[ƏĔË]/g, 'E').replace(/ē/g, 'é').replace(/Ē/g, 'É')
      .replace(/[ôōòó]/g, 'o').replace(/[ÔŌÒÓ]/g, 'O').replace(/[āàâá]/g, 'a').replace(/[ĀÀÂÁ]/g, 'A')
      .replace(/[īìîí]/g, 'i').replace(/[ĪÌÎÍ]/g, 'I').replace(/[ūùûúü]/g, 'u').replace(/[ŪÙÛÚÜ]/g, 'U')
      .replace(/[’‘`]/g, "'");
  }
  const latinRapi = t => t.replace(/\^/g, '');

  // Memecah teks menjadi huruf: [{a: aksara, l: bacaan Latin, k: keterangan}]
  function analisis(teks, { spasi = true } = {}) {
    let t = siapkan(teks).match(TOKEN) || [];
    if (!spasi) t = t.filter(x => !(x === ' ' || x === '\t' || x === '\u00a0'));
    const seg = [];
    for (let i = 0; i < t.length; i++) {
      const x = t[i], kecil = x.toLowerCase();
      if (x === '^') continue;
      // n'g dan n'y: tanda petik hanya pemisah, bukan tanda baca
      if (x === "'" && /^n$/i.test(t[i - 1] || '') && /^[gy]/i.test(t[i + 1] || '')) continue;
      if (kecil === 'ng') seg.push({ a: HURUF.ng, l: x, k: 'huruf sengau ng' });
      else if (kecil === 'ny') seg.push({ a: HURUF.ny, l: x, k: 'huruf sengau ny' });
      else if (VOKAL.includes(kecil)) seg.push({ a: HURUF[kecil], l: x, k: `huruf vokal ${NAMA_VOKAL[kecil]}` });
      else if (kecil in HURUF) seg.push({ a: HURUF[kecil], l: x, k: `huruf ${kecil}` });
      else if (kecil in SERAPAN) {
        const ganti = SERAPAN[kecil];
        seg.push({ a: [...ganti].map(h => HURUF[h]).join(''), l: x, k: `huruf ${kecil} tidak ada, ditulis ${ganti}` });
      }
      else seg.push({ a: x, l: x, k: '' });
    }
    return seg;
  }

  function alihAksara(teks, opsi) {
    return analisis(teks, opsi).map(s => s.a).join('');
  }

  // Aksara → Latin. Huruf n yang diikuti g atau y diberi tanda petik (n'g) agar tidak terbaca ng/ny.
  // Awal kalimat diberi huruf kapital.
  const BALIK = {};
  for (const [l, a] of Object.entries(HURUF)) BALIK[a] = l;
  function balik(teks) {
    const c = [...String(teks).normalize('NFC')];
    let out = '';
    for (let i = 0; i < c.length; i++) {
      const l = BALIK[c[i]] ?? c[i];
      out += l;
      if (c[i] === HURUF.n && (c[i + 1] === HURUF.g || c[i + 1] === HURUF.y)) out += "'";
    }
    return out.replace(/(^|[.!?]\s*|\n\s*)(\p{Ll})/gu, (m, a, b) => a + b.toUpperCase());
  }

  const TENTANG = Object.freeze({
    nama: 'Alih aksara Gayo',
    pembuat: 'Mahesa Muhammad Elba',
    situs: 'https://aksara.terus.in/gayo',
    hakCipta: '© 2026 Mahesa Muhammad Elba'
  });

  root.AksaraGayo = { alihAksara, analisis, balik, siapkan, latinRapi, HURUF, VOKAL, KONSONAN, SERAPAN, TENTANG };
  if (typeof module !== 'undefined') module.exports = root.AksaraGayo;
})(typeof window !== 'undefined' ? window : globalThis);
