import {AbsoluteFill,Composition,registerRoot,staticFile} from 'remotion';
import {Audio} from '@remotion/media';
import {TransitionSeries} from '@remotion/transitions';
import {Brand,ink} from './common';
import {Hook} from './Hook';
import {Assembly} from './Assembly';
import {Mirrors} from './Mirrors';
import {Evidence} from './Evidence';
import {Finale} from './Finale';
export const Roman=()=> <AbsoluteFill style={{backgroundColor:ink,overflow:'hidden'}}>
 <TransitionSeries>
  <TransitionSeries.Sequence name="Đốm sáng cạnh đèn pha" durationInFrames={410}><Hook/></TransitionSeries.Sequence>
  <TransitionSeries.Sequence name="Lắp thiết bị • nhiễu xạ" durationInFrames={397}><Assembly/></TransitionSeries.Sequence>
  <TransitionSeries.Sequence name="Gương biến dạng • giao thoa" durationInFrames={333}><Mirrors/></TransitionSeries.Sequence>
  <TransitionSeries.Sequence name="Ảnh quan sát Beta Carinae" durationInFrames={485}><Evidence/></TransitionSeries.Sequence>
  <TransitionSeries.Sequence name="Hệ sao khác" durationInFrames={175}><Finale/></TransitionSeries.Sequence>
 </TransitionSeries><Brand/><Audio src={staticFile('sound.wav')} />
</AbsoluteFill>;
const Root=()=> <Composition id="Roman" width={1080} height={2160} fps={30} durationInFrames={1800} component={Roman}/>;
registerRoot(Root);

