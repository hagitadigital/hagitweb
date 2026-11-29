# bash build.sh <frames-dir> <out-dir>
set -e
for n in ${3:-1 2 3 4}; do
 ffmpeg -v error -y -framerate 30 -i $1/s$n/%04d.jpg -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -r 30 -an -movflags +faststart $2/stand-story-$n.mp4
 ffmpeg -v error -y -i $1/s$n/0000.jpg -q:v 3 $2/stand-story-$n.jpg
done
