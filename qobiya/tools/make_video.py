"""Qobiya video builder.
usage: python3 make_video.py <spec.json> <lang> <out.mp4>
spec: {"label": "QOBIYA · EP. 02", "slides": [{"bg": "<key>", "red": bool, "it": [html, spoken], "fr": [html, spoken]}, ...]}
bg keys: zel, zelred, redbg, front, back, backfull, old_smile, old_morocco, old_front, atay, safi, trio
Voice: ElevenLabs SAEgqEoKAhh3ITNMHbOP, model eleven_v4 (darija written in Arabic).
"""
import json, subprocess, urllib.request, sys, os, re
SPEC, LANG, OUT = sys.argv[1], sys.argv[2], os.path.abspath(sys.argv[3])
VOICE, MODEL = "SAEgqEoKAhh3ITNMHbOP", "eleven_v4"
VOICES = {"me": VOICE, "driver": "VR6AewLTigWG4xSOukaG", "seller": "VR6AewLTigWG4xSOukaG", "zia": "XrExE9yKIg1WjnnlVkGX"}
TOOLS = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(TOOLS)
spec = json.load(open(SPEC))
W = os.path.join("/tmp", "qobiya_build_" + os.path.basename(SPEC).split(".")[0] + "_" + LANG)
os.makedirs(W, exist_ok=True); os.chdir(W)
def run(*a): subprocess.run(list(a), check=True)
def dur(f): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]))
slides = spec["slides"]; durs = []
for i, s in enumerate(slides):
    spoken = s[LANG][1]
    if spoken and os.environ.get("REUSE") and os.path.exists(f"r{i}.mp3"):
        run("ffmpeg","-y","-v","error","-i",f"r{i}.mp3","-af","silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse","-ar","44100","-ac","2",f"t{i}.wav")
        d = dur(f"t{i}.wav") + (1.4 if i == len(slides)-1 else 0.45) + 0.15
        run("ffmpeg","-y","-v","error","-i",f"t{i}.wav","-af",f"adelay=150|150,apad=whole_dur={d:.3f}",f"p{i}.wav")
    elif spoken:
        req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICES[s.get('voice','me')]}?output_format=mp3_44100_128",
            data=json.dumps(dict({"text": spoken, "model_id": MODEL}, **({"language_code": "ar"} if not re.search(r"[A-Za-zÀ-ÿ]", spoken) else {}))).encode(),
            headers={"xi-api-key": "dummy", "Content-Type": "application/json"})
        open(f"r{i}.mp3", "wb").write(urllib.request.urlopen(req).read())
        run("ffmpeg","-y","-v","error","-i",f"r{i}.mp3","-af","silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse","-ar","44100","-ac","2",f"t{i}.wav")
        d = dur(f"t{i}.wav") + (1.4 if i == len(slides)-1 else 0.45) + 0.15
        run("ffmpeg","-y","-v","error","-i",f"t{i}.wav","-af",f"adelay=150|150,apad=whole_dur={d:.3f}",f"p{i}.wav")
    else:
        d = s.get("hold", 1.6)
        run("ffmpeg","-y","-v","error","-f","lavfi","-i","anullsrc=r=44100:cl=stereo","-t",f"{d:.3f}",f"p{i}.wav")
    for k, fx in enumerate(s.get("sfx", [])):
        src = os.path.join(TOOLS, "sfx", fx["f"] + ".mp3"); ms = int(fx.get("at", 0) * 1000)
        run("ffmpeg","-y","-v","error","-i",f"p{i}.wav","-i",src,"-filter_complex",
            f"[1:a]volume={fx.get('vol',0.5)},adelay={ms}|{ms},atrim=0:{d:.3f}[f];[0:a][f]amix=inputs=2:duration=first:normalize=0[o]",
            "-map","[o]","-ar","44100","-ac","2",f"p{i}_m.wav")
        os.replace(f"p{i}_m.wav", f"p{i}.wav")
    durs.append(d)
open("a.txt","w").write("".join(f"file 'p{i}.wav'\n" for i in range(len(slides))))
run("ffmpeg","-y","-v","error","-f","concat","-safe","0","-i","a.txt","voice.wav")
D = os.path.join(ROOT, "design"); O = "/root/.claude/uploads/ab5ed6ef-a6eb-5b64-a124-f4410bb36e92/"
html = open(os.path.join(TOOLS, "slides_template.html")).read()
data = {"label": spec["label"], "design": "file://" + D, "mock": "file://" + os.path.join(ROOT, "mockup"), "old": "file://" + O, "fonts": "file://" + os.path.join(TOOLS, "fonts"),
        "slides": [{"bg": s["bg"], "red": s.get("red", False), "glasses": s.get("glasses", 0), "html": s[LANG][0], "tag": spec.get("tag", {"it":"La felpa, in darija.","fr":"Le sweat, en darija."})[LANG]} for s in slides], "n": len(slides)}
open("page.html","w").write(html.replace("__DATA__", json.dumps(data, ensure_ascii=False)).replace("__FONTS__", "file://" + os.path.join(TOOLS, "fonts") + "/fonts.css"))
open("r.js","w").write(f"""const {{ chromium }} = require('playwright');
(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1080,height:1920}}}});
await p.goto('file://{W}/page.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(900);
for(let i=0;i<{len(slides)};i++){{await p.locator('#b'+i).screenshot({{path:`b${{i}}.png`}});await p.locator('#t'+i).screenshot({{path:`tx${{i}}.png`,omitBackground:true}});}}
await b.close();}})();""")
run("node", "r.js")
clips = []
for i, x in enumerate(durs):
    fr = int(round(x*30)); out = f"c{i}.mp4"
    z = f"zoompan=z='1+0.10*on/{fr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={fr}:s=1080x1920:fps=30"
    tx = slides[i].get("taxi")
    TAXI = os.path.join(TOOLS, "taxi.png")
    if tx:
        if tx == "pass": xe = f"-760+(1900*t/{x:.3f})"
        elif tx == "stop": xe = "if(lt(t,1.1),-760+980*(1-pow(1-t/1.1,3)),220)"
        elif tx == "leave": xe = "if(lt(t,0.5),220,220+1300*pow((t-0.5)/1.2,2))"
        else: xe = "220"
        fc = f"[0:v]scale=2160:3840,{z}[bg];[2:v]format=rgba[tc];[bg][tc]overlay=x='{xe}':y=1270:eval=frame[bt];[1:v]format=rgba,fade=t=in:st=0:d=0.18:alpha=1[tx];[bt][tx]overlay=0:0,format=yuv420p[v]"
        run("ffmpeg","-y","-v","error","-loop","1","-i",f"b{i}.png","-loop","1","-i",f"tx{i}.png","-loop","1","-i",TAXI,"-filter_complex",fc,"-map","[v]","-frames:v",str(fr),"-c:v","libx264","-crf","19","-preset","fast",out)
    else:
        fc = f"[0:v]scale=2160:3840,{z}[bg];[1:v]format=rgba,fade=t=in:st=0:d=0.18:alpha=1[tx];[bg][tx]overlay=0:0,format=yuv420p[v]"
        run("ffmpeg","-y","-v","error","-loop","1","-i",f"b{i}.png","-loop","1","-i",f"tx{i}.png","-filter_complex",fc,"-map","[v]","-frames:v",str(fr),"-c:v","libx264","-crf","19","-preset","fast",out)
    clips.append(out)
open("c.txt","w").write("".join(f"file '{c}'\n" for c in clips))
run("ffmpeg","-y","-v","error","-f","concat","-safe","0","-i","c.txt","-i","voice.wav","-c:v","copy","-c:a","aac","-b:a","160k","-shortest","-movflags","+faststart",OUT)
print(json.dumps({"out": OUT, "dur": round(sum(durs),2), "starts": [round(sum(durs[:k]),2) for k in range(len(durs))], "workdir": W}))
