#!/bin/bash
# Film-style setup for a fresh session: voice (pipeline/setup.sh) + Blender as a Python module + the orchestra sound font. ~1-3 min.
set -e
bash "$(dirname "$0")/../setup.sh"
pip install bpy opencv-python-headless --break-system-packages -q
pip install tinysoundfont --no-deps --break-system-packages -q
G=~/tts/gu.sf2
if [ ! -s "$G" ] || [ "$(stat -c%s "$G")" -lt 30000000 ]; then
  curl -sfL -o "$G" https://raw.githubusercontent.com/mrbumpy409/GeneralUser-GS/main/GeneralUser-GS.sf2   # raw URL only: github.com/.../raw is refused from here
fi
[ "$(stat -c%s "$G")" -gt 30000000 ] || { echo "ERROR: sound font missing"; exit 1; }
python3 -c "import bpy,cv2,tinysoundfont;print('FILM_SETUP_OK Blender',bpy.app.version_string)"
