#!/bin/bash
# usage: mixmusic.sh video_in.mp4 vo.wav music.mp3 music_offset out.mp4
V=$1; VO=$2; M=$3; OFF=$4; OUT=$5
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$V")
FO=$(python3 -c "print(max(0,$DUR-1.6))")
ffmpeg -loglevel error -y -i "$V" -i "$VO" -ss $OFF -i "$M" -filter_complex "
[1:a]aformat=channel_layouts=stereo,asplit=2[vo][key];
[2:a]atrim=0:$DUR,asetpts=PTS-STARTPTS,aformat=channel_layouts=stereo,volume=0.32,afade=t=in:d=0.3,afade=t=out:st=$FO:d=1.6[m];
[m][key]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[md];
[vo][md]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -t $DUR "$OUT"
