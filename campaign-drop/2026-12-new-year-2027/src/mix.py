# edit the track to the picture and duck it under the narration: writes mix.wav
# drop 1 (10.55s) = out of the whirlpool, drop 2 (62.73s) = the 2027 letters, last chord (94.06s) = the logo opens
import subprocess
DUR=46.2;B=60/92;SP=1.015
s0=4.59;j1=10.55+30*B;j2=j1+32*B;h=62.73+12*B;fin=94.06;x=.03
f=(f"[0:a]atrim={s0}:{j1+x},asetpts=PTS-STARTPTS[a];[0:a]atrim={j2}:{h-.02},asetpts=PTS-STARTPTS[b];[0:a]atrim={fin-.02-x},asetpts=PTS-STARTPTS[c];"
 f"[a][b]acrossfade=d={x}[ab];[ab][c]acrossfade=d={x}[m];[m]atempo={SP},aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.08,afade=t=out:st={DUR-.7}:d=0.7,volume=-5dB,equalizer=f=2200:t=q:w=1:g=-2.5[mu];"
 f"[1:a]aresample=48000,aformat=channel_layouts=stereo,asplit[v][k];[mu][k]sidechaincompress=threshold=0.03:ratio=5:attack=60:release=450:makeup=1[d];[v][d]amix=inputs=2:normalize=0,apad=whole_dur={DUR},volume=2dB,alimiter=limit=0.84:level=0[o]")
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','music.mp3','-i','vo-timed.wav','-filter_complex',f,'-map','[o]','-t',str(DUR),'mix.wav'],check=True)
print('drop1',round((10.55-s0)/SP,2),'drop2',round((62.73-s0-32*B)/SP,2),'final',round((h-s0-32*B)/SP,2))
