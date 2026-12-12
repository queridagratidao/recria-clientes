#!/bin/bash
# usage: mux_title.sh dir out.mp4 [t0=30] ; joins c*.mp4 and mixes typing sound at t0
d=$1; out=$2; t0=${3:-30}
cd $d
ls c*.mp4 | sort | sed "s/.*/file '&'/" > list.txt
ffmpeg -nostdin -v error -y -f concat -safe 0 -i list.txt -c copy video_only.mp4
ms=$(python3 -c "print(int($t0*1000))")
ffmpeg -nostdin -v error -y -i video_only.mp4 -i in.mp4 -i ${SOM:-/home/claude/recria-clientes/recursos-compartilhados/sons/som-digitacao-teclado.mp3} \
 -filter_complex "[2:a]atrim=0.44:3.44,asetpts=PTS-STARTPTS,afade=t=out:st=2.7:d=0.3,volume=0.8,aformat=channel_layouts=stereo,adelay=${ms}|${ms}[s];[1:a]aformat=channel_layouts=stereo[v];[v][s]amix=inputs=2:duration=first:normalize=0[a]" \
 -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 160k -movflags +faststart "$out"
