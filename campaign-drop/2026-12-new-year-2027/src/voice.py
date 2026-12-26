# cut the narration and place each phrase on the picture; writes vo-timed.wav + env.json
import subprocess,array,json
DUR=46.2
seg=[(0,1.78,.3),(1.78,3.6,2.08),(3.6,6.26,4.1),(6.26,10.1,7.05),(10.1,11.77,11.35),(11.77,13.25,15.5),(13.25,14.35,18.3),(14.35,15.75,20.2),(15.75,18.1,24.0),(18.1,20.1,26.6),(20.1,24.8,28.7),(24.8,27.6,34.4),(27.6,30.1,37.75),(30.1,31.76,41.05)]
n=len(seg)
f=''.join(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={b-a-.03}:d=0.03,adelay={int(T*1000)}[a{i}];" for i,(a,b,T) in enumerate(seg))
f+=''.join(f'[a{i}]' for i in range(n))+f'amix=inputs={n}:normalize=0,apad=whole_dur={DUR},loudnorm=I=-15:TP=-1.5,aresample=48000[o]'
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','vo.wav','-filter_complex',f,'-map','[o]','-t',str(DUR),'vo-timed.wav'],check=True)
r=array.array('h',subprocess.run(['ffmpeg','-loglevel','error','-i','vo-timed.wav','-ac','1','-ar','6000','-f','s16le','-'],capture_output=True).stdout)
e=[(sum(v*v for v in r[i:i+200])/200)**.5 for i in range(0,len(r),200)];m=max(e)
json.dump([round(v/m,3) for v in e],open('env.json','w'))
