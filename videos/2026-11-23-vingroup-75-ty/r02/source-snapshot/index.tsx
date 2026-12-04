import {useEffect, useState} from 'react';
import type {CSSProperties} from 'react';
import {AbsoluteFill, Img, OffthreadVideo, Sequence, cancelRender, continueRender, delayRender, getStaticFiles, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {Graphics} from './Graphics';
import {frameAt, smooth} from './types';
import type {UpgradeProps, UpgradeScene, UpgradeShot} from './types';
export type {UpgradeProps, UpgradeTimeline, UpgradeScene, UpgradeShot} from './types';

const navy = '#0b1a30', gold = '#f3cd5e';
const owl = 'vingroup-upgrade/brand/cu-den-canonical-transparent-tight.png';
const body: CSSProperties = {fontFamily: 'UpgradeBody, sans-serif', fontWeight: 700};
const headline: CSSProperties = {fontFamily: 'UpgradeTitle, UpgradeBody, sans-serif', fontWeight: 800, lineHeight: 1.3};
const chapters = ['MỞ ĐẦU', 'CON SỐ TRÊN TIÊU ĐỀ', 'CHI PHÍ VÀ TIỀN', 'NGUỒN LỢI NHUẬN', 'THEO DẤU TIỀN', 'HAI CỬA VỐN', 'HAI LỊCH HẸN', 'TRỞ LẠI CÂU HỎI'];
const headings: Record<string, string> = {
  opening: 'GẦN 76 TỶ MỖI NGÀY?',
  expense: 'PHÉP CHIA TẠO RA TIÊU ĐỀ', breakdown: 'LÃI VAY VÀ PHÍ PHÁT HÀNH', paid: 'ĐI THEO TIỀN ĐÃ TRẢ', capital: 'CHI PHÍ NẰM TRONG CÔNG TRÌNH',
  profit: 'ĐỪNG TRỪ LÃI VAY THÊM LẦN NỮA', support: 'NGUỒN TẠO RA LỢI NHUẬN', investment: 'TIỀN CŨNG ĐANG ĐI VÀO ĐẦU TƯ',
};

function useBrandFonts() {
  const [handle] = useState(() => delayRender('Loading bundled Vietnamese brand fonts'));
  useEffect(() => {
    const files = getStaticFiles().filter(f => f.name.startsWith('vingroup-upgrade/'));
    const required = [['UpgradeBody', 'BeVietnamPro-Bold.ttf', '700'], ['UpgradeTitle', 'Baloo2-ExtraBold.ttf', '800']];
    Promise.all(required.map(async ([family, filename, weight]) => {
      const file = files.find(f => f.name.endsWith('/' + filename));
      if (!file) throw new Error(`Missing bundled font ${filename} under public/vingroup-upgrade`);
      const font = new FontFace(family, `url("${staticFile(file.name)}")`, {weight});
      document.fonts.add(await font.load());
    })).then(() => continueRender(handle)).catch(cancelRender);
  }, [handle]);
}

function Media({shot, scene}: {shot: UpgradeShot; scene: UpgradeScene}) {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const documentImage = shot.kind === 'image' && /document|expense|paid|cfo|support|current/.test(scene.visual) && /page|expense|paid|cfo|report|support/.test(shot.src);
  const scale = shot.kind === 'image' && !documentImage ? 1 + 0.035 * smooth(frame / (shot.duration * fps)) : 1;
  const style: CSSProperties = {width: '100%', height: '100%', objectFit: documentImage ? 'contain' : 'cover', transform: `scale(${scale})`};
  return <AbsoluteFill style={{backgroundColor: documentImage ? '#f4eddb' : navy, overflow: 'hidden'}}>
    {shot.kind === 'video' && <OffthreadVideo src={staticFile(shot.src)} startFrom={frameAt(shot.startFrom ?? 0, fps)} muted style={style}/>}
    {shot.kind === 'image' && <Img src={staticFile(shot.src)} style={documentImage ? {...style, position: 'absolute', top: 200, left: 325, width: 1370, height: 640} : style}/>}
  </AbsoluteFill>;
}

function Captions({scene, time, square}: {scene: UpgradeScene; time: number; square: boolean}) {
  const caption = scene.captions.find(c => time >= c.start && time < c.end);
  if (!caption) return null;
  return <div style={{position: 'absolute', ...(square ? {left: 65, right: 65, bottom: 70} : {left: 310, right: 130, bottom: 58}), textAlign: 'center', ...body, color: gold, fontSize: square ? 39 : 48, lineHeight: 1.4, textShadow: '0 3px 5px #000, 2px 0 2px #000, -2px 0 2px #000', whiteSpace: 'pre-line'}}>
    <span style={{backgroundColor: '#0b1a30e8', boxDecorationBreak: 'clone', padding: '8px 18px', borderRadius: 5}}>{caption.text}</span>
  </div>;
}

/** Everything in the world is positioned on the shared 1920×1080 canvas. */
function Picture({plan, square, time}: UpgradeProps & {time: number}) {
  const scene = plan.scenes.find(s => time >= s.start && time < s.start + s.duration) ?? plan.scenes[plan.scenes.length - 1];
  if (!scene) throw new Error('Cannot render an empty timeline');
  const shot = scene.shots.find(s => time >= s.start && time < s.start + s.duration);
  const media = shot?.kind === 'video' || shot?.kind === 'image';
  // Every new real shot gets an unobscured establishing interval. Graphics later
  // occupy a compact area so actual image subjects continue to carry the scene.
  const shotAge = time - (shot?.start ?? scene.start);
  const graphic = (shot?.kind === 'graphic' || !['real', 'documents', 'host', 'closing'].includes(scene.visual)) && (!media || shotAge >= 1.6);
  const documentKey = ['expense', 'paid', 'cfo', 'support'].includes(scene.visual) ? scene.visual : null;
  const illustration = shot?.illustrative;
  return <AbsoluteFill style={{background: navy, overflow: 'hidden'}}>
    {plan.scenes.flatMap(s => s.shots.filter(sh => sh.kind !== 'graphic').map((sh, i) => {
      const a = frameAt(sh.start, plan.fps), b = frameAt(sh.start + sh.duration, plan.fps);
      return <Sequence key={`${s.id}-${i}`} from={a} durationInFrames={Math.max(1, b - a)} layout="none"><Media shot={sh} scene={s}/></Sequence>;
    }))}
    {!media && <AbsoluteFill style={{background: scene.visual === 'host' || scene.visual === 'closing' ? 'radial-gradient(ellipse at 18% 65%, #27446a 0%, #0b1a30 65%)' : navy}}/>}
    {media && <AbsoluteFill style={{background: graphic ? 'linear-gradient(90deg, #071426c9, #07142670 45%, #07142618 85%), linear-gradient(0deg, #071426d9, transparent 30%)' : 'linear-gradient(180deg, #071426c9 0%, transparent 32%, transparent 60%, #071426d9 100%)'}}/>}
    {!square && <div style={{position: 'absolute', top: 62, left: 86, width: 1480, color: '#fff', fontSize: 43, ...headline, textShadow: '0 2px 6px #000'}}>{headings[scene.visual] ?? scene.focus}</div>}
    <div style={{position: 'absolute', top: square ? 45 : 132, left: 90, right: 265, display: 'flex', gap: 28, color: '#fff', fontSize: 20, ...body, lineHeight: 1.4, textShadow: '0 2px 4px #000'}}>
      <span style={{color: gold}}>{typeof scene.chapter === 'number' ? chapters[scene.chapter] : scene.chapter}</span>
      <span>{scene.sourceLabel || scene.source}</span>
    </div>
    {shot?.label && <div style={{position: 'absolute', top: square ? 82 : 170, left: 90, right: 265, color: '#f4eddb', fontSize: 19, ...body, textShadow: '0 2px 4px #000'}}>{shot.label}{illustration && !/minh họa/i.test(shot.label) ? ' · Hình minh họa' : ''}</div>}
    {!media && scene.visual === 'documents' && <div style={{position: 'absolute', left: 400, top: 285, width: 1260, color: '#f4eddb'}}>
      <div style={{...headline, fontSize: 80, color: gold}}>6 THÁNG ĐẦU NĂM 2025</div>
      <div style={{...body, fontSize: 43, marginTop: 40}}>Báo cáo hợp nhất đã soát xét</div>
      <div style={{...body, fontSize: 35, marginTop: 55, color: '#b4cadb'}}>Công ty mẹ + công ty con trong phạm vi hợp nhất</div>
      <div style={{...body, fontSize: 35, marginTop: 25}}>Đã loại trừ giao dịch nội bộ</div>
    </div>}
    {!media && ['host', 'closing'].includes(scene.visual) && <div style={{position: 'absolute', left: 480, top: 300, width: 1100, textAlign: 'center', color: '#f4eddb'}}>
      <div style={{...headline, fontSize: 72, marginTop: 40, color: gold}}>{scene.visual === 'host' ? 'SỰ THẬT ẨN GIẤU' : 'ĐÈN MÌNH VẪN ĐỂ SÁNG Ở ĐÂY'}</div>
    </div>}
    {graphic && <Graphics scene={scene} time={time} onMedia compact={Boolean(media) || Boolean(documentKey)} document={Boolean(documentKey)}/>}
    {documentKey && (!media || shotAge >= 1.6) && <div style={{position: 'absolute', left: documentKey === 'support' ? 950 : 385, top: documentKey === 'support' ? 230 : 645, width: documentKey === 'support' ? 840 : 1300, height: documentKey === 'support' ? 640 : 200, background: '#fffdf7', padding: 20, boxSizing: 'border-box', boxShadow: '0 8px 28px #0006', borderLeft: `5px solid ${gold}`}}>
      <div style={{...body, color: navy, fontSize: 21, marginBottom: 12}}>BẢN GỐC · TRIỆU VND · CỘT TRÁI: 6T2025 · CỘT PHẢI: 6T2024</div>
      <Img src={staticFile(`vingroup-upgrade/${documentKey}.png`)} style={{width: '100%', height: documentKey === 'support' ? 560 : 122, objectFit: 'contain'}}/>
    </div>}
    {/* Brand remains outside every shot/scene sequence: no fades, swaps or redraws. */}
    <Img src={staticFile(owl)} style={{position: 'absolute', left: 60, top: 600, width: 200, height: 275, objectFit: 'contain', filter: 'drop-shadow(0 4px 12px #0008)'}}/>
    {!square && <Captions scene={scene} time={time} square={false}/>}
    <div style={{position: 'absolute', left: 86, right: 86, bottom: 25, height: 3, backgroundColor: '#ffffff24'}}><div style={{height: '100%', width: `${Math.min(100, time * plan.fps / plan.durationFrames * 100)}%`, backgroundColor: gold}}/></div>
  </AbsoluteFill>;
}

export function VingroupUpgrade({plan, square = false}: UpgradeProps) {
  useBrandFonts();
  const frame = useCurrentFrame();
  const time = frame / plan.fps;
  const scene = plan.scenes.find(s => time >= s.start && time < s.start + s.duration) ?? plan.scenes[plan.scenes.length - 1];
  if (!square) return <Picture plan={plan} square={false} time={time}/>;
  return <AbsoluteFill style={{background: navy, overflow: 'hidden'}}>
    <div style={{position: 'absolute', top: 45, left: 65, right: 65, height: 170, display: 'flex', alignItems: 'center', justifyContent: 'center', textAlign: 'center', ...headline, color: gold, fontSize: 47}}>{headings[scene.visual] ?? scene.focus}</div>
    <div style={{position: 'absolute', left: 0, top: 236, width: 1920, height: 1080, transform: 'scale(0.5625)', transformOrigin: 'top left'}}><Picture plan={plan} square time={time}/></div>
    <Captions scene={scene} time={time} square/>
  </AbsoluteFill>;
}
