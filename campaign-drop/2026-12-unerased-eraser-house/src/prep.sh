#!/bin/bash
# prep.sh <workdir>: clips -> jpg frames (mirror cleaned in clip 2)
W=$1; D=$(cd "$(dirname "$0")"; pwd); for c in 1-bedroom 2-hand 3-sleeve; do mkdir -p $W/$c; ffmpeg -v error -y -i $D/clips/$c.mp4 $W/$c/%03d.png & done; wait
python3 -B $D/mirror.py $W/2-hand
for c in 1-bedroom 2-hand 3-sleeve; do ffmpeg -v error -y -i $W/$c/%03d.png -q:v 1 -qmin 1 $W/$c/%03d.jpg & done; wait
