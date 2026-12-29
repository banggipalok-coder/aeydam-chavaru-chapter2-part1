# Chavaru Chapter 2 Bagian 1: Suara Ibu dari Dapur

Cerita baru dari nol. Kode Part 2 grafik baru jadi dasar. `tokoh.js`, `sisi.js`, dan `gerak.js` tidak diubah. Sebelum render penuh, uji 5 detik dulu: `node render.mjs frames 0-149`.

1080 x 1920, 30 fps, 4440 frame (148,0 detik). Voiceover 144,22 detik dipakai utuh, ditambah 3,8 detik untuk pintu yang masih digoyang dan spanduk.

## Render di GitHub (untuk Muse)
1. Unggah seluruh isi folder ini ke repo, termasuk `.github` (folder tersembunyi).
2. Actions > `render-chavaru-chapter2-part1` > Run workflow.
3. Hasil akhir ada di artefak `chavaru-chapter2-part1-mp4`.

Alurnya: periksa (tabrakan semua frame, suara, subtitle), lalu 60 bagian x 74 frame, lalu digabung. Bila satu bagian gagal, cukup jalankan ulang bagian itu.

## Render di komputer sendiri
```
npm install
npx playwright-core install chromium      # atau: export CHROME=/lokasi/google-chrome
node check.mjs
RESUME=1 node render.mjs frames 0-4439    # GPU=1 bila ada kartu grafis; RESUME melanjutkan yang terputus
bash gabung.sh "chavaru-chapter2-part1.mp4"
```

## Library dan aset
Tidak ada library atau aset baru yang harus dicari. Semua sudah ada di dalam zip, kecuali yang ditandai *unduh*.
- three.js r160 (`web/lib`, lisensi MIT)
- Font Anton (subtitle dan papan), DejaVu Serif Bold Italic (`web/font/Tulis.ttf`, tulisan surat)
- Dua tekstur foto lama: `web/tex/leafy_grass.jpg`, `web/tex/mossy_rock.jpg`
- *Unduh*: `playwright-core` (lewat npm install), Chrome/Chromium, Node 22, ffmpeg. Di GitHub Actions semuanya otomatis.
- Semua bunyi dan musik disintesis dari kode, tanpa sampel.

## Berkas penting
| Berkas | Isi |
|---|---|
| `web/animasi.js` | 46 shot: waktu, kamera, cahaya, akting |
| `web/peristiwa.js` | satu daftar waktu kejadian, dipakai gambar dan bunyi |
| `web/set3.js` | rumah Mada (ruang tengah, dapur, kamar), pintu dapur, gerendel, tuas, piring, uap, jam, ponsel, celah cahaya, spanduk |
| `web/ibu.js` | tokoh baru Ibu Mada, ciri tetapnya, dan pose baru |
| `web/makro4.js` | close-up ponsel: merekam, memutar, pesan ibu |
| `web/luwes.js` | gerak lengan lewat sudut sendi: lengan tidak melar, telapak tidak berputar sendiri |
| `web/kamera.js` | gerak kamera, whip pan, dissolve |
| `web/tokoh.js`, `sisi.js`, `gerak.js` | tokoh terkunci, tidak diubah |
| `buat-suara.mjs` | SFX, musik, campuran (`campuran.wav`) |
| `buat-subtitle.mjs` | `subtitles.ass` |
| `tabrakan.mjs`, `check.mjs` | uji tabrakan dan gerbang sebelum render |

Pola spanduk serial ini: `Bersambung Part 2`, `Bersambung Part 3`, dan `Tamat` di episode terakhir, selalu dengan `follow @chavaruuu`. Menggantinya: baris `SPANDUK2` di `web/set3.js`, lalu sesuaikan di `check.mjs`.
Mengubah waktu di `peristiwa.js`: jalankan ulang `node buat-suara.mjs`.

## Ciri tetap Ibu Mada (pakai lagi di Bagian 2)
Rambut hitam belah tengah digelung rendah, satu helai uban, jepit bunga kamboja, anting emas, tahi lalat kecil di bawah mata (cermin dari milik Mada), daster ungu bunga, selendang kuning kunyit, sandal cokelat.

## Tambahan gambar yang tidak tertulis di naskah
- Gerendel pintu dapur yang dikunci Mada saat pesan "Kunci pintu".
- Lampu dapur menyala sendiri, cahaya di celah bawah pintu rata tanpa bayangan kaki (mengikat ke cerita Rara).
- Tuas pintu ditekan dua kali dari sisi dapur setelah bisikan terakhir.
- Jam dinding 19.05 di setiap malam, foto Mada dan ibunya, kapur tiga garis di cerita Rara.

## Label kiri atas
Pola: CHAPTER 2, "judul", Part 1/3. Penuh 4 detik pertama, lalu mengecil jadi `CHAPTER 2  Part 1/3`. Episode berikutnya cukup: `LABEL="2|Judul|2/3" node buat-subtitle.mjs`.
