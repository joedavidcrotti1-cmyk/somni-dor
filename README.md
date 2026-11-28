# SOMNI D'OR

*ho vas somiar*

A 27-second AI short film set in a Barcelona barrio in 1988. During a siesta in a Raval flat, the dreamer walks through a neighborhood where luxury has quietly replaced everyday objects: gold chains on the laundry line, diamonds on pa amb tomàquet, dominoes made of gold bars, watches sold on ice like prawns. Nobody reacts. He wakes up, and the gold tattoo on his arm says it was real.

**[Watch / download the film (MP4, 27 s, 4:3)](https://d2ol7oe51mr4n9.cloudfront.net/user_3EfOODdxvX8gH60wteo9uOnqaNo/75619481-e6a3-4842-86be-bcc571f79fd8.mp4)**

| | |
|---|---|
| Director | Joé Crotti |
| Music | "E.I.F.", Conway the Machine (Griselda Records). The film is cut to its backbeat at 76 BPM. Music rights belong to their owners. |
| Format | 4:3, 960x720, 24 fps, 23 shots |
| Stills | Higgsfield: GPT Image 2.6 (world shots), Seedream 5.5 (lead shots) |
| Animation | Higgsfield Cinema Studio Video 3.0, 4 s per clip |
| Edit | ffmpeg (`build.py`): hard cuts on the beat, shared film grain and vignette, serif end card |

## In this repo

- `cut-map.csv`: every shot with its in and out time and the URL of its animated clip
- `PROMPTS.md`: style block, lead block and the image and video prompt for each shot
- `build.py`: rebuilds the final edit from the 22 clips and the music track

## Rebuild the edit

```bash
# download the clips listed in cut-map.csv as c01.mp4 ... c22.mp4
python3 - <<'PY'
import csv, urllib.request
for r in csv.DictReader(open("cut-map.csv")):
    if r["clip_url"]:
        urllib.request.urlretrieve(r["clip_url"], f"c{int(r['shot']):02d}.mp4")
PY
# add your copy of the track as track.mp3, then:
python3 build.py
```

Inspired by the "luxury hidden in everyday life" style of short-form AI films.
