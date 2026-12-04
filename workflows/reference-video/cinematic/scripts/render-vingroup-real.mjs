import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {bundle} from '@remotion/bundler';
import {openBrowser,renderStill,renderMedia,selectComposition} from '@remotion/renderer';
const project=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),root=path.resolve(project,'../../..'),batch=path.join(root,'videos/2026-11-23-vingroup-75-ty/r04');
const args=process.argv.slice(2),mode=args[0]??'still',format=args[1]??'main';
const opt=(name,fallback)=>{const i=args.indexOf(name);return i<0?fallback:args[i+1]};
const plan=JSON.parse(fs.readFileSync(path.join(batch,'timeline.json'),'utf8'));
const output=path.join(batch,'renders');fs.mkdirSync(output,{recursive:true});
const selected=args[2]&&!args[2].startsWith('--')?args[2].split(','):null;
const scenes=selected?selected.map(id=>{const s=plan.scenes.find(s=>s.id===id);if(!s)throw new Error(id);return s}):plan.scenes;
const publicRoot=path.join(batch,'render-public'),bundleDir=path.join(batch,'render-bundle');
let serveUrl;
if(args.includes('--reuse-bundle'))serveUrl=bundleDir;
else{fs.mkdirSync(publicRoot,{recursive:true});fs.cpSync(path.join(project,'public/vingroup-real'),path.join(publicRoot,'vingroup-real'),{recursive:true});serveUrl=await bundle({entryPoint:path.join(project,'src/vingroup-real-entry.tsx'),publicDir:publicRoot,outDir:bundleDir,enableCaching:false,onProgress:()=>{}})}
const browserExecutable='C:/Users/tyranno/.cache/puppeteer/chrome-headless-shell/win64-155.0.8059.84/chrome-headless-shell-win64/chrome-headless-shell.exe';
const browser=await openBrowser('chrome',{browserExecutable,logLevel:'error'});
try{
 const inputProps={plan,square:format==='square',previewAudio:false};
 const composition=await selectComposition({serveUrl,id:format==='square'?'VingroupRealSquare':'VingroupReal',inputProps,puppeteerInstance:browser});
 const common={serveUrl,composition,inputProps,puppeteerInstance:browser,browserExecutable,logLevel:'error'};
 if(['still','shots','seams'].includes(mode)){
  const frames=mode==='shots'?plan.shots.map(s=>({frame:Math.round((s.startFrame+s.endFrame-1)/2),name:s.id})):mode==='seams'?plan.shots.slice(1).map(s=>({frame:s.startFrame,name:s.id})):scenes.map(s=>({frame:Math.round((s.start+s.duration*.72)*30),name:s.id}));
  for(const f of frames){await renderStill({...common,frame:f.frame,output:path.join(output,`${format}-${mode}-${f.name}.jpg`),imageFormat:'jpeg',scale:mode==='shots'||mode==='seams'?.5:1});process.stdout.write(`STILL ${format} ${f.name}\n`)}
 }else{
  const concurrency=Number(opt('--concurrency','3')),scale=['draft','proof','review'].includes(mode)?.5:1;
  for(const s of mode==='proof'?scenes:[null]){
   const frameRange=s?[Math.round(s.start*30),Math.round((s.start+s.duration)*30)-1]:args.includes('--from-frame')?[Number(opt('--from-frame','0')),Number(opt('--to-frame',String(plan.durationFrames-1)))]:undefined;
   const start=Date.now();let last=0;
   await renderMedia({...common,codec:'h264',outputLocation:path.join(output,`${format}-${s?'proof-'+s.id:mode==='draft'?'draft':mode==='review'?'review':'picture-full'}.mp4`),...(frameRange?{frameRange}:{}),scale,concurrency,crf:18,muted:true,pixelFormat:'yuv420p',onProgress:({progress,renderedFrames})=>{if(Date.now()-last>15000){last=Date.now();process.stdout.write(`${mode} ${format} ${s?.id??''} ${(progress*100).toFixed(1)}% ${renderedFrames} frames\n`)}}});
   fs.writeFileSync(path.join(output,`${format}-${s?.id??mode}-benchmark.json`),JSON.stringify({wallSeconds:(Date.now()-start)/1000,scale,concurrency,frameRange:frameRange??[0,plan.durationFrames-1]},null,2));process.stdout.write(`RENDERED ${mode} ${format} ${s?.id??''}\n`);
  }
 }
}finally{await browser.close({silent:true})}
