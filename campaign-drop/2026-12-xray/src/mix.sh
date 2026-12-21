#!/bin/bash
# usage: mix.sh silent.mp4 sfx.wav music.mp3 music_offset out.mp4
# Music bed under the sound design: "Runway Ready" (Hagit's own Suno track, also used in Meet Hagit).
# Offset 4.5s puts the track's lift (17s) on the zoom-out reveal (12.5s).
V=$1; SFX=$2; M=$3; OFF=$4; OUT=$5
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V")
FO=$(python3 -c "print(max(0,$DUR-1.4))")
ffmpeg -loglevel error -y -i "$V" -i "$SFX" -ss $OFF -i "$M" -filter_complex "
[2:a]atrim=0:$DUR,asetpts=PTS-STARTPTS,aformat=channel_layouts=stereo,volume=0.8,afade=t=in:d=0.25,afade=t=out:st=$FO:d=1.4[m];
[1:a]aformat=channel_layouts=stereo,volume=0.75[s];
[s][m]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -ar 48000 -t $DUR "$OUT"
