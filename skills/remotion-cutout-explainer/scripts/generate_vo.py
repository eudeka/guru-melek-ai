# generate_vo.py
# Menghasilkan Voice Over (VO) Bahasa Indonesia menggunakan model gemini-3.8-flash-tts
import os
import json
import base64
import wave
import subprocess
import urllib.request
import urllib.error

VO_DIR = "public/assets/vo"
DEFAULT_TTS_MODEL = os.environ.get("GEMINI_TTS_MODEL", "gemini-3.8-flash-tts")
DEFAULT_VOICE_NAME = os.environ.get("GEMINI_TTS_VOICE", "Puck")  # Pilihan: Puck, Kore, Aoede, Zephyr, Charon

# Daftar segmen naskah per adegan
SEGMENTS = [
    (
        "vo_1_hook",
        208,
        "Kalian sering begadang sampai punya mata panda? Eh, tapi kalau panda beneran... emangnya mereka hobi begadang main ponsel sampai matanya hitam begitu?",
    ),
    (
        "vo_2_twist",
        208,
        "Jawabannya: tentu bukan! Lingkaran hitam ini bukan kantung mata karena mengantuk, melainkan perlengkapan canggih untuk bertahan hidup di alam liar.",
    ),
    (
        "vo_3_poin1",
        238,
        "Pertama, bulu hitam ini berfungsi seperti kacamata hitam alami. Warnanya menyerap silau terik matahari dan pantulan salju putih.",
    ),
    (
        "vo_4_poin2",
        242,
        "Kedua, ini adalah KTP alami. Pola hitam di setiap mata panda itu berbeda-beda, jadi mereka bisa saling mengenali teman di hutan.",
    ),
    (
        "vo_5_poin3",
        210,
        "Ketiga, bikin muka panda kelihatan lebih galak dan besar supaya musuh takut mendekat!",
    ),
    (
        "vo_6_poin4",
        235,
        "Keempat, hitam dan putih ini adalah jubah kamuflase. Pas banget untuk bersembunyi di antara bayangan bambu dan tumpukan salju.",
    ),
    (
        "vo_7_cta",
        208,
        "Jadi, mata panda itu bukan tanda kurang tidur, tapi kacamata tempur serbaguna! Menurut kalian, fakta nomor berapa yang paling keren?",
    ),
]


def load_dotenv_key():
    """Membaca GEMINI_API_KEY dari environment atau file .env di workspace."""
    key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GOOGLE_API_KEY")
    if key:
        return key.strip()
    if os.path.exists(".env"):
        with open(".env", "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line.startswith("GEMINI_API_KEY=") or line.startswith("GOOGLE_API_KEY="):
                    val = line.split("=", 1)[1].strip().strip('"').strip("'")
                    if val:
                        return val
    return None


def generate_with_gemini_tts(api_key, model_name, text, out_wav_path, voice_name=DEFAULT_VOICE_NAME):
    """
    Memanggil endpoint Gemini API (gemini-3.8-flash-tts) dengan responseModalities=["AUDIO"]
    dan menyimpan output PCM L16 24kHz ke format WAV standar.
    """
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent?key={api_key}"
    payload = {
        "contents": [
            {
                "parts": [
                    {
                        "text": text
                    }
                ]
            }
        ],
        "generationConfig": {
            "responseModalities": ["AUDIO"],
            "speechConfig": {
                "voiceConfig": {
                    "prebuiltVoiceConfig": {
                        "voiceName": voice_name,
                    }
                }
            },
        },
    }

    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=45) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    part = data["candidates"][0]["content"]["parts"][0]["inlineData"]
    raw_audio = base64.b64decode(part["data"])
    mime_type = part.get("mimeType", "audio/L16;rate=24000")

    if "wav" in mime_type.lower() and raw_audio[:4] == b"RIFF":
        with open(out_wav_path, "wb") as wf:
            wf.write(raw_audio)
    else:
        sample_rate = 24000
        if "rate=" in mime_type:
            try:
                sample_rate = int(mime_type.split("rate=")[1].split(";")[0])
            except ValueError:
                sample_rate = 24000
        with wave.open(out_wav_path, "wb") as wf:
            wf.setnchannels(1)
            wf.setsampwidth(2)
            wf.setframerate(sample_rate)
            wf.writeframes(raw_audio)


def generate_with_macos_say(name, rate, text, out_wav_path):
    """Fallback lokal menggunakan suara Bahasa Indonesia macOS (Damayanti) jika GEMINI_API_KEY belum diset."""
    aiff = f"/tmp/{name}.aiff"
    subprocess.run(["say", "-v", "Damayanti", "-r", str(rate), "-o", aiff, text], check=True)
    subprocess.run(["afconvert", "-f", "WAVE", "-d", "LEI16@44100", aiff, out_wav_path], check=True)
    if os.path.exists(aiff):
        os.remove(aiff)


if __name__ == "__main__":
    os.makedirs(VO_DIR, exist_ok=True)
    api_key = load_dotenv_key()

    for name, rate, text in SEGMENTS:
        wav_path = os.path.join(VO_DIR, f"{name}.wav")
        used_model = None

        if api_key:
            try:
                generate_with_gemini_tts(api_key, DEFAULT_TTS_MODEL, text, wav_path)
                used_model = DEFAULT_TTS_MODEL
            except urllib.error.HTTPError as err:
                err_body = err.read().decode("utf-8", errors="ignore")
                print(f"[Info] {DEFAULT_TTS_MODEL} gagal ({err.code}), mencoba fallback model TTS: {err_body[:160]}")
                try:
                    generate_with_gemini_tts(api_key, "gemini-2.5-flash-preview-tts", text, wav_path)
                    used_model = "gemini-2.5-flash-preview-tts"
                except Exception as fallback_err:
                    print(f"[Info] Fallback ke macOS TTS (Damayanti): {fallback_err}")
                    generate_with_macos_say(name, rate, text, wav_path)
                    used_model = "macOS-Damayanti (fallback)"
            except Exception as exc:
                print(f"[Info] Gagal memanggil Gemini TTS ({exc}), menggunakan fallback lokal.")
                generate_with_macos_say(name, rate, text, wav_path)
                used_model = "macOS-Damayanti (fallback)"
        else:
            print(f"[Info] GEMINI_API_KEY belum ditemukan di .env, menggunakan fallback lokal untuk {name}.")
            generate_with_macos_say(name, rate, text, wav_path)
            used_model = "macOS-Damayanti (fallback)"

        with wave.open(wav_path, "r") as wf:
            dur = wf.getnframes() / wf.getframerate()
        print(f"{name} [{used_model}]: {dur:.2f}s ({int(dur * 30)} frames)")
