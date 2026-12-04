import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {bundle} from '@remotion/bundler';
import {openBrowser, renderMedia, renderStill, selectComposition} from '@remotion/renderer';

// node scripts/render-vingroup-upgrade.mjs still|proof|full main|square [scene-id,...]
// Optional: --timeline ABS_PATH --out ABS_DIR --frame N --concurrency N --browser ABS_EXE
// --reuse-bundle skips rebundling only when the caller deliberately requests it.
const project = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const root = path.resolve(project, '../../..');
const args = process.argv.slice(2);
const mode = args[0] ?? 'still', format = args[1] ?? 'main';
if (!['still', 'proof', 'patch', 'full'].includes(mode) || !['main', 'square'].includes(format)) throw new Error('Usage: still|proof|full main|square [scene IDs] [--timeline PATH] [--out DIR]');
const option = (name, fallback) => {const i = args.indexOf(name); if (i < 0) return fallback; if (!args[i + 1] || args[i + 1].startsWith('--')) throw new Error(`Missing ${name} value`); return args[i + 1];};
const timeline = path.resolve(option('--timeline', path.join(project, 'public/vingroup-upgrade/timeline.json')));
const output = path.resolve(option('--out', path.join(root, 'videos/2026-11-23-vingroup-75-ty/r02/renderer-upgrade')));
const browserExecutable = option('--browser', 'C:/Users/tyranno/.cache/puppeteer/chrome-headless-shell/win64-155.0.8059.84/chrome-headless-shell-win64/chrome-headless-shell.exe');
if (!fs.existsSync(browserExecutable)) throw new Error(`Browser missing: ${browserExecutable}; pass --browser`);
const plan = JSON.parse(fs.readFileSync(timeline, 'utf8'));
const fps = plan.fps;
if (fps !== 30) throw new Error('Contract requires fps:30');
const asset = src => path.resolve(project, 'public', src);
for (const src of ['vingroup-upgrade/brand/cu-den-canonical-transparent-tight.png', ...plan.scenes.flatMap(s => s.shots.filter(sh => sh.kind !== 'graphic').map(sh => sh.src))]) {
  if (!src || !fs.existsSync(asset(src))) throw new Error(`Missing public asset: ${src}`);
}
const selected = args[2] && !args[2].startsWith('--') ? args[2].split(',') : null;
const scenes = selected ? selected.map(id => {const s = plan.scenes.find(s => s.id === id); if (!s) throw new Error(`Unknown scene ${id}`); return s;}) : plan.scenes;
fs.mkdirSync(output, {recursive: true});
const outDir = path.join(output, 'bundle');
const serveUrl = args.includes('--reuse-bundle') && fs.existsSync(path.join(outDir, 'index.html')) ? outDir : await bundle({entryPoint: path.join(project, 'src/vingroup-upgrade-entry.tsx'), outDir, publicDir: path.join(project, 'public'), enableCaching: false, onProgress: () => {}});
const browser = await openBrowser('chrome', {browserExecutable, logLevel: 'error'});
try {
  const inputProps = {plan, square: format === 'square'};
  const composition = await selectComposition({serveUrl, id: format === 'square' ? 'VingroupUpgradeSquare' : 'VingroupUpgrade', inputProps, puppeteerInstance: browser});
  const common = {serveUrl, composition, inputProps, puppeteerInstance: browser, browserExecutable, logLevel: 'error'};
  if (mode === 'still') {
    const frame = option('--frame', null);
    for (const scene of frame === null ? scenes : [scenes[0]]) {
      const at = frame === null ? Math.min(plan.durationFrames - 1, Math.round((scene.start + scene.duration * 0.72) * fps)) : Number(frame);
      if (!Number.isInteger(at) || at < 0 || at >= plan.durationFrames) throw new Error('Invalid --frame');
      const file = path.join(output, `${format}-${frame === null ? scene.id : 'frame-' + at}.png`);
      await renderStill({...common, frame: at, output: file, imageFormat: 'png'});
      process.stdout.write(`STILL ${file}\n`);
    }
  } else {
    const concurrency = Number(option('--concurrency', '2'));
    if (!Number.isInteger(concurrency) || concurrency < 1) throw new Error('Invalid concurrency');
    for (const scene of mode === 'full' ? [null] : scenes) {
      const range = scene ? [Math.round(scene.start * fps), Math.round((scene.start + scene.duration) * fps) - 1] : undefined;
      const file = path.join(output, `${format}-${scene ? 'proof-' + scene.id : 'picture-full'}.mp4`);
      let last = 0;
      await renderMedia({...common, codec: 'h264', outputLocation: file, ...(range ? {frameRange: range} : {}), scale: mode === 'proof' ? 0.5 : 1, concurrency, crf: 18, muted: true, pixelFormat: 'yuv420p', onProgress: ({progress}) => {if (Date.now() - last > 15000) {last = Date.now(); process.stdout.write(`${mode} ${format} ${(progress * 100).toFixed(1)}%\n`);}}});
      process.stdout.write(`RENDERED ${file}\n`);
    }
  }
} finally {
  await browser.close({silent: true});
}
