import {Composition, registerRoot, staticFile} from 'remotion';
import {VingroupUpgrade} from './vingroup-upgrade';
import type {UpgradeProps, UpgradeTimeline} from './vingroup-upgrade';
import {validateTimeline} from './vingroup-upgrade/types';

const empty: UpgradeTimeline = {fps: 30, durationFrames: 30, title: 'Vingroup', scenes: []};
const metadata = async ({props}: {props: UpgradeProps}) => {
  const plan: UpgradeTimeline = props.plan.scenes.length ? props.plan : await fetch(staticFile('vingroup-upgrade/timeline.json')).then(r => {if (!r.ok) throw new Error('Missing public/vingroup-upgrade/timeline.json'); return r.json();});
  validateTimeline(plan);
  return {durationInFrames: plan.durationFrames, fps: plan.fps, props: {...props, plan}};
};
const Root = () => <>
  <Composition id="VingroupUpgrade" component={VingroupUpgrade} defaultProps={{plan: empty, square: false}} width={1920} height={1080} durationInFrames={30} fps={30} calculateMetadata={metadata}/>
  <Composition id="VingroupUpgradeSquare" component={VingroupUpgrade} defaultProps={{plan: empty, square: true}} width={1080} height={1080} durationInFrames={30} fps={30} calculateMetadata={metadata}/>
</>;
registerRoot(Root);
