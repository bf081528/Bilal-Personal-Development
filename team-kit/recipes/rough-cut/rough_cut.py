#!/usr/bin/env python3
"""Assemble a rough cut from a shot list CSV + voiceover, with ffmpeg.

CSV columns: index,duration,file[,effect]
  - file: a video clip or a still image (png/jpg/webp)
  - effect: for images, "kenburns" (slow zoom, default) or "none"; ignored for videos
Usage:
  python3 rough_cut.py shots.csv voiceover.wav out.mp4 [--size 1920x1080] [--fps 30] [--lufs -14]
Every shot is normalized to the same size/fps/codec, concatenated, then laid under the voiceover,
which is loudness-normalized (YouTube plays back around -14 LUFS).
"""
import argparse, csv, pathlib, shutil, subprocess, sys, tempfile

IMG = {".png", ".jpg", ".jpeg", ".webp", ".bmp"}

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"ffmpeg failed:\n{' '.join(cmd)}\n{r.stderr[-1500:]}")

def shot(src, dur, effect, w, h, fps, out):
    vf_fit = f"scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2,setsar=1"
    if src.suffix.lower() in IMG:
        frames = max(1, round(dur * fps))
        if effect != "none":
            vf = (f"scale={w*2}:{h*2}:force_original_aspect_ratio=increase,crop={w*2}:{h*2},"
                  f"zoompan=z='min(zoom+0.0008,1.12)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={w}x{h}:fps={fps},setsar=1")
        else:
            vf = vf_fit
        run(["ffmpeg", "-y", "-loop", "1", "-i", str(src), "-t", f"{dur}", "-vf", vf, "-r", str(fps),
             "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "veryfast", "-an", str(out)])
    else:
        run(["ffmpeg", "-y", "-stream_loop", "-1", "-i", str(src), "-t", f"{dur}", "-vf", vf_fit, "-r", str(fps),
             "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "veryfast", "-an", str(out)])

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv"); ap.add_argument("voiceover"); ap.add_argument("out")
    ap.add_argument("--size", default="1920x1080"); ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--lufs", type=float, default=-14.0)
    a = ap.parse_args()
    w, h = map(int, a.size.lower().split("x"))
    base = pathlib.Path(a.csv).resolve().parent
    rows = list(csv.DictReader(open(a.csv, newline="", encoding="utf-8")))
    if not rows: sys.exit("shot list is empty")
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="roughcut-"))
    try:
        parts = []
        for i, r in enumerate(sorted(rows, key=lambda r: int(r.get("index") or 0))):
            src = (base / r["file"]).resolve() if not pathlib.Path(r["file"]).is_absolute() else pathlib.Path(r["file"])
            if not src.exists(): sys.exit(f"row {r.get('index')}: file not found: {src}")
            out = tmp / f"part_{i:04d}.mp4"
            shot(src, float(r["duration"]), (r.get("effect") or "kenburns").strip().lower(), w, h, a.fps, out)
            parts.append(out); print(f"shot {i+1}/{len(rows)}: {src.name} ({r['duration']}s)", flush=True)
        (tmp / "list.txt").write_text("".join(f"file '{p}'\n" for p in parts))
        run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(tmp / "list.txt"), "-c", "copy", str(tmp / "video.mp4")])
        run(["ffmpeg", "-y", "-i", str(tmp / "video.mp4"), "-i", a.voiceover, "-map", "0:v", "-map", "1:a",
             "-af", f"loudnorm=I={a.lufs}:TP=-1.5:LRA=11", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
             "-shortest", a.out])
        print(f"done: {a.out}")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

if __name__ == "__main__":
    main()
