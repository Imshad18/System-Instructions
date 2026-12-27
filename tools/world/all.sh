#!/bin/bash
# bash all.sh 100 entry office plant deep : bakes the rooms, first number is quality
cd "$(dirname "$0")"; for s in ${@:2}; do node --max-old-space-size=8000 $s.mjs $1 16 2>&1 | grep -E "saved|rror"; done; echo finished
