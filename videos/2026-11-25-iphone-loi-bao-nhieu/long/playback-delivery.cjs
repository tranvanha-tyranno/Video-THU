const fs = require('node:fs');
const path = require('node:path');
const {pathToFileURL} = require('node:url');
const cache = path.join(process.env.LOCALAPPDATA,'npm-cache','_npx');
const packages = fs.readdirSync(cache).map(id=>path.join(cache,id,'node_modules','playwright-core'));
const {chromium} = require(packages.find(p=>fs.existsSync(path.join(p,'package.json'))));
const timeline = require('./timeline.json');
const shots=timeline.scenes.flatMap(s=>s.inserts.map(c=>({scene:s.id,file:c.file,
  from:(s.start+c.at)/30,to:(s.start+c.at+c.frames)/30})));

(async()=>{
  const browser=await chromium.launch({channel:'msedge',headless:true});
  try {
    const p=await browser.newPage({viewport:{width:400,height:225}});
    const file=path.join(__dirname,'delivery','iPhone-30-trieu.mp4');
    await p.goto(pathToFileURL(file).href);
    const result=await p.locator('video').evaluate(async(v,shots)=>{
      v.controls=false;v.muted=true;v.style.cssText='position:fixed;inset:0;width:400px;height:225px';
      const out=[];
      for(const shot of shots){
        v.pause();
        const seek=new Promise(ok=>v.addEventListener('seeked',ok,{once:true}));
        v.currentTime=shot.from-.07;
        await seek;
        await v.play();
        let presented=0,first,last;
        await new Promise((ok,reject)=>{
          const timeout=setTimeout(()=>reject(Error('stalled '+shot.file)),(shot.to-shot.from+14)*1000);
          const tick=(now,meta)=>{
            presented++; first??=meta.mediaTime; last=meta.mediaTime;
            if(last>=shot.to){clearTimeout(timeout);return ok();}
            v.requestVideoFrameCallback(tick);
          };
          v.requestVideoFrameCallback(tick);
        });
        out.push({...shot,presented,first,last,width:v.clientWidth});
      }
      v.pause(); return out;
    },shots);
    if(result.length!==shots.length || !result.every(x=>x.presented>0 && x.width===400 && x.last>=x.to)) throw Error('incomplete playback');
    fs.writeFileSync(path.join(__dirname,'delivery','phone-playback.json'),JSON.stringify(result,null,2));
    console.log('Played',result.length,'complete footage windows at 400px.');
  }finally{await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1});
