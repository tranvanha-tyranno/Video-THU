import {Composition,registerRoot} from 'remotion';
import {DocumentaryFilm} from './vingroup-documentary-film';
import type {DocPlan} from './vingroup-documentary-film/core';
const plan:DocPlan={title:'Vingroup',width:1920,height:1080,fps:30,durationFrames:1,scenes:[],assets:{}};
registerRoot(()=> <Composition id="VingroupDocumentary" component={DocumentaryFilm} width={1920} height={1080} fps={30} durationInFrames={1} defaultProps={{plan,previewAudio:false}} calculateMetadata={({props})=>({durationInFrames:props.plan.durationFrames})}/>);
