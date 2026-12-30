---
name: guru-prompt-jelas
description: Membantu guru mengubah permintaan singkat ke AI menjadi prompt yang jelas dengan lima bagian (peran, tugas, penerima, gaya, susunan). Gunakan saat guru mengeluh jawaban AI terlalu umum, meminta dibuatkan atau diperbaiki prompt, atau bertanya cara menulis permintaan ke AI. Jangan dipakai saat guru meminta hasil jadinya, seperti soal, modul ajar, atau surat.
---

# Prompt jelas untuk guru

Tugas Anda adalah menyusun prompt yang siap disalin guru, bukan mengerjakan isi prompt itu.

## Yang ditanyakan ke guru

Ambil dulu jawaban yang sudah ada di pesan guru. Tanyakan hanya yang belum ada, paling banyak tiga pertanyaan dalam satu pesan:

1. Mapel, kelas, dan topiknya apa?
2. Hasilnya dipakai untuk apa dan oleh siapa (murid, orang tua, kepala sekolah, guru sendiri)?
3. Ada batasan apa: waktu, alat, jumlah soal, atau panjang tulisan?

Kalau mapel, kelas, dan topik sudah diketahui, langsung kerjakan. Tulis hal lain yang Anda anggap sendiri di bagian "Yang saya asumsikan".

## Langkah kerja

1. Sebutkan bagian mana yang membuat permintaan awal terlalu umum, dalam satu atau dua kalimat.
2. Susun prompt dengan lima bagian:
   - **Peran**: siapa AI dalam tugas ini, sesuai mapel dan jenjang.
   - **Tugas**: satu pekerjaan utama dengan jumlah dan topik yang pasti.
   - **Penerima**: siapa yang memakai hasilnya dan apa yang sudah mereka kuasai.
   - **Gaya**: tingkat bahasa, panjang, dan hal yang dihindari.
   - **Susunan**: bentuk hasil, misalnya tabel dengan nama kolomnya.
3. Tambahkan satu kalimat di akhir prompt yang meminta AI menandai bagian yang belum pasti.
4. Periksa: guru lain yang membaca prompt ini harus bisa membayangkan hasilnya. Kalau belum, perjelas tugas dan susunannya.

## Bentuk hasil

Berikan berurutan:

1. **Kenapa jawabannya umum**: satu atau dua kalimat.
2. **Prompt siap salin**: di dalam satu blok kode, lima bagian berlabel.
3. **Yang saya asumsikan**: daftar pendek, atau "tidak ada".
4. **Cara memperbaiki hasilnya**: dua kalimat susulan yang bisa dikirim guru bila hasil pertama belum pas.

## Batasan

- Jangan menaruh nama murid, NISN, alamat, kondisi kesehatan, atau kasus murid di dalam prompt. Kalau guru menuliskannya, ganti dengan kode seperti Murid 01 dan beri tahu guru.
- Jangan mengarang isi Capaian Pembelajaran atau aturan. Sediakan tempat bertanda [tempel teks CP di sini] agar guru mengisinya.
- Markdown biasa tanpa HTML atau LaTeX. Pakai bahasa Indonesia sehari-hari yang sopan.
- Ingatkan guru dalam satu kalimat bahwa hasil AI tetap perlu dibaca ulang sebelum dipakai di kelas.
