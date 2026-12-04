import fs from'node:fs';import path from'node:path';import{fileURLToPath}from'node:url';
import{bundle}from'@remotion/bundler';import{openBrowser,selectComposition,renderStill,renderMedia}from'@remotion/renderer';
const project=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),root=path.resolve(project,'../../..'),batch=path.join(root,'videos/2026-11-23-vingroup-75-ty/r09-documentary-film'),args=process.argv.slice(2),mode=args[0]??'stills';
if(args.includes('--square')||args.includes('--vertical'))throw Error('Only16:9 horizontal is authorized.');
const opt=(k,d)=>{const i=args.indexOf(k);return i<0?d:args[i+1]};
const plan=JSON.parse(fs.readFileSync(path.join(batch,'timeline.json'),'utf8')),output=path.join(batch,'renders',opt('--output-name','')),serveUrl=path.join(batch,opt('--bundle-name','render-bundle'));fs.mkdirSync(output,{recursive:true});
if(!args.includes('--reuse-bundle')){const publicDir=path.join(batch,opt('--bundle-name','render-bundle')+'-public');fs.mkdirSync(publicDir,{recursive:true});fs.cpSync(path.join(project,'public/vingroup-documentary-film'),path.join(publicDir,'vingroup-documentary-film'),{recursive:true});await bundle({entryPoint:path.join(project,'src/vingroup-documentary-entry.tsx'),publicDir,outDir:serveUrl,enableCaching:false});}
const executable='C:/Users/tyranno/.cache/puppeteer/chrome-headless-shell/win64-155.0.8059.84/chrome-headless-shell-win64/chrome-headless-shell.exe';
const browser=await openBrowser('chrome',{browserExecutable:executable,logLevel:'error'});
try{
  const props={plan,previewAudio:mode==='proof'},comp=await selectComposition({serveUrl,id:'VingroupDocumentary',inputProps:props,puppeteerInstance:browser});
  const common={serveUrl,composition:comp,inputProps:props,puppeteerInstance:browser,browserExecutable:executable,logLevel:'error'};
  const ids=opt('--scenes','').split(',').filter(Boolean),scenes=ids.length?plan.scenes.filter(s=>ids.includes(s.id)):plan.scenes;
  if(mode==='stills'){
    const explicit=opt('--times','').split(',').filter(Boolean).map(Number);
    for(const s of scenes){for(const value of explicit.length?explicit:[.08,.3,.55,.8,.96])await renderStill({...common,frame:Math.min(plan.durationFrames-1,Math.round((s.start+(explicit.length?value:s.duration*value))*30)),output:path.join(output,`${s.id}-${explicit.length?'t':''}${value}.jpg`),scale:.6,imageFormat:'jpeg'});process.stdout.write('STILLS '+s.id+'\n')}
  }else{
    for(const s of mode==='proof'||mode==='repair'?scenes:[null]){
      const range=s?[Math.round(s.start*30),Math.round((s.start+s.duration)*30)-1]:undefined,name=s?(mode==='repair'?'repair-':'proof-')+s.id:'picture-full';let last=0;const started=Date.now();
      await renderMedia({...common,...(range?{frameRange:range}:{}),codec:'h264',outputLocation:path.join(output,name+'.mp4'),scale:mode==='proof'?.6:1,concurrency:Number(opt('--concurrency','4')),crf:18,pixelFormat:'yuv420p',muted:mode!=='proof',audioCodec:'aac',onProgress:({progress,renderedFrames})=>{if(Date.now()-last>15000){last=Date.now();process.stdout.write(`${mode} ${s?.id??''} ${(progress*100).toFixed(1)}% ${renderedFrames}frames\n`)}}});
      fs.writeFileSync(path.join(output,name+'-benchmark.json'),JSON.stringify({wallSeconds:(Date.now()-started)/1000,frames:range??[0,plan.durationFrames-1]},null,2));
    }
  }
}finally{await browser.close({silent:true})}
