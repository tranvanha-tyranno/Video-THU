import {Composition,registerRoot} from 'remotion';
import {ActionFilm} from './vingroup-action-film';
import type {Plan} from './vingroup-action-film/core';
const plan:Plan={fps:30,durationFrames:1,scenes:[]};
registerRoot(()=> <Composition id="VingroupActionFilm" component={ActionFilm} width={1920} height={1080} fps={30} durationInFrames={1} defaultProps={{plan}} calculateMetadata={({props})=>({durationInFrames:props.plan.durationFrames})}/>);
