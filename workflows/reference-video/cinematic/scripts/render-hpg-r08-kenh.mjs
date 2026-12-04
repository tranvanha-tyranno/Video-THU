import fs from 'node:fs';import path from 'node:path';import {fileURLToPath} from 'node:url';import {bundle} from '@remotion/bundler';import {getCompositions,openBrowser,renderMedia,renderStill} from '@remotion/renderer';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),b=path.resolve(root,'../../../videos/2026-11-25-hoa-phat/r08-mo-kenh'),group='r08-kenh',url=path.join(b,'bundle-'+group);
await bundle({entryPoint:path.join(root,'src/hpg-complete','channel-open.tsx'),publicDir:path.resolve(b,'../r04-ova/public'),outDir:url});
const exe='C:/Users/tyranno/.cache/puppeteer/chrome-headless-shell/win64-155.0.8059.84/chrome-headless-shell-win64/chrome-headless-shell.exe';
const browser=await openBrowser('chrome',{browserExecutable:exe});const opts={serveUrl:url,puppeteerInstance:browser,browserExecutable:exe,logLevel:'error'};
fs.mkdirSync(path.join(b,'qa'),{recursive:true});fs.mkdirSync(path.join(b,'parts'),{recursive:true});try{for(const composition of await getCompositions(url,opts)){const id=composition.id,dest=path.join(b,'parts',id+'.mp4');if(process.argv[3]&&!process.argv.slice(3).includes(id))continue;
await renderStill({...opts,composition,frame:Math.floor(composition.durationInFrames*.46),imageFormat:'jpeg',output:path.join(b,'qa','shot-'+id+'.jpg')});
await renderMedia({...opts,composition,codec:'h264',crf:18,x264Preset:'veryfast',imageFormat:'jpeg',jpegQuality:93,muted:true,concurrency:6,outputLocation:dest});console.log(id,composition.durationInFrames);
}}finally{await browser.close({silent:true})}
