"""Rebuild SOMNI D'OR from the 22 clips in cut-map.csv.

Usage:
  1. Download each clip_url in cut-map.csv as c01.mp4 ... c22.mp4
  2. Put the music as track.mp3 (first 27 s are used)
  3. python3 build.py  ->  SOMNI_DOR.mp4 (960x720, 24 fps, 27 s)
Needs ffmpeg and the Liberation Serif fonts for the end card.
"""
import csv, subprocess

rows = list(csv.DictReader(open("cut-map.csv")))
T = [0.0] + [float(r["out_s"]) for r in rows]
F = [round(t * 24) for t in T]
LATE = {9, 13, 19, 20, 21, 22}  # shots that use the end of the clip, where the action finishes
LOOK = "scale=960:720:flags=lanczos,setsar=1,fps=24,noise=alls=7:allf=t,eq=contrast=1.03:saturation=0.95,vignette=PI/5"
parts = []
for i in range(22):
    n = F[i + 1] - F[i]
    d = n / 24
    ss = max(0, (4.0 - d) - 0.15) if (i + 1) in LATE else max(0, (4.0 - d) / 2)
    out = f"s{i+1:02d}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ss:.3f}", "-i", f"c{i+1:02d}.mp4",
                    "-frames:v", str(n), "-vf", LOOK, "-an", "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "17", "-pix_fmt", "yuv420p", out], check=True)
    parts.append(out)

# End card
n = F[23] - F[22]
open("t1.txt", "w").write("ho vas somiar")
open("t2.txt", "w").write("SOMNI D'OR")
LI = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
LR = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
vf = (f"drawtext=fontfile={LI}:textfile=t1.txt:fontcolor=0xF2EBDD:fontsize=34:x=(w-tw)/2:y=h/2-70,"
      f"drawtext=fontfile={LR}:textfile=t2.txt:fontcolor=0xF2EBDD:fontsize=96:x=(w-tw)/2:y=h/2-20,"
      "noise=alls=7:allf=t,vignette=PI/5,fade=t=in:st=0:d=0.25")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=0x140F0B:s=960x720:r=24",
                "-frames:v", str(n), "-vf", vf, "-c:v", "libx264", "-preset", "veryfast", "-crf", "17",
                "-pix_fmt", "yuv420p", "s23.mp4"], check=True)
parts.append("s23.mp4")

open("concat.txt", "w").write("".join(f"file '{p}'\n" for p in parts))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "concat.txt", "-i", "track.mp3",
                "-map", "0:v", "-map", "1:a", "-vf", "fps=24,setpts=N/24/TB", "-c:v", "libx264", "-preset", "medium",
                "-crf", "17", "-pix_fmt", "yuv420p", "-af", "atrim=0:27,afade=t=out:st=26.3:d=0.7",
                "-c:a", "aac", "-b:a", "192k", "-t", "27", "-movflags", "+faststart", "SOMNI_DOR.mp4"], check=True)
print("done: SOMNI_DOR.mp4")
