import path from 'node:path';
import fs from 'node:fs';
import os from 'node:os';
import {fileURLToPath} from 'node:url';
import {bundle} from '@remotion/bundler';
import {openBrowser, renderMedia, renderStill, selectComposition} from '@remotion/renderer';

const cinematic = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const batch = path.resolve(cinematic, '../../../videos/2026-11-25-iphone-loi-bao-nhieu');
const timing = JSON.parse(fs.readFileSync(path.join(batch, 'timeline.json'), 'utf8'));
const cache = path.join(os.homedir(), '.cache', 'puppeteer', 'chrome-headless-shell');
const chrome = fs.readdirSync(cache)
  .filter(name => name.startsWith('win64-'))
  .map(name => path.join(cache, name, 'chrome-headless-shell-win64', 'chrome-headless-shell.exe'))
  .find(name => fs.existsSync(name));
const url = await bundle({
  entryPoint: path.join(cinematic, 'src', 'iphone-inframe.tsx'),
  publicDir: path.join(batch, 'public'),
  outDir: path.join(batch, 'inframe', 'bundle'),
});
const browser = await openBrowser('chrome', {browserExecutable: chrome});
const options = {serveUrl: url, browserExecutable: chrome, puppeteerInstance: browser, logLevel: 'warn'};
try {
  const composition = await selectComposition({...options, id: 'iPhoneLoiBaoNhieu'});
  if (process.argv.includes('--proof')) {
    for (const scene of timing.scenes) {
      const frames = scene.insert ?
        [0, .5, .88].map(fraction => scene.insert.at + Math.floor(scene.insert.frames * fraction))
          .concat(Math.min(scene.frames - 2, (scene.beats[1]?.at ?? 0) + 75)) :
        [scene.id === 'ident' ? 0 : Math.max(0, (scene.beats[1]?.at ?? 4) - 5),
          Math.min(scene.frames - 2, (scene.beats[1]?.at ?? 4) + 89)];
      for (const [index, frame] of frames.entries()) {
        await renderStill({...options, composition, frame: scene.start + frame, imageFormat: 'jpeg',
          jpegQuality: 93, output: path.join(batch, 'inframe', 'proof-' + scene.id + '-' + index + '.jpg')});
      }
    }
  } else {
    await renderMedia({...options, composition, codec: 'h264', crf: 18, x264Preset: 'veryfast',
      imageFormat: 'jpeg', jpegQuality: 93, muted: true, concurrency: 7,
      outputLocation: path.join(batch, 'inframe', 'picture.mp4'),
      onProgress: ({renderedFrames, encodedFrames}) => {
        if (renderedFrames % 300 === 0 && renderedFrames !== 0 && encodedFrames <= 10) {
          console.log('Rendered', renderedFrames, 'of', timing.frames);
        }
      },
    });
  }
} finally {
  await browser.close({silent: true});
}

