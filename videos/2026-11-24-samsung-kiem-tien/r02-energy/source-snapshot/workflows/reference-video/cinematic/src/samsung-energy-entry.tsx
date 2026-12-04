import {Composition,registerRoot} from 'remotion';
import {SamsungEnergy,type Plan} from './samsung-energy';
const plan:Plan={title:'Samsung',fps:30,width:1920,height:1080,durationFrames:1,scenes:[],assets:{},evidence:{}};
registerRoot(()=> <Composition id="SamsungEnergy" component={SamsungEnergy} width={1920} height={1080} fps={30} durationInFrames={1} defaultProps={{plan,previewAudio:false}} calculateMetadata={({props})=>({durationInFrames:props.plan.durationFrames})}/>);
