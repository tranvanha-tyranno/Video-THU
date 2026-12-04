import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {bundle} from '@remotion/bundler';
import {openBrowser,selectComposition,renderStill,renderMedia} from '@remotion/renderer';
const project=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),root=path.resolve(project,'../../..');
const batch=path.join(root,'videos/2026-11-23-vingroup-75-ty/r05-hybrid-study');
fs.mkdirSync(batch,{recursive:true});
const args=process.argv.slice(2),mode=args[0]??'stills',square=args.includes('--square');
const plan=JSON.parse(fs.readFileSync(path.join(root,'videos/2026-11-23-vingroup-75-ty/r04/timeline.json'),'utf8'));
const renderPublic=path.join(batch,'render-public'),bundleDir=path.join(batch,'render-bundle');
if(!args.includes('--reuse-bundle')){
 const dest=path.join(renderPublic,'vingroup-real');fs.mkdirSync(dest,{recursive:true});
 for(const file of ['timeline.json','final-mix.wav','owl.png','BeVietnamPro-Bold.ttf','Baloo2-ExtraBold.ttf','calendar-b.mp4','build-b.mp4','build-c.mp4','handover.mp4','times-city.jpg','expense.png','paid.png'])fs.copyFileSync(path.join(project,'public/vingroup-real',file),path.join(dest,file));
 await bundle({entryPoint:path.join(project,'src/vingroup-hybrid-entry.tsx'),publicDir:renderPublic,outDir:bundleDir,enableCaching:false});
}
const executable='C:/Users/tyranno/.cache/puppeteer/chrome-headless-shell/win64-155.0.8059.84/chrome-headless-shell-win64/chrome-headless-shell.exe';
const browser=await openBrowser('chrome',{browserExecutable:executable,logLevel:'error'});
try{
 const props={plan,square,previewAudio:mode!=='stills'},id=square?'VingroupHybridStudySquare':'VingroupHybridStudy';
 const comp=await selectComposition({serveUrl:bundleDir,id,inputProps:props,puppeteerInstance:browser});
 const common={serveUrl:bundleDir,composition:comp,inputProps:props,puppeteerInstance:browser,browserExecutable:executable,logLevel:'error'};
 const output=path.join(batch,'renders');fs.mkdirSync(output,{recursive:true});
 const prefix=square?'square':'main';
 if(mode==='stills'){
  const offsets=[0,Math.round(plan.scenes.find(s=>s.id==='u09').duration*30),Math.round((plan.scenes.find(s=>s.id==='u09').duration+plan.scenes.find(s=>s.id==='u19').duration)*30)];
  const times=[[.6,1.6,4.5,5.7,7.7,9,12],[.5,2.6,5.4,6.8,8.9,11.2,14],[1,3.3,5.4,7.8,9.4,11.5,14.5]];
  for(let i=0;i<3;i++)for(const t of times[i])await renderStill({...common,frame:offsets[i]+Math.round(t*30),output:path.join(output,`${prefix}-${['u09','u19','u25'][i]}-${t}.jpg`),scale:.5,imageFormat:'jpeg'});
 }else{
  let last=0;const start=Date.now();
  await renderMedia({...common,codec:'h264',outputLocation:path.join(output,`${prefix}-hybrid-study.mp4`),scale:mode==='draft'?.5:1,concurrency:3,crf:18,pixelFormat:'yuv420p',audioCodec:'aac',onProgress:({progress,renderedFrames})=>{if(Date.now()-last>15000){last=Date.now();process.stdout.write(`${prefix} ${(progress*100).toFixed(1)}% ${renderedFrames}frames\n`)}}});
  fs.writeFileSync(path.join(output,`${prefix}-benchmark.json`),JSON.stringify({wallSeconds:(Date.now()-start)/1000,frames:comp.durationInFrames,scale:mode==='draft'?.5:1,sourceAudio:'r02 exact mix, selected intervals; no TTS/time stretch'},null,2));
 }
}finally{await browser.close({silent:true})}
