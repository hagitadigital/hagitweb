# bash frames.sh  — pulls the women clips (already in the repo) into src/.work as jpg frames
set -e; cd "$(dirname "$0")"; C=../../../one-of-one/reel/clips
for c in k5-noa k6-dalia k3-snap; do mkdir -p .work/$c; ffmpeg -v error -y -i $C/$c.mp4 -q:v 3 .work/$c/%03d.jpg; done
ls .work/*/ | head -3
