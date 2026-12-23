# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Context

This directory is one part of the larger `AI_studies` git repository (root is three levels up), which collects independent study projects. It holds exercises from Felipe Tambasco's computer vision YouTube tutorials. Each exercise is a self-contained folder with its own `requirements.txt`, `.gitignore` and `.venv`; currently there is only `color-detection`.

## Commands

Run from inside the exercise folder (Python 3.12):

```bash
cd color-detection
python3 -m venv .venv                          # only if .venv is missing
.venv/bin/pip install -r requirements.txt
.venv/bin/python main.py                       # press q in a video window to quit
```

There are no tests, linter or build step. `main.py` needs a graphical display and a reachable video source, so it can't be verified headlessly; `get_limits` in `util.py` can be exercised on its own.

## color-detection

`main.py` reads frames, converts them to HSV, and shows the raw video next to a binary mask of pixels matching a target color. `util.get_limits` turns that color into the HSV range passed to `cv2.inRange`.

- Colors are specified in **BGR**, not RGB. OpenCV hue runs 0–179, not 0–359.
- The range is hue ±10 with saturation and value ≥ 100. Because red wraps around the hue axis, `get_limits` clamps to one end (hue ≥ 165 or ≤ 15) and returns a single range, so a red target only matches one side of the wrap.
- The video source is hardcoded in `main.py`: DroidCam on an Android phone connected by USB tethering. The host is the phone's gateway IP on the `enx*` interface (`ip route`), which can change when tethering is re-enabled. `cv2.VideoCapture(0)` is the local webcam alternative. If a read fails, the loop exits immediately without an error message.
