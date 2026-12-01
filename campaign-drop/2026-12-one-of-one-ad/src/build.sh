# bash build.sh <frames-dir> <out-dir>   — 9:16 MP4 + 4:5 feed version (paper side panels, nothing cropped)
set -e
ffmpeg -v error -y -framerate 30 -i $1/%04d.jpg -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -r 30 -an -movflags +faststart $2/one-of-one-ad.mp4
ffmpeg -v error -y -i $2/one-of-one-ad.mp4 -vf "scale=-2:1350,pad=1080:1350:(ow-iw)/2:0:color=0xF2A7C3" -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -r 30 -an -movflags +faststart $2/one-of-one-ad-4x5.mp4
ffmpeg -v error -y -i $1/0000.jpg -q:v 3 $2/one-of-one-ad.jpg
