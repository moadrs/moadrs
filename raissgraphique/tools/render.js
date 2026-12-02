const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:2200,height:1200}});
await p.goto('file://'+path.resolve(__dirname,'brand.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
const out=path.resolve(__dirname,'..','brand');
for(const id of ['logo_light','logo_dark','logo_cream','pfp','gig_web','gig_social','gig_manager'])
 await p.locator('#'+id).screenshot({path:path.join(out,id+'.png')});
await b.close();})();
