// Rasterize the approved HPG character rig, retaining its gesture interpolation and anchor.
const fs = require('fs');
const path = require('path');
const {createRequire} = require('module');
const cinematic = path.resolve(__dirname, '../../../workflows/reference-video/cinematic');
const req = createRequire(path.join(cinematic,'package.json'));
const React = req('react'), {renderToStaticMarkup} = req('react-dom/server');
const sharp = req('sharp'), esbuild = req('esbuild');
const component = fs.readFileSync(path.join(cinematic, 'src/hpg-motion/art.tsx'),'utf8');
const exportsRig = {};
new Function('require','exports','module',esbuild.transformSync(component, {loader:'tsx',format:'cjs'}).code)(req,exportsRig,exportsRig);
const out = path.join(__dirname,'art-assets');
fs.mkdirSync(out,{recursive:true});
(async()=>{
  for (const role of ['buyer','keeper','operator']) for(let i=0;i<=12;i++){
    const rig = React.createElement(exportsRig.exports.Person,{x:0,y:0,role,gesture:i/12,nod:2*i/12});
    const svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="-85 -303 200 323" width="300" height="485">'+renderToStaticMarkup(rig)+'</svg>';
    await sharp(Buffer.from(svg)).png().toFile(path.join(out,role+'-'+i+'.png'));
  }
})().catch(e=>{console.error(e);process.exitCode=1;});
