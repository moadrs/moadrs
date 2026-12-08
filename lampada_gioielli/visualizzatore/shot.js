const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const srv=http.createServer((q,s)=>{const f=path.join(__dirname,decodeURIComponent(q.url.split('?')[0]));
 fs.readFile(f,(e,d)=>{if(e){s.writeHead(404);return s.end();}s.writeHead(200,{'Content-Type':f.endsWith('.js')?'text/javascript':f.endsWith('.html')?'text/html':'application/octet-stream'});s.end(d);});}).listen(8765);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const p=await b.newPage({viewport:{width:1600,height:1200}});p.on('console',m=>console.log('console:',m.text()));p.on('pageerror',e=>console.log('err',e.message));
 for(const [name,q] of JSON.parse(process.argv[2])){await p.goto('http://localhost:8765/index.html?'+q);await p.waitForFunction('window.done',null,{timeout:300000});
  await p.locator('canvas').screenshot({path:name});console.log('ok',name);}
 await b.close();srv.close();})();
