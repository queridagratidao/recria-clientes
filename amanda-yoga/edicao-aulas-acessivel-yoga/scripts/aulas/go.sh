# go.sh dir outname [skip_render]
set -e
cd $1
read SS TO TT TB <<<$(python3 -c "import cfg;print(cfg.SS,cfg.TO,cfg.TITLE.t0,cfg.BEN.t0)")
SEL=$(python3 -c "
import cfg
c=getattr(cfg,'CUTS',[])
print('+'.join(f'between(t,{a-cfg.SS:.3f},{b-cfg.SS:.3f})' for a,b in c) or '0')")
if [ -z "$3" ]; then
N=$(python3 -c "print(int(round(($TO-$SS)*30000/1001)))"); h=$((N/2))
S2=$(python3 -c "print($SS+$h*1001/30000)")
python3 /home/claude/aulas/run.py render $SS $h c1.mp4 > r1.log 2>&1 &
python3 /home/claude/aulas/run.py render $S2 $((N-h)) c2.mp4 > r2.log 2>&1
wait
printf "file 'c1.mp4'\nfile 'c2.mp4'\n" > list.txt
ffmpeg -nostdin -v error -y -f concat -safe 0 -i list.txt -c copy video_only.mp4
fi
SOM=/home/claude/recria-clientes/recursos-compartilhados/sons/som-digitacao-teclado.mp3
d1=$(python3 -c "print(int(($TT-$SS)*1000))"); d2=$(python3 -c "print(int(($TB-$SS)*1000))")
ffmpeg -nostdin -v error -y -i video_only.mp4 -ss $SS -t $(python3 -c "print($TO-$SS)") -i in.mp4 -i $SOM -filter_complex \
"[0:v]select='not($SEL)',setpts=N/(30000/1001)/TB[v];[2:a]atrim=0.44:3.44,asetpts=PTS-STARTPTS,afade=t=out:st=2.6:d=0.4,volume=1.6,aformat=sample_rates=48000:channel_layouts=stereo,asplit[x][y];[x]adelay=${d1}|${d1}[s1];[y]adelay=${d2}|${d2}[s2];[1:a]highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,aformat=sample_rates=48000:channel_layouts=stereo[vo];[vo][s1][s2]amix=inputs=3:duration=first:normalize=0,aselect='not($SEL)',asetpts=N/SR/TB[a]" \
 -map "[v]" -map "[a]" -c:v libx264 -preset veryfast -crf 23 -c:a aac -b:a 160k -movflags +faststart "$2"
echo FIM
