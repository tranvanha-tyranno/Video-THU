import {Composition,registerRoot} from 'remotion';
import {DirectedFilm} from './vingroup-directed';
import type {Plan} from './vingroup-directed/design';
const plan:Plan={title:'',durationFrames:1,fps:30,scenes:[]};
registerRoot(()=> <><Composition id="VingroupDirected" component={DirectedFilm} width={1920} height={1080} fps={30} durationInFrames={1} defaultProps={{plan}} calculateMetadata={({props})=>({durationInFrames:props.plan.durationFrames})}/><Composition id="VingroupDirectedSquare" component={DirectedFilm} width={1080} height={1080} fps={30} durationInFrames={1} defaultProps={{plan,square:true}} calculateMetadata={({props})=>({durationInFrames:props.plan.durationFrames})}/></>);
