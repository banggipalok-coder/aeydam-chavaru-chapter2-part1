// peristiwa.js — SATU daftar kejadian Chapter 2 Bagian 1 (detik voiceover). Gambar (animasi.js), bunyi (buat-suara.mjs), dan pemeriksa memakai angka yang sama, jadi bunyi jatuh tepat di frame sentuhan.
// jenis: kontak = dua benda bersentuhan di layar | gerak = benda bergerak | suasana = ruang. sebab = apa yang terlihat di gambar pada frame itu.
export const AKHIR = 148.0;
export const P = {
  derit: .06, deritH: 1.70, bisik: [8.19, 59.48, 98.76, 141.81], dekat: [0, .34, .67, 1], tirai: 23.9, dengus: 28.9, bulu: 30.43, subuh: 31.95, keranjang: 35.36, uap: 46.2, detik: 54.50, pintuG: 57.62, detak: [68.66, 69.10, 69.54, 69.98],
  geser: [[73.62, 74.06], [74.42, 74.94]], geserH: 75.02, rekam: 94.92, putar: 101.95, layar: 122.96, getar: [[122.96, 123.36], [123.52, 123.94]], pesan: [125.70, 128.98, 130.18], slot: [129.06, 129.36], lampuD: 134.32, bulu2: 138.70, musikMati: 140.95, tuas: [[143.98, 144.30], [144.52, 144.86]], spanduk: 145.60,
};
export const SIKLUS = 26 / 30;
export const JALAN = [[57.10, 59.02, 'papan', .1]];          // [mulai, selesai, permukaan, fase]: Mada melangkah ke pintu dapur di malam kedua
export const tapakan = ([a, b, w, f]) => { const o = []; for (let n = Math.ceil((f + .02) * 2); ; n++) { const t = a + (n / 2 - f) * SIKLUS; if (t > b - .05) break; if (t > a + .05) o.push([t, w]); } return o; };
const E = (t, bunyi, jenis, sebab, o = {}) => ({ t, bunyi, jenis, sebab, ...o });
export const PERISTIWA = [
  E(P.derit, 'deritPintu', 'gerak', 'daun pintu dapur berayun terbuka sendiri', { lama: P.deritH - P.derit }), E(P.deritH, 'pintuT', 'kontak', 'daun pintu berhenti', { k: .5 }),
  ...P.bisik.map((t, i) => E(t - .30, 'bisikN', 'gerak', i === 3 ? 'pintu dapur tertutup, napas tepat di baliknya' : 'kamera dari arah suara, makin dekat ke Mada', { k: .45 + .55 * P.dekat[i], lama: i === 3 ? 2.6 : 2.3, dekat: P.dekat[i] })),
  E(P.bulu, 'buluB', 'gerak', 'bulu punggung Oyen naik'), E(P.dengus, 'lonK', 'gerak', 'kepala Oyen menegak, loncengnya bergerak', { k: .5 }), E(P.subuh, 'ayam', 'suasana', 'jendela berubah dari biru malam ke jingga subuh'),
  E(P.keranjang, 'anyam', 'kontak', 'keranjang pasar berayun di tangan ibu'), E(P.uap, 'uapP', 'gerak', 'uap naik dari nasi'), ...[0, 1, 2, 3].map(i => E(P.detik + i * .5, 'detikJ', 'kontak', 'jarum detik jam melompat', { k: i % 2 ? .8 : 1 })), E(P.pintuG, 'deritPintu', 'gerak', 'daun pintu dapur bergerak sejengkal', { k: .55, lama: 1.1 }),
  ...P.detak.map(t => E(t, 'jantung', 'gerak', 'kamera berdenyut bersama dada Mada')),
  ...P.geser.map(([a, b], i) => E(a, 'piringG', 'gerak', 'piring bergeser sendiri di meja', { lama: b - a, k: 1 - .15 * i })), E(P.geserH, 'piringT', 'kontak', 'bibir piring turun menyentuh meja'),
  E(P.rekam, 'ketukL', 'kontak', 'jempol Mada menekan tombol rekam'), E(P.putar, 'ketukL', 'kontak', 'jempol Mada menekan tombol putar', { k: .9 }),
  ...P.getar.map(([a, b]) => E(a, 'getarP', 'kontak', 'ponsel bergetar di atas kayu lemari', { lama: b - a })), ...P.pesan.map((t, i) => E(t, 'gelembung', 'gerak', ['pesan pertama ibu muncul', 'pesan kunci pintu muncul', 'pesan jangan lupa makan muncul'][i], { k: .9 })).filter((_, i) => i !== 1), E(P.slot[1], 'gerendelP', 'kontak', 'batang gerendel masuk ke lubangnya'),
  E(P.lampuD, 'saklar', 'kontak', 'lampu dapur menyala sendiri di balik pintu'), E(P.bulu2, 'buluB', 'gerak', 'bulu Oyen naik lagi', { k: .8 }), ...P.tuas.map(([a], i) => E(a, 'tuasP', 'gerak', 'tuas pintu ditekan dari sisi dapur, gerendel menahan', { k: 1 - .1 * i })), E(P.spanduk, 'kainS', 'gerak', 'spanduk tertiup angin'),
].sort((a, b) => a.t - b.t);
