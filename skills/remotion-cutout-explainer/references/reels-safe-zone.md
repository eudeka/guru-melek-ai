# Panduan Safe Zone Vertikal (9:16) untuk Instagram Reels, TikTok, & YouTube Shorts

Saat membuat video animasi 9:16 (`1080x1920`), antarmuka (UI overlay) platform media sosial sering menutupi bagian atas, samping kanan, dan bawah video.

---

## 📐 Peta Dimensi UI Overlay (Kanvas 1080 × 1920 px)

```text
+------------------------------------------+  0 px (Puncak Layar)
|          Top Danger Zone (160 px)        |  <- Ikon kamera, navigasi, search
+------------------------------------------+  160 px
|                                          |
|                                          |
|                                          |
|                SAFE ZONE                 |
|            Area Visual Utama             |
|                                          |
|                                    +-----+
|                                    | IKON|  <- Like, Comment, Share,
|                                    | KANAN|    Remix (lebar ~160 px)
|                                    +-----+
|                                          |
|     +------------------------------+     |  1560 px
|     |  KOTAK SUBTITLE / NARASI     |     |  <- Rekomendasi bottom: 340px - 360px
|     +------------------------------+     |
+------------------------------------------+  1620 px
|                                          |
|        Bottom Danger Zone (300 px)       |  <- Username (@akun), caption text,
|                                          |     audio track, progress bar
+------------------------------------------+  1920 px (Dasar Layar)
```

---

## 🛑 Zona Bahaya (Danger Zones)

### 1. Zona Bawah (`bottom: 0px` s/d `300px`)
- **Elemen Penutup**: Nama akun (`@username`), tombol *Follow*, 2–3 baris caption teks, nama lagu/audio original, serta bilah geser progress video.
- **Aturan Penempatan Subtitle**: Kotak subtitle (`NarrationStickerBox`) wajib diletakkan dengan jarak **`bottom: 340px` s/d `360px`**.

### 2. Zona Kanan (`right: 0px` s/d `150px`, pada tinggi `y: 900px` s/d `1650px`)
- **Elemen Penutup**: Deretan ikon aksi vertikal (Profile avatar, Heart/Like, Comment balloon, Share/Send, dan Audio disc).
- **Aturan Penempatan**: Batasi lebar elemen teks/kotak stiker maksimal **`84%`** kanvas (`width: 84%`, `left: 6%` atau `left: 8%`) agar sisi kanan memiliki ruang kosong minimal 140px.

### 3. Zona Atas (`top: 0px` s/d `160px`)
- **Elemen Penutup**: Notch / Dynamic Island ponsel, status bar baterai/jam, tombol Back, dan kolom Search platform.
- **Aturan Penempatan**: Teks judul (`ComicText`) diletakkan pada `y = -790px` (atau `top: 170px` dari atas) agar aman dan terlihat jelas.

---

## 💡 Contoh Rumus CSS Safe Zone di Komponen Remotion

```tsx
// Subtitle Box Aman:
<div
  style={{
    position: 'absolute',
    bottom: '340px',   // Bebas dari caption & audio track
    left: '6%',
    width: '84%',      // Bebas dari ikon Like & Share di kanan
    zIndex: 50,
  }}
>
  ...
</div>
```
