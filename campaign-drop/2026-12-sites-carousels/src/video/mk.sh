D=${D:-campaign-drop/2026-12-sites-carousels}; R=${R:-/tmp/rec}  # R: rec/<id>/ frames from rec.js + the m*.png masks
hero(){
 ffmpeg -v error -y -loop 1 -framerate 30 -i $D/a-hero-lab/a-0$1.png -f concat -safe 0 -i $R/rec/$2/list.txt -loop 1 -i $R/m470.png -f lavfi -i anullsrc=r=44100:cl=stereo \
 -filter_complex "[1:v]fps=30,crop=500:1040:100:100,scale=470:978,format=rgba[v];[2:v]format=gray[m];[v][m]alphamerge[vm];[0:v][vm]overlay=70:170:eof_action=repeat,format=yuv420p[o]" \
 -map "[o]" -map 3:a -t $3 -r 30 -c:v libx264 -crf 17 -preset slow -profile:v high -pix_fmt yuv420p -c:a aac -b:a 64k -movflags +faststart $D/a-hero-lab/a-0$1.mp4
}
hero 3 h02 8; hero 4 h03 6.5; hero 5 h01 6.5; hero 6 h05 6.5; hero 7 h06 6.5
A=0.15708
ffmpeg -v error -y -loop 1 -framerate 30 -i $D/a-hero-lab/a-01.png \
 -f concat -safe 0 -i $R/rec/h03/list.txt -f concat -safe 0 -i $R/rec/h05/list.txt -f concat -safe 0 -i $R/rec/h01/list.txt \
 -loop 1 -i $R/m300.png -loop 1 -i $R/m318.png -f lavfi -i anullsrc=r=44100:cl=stereo -filter_complex "
[4:v]format=gray,split[m1][m2];
[1:v]fps=30,trim=start=0.3,setpts=PTS-STARTPTS,crop=500:1040:100:100,scale=300:624,format=rgba[r0];[r0][m1]alphamerge,rotate=$A:ow=rotw($A):oh=roth($A):c=none[r];
[2:v]fps=30,tpad=start_duration=1.1:start_mode=clone,crop=500:1040:100:100,scale=300:624,format=rgba[l0];[l0][m2]alphamerge,rotate=-$A:ow=rotw($A):oh=roth($A):c=none[l];
[3:v]fps=30,tpad=start_duration=0.4:start_mode=clone,crop=500:1040:100:100,scale=318:662,format=rgba[c0];[5:v]format=gray[m3];[c0][m3]alphamerge[c];
[0:v][r]overlay=x=790-overlay_w/2:y=887-overlay_h/2:eof_action=repeat[s1];
[s1][l]overlay=x=290-overlay_w/2:y=887-overlay_h/2:eof_action=repeat[s2];
[s2][c]overlay=381:505:eof_action=repeat,format=yuv420p[o]" \
 -map "[o]" -map 6:a -t 6 -r 30 -c:v libx264 -crf 17 -preset slow -profile:v high -pix_fmt yuv420p -c:a aac -b:a 64k -movflags +faststart $D/a-hero-lab/a-01.mp4
