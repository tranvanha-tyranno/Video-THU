import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {bundle} from '@remotion/bundler';
import {openBrowser,selectComposition,renderMedia,renderStill} from '@remotion/renderer';
const project=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),b=path.resolve(project,'../../../videos/2026-11-24-samsung-kiem-tien/r07-atlas'),url=path.join(b,'bundle'),mode=process.argv[2],plan=JSON.parse(fs.readFileSync(path.join(b,'timeline.json')));
if(!process.argv.includes('--reuse'))await bundle({entryPoint:path.join(project,'src/samsung-atlas-entry.tsx'),publicDir:path.join(b,'public'),outDir:url});
const exe='C:/Users/tyranno/.cache/puppeteer/chrome-headless-shell/win64-155.0.8059.84/chrome-headless-shell-win64/chrome-headless-shell.exe',browser=await openBrowser('chrome',{browserExecutable:exe});
try{
const props={plan},comp=await selectComposition({serveUrl:url,id:'SamsungAtlas',inputProps:props,puppeteerInstance:browser}),base={serveUrl:url,composition:comp,inputProps:props,puppeteerInstance:browser,browserExecutable:exe,logLevel:'error',offthreadVideoThreads:1,offthreadVideoCacheSizeInBytes:512*1024*1024};
if(mode==='stills'){for(const frame of [0,181,237,334,475,653,836,1045,1372,1566,1763,2380,2460,2776,3281,3410,3903,4151,4430,4591,4777,5028,5114,5420,5800,6230,6558,7020])await renderStill({...base,frame,imageFormat:'jpeg',output:path.join(b,'qa',String(frame).padStart(5,'0')+'.jpg')});}
else {const ranges=mode==='proof'?[[171,339],[2312,2501],[4985,5160],[6960,7102]]:[[0,7102]];for(const [a,z] of ranges){let tick=0;await renderMedia({...base,frameRange:[a,z],scale:mode==='proof'?.5:1,outputLocation:path.join(b,'renders',mode==='proof'?'proof-'+a+'.mp4':'picture.mp4'),codec:'h264',crf:18,x264Preset:'fast',muted:true,concurrency:4,onProgress:({progress})=>{if(Date.now()-tick>20000){tick=Date.now();console.log(a,(progress*100).toFixed(1)+'%')}}})}}
}finally{await browser.close({silent:true})}
