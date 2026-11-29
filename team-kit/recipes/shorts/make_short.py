#!/usr/bin/env python3
"""Cut a vertical Short from a long 16:9 video, with burned-in captions.

Usage:
  python3 make_short.py long.mp4 --start 00:03:12.5 --end 00:03:52 --srt long.srt --out short_01.mp4
          [--title "Hook text shown for the first 3s"] [--size 1080x1920] [--crop center|blur]

- crop=center: crops the middle of the frame to 9:16 (good for centered subjects)
- crop=blur:   fits the full 16:9 frame in the middle over a blurred, zoomed copy (good for maps, wide shots)
- --srt: the long video's subtitles; only the lines inside the clip are kept and re-timed to start at 0.
"""
import argparse, pathlib, re, subprocess, sys, tempfile, shutil

def secs(t):
    p = [float(x) for x in str(t).replace(",", ".").split(":")]
    while len(p) < 3: p.insert(0, 0.0)
    return p[0]*3600 + p[1]*60 + p[2]

def srt_ts(s):
    s = max(0.0, s); h, r = divmod(int(round(s*1000)), 3600000); m, r = divmod(r, 60000); sec, ms = divmod(r, 1000)
    return f"{h:02}:{m:02}:{sec:02},{ms:03}"

def clip_srt(src, start, end, dst):
    blocks = re.split(r"\n\s*\n", pathlib.Path(src).read_text(encoding="utf-8-sig").strip())
    out, n = [], 0
    for b in blocks:
        lines = b.strip().splitlines()
        tl = next((l for l in lines if "-->" in l), None)
        if not tl: continue
        a, z = [secs(x.strip()) for x in tl.split("-->")]
        if z <= start or a >= end: continue
        n += 1
        text = "\n".join(lines[lines.index(tl)+1:])
        out.append(f"{n}\n{srt_ts(max(a,start)-start)} --> {srt_ts(min(z,end)-start)}\n{text}\n")
    pathlib.Path(dst).write_text("\n".join(out), encoding="utf-8")
    return n

def esc(path):  # escape a path for use inside an ffmpeg filter argument
    return str(path).replace("\\", "/").replace(":", "\\:").replace("'", "\\'")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video"); ap.add_argument("--start", required=True); ap.add_argument("--end", required=True)
    ap.add_argument("--srt"); ap.add_argument("--out", required=True); ap.add_argument("--title", default="")
    ap.add_argument("--size", default="1080x1920"); ap.add_argument("--crop", choices=["center", "blur"], default="blur")
    a = ap.parse_args()
    w, h = map(int, a.size.lower().split("x")); s, e = secs(a.start), secs(a.end)
    if e <= s: sys.exit("--end must be after --start")
    if e - s > 180: sys.exit("Shorts must be 3 minutes or less")
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="short-"))
    try:
        if a.crop == "center":
            vf = f"crop=ih*{w}/{h}:ih,scale={w}:{h},setsar=1"
        else:
            vf = (f"split[a][b];[a]scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},boxblur=20:2[bg];"
                  f"[b]scale={w}:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1")
        if a.srt:
            n = clip_srt(a.srt, s, e, tmp / "clip.srt")
            if n:
                style = f"FontName=DejaVu Sans,FontSize=13,Bold=1,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,Outline=2,Shadow=0,Alignment=2,MarginV={int(h*0.22/10)}"
                vf += f",subtitles='{esc(tmp / 'clip.srt')}':force_style='{style}'"
        if a.title:
            (tmp / "title.txt").write_text(a.title, encoding="utf-8")
            vf += (f",drawtext=textfile='{esc(tmp / 'title.txt')}':fontcolor=white:fontsize={int(w/14)}:box=1:boxcolor=black@0.55:"
                   f"boxborderw={int(w/40)}:x=(w-text_w)/2:y=h*0.12:enable='lt(t,3)'")
        cmd = ["ffmpeg", "-y", "-ss", f"{s}", "-to", f"{e}", "-i", a.video, "-filter_complex" if a.crop == "blur" else "-vf", vf,
               "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-c:a", "aac", "-b:a", "160k", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
               "-movflags", "+faststart", a.out]
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode: sys.exit(r.stderr[-1500:])
        print(f"done: {a.out} ({e-s:.1f}s, {w}x{h}, crop={a.crop})")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

if __name__ == "__main__":
    main()
