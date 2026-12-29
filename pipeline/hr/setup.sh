#!/bin/bash
# Croatian film setup: the film kit (Blender, sound font) + the Croatian voice and its checker, in ~/tts/hr. ~3-5 min.
set -e
bash "$(dirname "$0")/../film/setup.sh"
pip install sherpa-onnx --break-system-packages -q
mkdir -p ~/tts/hr && cd ~/tts/hr
R=https://github.com/k2-fsa/sherpa-onnx/releases/download
for x in tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11 asr-models/sherpa-onnx-whisper-small; do
  d=$(basename $x); [ -d $d ] || { curl -sSfL -o $d.tar.bz2 $R/$x.tar.bz2 && tar xjf $d.tar.bz2 && rm -f $d.tar.bz2; }
done
python3 -c "import sherpa_onnx;print('HR_SETUP_OK sherpa_onnx',sherpa_onnx.__version__)"
