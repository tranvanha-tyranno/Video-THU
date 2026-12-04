import {Composition,registerRoot,staticFile} from 'remotion';
import {Film} from './vingroup-clarity';
import type {Props,Plan} from './vingroup-clarity';
const empty:Plan={fps:30,durationFrames:30,title:'Vingroup r03',scenes:[],transitionFrames:12};
const metadata=async({props}:{props:Props})=>{
 const plan:Plan=props.plan.scenes.length?props.plan:await fetch(staticFile('vingroup-clarity/timeline.json')).then(r=>r.json());
 if(plan.scenes.reduce((n,s)=>n+Math.round(s.duration*30),0)!==plan.durationFrames)throw new Error('Transition compensation must retain exact source timing');
 return {durationInFrames:plan.durationFrames,fps:30,props:{...props,plan}};
};
const Root=()=> <><Composition id="VingroupClarity" component={Film} defaultProps={{plan:empty,square:false,previewAudio:true}} width={1920} height={1080} fps={30} durationInFrames={30} calculateMetadata={metadata}/><Composition id="VingroupClaritySquare" component={Film} defaultProps={{plan:empty,square:true,previewAudio:true}} width={1080} height={1080} fps={30} durationInFrames={30} calculateMetadata={metadata}/></>;
registerRoot(Root);
