import path from 'node:path';import fs from 'node:fs';import {fileURLToPath} from 'node:url';
import {bundle} from '@remotion/bundler';import {openBrowser,selectComposition,renderStill,renderMedia} from '@remotion/renderer';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),b=path.resolve(root,'../../../videos/2026-11-25-hoa-phat/r04-ova'),qa=path.join(b,'qa'),url=path.join(b,'bundle');
fs.mkdirSync(qa,{recursive:true});await bundle({entryPoint:path.join(root,'src/hpg-ova-proof/entry.tsx'),publicDir:path.join(b,'public'),outDir:url});
const exe='C:/Users/tyranno/.cache/puppeteer/chrome-headless-shell/win64-155.0.8059.84/chrome-headless-shell-win64/chrome-headless-shell.exe';
const browser=await openBrowser('chrome',{browserExecutable:exe});try{for(const id of ['MoDau','GiaoThep']){
const composition=await selectComposition({serveUrl:url,id,puppeteerInstance:browser}),opts={serveUrl:url,composition,puppeteerInstance:browser,browserExecutable:exe,logLevel:'error'};
if(process.argv[2]==='look'){for(const frame of (id==='MoDau'?[14,117,205,329,460,557,820,1148,1509,1780]:[31,135,254,415,569]))await renderStill({...opts,frame,imageFormat:'jpeg',output:path.join(qa,id+'-'+frame+'.jpg')});}
else{let last=0;await renderMedia({...opts,codec:'h264',crf:18,x264Preset:'veryfast',imageFormat:'jpeg',jpegQuality:94,muted:true,concurrency:7,outputLocation:path.join(b,id+'-picture.mp4'),onProgress:({renderedFrames})=>{if(Date.now()-last>20000){last=Date.now();console.log(id,renderedFrames)}}});}
}}finally{await browser.close({silent:true})}

