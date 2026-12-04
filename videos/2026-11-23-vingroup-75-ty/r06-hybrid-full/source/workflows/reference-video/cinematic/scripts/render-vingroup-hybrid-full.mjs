import fs from 'node:fs';import path from 'node:path';import{fileURLToPath}from'node:url';
import{bundle}from'@remotion/bundler';import{openBrowser,selectComposition,renderStill,renderMedia}from'@remotion/renderer';
const project=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),root=path.resolve(project,'../../..'),batch=path.join(root,'videos/2026-11-23-vingroup-75-ty/r06-hybrid-full');
const args=process.argv.slice(2),mode=args[0]??'stills',square=args.includes('--square'),prefix=square?'square':'main';
const opt=(k,d)=>{const i=args.indexOf(k);return i<0?d:args[i+1]};
const plan=JSON.parse(fs.readFileSync(path.join(batch,'timeline.json'),'utf8')),output=path.join(batch,'renders');fs.mkdirSync(output,{recursive:true});
const bundleName=opt('--bundle-name','render-bundle');
const publicDir=path.join(batch,bundleName+'-public'),outDir=path.join(batch,bundleName);
if(!args.includes('--reuse-bundle')){fs.mkdirSync(path.join(publicDir,'vingroup-real'),{recursive:true});fs.mkdirSync(path.join(publicDir,'vingroup-hybrid-film'),{recursive:true});
 for(const a of JSON.parse(fs.readFileSync(path.join(batch,'render-assets.json'),'utf8')))fs.copyFileSync(path.join(project,'public/vingroup-real',a.file),path.join(publicDir,'vingroup-real',a.file));
 fs.copyFileSync(path.join(batch,'timeline.json'),path.join(publicDir,'vingroup-hybrid-film/timeline.json'));
 await bundle({entryPoint:path.join(project,'src/vingroup-hybrid-film-entry.tsx'),publicDir,outDir,enableCaching:false});}
const executable='C:/Users/tyranno/.cache/puppeteer/chrome-headless-shell/win64-155.0.8059.84/chrome-headless-shell-win64/chrome-headless-shell.exe',browser=await openBrowser('chrome',{browserExecutable:executable,logLevel:'error'});
try{
 const props={plan,square,previewAudio:mode==='proof'},comp=await selectComposition({serveUrl:outDir,id:square?'VingroupHybridFullSquare':'VingroupHybridFull',inputProps:props,puppeteerInstance:browser});
 const common={serveUrl:outDir,composition:comp,inputProps:props,puppeteerInstance:browser,browserExecutable:executable,logLevel:'error'};
 const selected=opt('--scenes','').split(',').filter(Boolean),scenes=selected.length?plan.scenes.filter(s=>selected.includes(s.id)):plan.scenes;
 if(mode==='compare'){
  const reference=path.join(root,'videos/2026-11-23-vingroup-75-ty/r05-hybrid-study/render-bundle'),refProps={plan,previewAudio:false};
  const refComp=await selectComposition({serveUrl:reference,id:'VingroupHybridStudy',inputProps:refProps,puppeteerInstance:browser});
  let offset=0;
  for(const s of plan.scenes.filter(s=>['u09','u19','u25'].includes(s.id))){for(const local of [30,Math.round(s.duration*15),Math.round(s.duration*30)-2]){
   await renderStill({...common,frame:Math.round(s.start*30)+local,output:path.join(output,`compare-full-${s.id}-${local}.png`),scale:.5,imageFormat:'png'});
   await renderStill({serveUrl:reference,composition:refComp,inputProps:refProps,puppeteerInstance:browser,frame:offset+local,output:path.join(output,`compare-approved-${s.id}-${local}.png`),scale:.5,imageFormat:'png',logLevel:'error'});
  }offset+=Math.round(s.duration*30)}
 }else if(mode==='stills'||mode==='seams'){
  const frames=mode==='seams'?scenes.slice(1).flatMap(s=>[-1,0,7].map(offset=>({id:s.id+'-'+offset,frame:Math.round(s.start*30)+offset}))):scenes.flatMap(s=>[.16,.42,.72,.91].map(t=>({id:s.id+'-'+t,frame:Math.round((s.start+s.duration*t)*30)})));
  for(const a of frames){await renderStill({...common,frame:a.frame,output:path.join(output,`${prefix}-${mode}-${a.id}.jpg`),scale:.5,imageFormat:'jpeg'});process.stdout.write(`STILL ${prefix} ${a.id}\n`)}
 }else{
  for(const s of mode==='proof'||mode==='repair'?scenes:[null]){
   const frameRange=s?[Math.round(s.start*30),Math.round((s.start+s.duration)*30)-1]:undefined,scale=mode==='draft'||mode==='proof'?.5:1;
   const name=s?`${mode==='repair'?'repair':'proof'}-${s.id}`:mode==='draft'?'draft':'picture-full';let last=0;const start=Date.now();
   await renderMedia({...common,...(frameRange?{frameRange}:{}),codec:'h264',outputLocation:path.join(output,`${prefix}-${name}.mp4`),scale,concurrency:Number(opt('--concurrency','3')),crf:18,pixelFormat:'yuv420p',muted:mode!=='proof',audioCodec:'aac',onProgress:({progress,renderedFrames})=>{if(Date.now()-last>15000){last=Date.now();process.stdout.write(`${mode} ${prefix} ${s?.id??''} ${(progress*100).toFixed(1)}% ${renderedFrames}frames\n`)}}});
   fs.writeFileSync(path.join(output,`${prefix}-${name}-benchmark.json`),JSON.stringify({wallSeconds:(Date.now()-start)/1000,scale,frameRange:frameRange??[0,plan.durationFrames-1]},null,2));
  }
 }
}finally{await browser.close({silent:true})}
