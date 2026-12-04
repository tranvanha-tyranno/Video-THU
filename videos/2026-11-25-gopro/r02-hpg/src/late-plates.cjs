const fs=require('fs'), path=require('path');
const root=path.resolve(__dirname,'../../../../workflows/reference-video/cinematic');
const req=require('module').createRequire(path.join(root,'package.json'));
const R=req('react'),ser=req('react-dom/server').renderToStaticMarkup,sharp=req('sharp');
const cache={};function open(p){if(cache[p])return cache[p];const mod={exports:{}};
  const code=req('esbuild').transformSync(fs.readFileSync(p+'.tsx','utf8'),{loader:'tsx',format:'cjs'}).code;
  new Function('require','exports','module',code)(x=>x[0]==='.'?open(path.resolve(path.dirname(p),x)):req(x),mod.exports,mod);
  return cache[p]=mod.exports}
const world=open(path.join(root,'src/hpg-ova-proof/world')), stage=open(path.join(root,'src/hpg-complete/stage'));
const out=path.join(__dirname,'late-assets');fs.mkdirSync(out,{recursive:true});
(async()=>{for(const [name,C] of Object.entries({paper:stage.Paper,blueprint:stage.Blueprint,bay:stage.Bay,street:stage.Street,night:stage.Night})){
 const svg='<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="720" viewBox="0 0 1920 1080">'+ser(R.createElement(world.Defs))+ser(R.createElement(C,{door:1}))+'</svg>';
 await sharp(Buffer.from(svg)).png().toFile(path.join(out,name+'.png'));
}})().catch(e=>{console.error(e);process.exitCode=1})
