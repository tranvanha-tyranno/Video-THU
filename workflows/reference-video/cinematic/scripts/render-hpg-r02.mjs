import path from 'node:path';
import fs from 'node:fs';
import {fileURLToPath} from 'node:url';
import {bundle} from '@remotion/bundler';
import {openBrowser,selectComposition,renderMedia} from '@remotion/renderer';
const cwd=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),b=path.resolve(cwd,'../../../videos/2026-11-25-hoa-phat/r02'),mode=process.argv[2]??'proof',qa=path.join(b,'qa'),url=path.join(b,'bundle');
fs.mkdirSync(qa,{recursive:true});
await bundle({entryPoint:path.join(cwd,'src/hpg-motion/entry.tsx'),publicDir:path.join(b,'public'),outDir:url});
const exe=process.env.CHROME_BIN??'C:/Users/tyranno/.cache/puppeteer/chrome-headless-shell/win64-155.0.8059.84/chrome-headless-shell-win64/chrome-headless-shell.exe';
const browser=await openBrowser('chrome',{browserExecutable:exe});
try{
 const comp=await selectComposition({serveUrl:url,id:'HoaPhat-r02',puppeteerInstance:browser}),tl=JSON.parse(fs.readFileSync(path.join(b,'timeline.json')));
 const run=async(name,scale,range)=>{let last=0;await renderMedia({serveUrl:url,composition:comp,puppeteerInstance:browser,browserExecutable:exe,scale,frameRange:range,codec:'h264',audioBitrate:'192k',crf:18,x264Preset:'veryfast',imageFormat:'jpeg',jpegQuality:93,concurrency:6,outputLocation:name,onProgress:({progress})=>{if(Date.now()-last>20000){last=Date.now();console.log(path.basename(name),Math.round(progress*100)+'%')}}})};
 if(mode==='full')await run(path.join(b,'Hoa-Phat-r02.mp4'),1,undefined);
 else for(const [name,first,end] of [['opening','ident','hook'],['crane','sale','cost'],['ending','bye','bye']]){
  const a=tl.find(s=>s.id===first),z=tl.find(s=>s.id===end);await run(path.join(qa,name+'.mp4'),.5,[a.fromFrame,z.fromFrame+z.frames-1]);
 }
}finally{await browser.close({silent:true})}
