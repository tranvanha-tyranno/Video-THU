import {Composition,registerRoot} from 'remotion';
import {ClarityModelProof} from './vingroup-clarity-film/model-proof';
import type {DocPlan} from './vingroup-clarity-film/core';
const plan:DocPlan={title:'Vingroup',width:1920,height:1080,fps:30,durationFrames:1,scenes:[],assets:{}};
registerRoot(()=> <Composition id="VingroupClarity" component={ClarityModelProof} width={1920} height={1080} fps={30} durationInFrames={1} defaultProps={{plan,previewAudio:false}} calculateMetadata={({props})=>({durationInFrames:props.plan.durationFrames})}/>);
