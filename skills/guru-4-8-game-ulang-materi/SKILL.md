---
name: guru-4-8-game-ulang-materi
description: 'Membantu guru membuat game edukasi sederhana berbentuk satu berkas HTML untuk mengulang materi, bisa dibuka di peramban tanpa internet. Gunakan saat guru berkata "anak-anak bosan mengulang materi", "buatkan game kuis", atau "bikin game untuk review pelajaran".'
---

# Game ulang materi dalam satu berkas

Gamenya kumpul bintang: jawaban benar menambah bintang, soal yang belum tepat kembali lagi sampai terjawab. Tanpa batas waktu dan tanpa peringkat.

## Yang ditanyakan ke guru

1. Mapel, kelas, dan topik.
2. Materi yang sudah diajarkan (tempel ringkasan atau butir), atau daftar soalnya.
3. Mau dimainkan sendiri, berkelompok, atau ditayangkan di depan kelas.

Kalau kelas dan topik sudah ada, langsung buat dan tandai bahwa soal disusun tanpa melihat materi guru. Kalau keduanya belum ada, tanyakan dulu.

## Langkah kerja

1. Susun 8 sampai 10 soal (atau sebanyak yang diminta) hanya dari materi yang diajarkan. Tiap soal punya satu jawaban benar, tiga pilihan salah yang masuk akal (dua untuk kelas 1 sampai 3), dan alasan satu kalimat. Pilihan salah harus sejenis dengan jawaban benar dan diambil dari kekeliruan yang mungkin dilakukan murid; jangan pakai pilihan yang jelas tidak nyambung.
2. Kerjakan sendiri tiap soal. Pastikan hanya satu pilihan yang benar, tidak ada pilihan kembar atau senilai (misalnya 1/2 dan 2/4), dan alasan cocok dengan jawaban. Kalau guru memberi kunci yang keliru, sampaikan paling atas dan pakai yang benar.
3. Salin templat di bawah seutuhnya. Yang diubah hanya isi JUDUL dan SOAL. `t` pertanyaan, `b` jawaban benar, `s` pilihan salah, `a` alasan. Pilihan diacak otomatis. Di dalam teks pakai tanda kutip tunggal bila perlu mengutip. Pecahan ditulis 3/4, pangkat ditulis dengan ² atau kata.
4. Jangan menyingkat kode dengan komentar "bagian lain sama".

## Templat

```html
<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Game Ulang Materi</title>
<style>
body{font-family:sans-serif;margin:0;padding:16px;background:#f3f6fb;color:#172033}
main{max-width:560px;margin:auto}
button{display:block;width:100%;margin:8px 0;padding:14px;font-size:1.05rem;border:2px solid #31538f;border-radius:10px;background:#fff;color:#172033;text-align:left}
button:disabled:not(.benar):not(.salah){opacity:.45}
button.benar{background:#c9efd1;border-color:#1b7a35}
button.salah{background:#ffd9d6;border-color:#b3261e}
h1{font-size:1.4rem}
#skor{font-weight:bold;color:#31538f}
#info{font-size:1.2rem}
#aksi button{background:#31538f;color:#fff;text-align:center}
</style>
</head>
<body>
<main>
<h1 id="judul"></h1>
<p id="skor"></p>
<p id="info"></p>
<div id="pilihan"></div>
<p id="penjelasan" aria-live="polite"></p>
<div id="aksi"></div>
</main>
<script>
const JUDUL = "GANTI JUDUL";
const SOAL = [
  {t: "Pertanyaan?", b: "jawaban benar", s: ["salah 1", "salah 2", "salah 3"], a: "Alasan singkat."}
];
const el = id => document.getElementById(id);
const acak = x => { const y = [...x]; for (let i = y.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [y[i], y[j]] = [y[j], y[i]]; } return y; };
let antre, bintang, ulang;
function tombol(induk, teks, aksi) {
  const b = document.createElement("button");
  b.textContent = teks; b.onclick = aksi; el(induk).appendChild(b); return b;
}
function bersih() { for (const i of ["pilihan", "penjelasan", "aksi"]) el(i).textContent = ""; }
function mulai() { antre = acak(SOAL); bintang = 0; ulang = 0; tampil(); }
function tampil() {
  bersih();
  if (!antre.length) {
    el("skor").textContent = "";
    el("info").textContent = "Selesai! " + bintang + " bintang terkumpul. Soal yang diulang: " + ulang + " kali.";
    tombol("aksi", "Main lagi", mulai); return;
  }
  const q = antre[0];
  el("skor").textContent = "⭐ " + bintang + " dari " + SOAL.length;
  el("info").textContent = q.t;
  for (const p of acak([q.b, ...q.s])) tombol("pilihan", p, e => jawab(e.currentTarget, p === q.b));
}
function jawab(dipilih, betul) {
  const q = antre.shift();
  for (const b of el("pilihan").children) { b.disabled = true; if (b.textContent === q.b) { b.className = "benar"; b.textContent = "✔ " + b.textContent; } }
  if (betul) bintang++;
  else { dipilih.className = "salah"; dipilih.textContent = "✘ " + dipilih.textContent; antre.push(q); ulang++; }
  el("penjelasan").textContent = (betul ? "Benar! " : "Belum tepat, soal ini akan muncul lagi. ") + q.a;
  tombol("aksi", "Lanjut", tampil);
}
el("judul").textContent = JUDUL;
el("info").textContent = "Kumpulkan semua bintang. Soal yang belum tepat akan datang lagi.";
tombol("aksi", "Mulai", () => mulai());
</script>
</body>
</html>
```

## Bentuk hasil

1. **Periksa soalnya**: tabel nomor, pertanyaan, jawaban benar, supaya guru bisa mengecek tanpa membaca kode.
2. **Berkas game**: satu blok kode HTML lengkap.
3. **Cara membuka**: salin seluruh kode ke Notepad atau aplikasi teks polos, simpan sebagai `game.html` (jenis All files, encoding UTF-8), lalu klik dua kali. Coba mainkan sendiri sekali sebelum dibagikan.
4. **Cara main di kelas**: paling banyak tiga butir sesuai pilihan guru, termasuk cara tanpa perangkat murid (tayangkan, kelompok bergiliran menjawab).

## Batasan

- Jawaban hanya berisi bagian di Bentuk hasil (dan catatan perbaikan bila ada). Jangan membahas gaya desain, standar tampilan, atau pengaturan teknis yang tidak ditanyakan guru.
- Berkas tidak boleh memuat pustaka, gambar, huruf, atau tautan dari internet, dan tidak boleh mengumpulkan atau mengirim data.
- Jangan menambah isian nama murid, papan peringkat, atau hukuman. Bila diminta, jelaskan alasannya dalam satu kalimat dan beri skor kelompok di papan tulis sebagai ganti.
- Jangan memasukkan nama murid sungguhan ke soal. Bila disebut, ganti dengan tokoh rekaan tanpa mengulang namanya.
- Bintang di game bukan nilai rapor, karena soal diulang sampai benar dan kuncinya bisa dibaca di berkas.
