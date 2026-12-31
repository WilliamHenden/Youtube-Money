# Tries another voice on the penny Short. Usage: bash voices.sh NAME VOICE_ID   (about 530 credits; cached, so a repeat is free)
set -e
cd "$(dirname "$0")/../.."
.venv/bin/python pipeline/voice/tts.py shorts-lab --cut penny --voice "$2" --no-listen
mkdir -p projects/shorts-lab/build/penny-$1
cp projects/shorts-lab/build/penny/* projects/shorts-lab/build/penny-$1/
cp projects/shorts-lab/build/penny-james/* projects/shorts-lab/build/penny/
