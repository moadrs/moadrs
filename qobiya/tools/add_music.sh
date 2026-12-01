#!/bin/bash
# usage: add_music.sh in.mp4 music.mp3 out.mp4 [music_vol]
IN="$1"; M="$2"; OUT="$3"; V="${4:-0.35}"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN")
FO=$(python3 -c "print(max(0,$D-1.5))")
ffmpeg -nostdin -y -v error -i "$IN" -stream_loop -1 -i "$M" -filter_complex \
"[1:a]atrim=0:$D,asetpts=PTS-STARTPTS,volume=$V,afade=t=in:d=0.8,afade=t=out:st=$FO:d=1.5[m];[0:a]asplit=2[v][sc];[m][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[md];[v][md]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]" \
-map 0:v -map "[a]" -c:v copy -c:a aac -b:a 160k -movflags +faststart "$OUT"
