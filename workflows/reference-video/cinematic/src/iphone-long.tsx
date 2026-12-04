import React from 'react';
import {AbsoluteFill, Composition, Img, OffthreadVideo, Sequence, registerRoot, staticFile, useCurrentFrame} from 'remotion';
import {Defs} from './hpg-ova-proof/world';
import {Owl, Person, Night, Paper, Blueprint, box, word, e, tr, ink, cream, gold, Puck} from './hpg-complete/stage';
import {IPhoneLongEvidence} from './iphone-long-evidence';
import type {IPhoneEvidenceKind} from './iphone-long-evidence';
import timeline from '../../../../videos/2026-11-25-iphone-loi-bao-nhieu/long/timeline.json';
import {LiveActionTrace} from './iphone-long-live-action';

const W = 1920;
const H = 1080;
const mint = '#bbdcc5';
const teal = '#24675d';
const clay = '#9d563f';
const milk = '#fff5d9';
const amber = '#f1ca81';
type Scene = typeof timeline.scenes[number];
type VisualProps = {scene: Scene; f: number; cues: number[]; index: number};
const label = (x: number, y: number, value: string, color = ink, size = 47) => word(x, y, value, size, color);
const cue = (cues: number[], index: number) => cues[Math.min(index, cues.length-1)] ?? 0;
const lerp = (a: number, b: number, t: number) => a + (b-a)*t;
const pulse = (f: number, start: number, end: number) => Math.sin(Math.PI*e(f,start,end));

function Phone({x,y,angle=0,s=1, display=true}: {x:number;y:number;angle?:number;s?:number;display?:boolean}) {
  return <g transform={tr(x,y)+' rotate('+angle+') scale('+s+')'}>
    <ellipse cy="172" rx="98" ry="11" fill="#17323a" opacity=".19"/>
    {box(-105,-171,210,342,'#233846',31)}
    {box(-92,-157,184,310,display?'#94c8c0':'#d89e77',24,'#314d5e',3)}
    {display ? <>
      <path d="M-88 34Q-16-50 89-90V-129Q-18-100-88-20Z" fill="#c5e0ce"/>
      <path d="M-31 -141h62m-30 271h58" stroke="#233846" strokeWidth="6" strokeLinecap="round"/>
    </> : <><circle cx="-59" cy="-119" r="17" fill="#2a4a5c"/><circle cx="-25" cy="-119" r="17" fill="#2a4a5c"/></>}
  </g>;
}

function Tag({x,y,title,value,fill=milk,w=510}: {x:number;y:number;title:string;value:string;fill?:string;w?:number}) {
  return <g transform={tr(x,y)}>
    <path d={'M'+(-w/2)+' -73H'+(w/2-43)+'l43 64v86H'+(-w/2)+'z'} fill="#192b37" opacity=".23" transform="translate(8 11)"/>
    <path d={'M'+(-w/2)+' -73H'+(w/2-43)+'l43 64v86H'+(-w/2)+'z'} fill={fill} stroke={ink} strokeWidth="6" strokeLinejoin="round"/>
    <circle cx={w/2-42} cy="-17" r="10" fill="#ae9571"/>
    {label(-8,value?-17:16,title,ink,title.length>22?39:46)}
    {value && label(-9,51,value,teal,71)}
  </g>;
}

function Parcel({x,y,s=1,open=0}: {x:number;y:number;s?:number;open?:number}) {
  return <g transform={tr(x,y)+' scale('+s+')'} stroke={ink} strokeWidth="5" strokeLinejoin="round">
    <path d="M-129-55l49-44h200l43 44-49 31H-99Z" fill="#edc58e" transform={'translate(0 '+(-55*open)+') rotate('+(-12*open)+')'}/>
    <path d="M-129-55h243v147h-243z" fill="#c89562"/>
    <path d="M114-55l49-39V52l-49 40z" fill="#a67852"/>
    <path d="M-29-55h42v147h-42z" fill="#eed0a1" strokeWidth="2"/>
    <path d="M45 36h45m-45 16h32" stroke="#845b3d" strokeWidth="4"/>
  </g>;
}

function Shop({scene,f,cues,index}:VisualProps) {
  const a=e(f,cue(cues,0)+7,cue(cues,0)+53);
  const b=e(f,cue(cues,1)+7,cue(cues,1)+49);
  const c=e(f,cue(cues,2)+10,cue(cues,2)+46);
  const advert=scene.id==='markdown';
  const direct=scene.id==='direct';
  const hand=advert?0:lerp(.19,.77,a)-.33*c;
  const light=index%2===0;
  return <>
    <rect width={W} height={H} fill={light?'#a7c2ae':'#a1bcb8'}/>
    <path d="M0 659Q992 643 1920 633V1080H0Z" fill={light?'#9b765e':'#657d77'}/>
    <path d="M0 782h1920m-1920 97h1920m-1920 108h1920" stroke="#473a32" strokeWidth="4" opacity=".14"/>
    {box(402,116,427,375,'#f3dec2',14)}
    {box(425,140,381,331,'#78a1a2',4,'#516963')}
    <path d="M616 140v331m-190-151h380" stroke="#e5d8b7" strokeWidth="11"/>
    {[0,1,2].map((j)=><g key={j} opacity=".65">
      {box(1250+j*157,263,114,105,'#c1d0bd',6,'#708e85',3)}
      <path d={'M'+(1270+j*157)+' 318h71'} stroke="#708e85" strokeWidth="4"/>
    </g>)}
    <path d="M1170 392h559" stroke="#516359" strokeWidth="11"/>
    <Person x={662} y={753} role="buyer" scale={1.56} gesture={hand} nod={-4*a+5*c}/>
    <Person x={1448} y={746} role="keeper" scale={1.62} flip={-1} gesture={.30+.54*b}/>
    {box(508,744,1138,172,'#a57d5e',18)}
    <path d="M501 757h1160l36-82H565z" fill="#ebc093" stroke={ink} strokeWidth="6"/>
    <Phone x={direct?1002 + 109*b : 1028-124*a+58*c} y={684-116*a-25*b} angle={-70+56*a-13*b} s={.56}/>
    <Tag x={1045+75*b} y={227+16*c} title={scene.label} value={advert?(c>.56?'29 triệu':'30 triệu'):scene.value}/>
    {direct && b>0 && <g opacity={b} transform={tr(0,27*(1-b))}>{box(1104,516,265,133,milk,8)}{label(1237,599,'Trước thuế',teal,42)}</g>}
  </>;
}

function Receipt({scene,f,cues}:VisualProps) {
  const feed=e(f,cue(cues,0)+9,cue(cues,0)+51);
  const cut=e(f,cue(cues,1)+11,cue(cues,1)+58);
  const show=e(f,cue(cues,2)+8,cue(cues,2)+44);
  const vat=scene.id==='vat';
  return <>
    <Paper/><path d="M0 731l1920-62v411H0Z" fill="#987157"/>
    <path d="M284 845l1417-46m-1270 137l816-26" stroke="#c58d65" strokeWidth="4" opacity=".6"/>
    {box(1086,183,571,286,'#426d66',28)}
    {box(1110,202,526,145,'#5e9283',16)}
    {box(1131,337,484,28,'#243e42',11)}
    <defs><clipPath id="receipt-slot"><rect x="1120" y="353" width="498" height="565"/></clipPath></defs>
    <g clipPath="url(#receipt-slot)">
      <g transform={tr(0,-431*(1-feed))}>
        <path d="M1147 333h453v519l-25-14-27 14-25-14-27 14-26-14-25 14-26-14-26 14-25-14-27 14-24-14-28 14-26-14-25 14-27-14-27 14-30-17Z" fill={milk} stroke={ink} strokeWidth="5"/>
        {label(1374,454,'Đã gồm thuế')}
        {label(1374,540,'30 triệu',teal,91)}
        <path d="M1180 590h389" stroke="#a08c6c" strokeWidth="4" strokeDasharray="12 10"/>
        <g opacity={show}>{label(1374,672,'Trước thuế')}{label(1374,758,'27,78 triệu',teal,81)}</g>
      </g>
    </g>
    <g opacity={feed} transform={tr(1372-629*cut,655-48*pulse(f,cue(cues,1)+10,cue(cues,1)+58))+' rotate('+(-8*cut)+')'}>
      {box(-202,-55,404,112,'#ecc788',7)}
      {label(0,23,show>.65?'≈ 2,22 triệu':'VAT 8%',clay,59)}
    </g>
    {vat && <g opacity={e(f,cue(cues,0)+10,cue(cues,0)+40)}>
      {label(727,348,cut>.57?'30 triệu ÷ 1,08':'100 + 8 = 108',ink,70)}
    </g>}
  </>;
}

function Desk({scene,f,cues,index}:VisualProps) {
  const a=e(f,cue(cues,0)+4,cue(cues,0)+53);
  const b=e(f,cue(cues,1)+7,cue(cues,1)+53);
  const c=e(f,cue(cues,2)+8,cue(cues,2)+51);
  const lookup=scene.id==='revenueGap';
  const early=scene.id==='promise';
  const final=scene.id==='recap';
  const limitation=final&&f>=cue(cues,2);
  const netLimit=final&&f>=cue(cues,2)+90;
  return <>
    <Blueprint/>
    <path d="M354 284Q692 226 1017 268Q1379 223 1750 286V873Q1390 817 1017 874Q622 819 354 875Z" fill="#102232" opacity=".7" transform="translate(14 21)"/>
    <path d="M354 284Q692 226 1017 268Q1379 223 1750 286V873Q1390 817 1017 874Q622 819 354 875Z" fill={milk} stroke="#c4a981" strokeWidth="7"/>
    <path d="M1017 270v604" stroke="#b7a186" strokeWidth="5"/>
    {[392,456,520,584,648,712,776,840].map(y=><path key={y} d={'M405 '+y+'h542m150 0h580'} stroke="#9f967e" opacity=".26" strokeWidth="3"/>)}
    {lookup ? <>
      {label(1010,195,'Sổ iPhone',gold,76)}
      <g opacity={a}>{label(701,401,'Doanh thu cả năm')}{label(701,531,'Có số',teal,85)}</g>
      <g opacity={b} transform={tr(20*(1-b),0)}>{label(1376,401,'Giá vốn từng máy')}{label(1376,530,'?',clay,118)}</g>
      <path d="M1195 595h352" stroke={clay} strokeWidth="7" pathLength="1" strokeDasharray="1" strokeDashoffset={1-c}/>
    </> : <>
      {label(1035,194,early?'Mua trực tiếp':limitation?'Dữ liệu còn thiếu':'Phép tính minh họa',gold,76)}
      {early ? <>
        <image href={staticFile('photos/iphone.jpg')} x="514" y={355-12*a} width="359" height="435"/>
        {label(1368,446,'Lãi gộp minh họa')}{label(1368,580,'≈ 10,9 triệu',teal,90)}
        {b>0 && <path d="M1187 624h364" stroke={teal} strokeWidth="7" pathLength="1" strokeDasharray="1" strokeDashoffset={1-b}/>}
      </> : limitation ? <>
        <Phone x={726} y={577} s={.76} angle={-8}/>
        {label(1381,477,netLimit?'Lãi ròng từng máy':'Giá Apple nhận qua đại lý',ink,53)}
        {label(1381,664,'?',clay,123)}
      </> : <>
        <g transform={tr(79*(1-a),0)}>{label(711,405,'Giá trước thuế')}{label(711,524,'27,78 triệu',teal,87)}</g>
        <g opacity={final?b:Math.max(a,b)}>{label(1370,405,'Biên lãi nhóm sản phẩm',ink,44)}{label(1370,524,'39,3%',teal,87)}</g>
        <g opacity={b}>{label(1019,515,'×',clay,80)}<rect x="567" y="584" width={948} height="23" rx="11" fill="#c0a786"/><rect x="567" y="584" width={373*b} height="23" rx="11" fill="#2b796a"/></g>
        <g opacity={b} transform={tr(0,31*(1-b))}>{label(1050,746,scene.value,teal,108)}{label(1050,813,'Lãi gộp minh họa')}</g>
      </>}
    </>}
  </>;
}

function Bench({scene,f,cues}:VisualProps) {
  const a=e(f,cue(cues,0)+8,cue(cues,0)+60);
  const b=e(f,cue(cues,1)+12,cue(cues,1)+65);
  const c=e(f,cue(cues,2)+11,cue(cues,2)+68);
  const join=scene.id==='assembly';
  const study=scene.id==='rd';
  const spread=join?1-b:a;
  return <>
    <rect width={W} height={H} fill={study?'#344e61':'#4c7775'}/>
    <path d="M0 656H1920V1080H0Z" fill="#53615e"/>
    {box(403,278,1330,469,'#8bb2aa',22)}
    {box(430,301,1276,418,'#7ea9a1',16,'#355a5a')}
    <path d="M457 359h1215m-1215 282h1215" stroke="#507f78" strokeWidth="4" strokeDasharray="14 12"/>
    {label(1056,207,scene.label,milk,68)}
    <g transform={tr(1119-236*spread,514-38*spread)+' rotate(-16)'}>
      {box(-98,-143,196,288,'#658295',18)}
      {box(-72,-109,138,214,'#cad8ba',11)}
      <path d="M-49 40h91m-90 32h52" stroke="#718b80" strokeWidth="5"/>
    </g>
    <g transform={tr(1124+46*spread,492-42*spread)+' rotate('+(-16+11*spread)+')'}>
      {box(-70,-105,140,207,'#d7c49d',16)}
      <path d="M-58-34h113m-113 24h113" stroke="#b18854" strokeWidth="4"/>
    </g>
    <g transform={tr(1138+290*spread,489-10*spread)+' rotate('+(-16+22*spread)+')'}>
      {box(-48,-97,96,185,'#407c68',12)}
      {box(-30,-53,58,66,'#88b89e',4)}
      <path d="M-23 49H33M-23 63h41" stroke="#b5c4a2" strokeWidth="3"/>
    </g>
    {(!join||b>.45)&&<g opacity={join?b:1}><Phone x={1136-517*spread+121*c} y={485-9*spread} angle={-16+8*a} s={.84}/></g>}
    <Person x={1494} y={923} role="operator" scale={1.34} flip={-1} gesture={.09+.74*c} nod={-7*b}/>
    {c>.1 && <g opacity={c}><path d="M1345 786q90-86 220-85" stroke={gold} strokeWidth="5" fill="none" strokeDasharray="12 9"/><circle cx={1558} cy={703} r={17} stroke={gold} strokeWidth="5" fill="none"/></g>}
  </>;
}

function Warehouse({scene,f,cues}:VisualProps) {
  const a=e(f,cue(cues,0)+12,cue(cues,0)+63);
  const b=e(f,cue(cues,1)+9,cue(cues,1)+61);
  const c=e(f,cue(cues,2)+7,cue(cues,2)+56);
  const risk=scene.id==='risk';
  return <>
    <rect width={W} height={H} fill="#49656d"/>
    <path d="M0 707h1920v373H0z" fill="#637777"/>
    {box(435,291,1271,402,'#38535a',14)}
    {[0,1,2].map(i=><g key={i}>
      {box(470+i*404,325,364,325,'#77938f',3,'#344b53',5)}
      <path d={'M'+(470+i*404)+' 580h364'} stroke="#263d46" strokeWidth="8"/>
      <Parcel x={654+i*404+(i===0&&!risk?191*b:0)} y={500+(i===0&&!risk?142*b:0)-17*pulse(f,cue(cues,0)+7,cue(cues,0)+46)} s={.68}/>
    </g>)}
    {label(1070,203,scene.label,gold,70)}
    <Person x={1564-150*c} y={887} role="operator" scale={1.41} flip={-1} gesture={.19+.57*b}/>
    {risk ? <g opacity={b}>{box(768,749,493,121,milk,13)}{label(1014,825,c>.55?'Vốn nằm trong hàng':'Thêm một tuần',ink,48)}</g> :
      <g opacity={c}><path d="M854 857h422" stroke={gold} strokeWidth="6" strokeDasharray="14 11"/><path d="m1278 858-29-18v36z" fill={gold}/></g>}
  </>;
}

function Balance({scene,f,cues}:VisualProps) {
  const a=e(f,cue(cues,0)+8,cue(cues,0)+52);
  const b=e(f,cue(cues,1)+8,cue(cues,1)+52);
  const c=e(f,cue(cues,2)+8,cue(cues,2)+54);
  const weight=scene.id==='weight'||scene.id==='mix';
  const variants=scene.id==='variants';
  return <>
    <Paper/>
    <path d="M0 858l1920-70v300H0z" fill="#a28262"/>
    {label(1040,187,scene.label,ink,73)}
    {weight ? <>
      <path d="M1040 504L923 827h234Z" fill="#557d72" stroke={ink} strokeWidth="6"/>
      <g transform={'rotate('+((scene.id==='mix'?10:-7)*b)+' 1040 525)'}>
        <path d="M538 527h1004" stroke={ink} strokeWidth="16" strokeLinecap="round"/>
        <path d="M562 529l-84 118h168zM1519 529l-84 118h168z" fill="none" stroke="#6a7c72" strokeWidth="5"/>
        <path d="M432 645h262l-47 78H483zM1383 645h259l-48 78h-162z" fill="#dab995" stroke={ink} strokeWidth="5"/>
        <Puck x={551} y={619} r={49} label="30"/>
        <Puck x={1515} y={620-16*a} r={47} label="10"/>
        {scene.id==='mix' && b>0 && <g opacity={b}><Puck x={1538} y={537-61*(1-b)} r={43} label="10"/></g>}
      </g>
      {label(553,772,'Lãi 12 đồng',teal,43)}{label(1516,772,'Lãi 2 đồng',teal,43)}
      {b>0&&<g opacity={b}>{label(1042,373,scene.id==='mix'&&c>.45?'32%':'35%',teal,125)}</g>}
    </> : <>
      <path d="M432 504h1239v220H432Z" fill="#dbc5a5" stroke={ink} strokeWidth="6"/>
      <rect x="443" y="511" width={variants?1221*(.30+.15*b):1221*.607} height="207" fill={teal}/>
      <rect x={variants?443+1221*(.30+.15*b):443+1221*.607} y="511" width={variants?1221*(.70-.15*b):1221*.393} height="207" fill={amber}/>
      {label(1045,368,variants?(b>.55?'45% · 12,5 triệu':'30% · 8,33 triệu'):'27,78 triệu',ink,81)}
      {variants ? <g opacity={b}>{label(1051,804,'Hai giả định minh họa',ink,44)}</g> : <>
        {label(822,606,'Giá vốn giả định',milk,42)}{label(822,673,'≈ 16,86 triệu',milk,65)}
        {label(1426,606,'Lãi gộp',ink,42)}{label(1426,673,'≈ 10,92 triệu',ink,65)}
      </>}
    </>}
  </>;
}

function Transfer({scene,f,cues}:VisualProps) {
  const a=e(f,cue(cues,0)+13,cue(cues,0)+59);
  const b=e(f,cue(cues,1)+8,cue(cues,1)+66);
  const c=e(f,cue(cues,2)+5,cue(cues,2)+58);
  const questions=scene.id==='threeQuestions';
  const steps=questions?['Giá hãng ghi nhận','Giá vốn của máy','Lãi gộp hay lãi ròng?']:['Bên cung cấp','Đại lý','Người mua'];
  return <>
    <rect width={W} height={H} fill="#678e8b"/>
    <path d="M0 785l1920-54v349H0z" fill="#627a70"/>
    {label(1060,209,scene.label,milk,76)}
    <path d="M534 675H1658" stroke="#edc889" strokeWidth="6" strokeDasharray="15 14"/>
    {steps.map((s,i)=><g key={s}>
      {box(426+i*442,653,377,151,i%2?'#d7b17e':'#e9c793',12)}
      {label(614+i*442,745,s,ink,s.length>19?36:46)}
      {questions ? <g opacity={[a,b,c][i]}>{box(498+i*442,413,229,173,milk,7)}{label(612+i*442,531,'?',clay,101)}</g> :
        <Person x={614+i*442} y={663} role={i===0?'operator':i===1?'keeper':'buyer'} scale={1.25} flip={i===2?-1:1} gesture={.22+.59*[a,b,c][i]}/>}
    </g>)}
    {!questions && <>
      <Phone x={614+442*a+442*b} y={592-73*pulse(f,cue(cues,1)+8,cue(cues,1)+66)} s={.45} angle={-51+31*b}/>
      <Tag x={930+268*b} y={358} title={b>.6?'Hóa đơn người mua':'Phiếu kênh phân phối'} value={b>.6?'30 triệu':'?'}/>
    </>}
  </>;
}

function LedgerCalendar({scene,f,cues}:VisualProps) {
  const a=e(f,cue(cues,0)+8,cue(cues,0)+56);
  const b=e(f,cue(cues,1)+8,cue(cues,1)+72);
  const c=e(f,cue(cues,2)+9,cue(cues,2)+63);
  const calendar=scene.kind==='calendar';
  return <>
    <rect width={W} height={H} fill={calendar?'#9db7a9':'#719888'}/>
    <path d="M0 761l1920-68v387H0z" fill="#95715b"/>
    {box(438,307,1234,533,'#9a7255',13)}
    {box(421,286,1234,524,milk,11)}
    {label(1055,218,scene.label,ink,77)}
    {calendar ? <>
      {label(737,413,'Khi giao máy')}{label(1387,412,'Theo thời gian')}
      <Phone x={737} y={588} s={.59} angle={-8+8*a}/>
      <path d="M954 565h530" stroke="#9ca595" strokeWidth="7" strokeDasharray="12 13"/>
      {[0,1,2,3].map(i=><g key={i} opacity={Math.max(0,Math.min(1,b*5-i))}>
        {box(1137+i*112,542,79,62,i%2?amber:mint,5)}{label(1176+i*112,586,'✓',teal,42)}
      </g>)}
      {c>0 && <g opacity={c}>{label(1386,733,'Phần dịch vụ đi kèm',teal,45)}</g>}
    </> : <>
      {label(755,424,'Lãi gộp')}{label(1389,424,'Lãi ròng')}
      <path d="M1056 310v455" stroke="#b5a186" strokeWidth="5"/>
      {['Chi phí hoạt động','Khoản ngoài hoạt động','Thuế thu nhập'].map((s,i)=><g key={s} opacity={[a,b,c][i]} transform={tr(-110*(1-[a,b,c][i]),0)}>
        {box(540,474+i*91,437,75,i%2?amber:mint,8)}{label(758,524+i*91,s,ink,40)}
      </g>)}
      {label(1388,647,'?',clay,140)}
    </>}
  </>;
}

function Clip({scene, clip, frame}: {scene:Scene; clip:NonNullable<Scene["inserts"]>[number]; frame:number}) {
  const reveal=e(frame,clip.actionFrame,clip.actionFrame+30);
  const finish=e(frame,clip.actionFrame+21,clip.actionFrame+54);
  const side=clip.side;
  const x=side==='left'?342:1586;
  const boxX=side==='left'?74:1319;
  const by=clip.top?158:402;
  const t=clip.kind;
  const oneObject=['direct','logistics','assembly','rd'].includes(scene.id);
  const operation=scene.id==='direct'||clip.file.startsWith('06-')?'Đóng hộp':scene.id==='logistics'?'Rời kệ':scene.id==='rd'?'Kiểm tra bo mạch':'Siết vít';
  return <>
    <div style={{position:'absolute',inset:0,background:'linear-gradient(120deg,#173248,#254e50)'}}/>
    <div style={{position:'absolute',left:side==='left'?460:74,top:102,width:1386,height:780}}>
      <OffthreadVideo src={staticFile('footage/'+clip.file)} muted style={{width:'100%',height:'100%',objectFit:'contain'}}/>
    </div>
    <svg style={{position:'absolute',inset:0}} width={W} height={H}>
      <LiveActionTrace scene={scene.id} side={side} frame={frame} hit={clip.actionFrame} file={clip.file}/>
      <path d={side==='left'?'M554 496q-65-25-121-49':'M1350 506q71-36 145-65'} stroke={gold} strokeWidth="7" fill="none" pathLength="1" strokeDasharray="1" strokeDashoffset={1-reveal}/>
      {oneObject ? label(x,by+56,operation,milk,53) : t==='bench' ? <g transform={tr(x,by+144)}>
        {label(0,-105,'Linh kiện',milk,57)}
        <Phone x={60} y={88-46*reveal} s={.65} angle={-6}/>
        <g transform={tr(-20-87*reveal,121+65*reveal)+' rotate('+(-19*reveal)+')'} opacity={reveal}>
          {box(-62,-74,124,153,'#dfbc84',13)}{box(-39,-51,79,92,'#459176',7)}
        </g>
      </g> : t==='warehouse' || t==='transfer' ? <g transform={tr(x,by+135)}>
        {label(0,-98,t==='warehouse'?'Qua kho':'Giao máy',milk,58)}
        <path d="M-193 104h386" stroke={gold} strokeWidth="5" strokeDasharray="12 8"/>
        <Parcel x={-97+213*reveal} y={61-35*pulse(frame,clip.actionFrame,clip.actionFrame+30)} s={.64} open={t==='warehouse'?0:finish*.34}/>
      </g> : <>
        <g transform={tr((side==='left'?-1:1)*33*(1-reveal),52*(1-reveal))}>
          <Tag x={x} y={by+66} title={clip.title} value={clip.before} w={498}/>
        </g>
        {clip.result && <g transform={tr(0,25*(1-finish))} opacity={finish}>
          {box(boxX,by+175,531,131,'#173947',12,'#9fba9c',4)}
          {label(x,by+221,clip.resultLabel,milk,37)}
          {label(x,by+286,clip.result,gold,61)}
        </g>}
      </>}
    </svg>
  </>;
}

function SceneView({scene,index}: {scene:Scene; index:number}) {
  const f=useCurrentFrame();
  const cues=scene.beats.map(t=>t.at);
  const active=scene.inserts.find(clip=>f>=clip.at&&f<clip.at+clip.frames);
  const beat=scene.beats.filter(t=>f>=t.at).length-1;
  const current=cue(cues,Math.max(0,beat));
  const props={scene,f,cues,index};
  const useEvidence=['revenue','margin','channel','costs','services'].includes(scene.kind);
  if (scene.id==='ident') return <AbsoluteFill>
    <Img src={staticFile('open.png')} style={{width:W,height:H}}/>
    <div style={{position:'absolute',left:552,top:586,width:145,height:135,background:'radial-gradient(ellipse,#ffd65855,transparent 68%)',opacity:.22+.73*pulse(f,4,89)}}/>
  </AbsoluteFill>;
  let art:React.ReactNode;
  if (useEvidence) {
    const at = scene.id==='margin' || scene.id==='services' ? cues[0]+155 : scene.id==='costs' ? cues[1]+125 : cues[1]+27;
    art=<IPhoneLongEvidence kind={scene.kind as IPhoneEvidenceKind} frame={f} cues={[at]}/>;
  } else {
    switch (scene.kind) {
      case 'shop': art=<Shop {...props}/>; break;
      case 'receipt': art=<Receipt {...props}/>; break;
      case 'bench': art=<Bench {...props}/>; break;
      case 'warehouse': art=<Warehouse {...props}/>; break;
      case 'balance': art=<Balance {...props}/>; break;
      case 'transfer': art=<Transfer {...props}/>; break;
      case 'ledger':
      case 'calendar': art=<LedgerCalendar {...props}/>; break;
      case 'night': art=<><Night/>{label(1102,498,'Hẹn gặp lại bạn',gold,94)}<circle cx="551" cy="624" r={149+17*Math.sin(f/26)} fill={gold} opacity=".11"/></>; break;
      default: art=<Desk {...props}/>;
    }
  }
  const ending=scene.id==='bye';
  const pose=ending?'12-waving':beat<1?scene.pose:beat===1?'11-point-right':scene.endPose;
  const width=ending?496:active?345:useEvidence?320:369;
  const x=ending?523:active?.side==='left'?172:180;
  return <AbsoluteFill style={{background:ink}}>
    <style>{'@font-face{font-family:Baloo;src:url('+staticFile('fonts/Baloo2-ExtraBold.ttf')+');font-weight:100 900}@font-face{font-family:Be;src:url('+staticFile('fonts/BeVietnamPro-Bold.ttf')+');font-weight:100 900}'}</style>
    {active ? <Sequence from={active.at} durationInFrames={active.frames}><Clip scene={scene} clip={active} frame={f-active.at}/></Sequence> :
      <svg width={W} height={H}><Defs/>{art}</svg>}
    <Owl pose={pose} x={x} y={ending?944:1046} w={width}
      move={-7*pulse(f,current,current+32)} angle={-3.3*pulse(f,current,current+26)}/>
    <Img src={staticFile('logo.png')} style={{position:'absolute',width:135,right:38,bottom:36}}/>
  </AbsoluteFill>;
}

registerRoot(()=><>{timeline.scenes.map((scene,index)=>
  <Composition key={scene.id} id={'IPhone-'+scene.id} component={SceneView} durationInFrames={scene.frames}
    defaultProps={{scene,index}} width={W} height={H} fps={30}/>
)}</>);


