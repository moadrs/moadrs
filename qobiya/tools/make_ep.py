import json, subprocess, urllib.request, sys, os
# usage: make_ep.py <voice_id> <lang:it|fr> <out.mp4>
VOICE, LANG, OUT = sys.argv[1], sys.argv[2], os.path.abspath(sys.argv[3])
BASE = os.path.dirname(os.path.abspath(__file__))
W = os.path.join(BASE, f"build_{LANG}"); os.makedirs(W, exist_ok=True); os.chdir(W)
LINES = {
 "fr": [("J'ai lancé une marque<br>de sweats.","J'ai lancé une marque de sweats."),
  ("Des machines. Du stock.<br>Un comptable.","J'ai acheté des machines. Du stock. Un comptable. Tout."),
  ("J'ai vendu seulement<br>à ma famille.","J'ai vendu seulement à ma famille."),
  ("J'ai perdu<br><b>8 000 €</b>","J'ai perdu huit mille euros."),
  ("Le problème, c'était pas<br>les dessins.","Le problème, c'était pas les dessins."),
  ("C'est qu'ils ne parlaient<br>pas <b>de nous.</b>","C'est qu'ils ne parlaient pas de nous."),
  ("Alors je recommence.<br><span class='ar'>بالدارجة</span>","Alors je recommence. En darija."),
  ("Sans dépenser un euro<br>tant que je ne sais pas<br>si ça vous plaît.","Sans dépenser un euro, tant que je ne sais pas si ça vous plaît."),
  ("LOGO","Qobiya. Le sweat, en darija."),
  ("Écris <b style='font-size:150px'>DROP</b><br>en DM<br><small>→ liste d'attente · 45 € au lieu de 55 €</small>","Écris DROP en DM pour rejoindre la liste."),
  ("<span class='ar' style='font-size:210px'>ماشي مشكل</span><br><small>machi mochkil</small>","ماشي مشكل")],
 "it": [("Ho aperto un brand<br>di felpe.","Ho aperto un brand di felpe."),
  ("Macchinari. Magazzino.<br>Commercialista.","Ho comprato macchinari. Magazzino. Commercialista. Tutto."),
  ("Ho venduto solo<br>alla mia famiglia.","Ho venduto solo alla mia famiglia."),
  ("Ho perso<br><b>8.000 €</b>","Ho perso ottomila euro."),
  ("Il problema non erano<br>i disegni.","Il problema non erano i disegni."),
  ("Era che non parlavano<br><b>di noi.</b>","Era che non parlavano di noi."),
  ("Ora ci riprovo.<br><span class='ar'>بالدارجة</span>","Ora ci riprovo. In dàrigia."),
  ("Senza spendere un euro<br>finché non so<br>se vi piace.","Senza spendere un euro, finché non so se vi piace."),
  ("LOGO","Qobiya. La felpa, in dàrigia."),
  ("Scrivi <b style='font-size:150px'>DROP</b><br>in DM<br><small>→ lista d'attesa · 45 € invece di 55 €</small>","Scrivi DROP in DM per entrare nella lista."),
  ("<span class='ar' style='font-size:210px'>ماشي مشكل</span><br><small>machi mochkil</small>","ماشي مشكل")],
}[LANG]
def run(*a): subprocess.run(list(a), check=True)
def dur(f): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]))
durs=[]
for i,(_,t) in enumerate(LINES):
    req=urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}?output_format=mp3_44100_128",
      data=json.dumps({"text":t,"model_id":"eleven_v4"}).encode(),headers={"xi-api-key":"dummy","Content-Type":"application/json"})
    open(f"r{i}.mp3","wb").write(urllib.request.urlopen(req).read())
    run("ffmpeg","-y","-v","error","-i",f"r{i}.mp3","-af","silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse","-ar","44100","-ac","2",f"t{i}.wav")
    d=dur(f"t{i}.wav")+(1.5 if i==len(LINES)-1 else 0.4)+0.15; durs.append(d)
    run("ffmpeg","-y","-v","error","-i",f"t{i}.wav","-af",f"adelay=150|150,apad=whole_dur={d:.3f}",f"p{i}.wav")
open("a.txt","w").write("".join(f"file 'p{i}.wav'\n" for i in range(len(LINES))))
run("ffmpeg","-y","-v","error","-f","concat","-safe","0","-i","a.txt","voice.wav")
data={"lines":[l[0] for l in LINES],"durs":durs}
s=open(os.path.join(BASE,"v3","layers.html")).read()
if LANG=="fr": s=s.replace("La felpa, in darija.","Le sweat, en darija.")
open(os.path.join(BASE,"v3",f"layers_{LANG}.html"),"w").write(s.replace("DATA.lines","("+json.dumps(data,ensure_ascii=False)+").lines"))
js=f"""const {{ chromium }} = require('playwright');
(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1080,height:1920}}}});
await p.goto('file://{BASE}/v3/layers_{LANG}.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
for(let i=0;i<{len(LINES)};i++){{await p.locator('#b'+i).screenshot({{path:`b${{i}}.png`}});await p.locator('#t'+i).screenshot({{path:`tx${{i}}.png`,omitBackground:true}});}}
await b.close();}})();"""
open("r.js","w").write(js); run("node","r.js")
clips=[]
for i,x in enumerate(durs):
    fr=int(round(x*30)); out=f"c{i}.mp4"
    z=f"zoompan=z='1+0.10*on/{fr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={fr}:s=1080x1920:fps=30"
    fc=f"[0:v]scale=2160:3840,{z}[bg];[1:v]format=rgba,fade=t=in:st=0:d=0.18:alpha=1[tx];[bg][tx]overlay=0:0,format=yuv420p[v]"
    run("ffmpeg","-y","-v","error","-loop","1","-i",f"b{i}.png","-loop","1","-i",f"tx{i}.png","-filter_complex",fc,"-map","[v]","-frames:v",str(fr),"-c:v","libx264","-crf","19","-preset","fast",out)
    clips.append(out)
open("c.txt","w").write("".join(f"file '{c}'\n" for c in clips))
run("ffmpeg","-y","-v","error","-f","concat","-safe","0","-i","c.txt","-i","voice.wav","-c:v","copy","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",OUT)
print(OUT, round(sum(durs),2), "thumb_ms", int((sum(durs[:3])+0.6)*1000))
