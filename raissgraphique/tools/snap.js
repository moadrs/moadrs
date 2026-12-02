// uso: node tools/snap.js <file.html> <selector> <out.png> [selector out.png ...]
const {chromium}=require('playwright');const path=require('path');
(async()=>{const [f,...rest]=process.argv.slice(2);const b=await chromium.launch();const p=await b.newPage({viewport:{width:1400,height:1400}});
await p.goto('file://'+path.resolve(f));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
for(let i=0;i<rest.length;i+=2)await p.locator(rest[i]).screenshot({path:rest[i+1]});await b.close();})();
