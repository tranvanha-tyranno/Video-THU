import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {bundle} from '@remotion/bundler';
import {openBrowser,selectComposition,renderStill,renderMedia} from '@remotion/renderer';
const project=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const root=path.resolve(project,'../../..'),batch=path.join(root,'videos/2026-11-24-samsung-kiem-tien/r02-energy');
const args=process.argv.slice(2),mode=args[0]??'stills';
if(args.some(a=>/square|vertical|1x1|9x16/.test(a)))throw Error('Only horizontal 16:9 is permitted.');
const opt=(k,d)=>{const i=args.indexOf(k);return i<0?d:args[i+1]};
const plan=JSON.parse(fs.readFileSync(path.join(batch,'timeline.json'),'utf8'));
if(plan.width!==1920||plan.height!==1080||plan.fps!==30)throw Error('Format mismatch');
const serveUrl=path.join(batch,opt('--bundle-name','render-bundle')),out=path.join(batch,'renders');fs.mkdirSync(out,{recursive:true});
if(!args.includes('--reuse-bundle')){const publicDir=path.join(batch,opt('--bundle-name','render-bundle')+'-public');fs.mkdirSync(publicDir,{recursive:true});fs.cpSync(path.join(project,'public/samsung-energy'),path.join(publicDir,'samsung-energy'),{recursive:true});await bundle({entryPoint:path.join(project,'src/samsung-energy-entry.tsx'),publicDir,outDir:serveUrl,enableCaching:false});}
const executable='C:/Users/tyranno/.cache/puppeteer/chrome-headless-shell/win64-155.0.8059.84/chrome-headless-shell-win64/chrome-headless-shell.exe';
const browser=await openBrowser('chrome',{browserExecutable:executable,logLevel:'error'});
try{
 const inputProps={plan,previewAudio:mode==='proof'},comp=await selectComposition({serveUrl,id:'SamsungEnergy',inputProps,puppeteerInstance:browser});
 const common={serveUrl,composition:comp,inputProps,puppeteerInstance:browser,browserExecutable:executable,logLevel:'error',offthreadVideoCacheSizeInBytes:512*1024*1024,offthreadVideoThreads:1};
 const ids=opt('--scenes','').split(',').filter(Boolean),scenes=ids.length?plan.scenes.filter(s=>ids.includes(s.id)):plan.scenes;
 if(mode==='action-stills'){
 for(const s of scenes){for(const q of s.shots.filter(q=>q.part===0)){for(const dt of [.1,.65,1.2,1.8]){if(dt>=q.phaseDuration)continue;const f=Math.round((s.start+q.phaseStart+dt)*30);await renderStill({...common,frame:f,scale:.7,imageFormat:'jpeg',output:path.join(out,`${s.id}-${q.view}-${dt}.jpg`)});} }process.stdout.write('ACTIONS '+s.id+'\n');}
 }else if(mode==='stills'){
  for(const s of scenes){for(const f of [.12,.42,.7,.92])await renderStill({...common,frame:Math.min(plan.durationFrames-1,Math.round((s.start+s.duration*f)*30)),scale:.7,imageFormat:'jpeg',output:path.join(out,s.id+'-'+f+'.jpg')});process.stdout.write('STILLS '+s.id+'\n');}
 }else{
  for(const s of mode==='proof'||mode==='repair'?scenes:[null]){
   const explicitStart=opt('--from',null),explicitEnd=opt('--to',null);const frameRange=explicitStart!==null?[Number(explicitStart),Number(explicitEnd)]:s?[Math.round(s.start*30),Math.round((s.start+s.duration)*30)-1]:undefined,name=explicitStart!==null?opt('--name','repair-range'):s?(mode==='repair'?'repair-':'proof-')+s.id:'Samsung-energy-picture-16x9';let last=0;const tick=Date.now();
   await renderMedia({...common,...(frameRange?{frameRange}:{}),codec:'h264',outputLocation:path.join(out,name+'.mp4'),scale:mode==='proof'?.7:1,concurrency:Number(opt('--concurrency','3')),crf:18,x264Preset:'fast',muted:mode!=='proof',pixelFormat:'yuv420p',onProgress:({progress,renderedFrames})=>{if(Date.now()-last>15000){last=Date.now();process.stdout.write(`${name} ${(progress*100).toFixed(1)}% ${renderedFrames} frames\n`)}}});
   fs.writeFileSync(path.join(out,name+'-benchmark.json'),JSON.stringify({wallSeconds:(Date.now()-tick)/1000,frameRange:frameRange??[0,plan.durationFrames-1]},null,2));
  }
 }
}finally{await browser.close({silent:true})}
