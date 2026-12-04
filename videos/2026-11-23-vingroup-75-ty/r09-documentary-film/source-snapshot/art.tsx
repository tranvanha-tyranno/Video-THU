import type {CSSProperties, ReactNode} from 'react';
import {AbsoluteFill, Img, OffthreadVideo, Sequence} from 'remotion';
import {C, sf, ease, clamp, type DocScene, type Asset} from './core';

export type MediaRegistry = Record<string, Asset>;
export type SceneView = {scene: DocScene; time: number; assets?: MediaRegistry};
export const FONT = 'DocSans, sans-serif';
export const mix = (a: number, b: number, p: number) => a + (b - a) * clamp(p);
const fold = (s: string) => s.toLocaleLowerCase('vi').replace(/[.,:;!?“”"()]/g, '').replace(/\s+/g, ' ').trim();

/** Local speech time. No wall clock, carried state, timer or CSS animation. */
export function spoken(scene: DocScene, phrases: string | string[], fallback: number): number {
  for (const phrase of typeof phrases === 'string' ? [phrases] : phrases) {
    const cue = scene.cues.find(c => fold(c.text) === fold(phrase));
    if (cue) return cue.time;
    const words = scene.text.split(/\s+/).filter(Boolean);
    const needle = fold(phrase).split(' ');
    const index = words.findIndex((_, i) => needle.every((w, j) => fold(words[i + j] ?? '') === w));
    if (index >= 0 && Number.isFinite(scene.wordTimes[index])) return scene.wordTimes[index];
  }
  return scene.duration * fallback;
}
export function beat(scene: DocScene, time: number, phrases: string | string[], fallback: number, duration = .65) {
  return ease((time - spoken(scene, phrases, fallback)) / duration);
}

export function Frame({children}: {children: ReactNode}) {
  return <AbsoluteFill style={{background: C.navy, overflow: 'hidden', color: C.paper, fontFamily: FONT}}>{children}</AbsoluteFill>;
}
export function Layer({children, style}: {children?: ReactNode; style?: CSSProperties}) {
  return <div style={{position: 'absolute', inset: 0, ...style}}>{children}</div>;
}
export function Photo({file, style, position = '50% 50%', clip}: {file?: string; style?: CSSProperties; position?: string; clip?: string}) {
  if (!file || /\.(mp4|webm|mov|m4v)$/i.test(file)) return null;
  return <Img src={sf('media/' + file)} style={{position: 'absolute', width: '100%', height: '100%', objectFit: 'cover', objectPosition: position, clipPath: clip, ...style}}/>;
}
export function isVideo(file?: string) {return Boolean(file && /\.(mp4|webm|mov|m4v)$/i.test(file));}
export function assetInfo(file: string, assets?: MediaRegistry): Asset | undefined {
  return assets?.[file] ?? Object.values(assets ?? {}).find(a => a.file === file);
}

/** A photograph remains the context; an actual action clip has a bounded speech window.
 * Pass assets so short sources are bounded by their real duration. No loops/end-frame holds. */
export function Subject({scene, time, assets, actionAt, actionFor = 3.5, side = 'left'}: SceneView & {actionAt?: number; actionFor?: number; side?: 'left' | 'right' | 'bottom' | 'none'}) {
  const primaryVideo = isVideo(scene.asset);
  const photo = primaryVideo ? (!isVideo(scene.secondary) ? scene.secondary : undefined) : scene.asset;
  const video = primaryVideo ? scene.asset : isVideo(scene.secondary) ? scene.secondary : undefined;
  const info = video ? assetInfo(video, assets) : undefined;
  // With no duration receipt, only the initial 2 seconds are used pending main's asset pass.
  const available = info?.duration ?? 2;
  const from = actionAt ?? 0;
  const duration = Math.max(0, Math.min(actionFor, available, scene.duration - from));
  const frameCount = Math.floor(duration * 30);
  const play = video && time >= from && time < from + frameCount / 30;
  return <>
    <Photo file={photo}/>
    {video && frameCount > 0 && <Sequence from={Math.round(from * 30)} durationInFrames={frameCount}>
      <OffthreadVideo muted src={sf('media/' + video)} startFrom={0} endAt={frameCount} style={{position: 'absolute', width: '100%', height: '100%', objectFit: 'cover'}}/>
    </Sequence>}
    {side !== 'none' && <Layer style={{background: side === 'left'
      ? 'linear-gradient(90deg, rgba(11,23,38,.94) 0%, rgba(11,23,38,.76) 30%, rgba(11,23,38,.08) 72%)'
      : side === 'right' ? 'linear-gradient(270deg, rgba(11,23,38,.94), rgba(11,23,38,.62) 35%, transparent 78%)'
      : 'linear-gradient(0deg, rgba(11,23,38,.96), rgba(11,23,38,.7) 30%, transparent 78%)'}}/>}
    {(info?.label || (!play && photo && assetInfo(photo, assets)?.label)) && <div style={{position: 'absolute', top: 36, right: 65, maxWidth: 900, fontSize: 25, lineHeight: 1.35, padding: '8px 14px', color: C.paper, background: 'rgba(11,23,38,.86)'}}>
      {play ? info?.label : photo ? assetInfo(photo, assets)?.label : ''}
    </div>}
  </>;
}

/** Cropped photo planes, not invented alpha extraction. Use only explicit *cutout.png for alpha. */
export function PhotoPlane({file, x, y, width, height, p = 1, tilt = -3, shape = 'polygon(3% 0, 100% 5%, 96% 100%, 0 94%)', position}: {
  file?: string; x: number; y: number; width: number; height: number; p?: number; tilt?: number; shape?: string; position?: string;
}) {
  if (!file || isVideo(file)) return null;
  const alpha = /cutout\.png$/i.test(file);
  return <div style={{position: 'absolute', left: x + 90 * (1 - p), top: y + 30 * (1 - p), width, height, opacity: p, rotate: `${tilt}deg`, filter: 'drop-shadow(0 16px 22px rgba(0,0,0,.24))'}}>
    {!alpha && <div style={{position: 'absolute', inset: -9, background: C.paper, clipPath: shape}}/>}
    <Photo file={file} position={position} clip={alpha ? undefined : shape} style={{objectFit: alpha ? 'contain' : 'cover'}}/>
  </div>;
}
export function Words({children, x, y, width = 1100, size = 56, color = C.paper, weight = 800, p = 1, align = 'left', style}: {
  children: ReactNode; x: number; y: number; width?: number; size?: number; color?: string; weight?: number; p?: number; align?: CSSProperties['textAlign']; style?: CSSProperties;
}) {
  return <div style={{position: 'absolute', left: x, top: y, width, fontFamily: size >= 56 ? 'DocTitle, DocSans, sans-serif' : FONT, fontSize: size, fontWeight: weight, lineHeight: 1.14, letterSpacing: '-.025em', textAlign: align, color, opacity: p, ...style}}>{children}</div>;
}
export function Eyebrow({children, x = 100, y = 85, color = C.gold}: {children: ReactNode; x?: number; y?: number; color?: string}) {
  return <Words x={x} y={y} width={1600} size={28} color={color} weight={700} style={{letterSpacing: '.1em', textTransform: 'uppercase'}}>{children}</Words>;
}
export function Svg({children}: {children: ReactNode}) {
  return <svg viewBox="0 0 1920 1080" width="1920" height="1080" style={{position: 'absolute', inset: 0, overflow: 'hidden'}}>{children}</svg>;
}
export function Ink({x, y, children, size = 38, color = C.paper, anchor = 'start'}: {
  x: number; y: number; children: string; size?: number; color?: string; anchor?: 'start' | 'middle' | 'end';
}) {
  return <text x={x} y={y} fill={color} fontFamily={FONT} fontSize={size} fontWeight={750} textAnchor={anchor}>{children.split('|').map((line, i) => <tspan key={i} x={x} dy={i ? size * 1.25 : 0}>{line}</tspan>)}</text>;
}
export function Stroke({d, p = 1, color = C.gold, width = 7, dashed = false}: {d: string; p?: number; color?: string; width?: number; dashed?: boolean}) {
  return <path d={d} fill="none" stroke={color} strokeWidth={width} strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={dashed ? '.015 .015' : 1} strokeDashoffset={dashed ? 0 : 1 - p} opacity={p > 0 ? 1 : 0}/>;
}
export function Arrow({x1, y1, x2, y2, p, color = C.gold, bend = 0}: {x1: number; y1: number; x2: number; y2: number; p: number; color?: string; bend?: number}) {
  const mx = (x1 + x2) / 2, my = (y1 + y2) / 2 + bend;
  const angle = Math.atan2(y2 - my, x2 - mx) * 180 / Math.PI;
  return <g><Stroke d={`M${x1} ${y1}Q${mx} ${my} ${x2} ${y2}`} p={p} color={color}/><g opacity={clamp((p - .85) / .15)} transform={`translate(${x2} ${y2}) rotate(${angle})`}><path d="M-24-17L0 0-24 17" fill="none" stroke={color} strokeWidth="7" strokeLinecap="round" strokeLinejoin="round"/></g></g>;
}
export function Mark({x, y, p = 1, size = 30, color = C.red}: {x: number; y: number; p?: number; size?: number; color?: string}) {
  return <g><Stroke d={`M${x - size} ${y - size}l${size * 2} ${size * 2}`} p={p} color={color}/><Stroke d={`M${x + size} ${y - size}l${-size * 2} ${size * 2}`} p={p} color={color}/></g>;
}

export function Source({scene, extra}: {scene: DocScene; extra?: string}) {
  const e = scene.evidence;
  const page = e ? `tr. ${e.printedPage} · PDF ${e.page}` : '';
  const label = e ? `Vingroup · BCTC hợp nhất soát xét 6T2025 · ${page} · ${e.unit}` : extra ?? scene.source;
  if (!label) return null;
  return <div style={{position: 'absolute', left: 305, top: 887, maxWidth: 1500, padding: '5px 10px', fontSize: 23, lineHeight: 1.3, color: C.paper, background: 'rgba(11,23,38,.78)'}}>{label}</div>;
}

/** Original crop is never repainted. Fit and authored box use the same transform. */
export function EvidenceCrop({scene, x = 710, y = 260, width = 1090, height = 470, p = 1, focus = 0, notes = false}: {
  scene: DocScene; x?: number; y?: number; width?: number; height?: number; p?: number; focus?: number; notes?: boolean;
}) {
  const evidence = scene.evidence;
  const e = notes ? evidence?.notes : evidence;
  if (!e) return null;
  const ratio = e.ratio > 0 ? e.ratio : 2;
  const iw = Math.min(width, height * ratio), ih = iw / ratio;
  const ox = (width - iw) / 2, oy = (height - ih) / 2;
  return <div style={{position: 'absolute', left: x, top: y, width, height, opacity: p, background: C.paper, boxShadow: '0 18px 55px rgba(0,0,0,.2)'}}>
    <Img src={sf(e.src)} style={{position: 'absolute', left: ox, top: oy, width: iw, height: ih}}/>
    <svg width={width} height={height} style={{position: 'absolute', inset: 0}}>{e.boxes.map((box, i) => {
      const norm = Math.max(...box) > 1 ? 1000 : 1;
      const [bx, by, bw, bh] = box.map(v => v / norm);
      return <rect key={i} x={ox + bx * iw - 5} y={oy + by * ih - 5} width={bw * iw + 10} height={bh * ih + 10} fill="none" stroke={C.red} strokeWidth={4} pathLength={1} strokeDasharray={1} strokeDashoffset={1 - focus}/>;
    })}</svg>
  </div>;
}

/** A fixed contractual boundary and independently movable expected collection. */
export function TimeRelation({receipt, due, gap = 0, p = 1, x = 670, y = 510, width = 1100, receiptLabel = 'TIỀN VỀ', dueLabel = 'HẠN TRẢ'}: {
  receipt: number; due: number; gap?: number; p?: number; x?: number; y?: number; width?: number; receiptLabel?: string; dueLabel?: string;
}) {
  const rx = x + width * receipt, dx = x + width * due;
  return <Svg><g opacity={p}>
    <Stroke d={`M${x} ${y}h${width}`} color={C.paper} width={3}/>
    {[0,.25,.5,.75,1].map(v => <path key={v} d={`M${x + v * width} ${y - 10}v20`} stroke={C.paper} strokeWidth="3" opacity=".5"/>)}
    <Stroke d={`M${dx} ${y - 145}v290`} color={C.red} width={4} dashed/>
    <circle cx={rx} cy={y} r="16" fill={C.gold} stroke={C.navy} strokeWidth="4"/>
    <path d={`M${rx} ${y - 20}v-70`} stroke={C.gold} strokeWidth="4"/>
    <Ink x={rx} y={y - 115} anchor="middle" size={36} color={C.gold}>{receiptLabel}</Ink>
    <Ink x={dx} y={y + 195} anchor="middle" size={36} color={C.paper}>{dueLabel}</Ink>
    {gap > 0 && <><path d={`M${Math.min(rx, dx)} ${y + 95}H${Math.max(rx, dx)}`} stroke={C.red} strokeWidth="14"/><Ink x={(rx + dx) / 2} y={y + 145} anchor="middle" size={31} color={C.paper}>KHOẢNG LỆCH</Ink></>}
  </g></Svg>;
}
