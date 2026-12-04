import {useEffect,useState} from 'react';
import {Composition,registerRoot,staticFile,delayRender,continueRender,cancelRender} from 'remotion';
import {HybridProof,proofDuration,type HybridPlan} from './vingroup-hybrid';
type Props={plan?:HybridPlan;sceneId?:string;square?:boolean;previewAudio?:boolean};
function Load(props:Props){const[p,setP]=useState(props.plan),[h]=useState(()=>delayRender('Hybrid plan'));useEffect(()=>{if(props.plan){continueRender(h);return}fetch(staticFile('vingroup-real/timeline.json')).then(r=>r.json()).then(p=>{setP(p);continueRender(h)}).catch(cancelRender)},[h,props.plan]);return p?<HybridProof {...props} plan={p}/>:null}
const calculateMetadata=async({props}:{props:Props})=>{const p=props.plan??await fetch(staticFile('vingroup-real/timeline.json')).then(r=>r.json()) as HybridPlan;return {durationInFrames:props.sceneId?Math.round(p.scenes.find(s=>s.id===props.sceneId)!.duration*30):proofDuration(p)}};
registerRoot(()=> <><Composition id="VingroupHybridStudy" component={Load} width={1920} height={1080} fps={30} durationInFrames={1400} calculateMetadata={calculateMetadata}/><Composition id="VingroupHybridStudySquare" component={Load} width={1080} height={1080} fps={30} durationInFrames={1400} calculateMetadata={calculateMetadata} defaultProps={{square:true}}/></>);
