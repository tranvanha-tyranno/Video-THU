import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {bundle} from '@remotion/bundler';
import {getCompositions, openBrowser, renderMedia, renderStill} from '@remotion/renderer';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const batch = path.resolve(root,'../../../videos/2026-11-25-iphone-loi-bao-nhieu/long');
const timeline = JSON.parse(fs.readFileSync(path.join(batch,'timeline.json'),'utf8'));
const renderSuffix = process.env.IPHONE_RENDER_SUFFIX || '';
const parts = path.join(batch,'parts'+renderSuffix);
fs.mkdirSync(parts,{recursive:true});
const proof = process.argv.includes('--proof');
const selected = process.argv.slice(2).filter(a=>a!=='--proof'&&a!=='--force');
const cache = path.join(os.homedir(),'.cache','puppeteer','chrome-headless-shell');
const chrome = fs.readdirSync(cache)
  .map(dir=>path.join(cache,dir,'chrome-headless-shell-win64','chrome-headless-shell.exe'))
  .find(file=>fs.existsSync(file));
const url = await bundle({entryPoint:path.join(root,'src','iphone-long.tsx'),
  publicDir:path.join(batch,'public'),outDir:path.join(batch,'bundle'+renderSuffix)});
const browser = await openBrowser('chrome',{browserExecutable:chrome});
const common = {serveUrl:url,browserExecutable:chrome,puppeteerInstance:browser,logLevel:'error'};
try {
  const comps = await getCompositions(url,common);
  for (const scene of timeline.scenes) {
    if (selected.length && !selected.includes(scene.id)) continue;
    const comp = comps.find(c=>c.id==='IPhone-'+scene.id);
    if (!comp || comp.durationInFrames!==scene.frames) throw new Error('Wrong composition '+scene.id);
    if (proof) {
      const frames = [scene.id==='ident'?0:Math.floor(comp.durationInFrames*.81), ...scene.inserts.map(t=>t.at+Math.floor(t.frames*.68))];
      for (const [i,frame] of frames.entries()) {
        await renderStill({...common,composition:comp,frame,imageFormat:'jpeg',jpegQuality:94,
          output:path.join(batch,'qa','proof-'+scene.id+'-'+i+'.jpg')});
      }
      continue;
    }
    const dst = path.join(parts,scene.id+'.mp4');
    if (fs.existsSync(dst)&&!process.argv.includes('--force')) continue;
    const temp = path.join(parts,scene.id+'.partial.mp4');
    await renderMedia({...common,composition:comp,codec:'h264',crf:19,x264Preset:'ultrafast',
      imageFormat:'jpeg',jpegQuality:87,muted:true,concurrency:renderSuffix ? 5 : 8,
      offthreadVideoThreads:2,outputLocation:temp});
    if (fs.existsSync(dst)) fs.unlinkSync(dst);
    fs.renameSync(temp,dst);
    console.log('Rendered',scene.id,scene.frames);
  }
} finally {
  await browser.close({silent:true});
}

