import React from 'react';
import {AbsoluteFill,Audio,Composition,Img,OffthreadVideo,registerRoot,Sequence,staticFile,useCurrentFrame} from 'remotion';
import clock from './hpg-clock.json';

type Beat=typeof clock[number];
const ink='#18353a', mint='#87d2ae', paper='#f6f5ed', red='#a63e35';
const src=(x:string)=>staticFile('hpg-r01/'+x);
const go=(n:number,d:number)=>{const p=Math.max(0,Math.min(1,n/d));return p*p*(3-2*p)};
const pos=(left:number,top:number,width?:number,height?:number):React.CSSProperties=>({position:'absolute',left,top,width,height});
const Txt=({x,y,size,children,color=ink,w=1500,style={}}:{x:number;y:number;size:number;children:React.ReactNode;color?:string;w?:number;style?:React.CSSProperties})=><div style={{...pos(x,y,w),fontSize:size,color,fontFamily:'Be,Arial',lineHeight:1.16,fontWeight:700,...style}}>{children}</div>;
function Evidence({s,f}:{s:Beat;f:number}){
 const market=['three','one','analyst'].includes(s.id), analyst=s.id==='analyst', prev=s.id==='base', short=s.id==='one';
 const x=market?1110:592,y=market?38:185,w=market?670:1280,h=market?w*841.92/595.32:720;
 const cell=market?(short?[125,307,18,12]:[151,307,21,12]):(prev?[570,299,61,22]:[466,299,61,22]);
 const ratio=w/(market?595.32:1920);
 const reveal=go(f-((short||prev)?7:(s.parts[1]?.fromFrame??0)+7),10);
 return <><Img src={src(market?'market.png':'issuer.png')} style={{...pos(x,y,w,h),boxShadow:'0 8px 24px #17363722'}}/>
 {!analyst&&<div style={{...pos(x+cell[0]*ratio-2,y+cell[1]*ratio-2,cell[2]*ratio+4,cell[3]*ratio+4),border:'3px solid #c84125',boxSizing:'border-box',opacity:reveal}}/>}
 <Txt x={75} y={market?240:278} size={36} w={market?960:490}>{market?(analyst?'ACBS · 10/11/2026':'Biến động giá HPG'):'LNST hợp nhất'}</Txt>
 <Txt x={72} y={market?320:350} size={analyst?74:market?124:99} w={market?980:510} color={market&&!short&&!analyst?red:'#146853'}>{analyst?'Nâng dự báo lãi':market?(short?'+6,0%':'−5,8%'):prev?'11.627':'23.746'}</Txt>
 <Txt x={78} y={market?500:490} size={analyst?49:38} w={market?900:470}>{analyst?'Mục tiêu giá cuối 2027 thấp hơn mục tiêu 2026':market?(short?'Trong 1 tháng':'Trong 3 tháng'):'tỷ đồng · 9 tháng '+(prev?'2025':'2026')}</Txt>
 {market&&!analyst&&<svg style={pos(265,696,735,229)} viewBox="26 279 178 55"><image href={src('market.png')} width="595.32" height="841.92"/><rect x={cell[0]} y={cell[1]} width={cell[2]} height={cell[3]} stroke="#c84125" strokeWidth=".9" fill="none" opacity={reveal}/></svg>}
 <Txt x={market?1100:592} y={market?1004:945} size={23} w={market?780:1280}>{market?'ACBS · Cập nhật HPG, 10/11/2026 · tr. 1':'Hòa Phát · Tổng quan kinh doanh quý III/2026 · trang PDF 3'}</Txt></>
}
const svgText=(x:number,y:number,text:string,size=36,color=ink)=><text x={x} y={y} fontSize={size} fill={color} fontFamily="Be,Arial" fontWeight="700">{text}</text>;
function Coil({x,y}:{x:number;y:number}){
 return <g transform={'translate('+x+' '+y+')'} stroke={ink} strokeWidth="5"><path d="M-64 -54 L-8 -85 Q48 -90 77 -45 Q107 10 63 44 L6 74Z" fill="#819b9e"/><ellipse cy="10" rx="66" ry="68" fill="#c3d3d0"/>{[49,37,25,12].map(r=><ellipse key={r} cy="10" rx={r*.9} ry={r} fill={r===12?ink:'none'} strokeWidth="3"/>)}<path d="m24 -74 40 24m-36 -12 45 24" stroke="#c7d8d3"/></g>
}
function Worker({x,flip,color,reach}:{x:number;flip:number;color:string;reach:number}){
 return <g transform={'translate('+x+' 570) scale('+flip+' 1)'} stroke={ink} strokeWidth="7" strokeLinejoin="round" strokeLinecap="round">
 <path d="M-24 103l-9 82h-28v-10l10-83m85 5 20 82h-28L2 102" fill="#4a676e"/><path d="M-42 18q36-22 66-2l19 91h-96z" fill={color}/>
 <path d="M-20 16l13 62h32L19 15" fill="#477076"/><path d="M-18 -25q-10-40 27-43 36 1 30 35l-1 23q-8 19-29 13-20-4-27-28z" fill="#edb88c"/>
 <path d="M-31 -43q2-48 37-48 33 2 39 38l11 7-1 9-86 3z" fill="#edb943"/><circle cx="23" cy="-27" r="3.5" fill={ink} stroke="none"/>
 <path d={'M25 27 Q47 16 '+(55+reach*12)+' 0 L'+(72+reach*28)+' '+(-30-reach*24)} fill="none" strokeWidth="18" stroke="#e6ad7e"/>
 <path d="M-29 29l-8 39 20 18" fill="none" strokeWidth="17" stroke="#e6ad7e"/></g>
}
function Mill({s,f}:{s:Beat;f:number}){
 const second=s.id==='cost',start=s.parts[second?1:2].fromFrame,d=go(f-start,27),cost=second?(8+go(f-start,14)):8;
 const qty=second?go(f-2,28):1;
 return <svg width="1920" height="1080" viewBox="0 0 1920 1080">
 <rect width="1920" height="1080" fill="#dce9e4"/><path d="M0 443V354l206-83v88l219-88v78l210-78v168h117l4-168h48l12 167h1104v415H0" fill="#b6cfca"/>
 <path d="M0 775h1920v305H0" fill="#b5bcb0"/><path d="M0 851h1920M0 998h1920" stroke="#9da99e" strokeWidth="4"/>
 <rect x="183" y="554" width="1552" height="37" fill="#f5e8c0" stroke={ink} strokeWidth="6"/>{[225,1660].map(x=><rect key={x} x={x} y="592" width="33" height="157" fill="#597776"/>)}
 <Worker x={340} flip={1} color="#e2b737" reach={1-d}/><Worker x={1510} flip={-1} color="#6cae9c" reach={d}/>
 <Coil x={second?1345+156*go(f,28):505+840*d} y={474}/>{second&&<g opacity={qty}><Coil x={505+840*d} y={474}/></g>}
 {svgText(118,142,second?'Cuộn kế tiếp':'Một cuộn thép',69)}
 {svgText(120,210,'Giá bán: 10 đồng',36)}
 {Array.from({length:10},(_,i)=><rect key={i} x={448+i*110} y="810" width="100" height="64" rx="5" fill={i<8?'#668187':i===8&&second&&cost>8.5?'#668187':'#238063'} stroke={ink} strokeWidth="3"/>)}
 {svgText(451,942,'Giá vốn: '+(cost>8.5?'9':'8'),39)}{svgText(1140,942,'Lãi gộp: '+(cost>8.5?'1':'2')+' đồng',39,'#15583b')}
 </svg>
}
function TimeValue({s,f}:{s:Beat;f:number}){
 const rate=s.id==='rate',q=rate&&f>=s.parts[1].fromFrame, show=rate?go(f,16):0;
 const x=500+850*(1-show);
 return <svg width="1920" height="1080"><rect width="1920" height="1080" fill="#173e43"/>
 {svgText(108,170,'Cùng một khoản tiền',75,'#fff9dc')}{svgText(112,246,'Một năm chờ đợi',39,'#a3c9bf')}
 <path d="M490 645H1510" stroke="#96c3af" strokeWidth="8"/>{[500,1350].map(v=><g key={v}><path d={'M'+v+' 625v44'} stroke="#eff9e7" strokeWidth="8"/></g>)}
 {svgText(366,744,'Hôm nay',54,'#eaffdc')}{svgText(1230,744,'Sau 1 năm',54,'#eaffdc')}
 {svgText(1160,530,'110 đồng',78,'#f1c875')}
 {rate&&<g opacity={show}>{svgText(x-145,530,q?'91,67 đồng':'100 đồng',68,'#f1c875')}{svgText(650,868,'Mức sinh lời yêu cầu: '+(q?'20%':'10%'),40,'#e5f2e9')}</g>}
 </svg>
}
function BeatView({s}:{s:Beat}){
 const f=useCurrentFrame(),id=s.id;
 const evidence=['profit','base','one','three','analyst'].includes(id);
 const pic=['hook','host','end','bye'].includes(id);
 return <AbsoluteFill style={{background:paper}}>
 {evidence?<Evidence s={s} f={f}/>:id==='read'?<OffthreadVideo muted src={staticFile('vingroup-upgrade/media/document-closeup-7646681-12s.mp4')} style={{width:'100%',height:'100%',objectFit:'contain',background:ink}}/>:
 pic?<><Img src={src('port.jpg')} style={{...pos(0,0,1920,1080),objectFit:'contain',background:ink}}/>{id!=='host'&&<div style={{...pos(0,0,1920,285),background:'linear-gradient(#0c292eeb,#143338a8,transparent)'}}/>}
 {id==='hook'?<Txt x={98} y={74} size={80} w={1750} color="white">{f<s.parts[1].fromFrame?'Hòa Phát lãi gấp đôi cùng kỳ':'Vì sao HPG giảm trong 3 tháng?'}</Txt>:id==='end'?<Txt x={98} y={72} size={69} color="white">Cuộn thép sau còn lãi bao nhiêu?</Txt>:id==='bye'?<Txt x={98} y={80} size={64} color="white">Hẹn bạn ở sự thật tiếp theo.</Txt>:null}</>:
 ['sale','cost'].includes(id)?<Mill s={s} f={f}/>:<TimeValue s={s} f={f}/>}
 <Img src={staticFile('samsung-energy/owl/'+s.pose+'.png')} style={{position:'absolute',bottom:25,left:40,width:204,height:215,objectFit:'contain',objectPosition:'center bottom',transform:'rotate('+((1-go(f,10))*2)+'deg)',filter:'drop-shadow(0 3px 3px #15333755)'}}/>
 </AbsoluteFill>
}
function Film(){return <AbsoluteFill><style>{'@font-face{font-family:Be;src:url("'+staticFile('samsung-energy/fonts/BeVietnamPro-Bold.ttf')+'");font-weight:700}'}</style>{clock.map(s=><Sequence key={s.id} from={s.fromFrame} durationInFrames={s.frames}><BeatView s={s}/></Sequence>)}<Audio src={src('mix.wav')}/></AbsoluteFill>}
registerRoot(()=> <Composition id="HoaPhat" component={Film} durationInFrames={clock.reduce((n,s)=>n+s.frames,0)} fps={30} width={1920} height={1080}/>);
