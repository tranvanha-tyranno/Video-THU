import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {bundle} from '@remotion/bundler';
import {openBrowser,selectComposition,renderStill,renderMedia} from '@remotion/renderer';
const project=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const root=path.resolve(project,'../../..'),batch=path.join(root,'videos/2026-11-24-samsung-kiem-tien/r06-stable-edit');
const args=process.argv.slice(2),mode=args[0]??'stills';
const opt=(k,d)=>{const i=args.indexOf(k);return i<0?d:args[i+1]};
const plan=JSON.parse(fs.readFileSync(path.join(batch,'timeline.json'),'utf8'));
if(plan.width!==1920||plan.height!==1080||plan.fps!==30)throw Error('Only 1920x1080p30');
const serveUrl=path.join(batch,'render-bundle');
if(!args.includes('--reuse-bundle'))await bundle({entryPoint:path.join(project,'src/samsung-stable-entry.tsx'),publicDir:path.join(batch,'render-public'),outDir:serveUrl,enableCaching:false});
const executable='C:/Users/tyranno/.cache/puppeteer/chrome-headless-shell/win64-155.0.8059.84/chrome-headless-shell-win64/chrome-headless-shell.exe';
const browser=await openBrowser('chrome',{browserExecutable:executable,logLevel:'error'});
try{
 const inputProps={plan,previewAudio:false},comp=await selectComposition({serveUrl,id:'SamsungEnergy',inputProps,puppeteerInstance:browser});
 const common={serveUrl,composition:comp,inputProps,puppeteerInstance:browser,browserExecutable:executable,logLevel:'error',offthreadVideoCacheSizeInBytes:512*1024*1024,offthreadVideoThreads:1};
 if(mode==='stills'){
  const frames=opt('--frames','93,94,187,188,233,278,279,324,1257,1349,1440,1633,1722,1811,2501,2502,2590,2698,2699,2792,2793,3423,3424,3937,3938,5883,5884,6701,6702,6784,6785').split(',').map(Number);
  for(const frame of frames){await renderStill({...common,frame,scale:1,imageFormat:'jpeg',output:path.join(batch,'qa',`native-${String(frame).padStart(6,'0')}.jpg`)});}
  console.log('STILLS',frames.length);
 }else{
  const first=Number(opt('--from','0')),last=Number(opt('--to',String(plan.durationFrames-1))),name=opt('--name','Samsung-stable-picture');let tick=0;const start=Date.now();
  await renderMedia({...common,frameRange:[first,last],codec:'h264',outputLocation:path.join(batch,'renders',name+'.mp4'),concurrency:Number(opt('--concurrency','3')),crf:18,x264Preset:'fast',muted:true,pixelFormat:'yuv420p',onProgress:({progress,renderedFrames})=>{if(Date.now()-tick>15000){tick=Date.now();console.log(name,(progress*100).toFixed(1)+'%',renderedFrames)}}});
  fs.writeFileSync(path.join(batch,'qa',name+'-benchmark.json'),JSON.stringify({wallSeconds:(Date.now()-start)/1000,frameRange:[first,last]},null,2));
 }
}finally{await browser.close({silent:true})}
