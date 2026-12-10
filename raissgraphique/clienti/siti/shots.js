// node shots.js -> <slug>/desktop.png, mobile.png, ../bozze/<slug>_sito.png
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
const slugs=['cremeria_fontana','pianbosco','pizzelia','pizzoteca','numero8'];
(async()=>{const b=await chromium.launch();
for(const s of slugs){const f='file://'+path.resolve(__dirname,s,'index.html');
 let p=await b.newPage({viewport:{width:1440,height:900}});await p.goto(f);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 await p.screenshot({path:path.join(__dirname,s,'desktop.png')});await p.close();
 p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});await p.goto(f);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 await p.screenshot({path:path.join(__dirname,s,'mobile.png')});await p.close();
 const bg=fs.readFileSync(path.join(__dirname,s,'index.html'),'utf8').match(/body\{background:(#[0-9A-Fa-f]+)/)[1];
 p=await b.newPage({viewport:{width:1600,height:1000}});
 await p.setContent(`<body style="margin:0;width:1600px;height:1000px;background:#1b1b1b;position:relative;overflow:hidden;font-family:sans-serif">
 <div style="position:absolute;left:50px;top:70px;width:1180px;border-radius:14px;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.6);background:#e9e9e9">
  <div style="height:36px;display:flex;align-items:center;gap:8px;padding-left:14px"><i style="width:12px;height:12px;border-radius:50%;background:#ff5f57"></i><i style="width:12px;height:12px;border-radius:50%;background:#febc2e"></i><i style="width:12px;height:12px;border-radius:50%;background:#28c840"></i></div>
  <img src="data:image/png;base64,${fs.readFileSync(path.join(__dirname,s,'desktop.png')).toString('base64')}" style="width:1180px;display:block"></div>
 <div style="position:absolute;right:60px;top:150px;width:330px;border:10px solid #000;border-radius:44px;overflow:hidden;box-shadow:0 30px 80px rgba(0,0,0,.7);background:${bg}">
  <img src="data:image/png;base64,${fs.readFileSync(path.join(__dirname,s,'mobile.png')).toString('base64')}" style="width:310px;display:block"></div></body>`);
 await p.waitForTimeout(300);await p.screenshot({path:path.join(__dirname,'..','bozze',s+'_sito.png')});await p.close();}
await b.close();})();
