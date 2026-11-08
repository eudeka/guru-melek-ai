---
name: remotion-cutout-explainer
description: Membuat video explainer bergaya kolase/kliping kertas (paper cutout animation) yang lucu dan interaktif menggunakan Remotion.dev (React), lengkap dengan pemrosesan aset gambar (flood-fill + border stiker putih), animasi bouncy/stop-motion, tipografi Comic Sans, generasi audio Voice Over dengan model gemini-3.8-flash-tts, SFX komik sintetis, serta safe zone layout untuk Instagram Reels/TikTok/Shorts. Gunakan skill ini saat pengguna ingin membuat video animasi explainer dari foto/aset dengan gaya kliping lucu.
---

# Remotion Cutout Explainer Skill

Skill ini membantu merancang, memotong aset gambar, menghasilkan audio Voice Over (Gemini TTS) & SFX komik, serta membuat video animasi explainer bergaya kliping kertas (*paper cutout*) yang jenaka dan interaktif menggunakan **Remotion.dev** (React).

---

## 🎨 1. Karakteristik Visual & Gaya Utama

1. **Kanvas / Background**:
   - Selalu berlatar belakang terang (`#FFFFFF` atau `#FAFAFA`).
   - Gunakan tekstur kertas bertitik halus (*dot grid*) dan bingkai garis putus-putus (*dashed line*) khas kertas guntingan pola prakarya.
2. **Tipografi Komik**:
   - Font: `'Comic Sans MS', 'Chalkboard SE', 'Comic Neue', cursive, sans-serif`.
   - Huruf tebal (*bold/black*), warna kontras tinggi, dengan *text-shadow* / *outline* tebal ganda (misal: kuning `#FFE600` + putih `#FFFFFF` + bayangan hitam `#111111`).
3. **Gaya Aset (Kliping Stiker Fisik)**:
   - Setiap aset diberi tepian putih tebal (*white paper cutout border* 14–18px) dan *drop-shadow* tegas agar terlihat seperti guntingan kertas nyata yang bertumpuk.
   - Gunakan skrip `scripts/prepare_assets.py` untuk otomatis menghapus background dan mencetak pinggiran kertas putih.
4. **Gaya Animasi (Lucu, Membal, & Stop-Motion)**:
   - **Bouncy Pop-in**: Menggunakan `spring()` dari Remotion (`damping: 9–11`, `stiffness: 150–180`, `mass: 0.8`).
   - **Stop-Motion Quantization**: Kuantisasi frame (`Math.floor(frame / 4) * 4`) untuk gerakan patah-patah khas animasi stop-motion fisik.
   - **Wiggle / Tilt**: Efek goyang sudut acak kiri-kanan (`Math.sin(steppedFrame * 0.35) * amp`) saat elemen muncul atau berbicara.
5. **Safe Zone Vertikal (Instagram Reels / Shorts / TikTok)**:
   - Pada rasio `9:16` (`1080x1920`), kotak subtitle dan elemen penting **wajib diberi margin bawah minimal `bottom: 340px` (sampai `360px`)**.
   - Lebar kotak narasi maksimal `84%` (`left: 6%` atau `left: 8%`) agar tidak terpotong oleh ikon Like, Comment, dan Share di sisi kanan.
   - Rincian panduan safe zone dapat dibaca di [references/reels-safe-zone.md](references/reels-safe-zone.md).
6. **Voice Over & SFX Terintegrasi**:
   - Gunakan model **`gemini-3.8-flash-tts`** melalui script `scripts/generate_vo.py` untuk narasi natural, ceria, dan ekspresif.
   - Gunakan generator suara gelombang sintetis `scripts/generate_sfx.py` untuk menghasilkan SFX kartun (pop, zing, wrong buzzer, whoosh, cool, scan, shake, ding).

---

## 🛠️ 2. Alur Kerja (Workflow Standard)

### Langkah 1: Konfirmasi Parameter Awal
Pastikan parameter berikut jelas sebelum menulis kode:
1. **Rasio**: `9:16` (`1080x1920`, *default* Shorts/Reels) atau `16:9` (`1920x1080`, YouTube).
2. **Topik & Naskah Narasi**: Cerita/penjelasan yang dibagi ke beberapa adegan (Scene Hook, Twist, Poin Penjelasan, Penutup/CTA).
3. **Aset Visual**: Folder gambar mentah (JPEG/PNG).

### Langkah 2: Penyusunan Storyboard & Alokasi Frame (30 FPS)
Susun tabel scene-by-scene:
- Frame mulai & durasi.
- Teks layar (`ComicText`) & naskah suara (`Audio`).
- Aset kliping & aksi animasi (`PaperCutout`, `StickerBadge`, efek komik).

### Langkah 3: Pemotongan Aset Otomatis
Jalankan skrip pemotong aset kliping:
```bash
python3 scripts/prepare_assets.py
```
Aset transparan dengan border stiker putih akan tersimpan di `public/assets/`.

### Langkah 4: Generasi Audio (VO & SFX)
1. Buat efek suara kartun:
   ```bash
   python3 scripts/generate_sfx.py
   ```
2. Buat Voice Over Bahasa Indonesia dengan Gemini TTS:
   ```bash
   GEMINI_API_KEY="AIza..." python3 scripts/generate_vo.py
   ```
   *Catatan:* Skrip otomatis mengukur durasi audio per segmen sehingga panjang Sequence di Remotion dapat disesuaikan presisi.

### Langkah 5: Implementasi Kode Remotion
Gunakan komponen modular standar dari skill ini di `src/CutoutExplainer.tsx`.

---

## 🧩 3. Komponen Inti Remotion (Reusable)

### 1. `PaperCutout` (Aset Gambar Kliping)
```tsx
export const PaperCutout: React.FC<{
  src: string;
  x?: number;
  y?: number;
  scale?: number;
  rotate?: number;
  hasWhiteBg?: boolean;
  wiggleSpeed?: number;
  wiggleAmp?: number;
  maxWidth?: number;
  maxHeight?: number;
  flipX?: boolean;
  zIndex?: number;
}> = ({
  src,
  x = 0,
  y = 0,
  scale = 1,
  rotate = 0,
  hasWhiteBg = false,
  wiggleSpeed = 4,
  wiggleAmp = 4.5,
  maxWidth = 650,
  maxHeight = 650,
  flipX = false,
  zIndex = 2,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const steppedFrame = Math.floor(frame / wiggleSpeed) * wiggleSpeed;
  const popScale = spring({
    frame,
    fps,
    config: { damping: 9, stiffness: 160, mass: 0.8 },
  });
  const wiggleRotate = Math.sin(steppedFrame * 0.35) * wiggleAmp + rotate;
  const flipScaleX = flipX ? -1 : 1;

  return (
    <div
      style={{
        position: 'absolute',
        left: '50%',
        top: '50%',
        zIndex,
        transform: `translate(-50%, -50%) translate(${x}px, ${y}px) scale(${
          popScale * scale * flipScaleX
        }, ${popScale * scale}) rotate(${wiggleRotate}deg)`,
        filter: hasWhiteBg
          ? 'contrast(1.05)'
          : 'drop-shadow(0px 10px 0px #dcdcdc) drop-shadow(0px 14px 20px rgba(0,0,0,0.22))',
        mixBlendMode: hasWhiteBg ? 'multiply' : 'normal',
      }}
    >
      <Img
        src={staticFile(src)}
        style={{
          maxWidth: `${maxWidth}px`,
          maxHeight: `${maxHeight}px`,
          objectFit: 'contain',
          borderRadius: hasWhiteBg ? '12px' : '0px',
          display: 'block',
        }}
      />
    </div>
  );
};
```

### 2. `ComicText` (Teks Judul & Callout)
```tsx
export const ComicText: React.FC<{
  text: string;
  y?: number;
  x?: number;
  color?: string;
  strokeColor?: string;
  fontSize?: number;
  wiggleAmp?: number;
  zIndex?: number;
  bgPill?: string;
}> = ({
  text,
  y = -790,
  x = 0,
  color = '#111111',
  strokeColor = '#FFE600',
  fontSize = 66,
  wiggleAmp = 2.2,
  zIndex = 20,
  bgPill,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const scale = spring({ frame, fps, config: { damping: 10, stiffness: 180 } });
  const steppedFrame = Math.floor(frame / 5) * 5;
  const tilt = Math.cos(steppedFrame * 0.25) * wiggleAmp;

  return (
    <div
      style={{
        position: 'absolute',
        width: '88%',
        left: '6%',
        top: '50%',
        transform: `translate(${x}px, ${y}px) scale(${scale}) rotate(${tilt}deg)`,
        textAlign: 'center',
        fontFamily: '"Comic Sans MS", "Chalkboard SE", "Comic Neue", cursive, sans-serif',
        fontWeight: 900,
        fontSize: `${fontSize}px`,
        color,
        lineHeight: 1.2,
        textShadow: `5px 5px 0px ${strokeColor}, -3px -3px 0px #FFFFFF, 3px -3px 0px #FFFFFF, -3px 3px 0px #FFFFFF`,
        zIndex,
        pointerEvents: 'none',
      }}
    >
      {bgPill ? (
        <span
          style={{
            display: 'inline-block',
            backgroundColor: bgPill,
            padding: '14px 32px',
            borderRadius: '26px',
            border: '5px solid #111111',
            boxShadow: '0px 10px 0px #111111',
          }}
        >
          {text}
        </span>
      ) : (
        text
      )}
    </div>
  );
};
```

### 3. `NarrationStickerBox` (Subtitle Aman Instagram Reels)
```tsx
export const NarrationStickerBox: React.FC<{
  lines: { text: string; from: number; to: number }[];
}> = ({ lines }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const steppedFrame = Math.floor(frame / 4) * 4;

  const activeLine =
    lines.find((l) => frame >= l.from && frame < l.to) || lines[lines.length - 1];
  const localFrame = Math.max(0, frame - activeLine.from);
  const pop = spring({ frame: localFrame, fps, config: { damping: 11, stiffness: 200, mass: 0.6 } });
  const wobble = Math.sin(steppedFrame * 0.25) * 1.1;

  return (
    <div
      style={{
        position: 'absolute',
        bottom: '340px', // Safe zone Reels / TikTok
        left: '6%',
        width: '84%',
        zIndex: 50,
        transform: `scale(${0.92 + 0.08 * pop}) rotate(${wobble}deg)`,
      }}
    >
      <div
        style={{
          backgroundColor: '#FFFDF7',
          border: '5px solid #111111',
          borderRadius: '28px',
          padding: '22px 28px',
          boxShadow: '8px 10px 0px #111111, 0px 14px 24px rgba(0,0,0,0.16)',
          fontFamily: '"Comic Sans MS", "Chalkboard SE", "Comic Neue", cursive, sans-serif',
          fontSize: '39px',
          fontWeight: 'bold',
          color: '#111111',
          textAlign: 'center',
          lineHeight: 1.3,
          position: 'relative',
        }}
      >
        <div
          style={{
            position: 'absolute',
            top: '-18px',
            left: '50%',
            transform: 'translateX(-50%) rotate(-2deg)',
            width: '150px',
            height: '32px',
            backgroundColor: 'rgba(255, 230, 0, 0.85)',
            border: '3px solid #111111',
            borderRadius: '6px',
          }}
        />
        “{activeLine.text}”
      </div>
    </div>
  );
};
```

---

## 📂 4. Referensi & Skrip Pendukung
- [Panduan Safe Zone Vertikal](references/reels-safe-zone.md)
- [Template Kode Komposisi Remotion](references/remotion-cutout-template.md)
- [Skrip Pemotong Kliping Otomatis](scripts/prepare_assets.py)
- [Skrip Voice Over Gemini TTS](scripts/generate_vo.py)
- [Skrip Efek Suara Komik](scripts/generate_sfx.py)
