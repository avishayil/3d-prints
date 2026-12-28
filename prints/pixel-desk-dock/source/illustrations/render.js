// Saves every illustration in scenes.html to ../../images. Needs: npm i playwright
// Usage: node render.js [name ...]      e.g. node render.js step1 check_a
const path=require('path'),{chromium}=require(process.env.PLAYWRIGHT||'playwright');
const root=path.resolve(__dirname,'../..'),three=process.env.THREE_DIR; // THREE_DIR: optional local copy of three 0.147.0
const all={};for(let i=1;i<9;i++)all['step'+i]=i;for(const k of 'abcd')all['check_'+k]=k;for(const k of ['r1','r2','r3','r4'])all['remove_'+k]=k;
(async()=>{const b=await chromium.launch({args:['--use-gl=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:1200,height:900}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.route('**/*',r=>{const u=new URL(r.request().url());
 if(u.host=='dock')return r.fulfill({path:path.join(root,u.pathname)});
 if(three&&u.href.includes('three@0.147.0/'))return r.fulfill({path:path.join(three,u.href.split('three@0.147.0/')[1])});return r.continue()});
await p.goto('http://dock/source/illustrations/scenes.html');await p.waitForTimeout(1500);
for(const n of process.argv.length>2?process.argv.slice(2):Object.keys(all)){await p.evaluate(i=>step(i),all[n]);await p.waitForTimeout(150);
 await p.screenshot({path:path.join(root,`images/steps/${n}.jpg`),type:'jpeg',quality:84})}
await b.close()})()
