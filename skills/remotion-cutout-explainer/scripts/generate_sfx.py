# generate_sfx.py
# Menghasilkan efek suara (SFX) kartun/komik (.wav) sintetis tanpa dependensi eksternal
import os
import wave
import math
import struct
import random

SFX_DIR = "public/assets/sfx"
SAMPLE_RATE = 44100

def save_wav(filename, samples):
    os.makedirs(SFX_DIR, exist_ok=True)
    path = os.path.join(SFX_DIR, filename)
    with wave.open(path, "w") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SAMPLE_RATE)
        frames = bytearray()
        for s in samples:
            clamped = max(-1.0, min(1.0, s))
            frames.extend(struct.pack("<h", int(clamped * 32767)))
        wf.writeframes(frames)
    print(f"SFX dibuat: {path}")

def gen_zing(duration=0.55):
    """Efek suara 'Zing!' berkilau saat zoom ke mata panda atau aksen komik"""
    n = int(SAMPLE_RATE * duration)
    out = []
    for i in range(n):
        t = i / SAMPLE_RATE
        env = math.exp(-t * 5.5) * min(1.0, t * 80)
        freq = 900 + 1800 * (t / duration) ** 0.6
        val = (
            0.55 * math.sin(2 * math.pi * freq * t)
            + 0.30 * math.sin(2 * math.pi * (freq * 1.5) * t)
            + 0.15 * math.sin(2 * math.pi * (freq * 2.0) * t)
        )
        out.append(val * env * 0.7)
    save_wav("zing.wav", out)

def gen_pop(duration=0.18):
    """Efek suara 'Pop!' saat stiker kliping kertas muncul membal"""
    n = int(SAMPLE_RATE * duration)
    out = []
    for i in range(n):
        t = i / SAMPLE_RATE
        env = math.exp(-t * 22.0) * min(1.0, t * 150)
        freq = 240 + 480 * (t / duration)
        val = math.sin(2 * math.pi * freq * t)
        out.append(val * env * 0.65)
    save_wav("pop.wav", out)

def gen_wrong(duration=0.5):
    """Efek suara Buzzer 'Tetot!' saat tanda silang merah (❌) muncul"""
    n = int(SAMPLE_RATE * duration)
    out = []
    for i in range(n):
        t = i / SAMPLE_RATE
        env = 0.85 if t < duration * 0.85 else max(0.0, (duration - t) / (duration * 0.15))
        f1, f2 = 145.0, 154.0
        val = (
            0.4 * math.sin(2 * math.pi * f1 * t)
            + 0.35 * math.sin(2 * math.pi * f2 * t)
            + 0.25 * math.sin(2 * math.pi * (f1 * 2) * t)
            + 0.15 * math.sin(2 * math.pi * (f2 * 3) * t)
        )
        out.append(val * env * 0.6)
    save_wav("wrong.wav", out)

def gen_whoosh(duration=0.35):
    """Efek suara transisi kertas cepat / perpindahan adegan"""
    n = int(SAMPLE_RATE * duration)
    out = []
    random.seed(42)
    prev = 0.0
    for i in range(n):
        t = i / SAMPLE_RATE
        env = math.sin(math.pi * (t / duration)) ** 1.5
        noise = random.uniform(-1.0, 1.0)
        alpha = 0.15 + 0.35 * math.sin(math.pi * (t / duration))
        prev = prev + alpha * (noise - prev)
        tone = math.sin(2 * math.pi * (320 - 180 * (t / duration)) * t) * 0.3
        out.append((prev * 0.7 + tone) * env * 0.55)
    save_wav("whoosh.wav", out)

def gen_cool(duration=0.65):
    """Efek nada akord keren ('Cool chord')"""
    n = int(SAMPLE_RATE * duration)
    out = []
    notes = [523.25, 659.25, 783.99, 1046.50]  # C5, E5, G5, C6
    for i in range(n):
        t = i / SAMPLE_RATE
        env = math.exp(-t * 3.8) * min(1.0, t * 60)
        val = sum(math.sin(2 * math.pi * f * t) for f in notes) / len(notes)
        out.append(val * env * 0.65)
    save_wav("cool.wav", out)

def gen_scan(duration=0.45):
    """Efek suara scan / verifikasi kartu identitas ('Beep-Boop!')"""
    n = int(SAMPLE_RATE * duration)
    out = []
    for i in range(n):
        t = i / SAMPLE_RATE
        freq = 880.0 if t < duration * 0.45 else 1318.5
        env = math.exp(-((t % (duration * 0.48)) * 10.0))
        val = math.sin(2 * math.pi * freq * t)
        out.append(val * env * 0.55)
    save_wav("scan.wav", out)

def gen_shake(duration=0.7):
    """Efek suara guncangan garang / hentakan komik"""
    n = int(SAMPLE_RATE * duration)
    out = []
    random.seed(99)
    for i in range(n):
        t = i / SAMPLE_RATE
        env = math.exp(-t * 4.2) * min(1.0, t * 90)
        rumble = (
            0.5 * math.sin(2 * math.pi * 75 * t)
            + 0.3 * math.sin(2 * math.pi * 110 * t + math.sin(2 * math.pi * 18 * t))
            + 0.2 * random.uniform(-1.0, 1.0)
        )
        out.append(rumble * env * 0.7)
    save_wav("shake.wav", out)

def gen_ding(duration=0.85):
    """Efek suara bel 'Ding!' di akhir video (Call to Action)"""
    n = int(SAMPLE_RATE * duration)
    out = []
    for i in range(n):
        t = i / SAMPLE_RATE
        env = math.exp(-t * 4.5) * min(1.0, t * 120)
        val = (
            0.6 * math.sin(2 * math.pi * 1567.98 * t)
            + 0.25 * math.sin(2 * math.pi * 3135.96 * t) * math.exp(-t * 8.0)
            + 0.15 * math.sin(2 * math.pi * 4703.94 * t) * math.exp(-t * 12.0)
        )
        out.append(val * env * 0.7)
    save_wav("ding.wav", out)

if __name__ == "__main__":
    gen_zing()
    gen_pop()
    gen_wrong()
    gen_whoosh()
    gen_cool()
    gen_scan()
    gen_shake()
    gen_ding()
