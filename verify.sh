#!/bin/sh
set -eu
cd "$(dirname "$0")"
export LEAN_NUM_THREADS="${LEAN_NUM_THREADS:-4}"
lean --version
if [ "${SKIP_FETCH:-0}" != 1 ]; then lake exe cache get; fi
lake build DistanceFields
lake env leanchecker -v DistanceFields
python3 -B hexagons.py
python3 -B sharp.py
python3 -B fields.py
