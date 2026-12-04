import {useEffect,useState} from 'react';
import {Composition,registerRoot,staticFile,cancelRender,continueRender,delayRender} from 'remotion';
import {Film} from './vingroup-real';
import type {Plan} from './vingroup-real';
const Loader=({plan,square=false,previewAudio=true}:{plan?:Plan;square?:boolean;previewAudio?:boolean})=>{const[p,setP]=useState(plan);const[h]=useState(()=>delayRender('Load real edit'));useEffect(()=>{if(plan){continueRender(h);return}fetch(staticFile('vingroup-real/timeline.json')).then(r=>r.json()).then(p=>{setP(p);continueRender(h)}).catch(cancelRender)},[plan,h]);return p?<Film plan={p} square={square} previewAudio={previewAudio}/>:null};
const Root=()=> <><Composition id="VingroupReal" component={Loader} durationInFrames={13206} fps={30} width={1920} height={1080}/><Composition id="VingroupRealSquare" component={Loader} durationInFrames={13206} fps={30} width={1080} height={1080} defaultProps={{square:true}}/></>;
registerRoot(Root);
