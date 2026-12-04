import React from 'react';import {Composition,registerRoot,useCurrentFrame} from 'remotion';
import {Finance} from './finance';import tl from '../hpg-long/clock.json';
const Scene=({id}:{id:string})=><Finance id={id} f={useCurrentFrame()}/>;
registerRoot(()=> <>{tl.filter(s=>["profit","base","three","one","path","discount","rate","analyst","end","bye"].includes(s.id)).map(s=><Composition key={s.id} id={'Cut-'+s.id} component={Scene} defaultProps={{id:s.id}} durationInFrames={s.frames} width={1920} height={1080} fps={30}/>)}</>);
