import React from 'react';
import {Composition,registerRoot} from 'remotion';
import {Atlas} from './samsung-atlas';
registerRoot(()=><Composition id="SamsungAtlas" component={Atlas} defaultProps={{plan:{}}} width={1920} height={1080} fps={30} durationInFrames={7103}/>);
