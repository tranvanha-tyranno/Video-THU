import React from 'react';
import {Composition, registerRoot} from 'remotion';
import {VingroupFilm} from './vingroup-ova6';
import type {FilmProps} from './vingroup-ova6';
import plan from '../public/vingroup-20261123/plan.json';
const defaults:FilmProps={plan,previewAudio:true};
const Root:React.FC=()=> <Composition id="VingroupOVA6" component={VingroupFilm} defaultProps={defaults} width={1920} height={1080} fps={30} durationInFrames={plan.durationFrames} calculateMetadata={({props})=>({durationInFrames:props.frames??props.plan.durationFrames-(props.startFrame??0),fps:props.plan.fps})}/>;
registerRoot(Root);
