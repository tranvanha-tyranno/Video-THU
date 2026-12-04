import React from 'react';import {Composition,registerRoot,useCurrentFrame} from 'remotion';
import {Work} from './workshop';import tl from '../hpg-long/clock.json';
const Scene=({id}:{id:string})=><Work id={id} f={useCurrentFrame()}/>;
registerRoot(()=> <>{tl.filter(s=>["scope","flow","inventory","cost","volume","order","P03-after","P04-after","P05-after","P08-after","P09-after","P10-after","P12-after"].includes(s.id)).map(s=><Composition key={s.id} id={'Cut-'+s.id} component={Scene} defaultProps={{id:s.id}} durationInFrames={s.frames} width={1920} height={1080} fps={30}/>)}</>);
