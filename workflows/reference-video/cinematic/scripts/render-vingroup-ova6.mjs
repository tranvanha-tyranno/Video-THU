import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {bundle} from '@remotion/bundler';
import {openBrowser, renderMedia, renderStill, selectComposition} from '@remotion/renderer';

const project=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const root=path.resolve(project,'../../..');
const batch=path.join(root,'videos/2026-11-23-vingroup-75-ty');
const plan=JSON.parse(fs.readFileSync(path.join(batch,'timeline.json'),'utf8'));
const stage=process.argv[2]??'proof';
const browserExecutable='C:/Users/tyranno/.cache/puppeteer/chrome-headless-shell/win64-155.0.8059.84/chrome-headless-shell-win64/chrome-headless-shell.exe';
const serveUrl=await bundle({entryPoint:path.join(project,'src/vingroup-ova6-entry.tsx'),outDir:path.join(batch,'render-bundle'),enableCaching:false,publicDir:path.join(project,'public'),onProgress:()=>{}});
const browser=await openBrowser('chrome',{browserExecutable});
const inputProps={plan,previewAudio:false};
const composition=await selectComposition({serveUrl,id:'VingroupOVA6',inputProps,puppeteerInstance:browser});
const common={serveUrl,composition,inputProps,puppeteerInstance:browser,browserExecutable,logLevel:'error'};
try{
 if(stage==='proof'){
  fs.mkdirSync(path.join(batch,'qa/stills'),{recursive:true});
  for(const s of plan.scenes){
   await renderStill({...common,frame:s.fromFrame+Math.floor(s.durationFrames*.7),output:path.join(batch,`qa/stills/${s.id}.png`),scale:.65,imageFormat:'png'});
   process.stdout.write(`STILL ${s.id}\n`);
  }
  for(const id of ['01','21','35']){
   const s=plan.scenes.find(x=>x.id===id);
   const start=Date.now();
   await renderMedia({...common,codec:'h264',outputLocation:path.join(batch,`qa/motion-${id}.mp4`),frameRange:[s.fromFrame,s.fromFrame+s.durationFrames-1],scale:.5,concurrency:2,crf:20,muted:true});
   process.stdout.write(`PROOF ${id} ${s.durationFrames/30}s ${((Date.now()-start)/1000).toFixed(1)}s wall\n`);
  }
 } else if(stage==='patch'){
  const ids=process.argv[3]?process.argv[3].split(','):['02','13','14','20','23','25','26','35'];
  fs.mkdirSync(path.join(batch,'renders/patch'),{recursive:true});
  for(const id of ids){
   const s=plan.scenes.find(x=>x.id===id);
   await renderMedia({...common,codec:'h264',outputLocation:path.join(batch,`renders/patch/${id}.mp4`),frameRange:[s.fromFrame,s.fromFrame+s.durationFrames-1],concurrency:3,crf:18,muted:true,pixelFormat:'yuv420p'});
   await renderStill({...common,frame:s.fromFrame+Math.floor(s.durationFrames*.8),output:path.join(batch,`qa/repair-${id}.png`),imageFormat:'png'});
   process.stdout.write(`PATCH ${id} ${s.durationFrames} frames\n`);
  }
  fs.writeFileSync(path.join(batch,process.argv[3]?'qa/repair-render-extra.json':'qa/repair-render.json'),JSON.stringify({ids,reason:'City overlay top-safe baseline; net borrowing labelled on incoming direction.',audioChanged:false,timingChanged:false},null,2));
 } else if(stage==='final'){
  const start=Date.now();let last=0;
  await renderMedia({...common,codec:'h264',outputLocation:path.join(batch,'renders/picture-1080p.mp4'),concurrency:3,crf:18,muted:true,pixelFormat:'yuv420p',onProgress:({renderedFrames,progress})=>{
   if(Date.now()-last>15000){last=Date.now();process.stdout.write(`RENDER ${renderedFrames}/${plan.durationFrames} ${(progress*100).toFixed(1)}% wall ${((Date.now()-start)/1000).toFixed(0)}s\n`);}
  }});
  fs.writeFileSync(path.join(batch,'qa/render-benchmark.json'),JSON.stringify({frames:plan.durationFrames,fps:30,width:1920,height:1080,wallSeconds:(Date.now()-start)/1000,concurrency:3,crf:18},null,2));
  process.stdout.write('PICTURE_RENDER_COMPLETE\n');
 } else throw new Error('Unknown stage '+stage);
}finally{await browser.close({silent:true});}
