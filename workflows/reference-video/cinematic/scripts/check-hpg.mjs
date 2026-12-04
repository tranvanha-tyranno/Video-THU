import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {bundle} from '@remotion/bundler';
import {openBrowser,selectComposition,renderStill,renderMedia} from '@remotion/renderer';
const project=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const batch=path.resolve(project,'../../../videos/2026-11-25-hoa-phat/r01'),qa=path.join(batch,'qa'),pub=path.join(batch,'public');
const timeline=JSON.parse(fs.readFileSync(path.join(batch,'timeline.json')));
fs.mkdirSync(qa,{recursive:true});
for(const asset of new Set(['hpg-r01/mix.wav','hpg-r01/port.jpg','hpg-r01/issuer.png','hpg-r01/market.png','samsung-energy/fonts/BeVietnamPro-Bold.ttf','vingroup-upgrade/media/document-closeup-7646681-12s.mp4',...timeline.map(s=>'samsung-energy/owl/'+s.pose+'.png')])){
 const target=path.join(pub,asset); fs.mkdirSync(path.dirname(target),{recursive:true});fs.copyFileSync(path.join(project,'public',asset),target);
}
const url=await bundle({entryPoint:path.join(project,'src/hpg-entry.tsx'),outDir:path.join(batch,'bundle'),publicDir:pub});
const exe=process.env.CHROME_BIN??'C:/Users/tyranno/.cache/puppeteer/chrome-headless-shell/win64-155.0.8059.84/chrome-headless-shell-win64/chrome-headless-shell.exe';
const browser=await openBrowser('chrome',{browserExecutable:exe});
try{
 const comp=await selectComposition({serveUrl:url,id:'HoaPhat',puppeteerInstance:browser});
 const opts={serveUrl:url,composition:comp,puppeteerInstance:browser,browserExecutable:exe,logLevel:'error'};
 for (const s of timeline) await renderStill({...opts,frame:s.fromFrame+Math.round(s.frames*.7),imageFormat:'jpeg',output:path.join(qa,s.id+'.jpg')});
 for(const [name,ids] of [['open',['hook']],['middle',['sale','cost']],['end',['bye']]]){
  const beats=timeline.filter(s=>ids.includes(s.id));const last=beats.at(-1);
  await renderMedia({...opts,frameRange:[beats[0].fromFrame,last.fromFrame+last.frames-1],scale:.5,codec:'h264',concurrency:4,outputLocation:path.join(qa,name+'-check.mp4')});
 }
}finally{await browser.close({silent:true})}
