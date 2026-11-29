"""Open-source voiceover on Modal with Kokoro-82M (Apache-2.0 weights).

Kokoro covers English (US/UK), Spanish, French, Hindi, Italian, Japanese, Brazilian Portuguese and Mandarin.
It does NOT cover Urdu. See README for Urdu options and their licenses.

Run:  modal run tts_kokoro.py --script vo_01.txt --lang a --voice af_heart
      lang codes: a=US English, b=UK English, e=Spanish, f=French, h=Hindi, i=Italian, j=Japanese, p=PT-BR, z=Mandarin
Output: vo_01.wav (24 kHz). Prep the text first with the voiceover-prep skill.
"""
import pathlib
import modal

app = modal.App("team-kit-tts")
image = (modal.Image.debian_slim(python_version="3.11")
         .apt_install("espeak-ng")
         .pip_install("kokoro==0.9.4", "soundfile==0.12.1", "numpy<2.3"))

@app.function(gpu="T4", image=image, timeout=1800)
def speak(text: str, lang: str = "a", voice: str = "af_heart", speed: float = 1.0) -> bytes:
    import io, numpy as np, soundfile as sf
    from kokoro import KPipeline
    pipe = KPipeline(lang_code=lang)
    pause = np.zeros(int(24000 * 0.6), dtype=np.float32)
    chunks = []
    for para in [p.strip() for p in text.replace("[LONG PAUSE]", "\n\n").split("\n\n") if p.strip()]:
        for part in para.split("[PAUSE]"):
            if part.strip():
                for _, _, audio in pipe(part.strip(), voice=voice, speed=speed):
                    chunks.append(np.asarray(audio, dtype=np.float32))
            chunks.append(pause)
    buf = io.BytesIO(); sf.write(buf, np.concatenate(chunks), 24000, format="WAV"); return buf.getvalue()

@app.local_entrypoint()
def main(script: str, lang: str = "a", voice: str = "af_heart", speed: float = 1.0):
    src = pathlib.Path(script)
    wav = speak.remote(src.read_text(encoding="utf-8"), lang, voice, speed)
    dst = src.with_suffix(".wav"); dst.write_bytes(wav); print(f"wrote {dst}")
