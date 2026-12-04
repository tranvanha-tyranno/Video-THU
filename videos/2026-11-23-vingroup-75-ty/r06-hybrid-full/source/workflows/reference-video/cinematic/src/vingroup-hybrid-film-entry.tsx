import {useState,useEffect} from 'react';
import {Composition,registerRoot,staticFile,delayRender,continueRender,cancelRender} from 'remotion';
import {FullFilm,type FullPlan} from './vingroup-hybrid-film';
type Props={plan?:FullPlan;square?:boolean;previewAudio?:boolean};
function Loader(props:Props){const[p,setP]=useState(props.plan),[h]=useState(()=>delayRender('Full hybrid timeline'));useEffect(()=>{if(props.plan){continueRender(h);return}fetch(staticFile('vingroup-hybrid-film/timeline.json')).then(r=>r.json()).then(p=>{setP(p);continueRender(h)}).catch(cancelRender)},[props.plan,h]);return p?<FullFilm {...props} plan={p}/>:null}
registerRoot(()=> <><Composition id="VingroupHybridFull" component={Loader} width={1920} height={1080} fps={30} durationInFrames={13206}/><Composition id="VingroupHybridFullSquare" component={Loader} width={1080} height={1080} fps={30} durationInFrames={13206} defaultProps={{square:true}}/></>);
