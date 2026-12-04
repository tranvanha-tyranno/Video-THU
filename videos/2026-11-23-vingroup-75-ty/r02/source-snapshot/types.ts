export type UpgradeShot = {
  start: number;
  duration: number;
  kind: 'video' | 'image' | 'graphic';
  src: string;
  label: string;
  illustrative: boolean;
  /** Media trim, in seconds. Timeline positions remain GLOBAL seconds. */
  startFrom?: number;
};
export type UpgradeScene = {
  id: string;
  chapter: string | number;
  start: number;
  duration: number;
  text: string;
  visual: string;
  focus: string;
  source: string;
  /** Optional human-readable citation supplied by the parent. */
  sourceLabel?: string;
  shots: UpgradeShot[];
  captions: {start: number; end: number; text: string}[];
  cues: {time: number; text: string}[];
};
export type UpgradeTimeline = {fps: number; durationFrames: number; title: string; scenes: UpgradeScene[]};
export type UpgradeProps = {plan: UpgradeTimeline; square?: boolean};

export const frameAt = (seconds: number, fps: number) => Math.round(seconds * fps);
export const clamp = (n: number) => Math.max(0, Math.min(1, n));
export const smooth = (n: number) => {const t = clamp(n); return t * t * (3 - 2 * t);};

/** Fail early rather than quietly rendering an incorrect clock or a black gap. */
export function validateTimeline(plan: UpgradeTimeline) {
  if (plan.fps !== 30 || !Number.isInteger(plan.durationFrames) || plan.durationFrames < 1) throw new Error('Expected fps:30 and positive integer durationFrames');
  if (!plan.title || !plan.scenes.length) throw new Error('Timeline title/scenes missing');
  const ids = new Set<string>();
  let previousEnd = 0;
  for (const scene of plan.scenes) {
    const a = frameAt(scene.start, plan.fps), b = frameAt(scene.start + scene.duration, plan.fps);
    if (ids.has(scene.id) || b <= a || a !== previousEnd) throw new Error(`Scene ${scene.id}: duplicate ID, invalid duration or noncontiguous GLOBAL timing`);
    ids.add(scene.id); previousEnd = b;
    let shotEnd = a;
    for (const shot of scene.shots) {
      const from = frameAt(shot.start, plan.fps), end = frameAt(shot.start + shot.duration, plan.fps);
      if (from !== shotEnd || end <= from || end > b) throw new Error(`${scene.id}: shots must cover scene contiguously in GLOBAL seconds`);
      if (!['video', 'image', 'graphic'].includes(shot.kind) || (shot.kind !== 'graphic' && !shot.src)) throw new Error(`${scene.id}: invalid shot kind/src`);
      if ((shot.startFrom ?? 0) < 0) throw new Error(`${scene.id}: negative media trim`);
      shotEnd = end;
    }
    if (shotEnd !== b) throw new Error(`${scene.id}: shots do not cover full scene`);
    for (const c of scene.captions) if (frameAt(c.start, plan.fps) < a || frameAt(c.end, plan.fps) > b || c.end <= c.start) throw new Error(`${scene.id}: caption outside scene GLOBAL interval`);
    for (const c of scene.cues) if (c.time < scene.start - 1 / plan.fps || c.time > scene.start + scene.duration + 1 / plan.fps) throw new Error(`${scene.id}: cue must use GLOBAL seconds`);
  }
  if (previousEnd !== plan.durationFrames) throw new Error('Scene endpoint differs from durationFrames');
}
