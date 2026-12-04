import React from 'react';
import {AbsoluteFill, Composition, Img, OffthreadVideo, registerRoot, Sequence, staticFile, useCurrentFrame} from 'remotion';
import {Defs} from './hpg-ova-proof/world';
import {Owl, Person, Night, Paper, Blueprint, box, word, e, tr, ink, cream, gold, mint} from './hpg-complete/stage';
import timing from '../../../../videos/2026-11-25-iphone-loi-bao-nhieu/timeline.json';

type Scene = typeof timing.scenes[number];
const W = 1920;
const H = 1080;
const teal = '#24675d';
const green = '#b9d8c2';
const rust = '#a9493e';
const milk = '#fff5dd';
const label = (x: number, y: number, value: string, color = ink) => word(x, y, value, 43, color);
const surface = (back: string, floor: string) => <>
  <rect width={W} height={H} fill={back}/>
  <path d="M0 778L1920 733V1080H0Z" fill={floor}/>
  <path d="M0 778L1920 733" stroke={ink} strokeWidth="6" opacity=".27"/>
</>;

function Phone({x, y, size = 1, angle = 0, dark = false}: {
  x: number; y: number; size?: number; angle?: number; dark?: boolean;
}) {
  return <g transform={tr(x, y) + ' rotate(' + angle + ') scale(' + size + ')'}>
    {box(-94, -156, 188, 312, '#141e2a', 27)}
    {box(-83, -145, 166, 287, dark ? '#426c75' : '#a4d7c7', 22, '#44606b', 3)}
    <path d="M-79 69Q-20 -14 81 -71V-114Q-13 -80 -79 22Z" fill="#ecf5da" opacity=".32"/>
    <path d="M-28 -132h56M-27 124h54" stroke="#152e3a" strokeWidth="6" strokeLinecap="round"/>
  </g>;
}

function Price({x, y, title, value, fill = milk}: {
  x: number; y: number; title: string; value: string; fill?: string;
}) {
  return <g transform={tr(x, y)}>
    <path d="M-269-84H214L270-26V84H-269Z" fill={ink} opacity=".24" transform="translate(5 11)"/>
    <path d="M-269-84H214L270-26V84H-269Z" fill={fill} stroke={ink} strokeWidth="6" strokeLinejoin="round"/>
    <circle cx="225" cy="-27" r="12" fill="#ab8d6a"/>
    {label(-10, -24, title)}
    {word(-10, 52, value, 76, teal)}
  </g>;
}

function Counter({frame, beat, kind}: {frame: number; beat: number; kind: 'hook' | 'retail' | 'answer'}) {
  const inMotion = e(frame, beat + 7, beat + 46);
  const after = e(frame, beat + 43, beat + 70);
  if (kind === 'answer') return <>
    {surface('#8ab4a7', '#687f73')}
    <path d="M354 225Q695 146 962 207T1676 180M350 258Q695 180 962 240T1676 211" stroke="#f3e0b7" strokeWidth="7" opacity=".38" fill="none"/>
    {box(511, 342, 1125, 492, '#a67555', 22)}
    {box(528, 319, 1092, 469, milk, 20)}
    <path d="M1076 322v460" stroke="#b4a27f" strokeWidth="6"/>
    {word(1060, 247, frame < beat ? 'Phép tính minh họa' : 'Lãi từng chiếc?', 76)}
    <image href={staticFile('iphone-photo.jpg')} x={626 + 12 * inMotion} y={355} width={268} height={405} preserveAspectRatio="xMidYMid meet"/>
    <g transform={tr(0, 16 * (1 - inMotion))}>
      {frame < beat && label(1334, 461, 'Lãi gộp minh họa')}
      <path d="M1158 490h352M1168 647h332" stroke="#b6a587" strokeWidth="4"/>
      {word(1334, 602, frame < beat ? '≈ 10,9 triệu' : 'Apple không công bố', frame < beat ? 85 : 45, frame < beat ? teal : rust)}
    </g>
  </>;
  if (kind === 'retail') return <>
    {surface('#58918e', '#77918a')}
    <path d="M0 151h1920M0 208h1920M0 257h1920" stroke="#74a2a0" strokeWidth="4"/>
    {box(472, 679, 453, 154, '#bb845c', 12)}
    {box(1208, 679, 481, 154, '#bb845c', 12)}
    <Person x={657} y={728} role="operator" scale={1.44} gesture={.55 - .31 * inMotion}/>
    <Person x={1479} y={728} role="keeper" scale={1.58} flip={-1} gesture={.15 + .66 * inMotion}/>
    <path d="M825 590h540" stroke="#f9e7bb" strokeWidth="8" opacity=".57" strokeDasharray="19 14"/>
    <Phone x={825 + 533 * inMotion} y={580 - 65 * Math.sin(Math.PI * inMotion)} size={.45} angle={-72 + 32 * inMotion}/>
    {label(695, 789, 'Apple', milk)}
    {label(1450, 789, 'Đại lý', milk)}
    <g transform={'translate(0 ' + (-30 * after) + ')'}>
      <Price x={1064} y={313} title="Giá cho kênh phân phối" value="?"/>
    </g>
  </>;
  return <>
    {surface('#a9c8b8', '#9a755d')}
    {box(400, 139, 510, 362, '#e8dec0', 18)}
    {box(423, 162, 465, 315, '#779ca0', 12, '#395763')}
    <path d="M433 449h445M652 169v289" stroke="#dbcaa8" strokeWidth="14"/>
    {box(513, 717, 1136, 205, '#a47354', 20)}
    <path d="M514 732h1135l51-81H575Z" fill="#dfb787" stroke={ink} strokeWidth="6"/>
    <Person x={1407} y={727} role="keeper" scale={1.68} flip={-1} gesture={.46 + .21 * inMotion}/>
    <Person x={663} y={742} role="buyer" scale={1.72} gesture={.29 + .43 * inMotion} nod={-5 * inMotion}/>
    <Phone x={911 + 126 * inMotion} y={636 - 111 * inMotion} size={.73} angle={-63 + 56 * inMotion} />
    <g transform={tr(0, -12 * inMotion)}>
      <Price x={1062} y={119} title="Chiếc iPhone" value="30 triệu"/>
    </g>
    {after > 0 && <path d="M1034 371q-63 40-53 85" fill="none" stroke={rust} strokeWidth={6} opacity={after}/>}
  </>;
}

function Receipt({f, cues}: {f: number; cues: number[]}) {
  const feed = e(f, cues[0] + 8, cues[0] + 50);
  const split = e(f, cues[1] + 10, cues[1] + 55);
  return <>
    <Paper/>
    <path d="M0 722Q645 696 1920 675V1080H0Z" fill="#b98967"/>
    <path d="M379 931h1123m-743 72h941" stroke="#8d644e" strokeWidth="5" opacity=".42"/>
    {box(1103, 196, 539, 271, '#406e6a', 32)}
    {box(1123, 222, 499, 128, '#68998c', 24, '#2a5457')}
    {box(1164, 330, 425, 31, '#253e42', 8)}
    <circle cx="1550" cy="275" r="11" fill={mint} stroke="#243d40" strokeWidth="4"/>
    <defs><clipPath id="printer-exit"><rect x="1134" y="345" width="479" height="574"/></clipPath></defs>
    <g clipPath="url(#printer-exit)">
      <g transform={tr(0, -330 * (1 - feed))}>
        <path d="M1167 337h419v455l-24-15-26 15-24-15-27 15-24-15-26 15-24-15-28 15-24-15-25 15-24-15-29 15-24-15-26 15-28-15-34 15Z" fill={milk} stroke={ink} strokeWidth="6"/>
        {label(1375, 436, 'Giá đã gồm thuế')}
        {word(1376, 531, '30 triệu', 77, teal)}
        <path d="M1204 574h344" stroke="#988a74" strokeWidth="4" strokeDasharray="10 11"/>
      </g>
    </g>
    <g transform={tr(1376 - 611 * split, 650 - 26 * Math.sin(Math.PI * split)) + ' rotate(' + (-6 * split) + ')'} opacity={feed}>
      {box(-195, -61, 390, 122, '#f1cf97', 6, ink)}
      {word(0, 25, 'VAT 8%', 65, '#72502a')}
    </g>
    {split > .67 && <g opacity={e(f, cues[1] + 43, cues[1] + 55)}>
      {word(1377, 660, '27,78 triệu', 70, teal)}
      {label(1377, 713, 'Giá trước thuế')}
    </g>}
  </>;
}

function Report({f, cues}: {f: number; cues: number[]}) {
  const focus = e(f, cues[1] - 2, cues[1] + 28);
  const family = e(f, cues[2] + 4, cues[2] + 45);
  const x = 365 - 10 * family;
  const y = 84;
  const scale = 1.05;
  return <>
    <rect width={W} height={H} fill="#3e6a66"/>
    <path d="M0 805L1920 607V1080H0Z" fill="#335653"/>
    <path d="M0 905l1920-198m-1153 192 1001-101" stroke="#82a099" opacity=".21" strokeWidth="5"/>
    {box(x + 11, y + 13, 612 * scale, 792 * scale, '#1f4847', 0, 'none')}
    <image href={staticFile('report.png')} x={x} y={y} width={612 * scale} height={792 * scale}/>
    <rect x={x + 389 * scale} y={y + 169 * scale} width={35 * scale} height={15 * scale} fill="none" stroke="#b14539" strokeWidth="3" opacity={focus}/>
    <g opacity={focus} transform={tr(19 * (1 - focus), 0)}>
      <path d={'M' + (x + 426 * scale) + ' ' + (y + 176 * scale) + 'L1045 362'} stroke="#edc571" strokeWidth="4"/>
      {box(1041, 271, 825, 231, '#fffdf4', 12, '#173939')}
      <svg x="1067" y="285" width="772" height="200" viewBox="55 157 379 31" overflow="hidden">
        <image href={staticFile('report.png')} width="612" height="792"/>
        <rect x="389" y="169" width="35" height="15" fill="none" stroke="#b14539" strokeWidth="2"/>
      </svg>
      {word(1453, 642 - 26 * family, '39,3%', 118, gold)}
      {label(1453, 702 - 26 * family, 'Biên lãi gộp nhóm sản phẩm', milk)}
      {label(1453, 754 - 26 * family, 'Năm tài chính 2026', milk)}
    </g>
    {family > 0 && <g transform={tr(1442, 840 + 27 * (1 - family))} opacity={family}>
      <Phone x={-210} y={13} size={.30}/>
      {box(-106, -31, 143, 86, '#a6c7bb', 7)}
      <path d="M-122 55H53l-17 13H-109Z" fill="#e5d2a2" stroke={ink} strokeWidth="4"/>
      {box(90, -36, 157, 107, '#89aeaa', 9)}
      {box(100, -25, 136, 86, '#bbd9c6', 5, ink, 3)}
    </g>}
    {word(x, 972, 'Apple Form 10-K · FY2026 · trang 27', 45, milk, 'start', false)}
  </>;
}

function Estimate({f, cues}: {f: number; cues: number[]}) {
  const slide = e(f, cues[0] + 5, cues[0] + 53);
  const cut = e(f, cues[1] + 8, cues[1] + 60);
  const result = e(f, cues[1] + 47, cues[1] + 82);
  return <>
    <Blueprint/>
    <path d="M348 286Q678 218 1012 259Q1344 232 1734 290V846Q1416 820 1015 874Q706 830 348 872Z" fill="#102538" opacity=".66" transform="translate(17 24)"/>
    <path d="M348 286Q678 218 1012 259Q1344 232 1734 290V846Q1416 820 1015 874Q706 830 348 872Z" fill={milk} stroke="#c7ac84" strokeWidth="7"/>
    <path d="M1012 262v604" stroke="#b6a284" strokeWidth="5"/>
    {[373, 431, 489, 547, 605, 663, 721, 779].map(y => <path key={y} d={'M400 ' + y + 'h548m146 0h575'} stroke="#b4ae9a" strokeWidth="2" opacity=".42"/>)}
    {word(1054, 178, 'Phép tính minh họa', 76, gold)}
    <g transform={tr(48 * (1 - slide), 0)}>
      {label(733, 379, 'Giá trước thuế')}
      {word(733, 473, '27,78 triệu', 96, teal)}
      {label(1338, 379, 'Biên lãi gộp giả định')}
      {word(1338, 473, '39,3%', 96, teal)}
      {word(1016, 465, '×', 82, rust)}
    </g>
    <path d="M572 565H1510" stroke="#c6b89d" strokeWidth="13" strokeLinecap="round"/>
    <rect x="570" y="555" width="938" height="22" rx="11" fill="#a98c72"/>
    <rect x="570" y="555" width={369 * cut} height="22" rx="11" fill={teal}/>
    <path d={'M' + (570 + 369 * cut) + ' 547v40'} stroke={ink} strokeWidth="4" opacity={cut}/>
    <g opacity={result} transform={tr(0, 18 * (1 - result))}>
      {word(1045, 714, '≈ 10,9 triệu', 111, teal)}
      {label(1045, 782, 'Lãi gộp minh họa')}
    </g>
  </>;
}

function Ledger({f, cue}: {f: number; cue: number}) {
  const a = e(f, cue + 12, cue + 49);
  const b = e(f, cue + 44, cue + 82);
  const c = e(f, cue + 76, cue + 105);
  return <>
    {surface('#8bb4a9', '#8b6955')}
    {box(491, 256, 1128, 579, '#745847', 22, '#263d3c')}
    {box(478, 229, 1126, 574, milk, 18, '#2a4545')}
    <path d="M1028 232v561" stroke="#9f957c" strokeWidth="6"/>
    {word(745, 343, 'Chi phí', 72)}
    {word(1312, 345, 'Lãi ròng', 72)}
    {[['Nghiên cứu', a], ['Bán hàng', b], ['Quản lý', c]].map(([name, phase], i) => {
      const t = Number(phase);
      const y = 462 + i * 104;
      return <g key={name} transform={tr(-132 * (1 - t), 0)} opacity={t}>
        {box(553, y - 65, 391, 87, i % 2 ? '#e6ca9e' : green, 8, ink, 4)}
        {label(748, y - 7, String(name))}
      </g>;
    })}
    <path d="M1108 474h406m-406 176h406" stroke="#b6a587" strokeWidth="4"/>
    {word(1313, 617, '?', 138, rust)}
    {c > .1 && <g opacity={c}>{label(1310, 727, 'Còn tính thuế thu nhập')}</g>}
  </>;
}

function FootageGraphic({id, frame}: {id: string; frame: number}) {
  if (id === 'cost') {
    const t = e(frame, 23, 61);
    return <>
      <Phone x={1580} y={549 - 59 * t} size={.9} angle={-8}/>
      <g transform={tr(1503 - 85 * t, 576 + 99 * t) + ' rotate(' + (-14 * t) + ')'} opacity={t}>
        {box(-65, -107, 130, 214, '#d6bc83', 12)}
        {box(-43, -80, 86, 118, '#42776e', 8)}
        {box(-20, -50, 40, 44, '#99c9ad', 5)}
        <path d="M-46 58h92m-67 21h42" stroke="#6e664e" strokeWidth="4"/>
      </g>
      {word(1580, 278, 'Linh kiện', 69, milk)}
    </>;
  }
  if (id === 'retail') {
    const receipt = e(frame, 30, 50);
    const branch = e(frame, 118, 136);
    return <>
      <path d="M1340 650Q1412 630 1470 578" stroke={gold} opacity={receipt} strokeWidth="8" fill="none"/>
      <g transform={tr(26 * (1 - receipt), 43 * (1 - receipt))} opacity={receipt}>
        <Price x={1578} y={352} title="Giá bạn trả" value="30 triệu"/>
      </g>
      {branch > 0 && <g transform={tr(0, 20 * (1 - branch))} opacity={branch}>
        {box(1460, 492, 395, 124, '#17323e', 12, gold, 4)}
        {label(1657, 544, 'Giá Apple nhận', milk)}
        {word(1657, 601, '?', 64, gold)}
      </g>}
    </>;
  }
  if (id === 'answer') {
    const t = e(frame, 11, 35);
    return <>
      <g transform={tr(27 * (1 - t), 26 * (1 - t))}>
        {box(1302, 169, 554, 321, '#153641', 22, '#78a79c', 4)}
        {label(1579, 234, 'Mua trực tiếp', milk)}
        <path d="M1349 252h461" stroke="#638e87" strokeWidth="3"/>
        {word(1580, 330, '27,78 × 39,3%', 60, milk)}
        <g opacity={t}>{word(1580, 419, '≈ 10,9 triệu', 73, gold)}{label(1580, 469, 'Lãi gộp minh họa', milk)}</g>
      </g>
    </>;
  }
  const lift = e(frame, 53, 86);
  return <>
    <path d="M1399 546Q1462 530 1534 430" stroke={gold} strokeWidth="6" fill="none" pathLength="1" strokeDasharray="1" strokeDashoffset={1 - lift}/>
    <g transform={tr(24 * (1 - lift), 94 * (1 - lift))}>
      <Price x={1578} y={399} title="Giá trên thẻ" value="30 triệu"/>
    </g>
  </>;
}

function Insert({scene, frame}: {scene: Scene; frame: number}) {
  const n = scene.insert!.frames;
  const t = e(frame, 5, n * .72);
  const follow = e(frame, n * .37, n * .85);
  const kind = scene.id;
  const note = (x:number, y:number, v:string, sz:number) => word(x,y,v,sz,milk);
  return <>
    <div style={{position: 'absolute', inset: 0}}>
      <OffthreadVideo src={staticFile('footage/' + scene.id + '.mp4')} muted style={{width: '100%', height: '100%', objectFit: 'contain'}}/>
    </div>
    <svg width={W} height={H} style={{position: 'absolute', inset: 0}}>
      <defs><linearGradient id="foot-shade"><stop stopColor="#102938" stopOpacity=".95"/><stop offset=".78" stopColor="#102938" stopOpacity=".8"/><stop offset="1" stopColor="#102938" stopOpacity="0"/></linearGradient></defs>
      <path d="M0 0h800v318Q388 368 0 330Z" fill="url(#foot-shade)"/>
      {kind === 'cost' ? <g>
        <g transform={tr(245-75*t,189)+' rotate(-14)'}>{box(-62,-94,124,188,'#cfb177',18)}
          {box(-39,-56,78,90,teal,7)}<path d="M-32 54h64m-64 12h44" stroke={ink} strokeWidth="6"/></g>
        <Phone x={245+65*t} y={188-13*t} angle={-14} size={.61}/>
        {note(522,143,'Màn hình',53)}{note(522,215,'Linh kiện',53)}
      </g> : kind === 'answer' ? <g>
        {note(295,84,'Lãi gộp minh họa',55)}
        <rect x="65" y="112" width="465" height="49" rx="8" fill="#8a9d9b" stroke={milk} strokeWidth="4"/>
        <rect x="67" y="114" width={461*.393*t} height="45" rx="6" fill={gold}/>
        <g opacity={.25+.75*t}>{note(300,253,'≈ 10,9 triệu',81)}</g>
      </g> : kind === 'retail' ? <g>
        {note(305,78,'Giá khách trả',54)}
        <g transform={tr(88,103)}>{box(0,0,432,105,milk,9)}{word(216,72,'30 triệu',76,teal)}</g>
        <path d="M98 220v42h53" fill="none" stroke={gold} strokeWidth="8" pathLength="1" strokeDasharray="1" strokeDashoffset={1-t}/>
        <g opacity={follow}>{note(374,282,'Giá cho đại lý: ?',52)}</g>
      </g> : <g>
        {note(321,82,'Bạn trả 30 triệu',60)}
        <path d="M141 243q90-17 206-71" fill="none" stroke={milk} strokeWidth="5" strokeDasharray="9 10"/>
        {[0,1,2].map(i=>{const p=e(frame,4+i*11,45+i*12);return <g key={i} transform={tr(93+265*p,207+i*11-64*Math.sin(Math.PI*p)-36*p)+' rotate('+(-12+16*p)+')'}>{box(0,0,124,61,'#b6d9b9',5)}<circle cx="62" cy="30" r="17" fill="none" stroke={teal} strokeWidth="4"/></g>})}
        <g opacity={follow}>{note(317,297,'Apple giữ bao nhiêu?',50)}</g>
      </g>}
    </svg>
  </>;
}

function Opening({frame}: {frame: number}) {
  return <>
    <Img src={staticFile('open.png')} style={{width: '100%', height: '100%'}}/>
    <div style={{position: 'absolute', left: 560, top: 584, width: 126, height: 136, background: 'radial-gradient(ellipse,rgba(255,218,101,.36),transparent 70%)', opacity: .14 + .61 * Math.sin(Math.PI * e(frame, 0, 88))}}/>
  </>;
}

function Farewell({f}: {f: number}) {
  return <>
    <Night/>
    <path d="M0 987Q960 918 1920 961V1080H0Z" fill="#112b42"/>
    <circle cx="582" cy="609" r={143 + 26 * Math.sin(f / 39)} fill="#efc673" opacity=".08"/>
    {word(1119, 488, 'Hẹn gặp lại bạn', 91, gold)}
    <path d="M777 553h646" stroke="#e1bc6e" strokeWidth="3" opacity=".63"/>
  </>;
}

function SceneView({scene}: {scene: Scene}) {
  const f = useCurrentFrame();
  const cues = scene.beats.map(beat => beat.at);
  const inside = scene.insert && f >= scene.insert.at && f < scene.insert.at + scene.insert.frames;
  if (scene.id === 'ident') return <AbsoluteFill><Opening frame={f}/></AbsoluteFill>;

  const pose = inside ? scene.pose : f >= (cues[1] ?? 10000) && scene.id !== 'bye' ? scene.endPose : scene.pose;
  const evidence = scene.id === 'report';
  const end = scene.id === 'bye';
  const change = Math.max(0, f - (cues[1] ?? f));
  const art = (() => {
    switch (scene.id) {
      case 'vat': return <Receipt f={f} cues={cues}/>;
      case 'report': return <Report f={f} cues={cues}/>;
      case 'estimate': return <Estimate f={f} cues={cues}/>;
      case 'cost': return <Ledger f={f} cue={cues[1]}/>;
      case 'bye': return <Farewell f={f}/>;
      default: return <Counter frame={f} beat={cues[1]} kind={scene.id as 'hook' | 'retail' | 'answer'}/>;
    }
  })();

  return <AbsoluteFill style={{background: ink}}>
    <style>{'@font-face{font-family:Baloo;src:url(' + staticFile('fonts/Baloo2-ExtraBold.ttf') + ');font-weight:100 900}@font-face{font-family:Be;src:url(' + staticFile('fonts/BeVietnamPro-Bold.ttf') + ');font-weight:100 900}'}</style>
    {scene.insert && <Sequence from={scene.insert.at} durationInFrames={scene.insert.frames}>
      <Insert scene={scene} frame={f - scene.insert.at}/>
    </Sequence>}
    {!inside && <svg width={W} height={H}><Defs/>{art}</svg>}
    <Owl pose={pose} x={end ? 508 : evidence ? 161 : 190} y={end ? 936 : 1048} w={end ? 460 : evidence ? 330 : 364}
      angle={-2.4 * Math.sin(Math.PI * e(change, 0, 18))} move={-5 * Math.sin(Math.PI * e(f, 0, 43))}/>
    <Img src={staticFile('logo.png')} style={{position: 'absolute', width: 136, bottom: 37, right: 37}}/>
  </AbsoluteFill>;
}

function Film() {
  return <AbsoluteFill>{timing.scenes.map(scene =>
    <Sequence key={scene.id} from={scene.start} durationInFrames={scene.frames} premountFor={8}>
      <SceneView scene={scene}/>
    </Sequence>
  )}</AbsoluteFill>;
}

registerRoot(() => <Composition id="iPhoneLoiBaoNhieu" component={Film} width={W} height={H} fps={30} durationInFrames={timing.frames}/>);




