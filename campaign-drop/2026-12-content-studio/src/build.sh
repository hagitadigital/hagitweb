#!/usr/bin/env bash
# Builds the CONTENT-DEC26 ads. Source videos are Hagit's own footage and are NOT in the repo:
#   HAGIT = CONTENT-STUDIO-hagit-v2-9x16.mp4 (38s, voice)   FILM = content-studio/studio-film.mp4 (silent)
# Usage: HAGIT=/path/hagit.mp4 FILM=/path/film.mp4 ./build.sh
set -euo pipefail
cd "$(dirname "$0")/.."
: "${HAGIT:?}" "${FILM:?}"
ENC="-c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -r 30 -movflags +faststart"
CARD=3
# end card clips (silent stereo track so concat works with the voice clip)
for f in 9x16 4x5; do
  ffmpeg -v error -y -loop 1 -t $CARD -i src/card-$f.png -f lavfi -t $CARD -i anullsrc=r=48000:cl=stereo \
    -vf "fade=in:st=0:d=0.35" $ENC -c:a aac -b:a 160k -shortest /tmp/card-$f.mp4
done
# A: Hagit, cut at 34.4s (after "המותג שלך כן.", before the comment CTA)
ffmpeg -v error -y -i "$HAGIT" -t 34.4 -vf "scale=1080:1920,fade=out:st=34.1:d=0.3" -af "afade=out:st=34.2:d=0.2,aresample=48000" $ENC -c:a aac -b:a 160k -ac 2 /tmp/a-body.mp4
ffmpeg -v error -y -i /tmp/a-body.mp4 -i /tmp/card-9x16.mp4 -filter_complex "[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]" -map "[v]" -map "[a]" $ENC -c:a aac -b:a 160k A-HAGIT-9x16.mp4
# 4:5 = the 9:16 video centred on a blurred copy of itself
ffmpeg -v error -y -i /tmp/a-body.mp4 -filter_complex "[0:v]split[b][f];[b]scale=1080:1350:force_original_aspect_ratio=increase,crop=1080:1350,boxblur=30:2,eq=brightness=-0.05[bg];[f]scale=-2:1350[fg];[bg][fg]overlay=(W-w)/2:0" $ENC -c:a aac -b:a 160k /tmp/a-body45.mp4
ffmpeg -v error -y -i /tmp/a-body45.mp4 -i /tmp/card-4x5.mp4 -filter_complex "[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]" -map "[v]" -map "[a]" $ENC -c:a aac -b:a 160k A-HAGIT-4x5.mp4
# B: studio film highlights (silent): hook, brand language, the week, post card, creation, "ELVÉA° לא קיים"
SEG="0:3.6 12:15 22:25 27:31 38.6:41.6 42.2:44.4"
i=0; list=""
for s in $SEG; do a=${s%:*}; b=${s#*:}
  ffmpeg -v error -y -ss $a -to $b -i "$FILM" -f lavfi -i anullsrc=r=48000:cl=stereo -vf "scale=1080:1920" -shortest $ENC -c:a aac -b:a 160k /tmp/b$i.mp4
  list="$list -i /tmp/b$i.mp4"; i=$((i+1)); done
n=$i; fc=""; for k in $(seq 0 $((n-1))); do fc="$fc[$k:v][$k:a]"; done
ffmpeg -v error -y $list -i /tmp/card-9x16.mp4 -filter_complex "${fc}[$n:v][$n:a]concat=n=$((n+1)):v=1:a=1[v][a]" -map "[v]" -map "[a]" $ENC -c:a aac -b:a 96k B-FILM-9x16.mp4
ffmpeg -v error -y -i B-FILM-9x16.mp4 -t $(python3 -c "import subprocess;d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','B-FILM-9x16.mp4']));print(round(d-$CARD,2))") \
  -filter_complex "[0:v]split[b][f];[b]scale=1080:1350:force_original_aspect_ratio=increase,crop=1080:1350,boxblur=30:2,eq=brightness=-0.05[bg];[f]scale=-2:1350[fg];[bg][fg]overlay=(W-w)/2:0" $ENC -c:a aac /tmp/b45.mp4
ffmpeg -v error -y -i /tmp/b45.mp4 -i /tmp/card-4x5.mp4 -filter_complex "[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]" -map "[v]" -map "[a]" $ENC -c:a aac -b:a 96k B-FILM-4x5.mp4
ls -la *.mp4
