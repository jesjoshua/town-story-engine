# Town Story Engine — Motion + Neural Voice Upgrade

This is a free-first starter implementation for the approved Episode 001 pipeline.
It is deliberately honest about dependencies: Blender and FFmpeg must be installed
on the render machine. GitHub-hosted runners are not assumed to have a GPU.

## Production targets
- Vertical 1080x1920, 30 fps, 90 seconds.
- Blender-rendered character animation and animated camera (not a still-image slideshow).
- Neural narration: Edge TTS primary, Piper fallback.
- Synchronized SRT and burned-in captions.
- QA checks for duration, dimensions, audio, subtitles and non-static frames.

## Setup
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```
Install FFmpeg and Blender separately. For Piper fallback, install Piper and download
a compatible voice model from its official project. Edge TTS requires network access.

## Voice
Set `TTS_PROVIDER=edge` (default) or `TTS_PROVIDER=piper`.
For Piper, set `PIPER_MODEL` to the local `.onnx` voice model path.
Use `scripts/voiceover.py --text narration.txt --out build/narration.wav`.

Edge TTS voices are neural voices, but voice availability and delivery style vary.
This package uses sentence segmentation and punctuation for more natural phrasing;
it does not claim studio-grade emotion control.

## Captions
`scripts/captions.py` creates SRT from sentence timings supplied in JSON. For precise
word-level timing, connect a forced aligner or Whisper/faster-whisper after synthesis.
Do not estimate timings and call them word-accurate.

## Blender animation
`scripts/blender_scene.py` is a procedural animation starter. It demonstrates animated
camera motion and keyframed character transforms. Replace proxy meshes with rigged
Roblox-style character assets and add authored walk/gesture actions before final render.
A proxy animation is not a finished episode.

## QA
```bash
python scripts/qa.py --video build/episode.mp4 --srt build/episode.srt --expected-seconds 90
```
QA fails when required outputs are missing or video dimensions/duration/audio/subtitles
do not meet the target. Motion QA uses sampled-frame difference as a basic check; it
cannot prove believable character acting.

## Approval gate
Do not run the render stage until the storyboard status is `APPROVED`.
Episode 001's story is locked; production may improve motion, voice and captions but
must not rewrite the plot.
