import path from 'node:path';import fs from 'node:fs';import {fileURLToPath} from 'node:url';
import {bundle} from '@remotion/bundler';import {openBrowser,selectComposition,renderMedia,renderStill} from '@remotion/renderer';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),b=path.resolve(root,'../../../videos/2026-11-25-hoa-phat/r03-long'),qa=path.join(b,'qa'),url=path.join(b,'bundle'),mode=process.argv[2]??'proof';
const tl=JSON.parse(fs.readFileSync(path.join(b,'timeline.json'),'utf8'));
await bundle({entryPoint:path.join(root,'src/hpg-long/entry.tsx'),publicDir:path.join(b,'public'),outDir:url});
const exe=process.env.CHROME_BIN??'C:/Users/tyranno/.cache/puppeteer/chrome-headless-shell/win64-155.0.8059.84/chrome-headless-shell-win64/chrome-headless-shell.exe';
const browser=await openBrowser('chrome',{browserExecutable:exe});
try{
const composition=await selectComposition({serveUrl:url,id:'HoaPhat-r03',puppeteerInstance:browser}),opts={serveUrl:url,composition,puppeteerInstance:browser,browserExecutable:exe,logLevel:'error',offthreadVideoThreads:1};
if(mode==='proof'){
 for(const s of tl)await renderStill({...opts,frame:s.fromFrame+Math.floor((s.photoFrames??s.frames)*.55),imageFormat:'jpeg',output:path.join(qa,'shot-'+s.id+'.jpg')});
 for(const [idx,offset] of [['ident',0],['sale',0],['bye',0]]){const s=tl.find(x=>x.id===idx);await renderMedia({...opts,frameRange:[s.fromFrame+offset,Math.min(17549,s.fromFrame+offset+Math.min(idx==='sale'?s.parts[3].fromFrame:145,230)-1)],scale:.5,codec:'h264',concurrency:5,outputLocation:path.join(qa,'proof-'+idx+'.mp4')});}
}else{
 let last=0;await renderMedia({...opts,codec:'h264',crf:19,x264Preset:'veryfast',imageFormat:'jpeg',jpegQuality:92,muted:true,concurrency:7,outputLocation:path.join(b,'picture.mp4'),onProgress:({renderedFrames,progress})=>{if(Date.now()-last>22000){last=Date.now();console.log(renderedFrames,Math.round(progress*100)+'%')}}});
}
}finally{await browser.close({silent:true})}
