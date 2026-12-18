#!/usr/bin/env bash
# Downloads the open voice models for the voice coach into data/models/ (gitignored).
#   Kokoro v1.0 (Apache-2.0): text-to-speech, runs on this computer.
#   Whisper "base" (MIT) via faster-whisper: speech recognition in local mode (downloaded on first use, ~150 MB).
set -euo pipefail
cd "$(dirname "$0")/.."
D=data/models/kokoro
mkdir -p "$D"
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  [ -s "$D/$f" ] || curl -fL --retry 3 -o "$D/$f" "$B/$f"
done
uv run python -c "from faster_whisper import WhisperModel; WhisperModel('base', device='cpu', compute_type='int8', download_root='data/models/whisper')"
ls -lh "$D" data/models/whisper
