"""Captions on a rented GPU: video/audio file -> .srt, with faster-whisper on Modal.

Setup (once per person):  pip install modal && modal setup     # new accounts get free monthly credit
Run:                      modal run whisper_captions.py --path episode.mp4 --language ur
Omit --language to auto-detect. Output: episode.srt next to the input.
"""
import pathlib
import modal

app = modal.App("team-kit-captions")
image = (modal.Image.debian_slim(python_version="3.11")
         .apt_install("ffmpeg")
         .pip_install("faster-whisper==1.0.3"))
cache = modal.Volume.from_name("whisper-models", create_if_missing=True)  # model downloads once, reused

def _ts(t: float) -> str:
    h, rem = divmod(int(t * 1000), 3_600_000); m, rem = divmod(rem, 60_000); s, ms = divmod(rem, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

@app.function(gpu="T4", image=image, timeout=3600, volumes={"/models": cache})
def transcribe(data: bytes, suffix: str, language: str = "", model_size: str = "large-v3") -> str:
    import tempfile
    from faster_whisper import WhisperModel
    with tempfile.NamedTemporaryFile(suffix=suffix) as f:
        f.write(data); f.flush()
        model = WhisperModel(model_size, device="cuda", compute_type="float16", download_root="/models")
        segments, info = model.transcribe(f.name, language=language or None, vad_filter=True)
        out = []
        for i, seg in enumerate(segments, 1):
            out.append(f"{i}\n{_ts(seg.start)} --> {_ts(seg.end)}\n{seg.text.strip()}\n")
    cache.commit()
    return "\n".join(out)

@app.local_entrypoint()
def main(path: str, language: str = "", model_size: str = "large-v3"):
    src = pathlib.Path(path)
    srt = transcribe.remote(src.read_bytes(), src.suffix, language, model_size)
    dst = src.with_suffix(".srt"); dst.write_text(srt, encoding="utf-8")
    print(f"wrote {dst} ({srt.count('-->')} captions)")
