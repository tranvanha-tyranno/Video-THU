import React from 'react';
import {AbsoluteFill,Audio,Composition,Img,OffthreadVideo,registerRoot,Sequence,staticFile,useCurrentFrame} from 'remotion';
import clock from './clock.json';
import {Desk,Mill,Value,type Beat} from './scenes';
import {e,Ident,I,Owl,tx} from './art';
const source=(name:string)=>staticFile('hpg-r01/'+name);
function Evidence({s,f}:{s:Beat;f:number}){
 const isM=['three','one','analyst'].includes(s.id),one=s.id==='one',base=s.id==='base',analyst=s.id==='analyst';
 const x=isM?1110:592,y=isM?38:185,w=isM?670:1280,h=isM?w*841.92/595.32:720;
 const rect=isM?(one?[125,307,18,12]:[151,307,21,12]):base?[570,299,61,22]:[466,299,61,22];
 const k=w/(isM?595.32:1920),a=one||base?7:(s.parts[1]?.fromFrame??0)+7,p=e(f,a,a+16);
 const photo=source(isM?'market.png':'issuer.png'),value=isM?(one?'+6,0%':'−5,8%'):(base?'11.627':'23.746');
 return <svg width="1920" height="1080"><rect width="1920" height="1080" fill="#f5f3e9"/><image href={photo} x={x} y={y} width={w} height={h}/>
 {tx(78,282,analyst?'ACBS · 10/11/2026':isM?'Biến động giá HPG':'LNST hợp nhất',39)}
 {tx(72,440,analyst?'Nâng dự báo lãi':value,analyst?77:isM?123:101,isM&&!one&&!analyst?'#a5463e':'#236844')}
 {analyst?<g opacity={e(f,169,189)}>{tx(78,576,'Mục tiêu cuối 2027 thấp hơn',49)}{tx(78,641,'mục tiêu 2026',49)}</g>:tx(78,545,isM?'Trong '+(one?'1':'3')+' tháng':'tỷ đồng · 9 tháng '+(base?'2025':'2026'),38)}
 {!analyst&&<rect x={x+rect[0]*k-2} y={y+rect[1]*k-2} width={rect[2]*k+4} height={rect[3]*k+4} fill="none" stroke="#bd492b" strokeWidth="3.5" pathLength="1" strokeDasharray="1" strokeDashoffset={1-p}/>}
 {isM&&!analyst&&<svg x="253" y="682" width="755" height="225" viewBox="26 279 178 55"><image href={photo} width="595.32" height="841.92"/><rect x={rect[0]} y={rect[1]} width={rect[2]} height={rect[3]} fill="none" stroke="#bd492b" strokeWidth="1" pathLength="1" strokeDasharray="1" strokeDashoffset={1-p}/></svg>}
 {tx(x,isM?1023:952,isM?'ACBS · Cập nhật HPG, 10/11/2026 · tr. 1':'Hòa Phát · Tổng quan kinh doanh quý III/2026 · trang PDF 3',23)}</svg>
}
function Scene({s}:{s:Beat}){
 const f=useCurrentFrame(),id=s.id;
 const part=Math.max(0,s.parts.filter(q=>q.fromFrame<=f).length-1),local=f-s.parts[part].fromFrame;
 if(id==='ident')return <Ident f={f}/>;
 const desk=['hook','host','end','bye'].includes(id), mill=['sale','cost'].includes(id),rate=['discount','rate'].includes(id);
 const poses:Record<string,string[]>={hook:['05-questioning','04-surprised'],host:['12-waving','11-point-right','16-confident'],end:['05-questioning','06-idea'],bye:['16-confident','02-happy','12-waving'],read:['05-questioning','11-point-right','06-idea'],discount:['05-questioning','14-point-up'],rate:['14-point-up','07-worried','16-confident'],analyst:['11-point-right','06-idea','13-point-left']};
 const selected=poses[id]?.[part]??s.pose,turn=Math.sin(Math.PI*e(local,0,17));
 return <AbsoluteFill>{desk?<Desk s={s} f={f}/>:mill?<Mill s={s} f={f}/>:rate?<Value s={s} f={f}/>:id==='read'?<OffthreadVideo src={staticFile('vingroup-upgrade/media/document-closeup-7646681-12s.mp4')} muted style={{width:'100%',height:'100%',objectFit:'contain',background:I}}/>:<Evidence s={s} f={f}/>}
 <Owl pose={selected} x={desk?185:139} y={desk?941:1040} w={desk?248:196} angle={(part%2?-4:3)*turn} move={-4*turn}/></AbsoluteFill>
}
function Film(){return <AbsoluteFill style={{background:I}}><style>{'@font-face{font-family:Be;src:url("'+staticFile('samsung-energy/fonts/BeVietnamPro-Bold.ttf')+'");font-weight:700}'}</style>{clock.map(s=><Sequence key={s.id} from={s.fromFrame} durationInFrames={s.frames}><Scene s={s}/></Sequence>)}<Audio src={staticFile('motion/mix.wav')}/></AbsoluteFill>}
registerRoot(()=> <Composition id="HoaPhat-r02" component={Film} fps={30} width={1920} height={1080} durationInFrames={clock.reduce((n,s)=>n+s.frames,0)}/>);
