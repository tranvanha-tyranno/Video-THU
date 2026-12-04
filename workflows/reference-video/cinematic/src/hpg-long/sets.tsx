import React from 'react';
import {staticFile} from 'remotion';
import {I,Y,M,P,e,tx,tr,Person,Night,Lamp} from '../hpg-motion/art';
export type Shot={id:string;kind:string;title:string;frames:number;fromFrame:number;photoFrames?:number;parts:{fromFrame:number;n:number;text:string}[]};
const rect=(x:number,y:number,w:number,h:number,fill:string,rx=0)=><rect x={x} y={y} width={w} height={h} fill={fill} rx={rx}/>;
const at=(s:Shot,n:number)=>s.parts[Math.min(n,s.parts.length-1)].fromFrame;
const cue=(s:Shot,n:number,f:number,d=32)=>e(f,at(s,n),at(s,n)+d);
export function Coil({x,y,r=61}:{x:number;y:number;r?:number}){return <g transform={tr(x,y)+' scale('+r/61+')'} stroke={I} strokeWidth="4"><path d="M-57-25q11-47 51-51l49 2q57 18 55 73-4 49-53 63l-45 0z" fill="#819aa5"/><circle r="61" fill="#c6d8d6"/>{[50,41,33,25,18].map(a=><circle key={a} r={a} fill={a===18?'#354c56':'none'} strokeWidth={a===18?4:2}/>)}</g>}
function clockDial(x:number,y:number,label:string,val:string,p:number){return <g transform={tr(x,y)}><circle cy="-34" r="124" fill="#edf3df" stroke="#6e9a9c" strokeWidth="9"/>{Array.from({length:12},(_,i)=><path key={i} d="M0-147v15" transform={'rotate('+30*i+' 0 -34)'} stroke="#617a77" strokeWidth="5"/>)}<path d="M0-34v-67" transform={'rotate('+(14+111*p)+' 0 -34)'} stroke="#b15c45" strokeWidth="10" strokeLinecap="round"/><circle cy="-34" r="9" fill={I}/>{tx(0,164,label,33,P,'middle')}{tx(0,225,val,48,Y,'middle')}</g>}
export function Table({s,f,k}:{s:Shot;f:number;k:number}){
 const p=cue(s,1,f,54),turn=cue(s,2,f,53),local=f-at(s,k),hand=Math.sin(Math.PI*e(local,1,49));
 const end=s.id==='end',bye=s.id==='bye',host=s.id==='host',scope=s.id==='scope';
 return <svg width="1920" height="1080"><Night/>{tx(95,133,s.title,68,P)}
 <path d="M0 870H1920v210H0" fill="#203d50"/><Person x={315} y={928} role="buyer" scale={1.30} gesture={.21+.67*hand} nod={5*turn}/>
 <Person x={1615} y={928} role="keeper" flip={-1} scale={1.34} gesture={.2+.58*(1-hand)*p} nod={-3*hand}/>
 {rect(434,705,1052,49,'#b38860',7)}{rect(470,754,25,140,'#7c6853')}{rect(1420,754,25,140,'#7c6853')}
 {bye?<><Lamp x={956} y={641} lit={.4+.6*p}/>{tx(952,345,'Đèn mình vẫn để sáng ở đây.',50,Y,'middle')}</>:
 host||scope?<><Coil x={686+148*p} y={635}/><path d="M914 657h95" stroke={Y} strokeWidth="5" strokeDasharray="7 8"/><g transform={tr(1075,505)}>{rect(0,0,278,191,'#fff0c9',6)}{tx(137,72,scope?'Tập đoàn':'Lô kế tiếp',34,I,'middle')}{tx(137,140,scope?'≠ một cuộn':'?',scope?30:53,'#ab4a40','middle')}</g></>:
 <>{clockDial(729,484,'Kỳ lợi nhuận','9 tháng',p)}{clockDial(1180,484,'Kỳ biến động giá','3 tháng',turn)}{end&&k>2&&tx(954,877,'Phần lãi nào còn giữ được?',42,Y,'middle')}</>}
 </svg>
}
export function Floor({s,f,k}:{s:Shot;f:number;k:number}){
 const volume=s.kind==='volume',order=s.id==='order',inventory=s.id==='inventory',r=e(f,at(s,1),at(s,1)+78),q=cue(s,2,f,72),u=cue(s,3,f,68),v=cue(s,4,f,72);
 return <svg width="1920" height="1080"><rect width="1920" height="1080" fill="#e7ece2"/>{rect(0,208,1920,417,'#c2d5ce')}{Array.from({length:7},(_,i)=><g key={i}>{rect(i*281+14,244,239,178,'#edf2df')}<path d={'M'+(i*281+134)+' 244v178m-120-89h240'} stroke="#93b0ab" strokeWidth="8"/></g>)}{rect(0,705,1920,375,'#d9ceaf')}
 {tx(95,132,s.title,69)}<Person x={272} y={743} scale={1.05} role="operator" gesture={.18+.71*r-.5*u} nod={-4*q}/>
 {rect(408,592,1110,48,'#637e7d',6)}{Array.from({length:14},(_,i)=><g key={i}><circle cx={441+i*79} cy="611" r="14" fill="#aebfb5"/><path d={'M'+(433+i*79)+' 611h16'} transform={'rotate('+(390*r+240*u)+' '+(441+i*79)+' 611)'} stroke="#657874" strokeWidth="3"/></g>)}{rect(443,638,28,68,'#617976')}{rect(1467,638,28,68,'#617976')}
 {volume?<><g><path d="M1100 595h334v-87h64l63 69v47h-461z" fill="#bd7958" stroke={I} strokeWidth="6"/><path d="M1444 520h49l36 44h-85z" fill="#b9dad9"/>{[1152,1492].map(x=><circle key={x} cx={x} cy="634" r="25" fill={I}/>)}</g><Coil x={566} y={527}/>{!order&&<Coil x={858+402*cue(s,4,f,67)} y={527}/>}
 {tx(445,844,order?'Lô chờ khách nhận':'Kho thành phẩm',42)}{tx(1080,844,order?'Chưa giao':k>=4?'Đã giao 1 cuộn':'Nếu giao 2 cuộn',40)}
 {!order&&k>=2&&tx(900,944,k>=4?'Lãi gộp trong kỳ: 2 đồng':'Nếu bán cả hai: 4 đồng',36,I,'middle')}</>:
 inventory?<><Coil x={605+661*u} y={527}/>{tx(447,848,'Kho thành phẩm',44)}{rect(1097,764,447,180,'#f5ecd5',7)}{tx(1320,830,'Phiếu khách nhận',34,I,'middle')}{u>.92&&tx(1320,903,'Đã giao',47,'#277358','middle')}</>:
 <>{rect(443+360*r,561,322-240*q,24,'#d46d43',7)}{rect(795,423,115,163,'#527b7b',9)}<circle cx="849" cy="499" r="30" fill="#aaca9a"/><path d={'M909 559h'+(100+272*q)} stroke="#c67941" strokeWidth="14"/>
 <g opacity={q}><Coil x={1118+204*u} y={527}/></g>{tx(432,849,'Phôi tấm',46)}{tx(832,849,'Cán',46)}{tx(1262,849,'Cuộn thép',46)}</>}
 <Person x={1669} y={749} flip={-1} scale={1.0} role="buyer" gesture={.17+.65*u-.48*v}/></svg>
}
export function Tokens({s,f,k}:{s:Shot;f:number;k:number}){
 const cost=s.id==='cost',local=f-at(s,k),p=cue(s,3,f,60),change=cost?e(f,at(s,3),at(s,3)+58):0;
 return <svg width="1920" height="1080"><rect width="1920" height="1080" fill="#f1e7ce"/>{tx(97,141,'Cùng một giá bán',67)}{tx(97,215,'Ví dụ · 10 đồng',38)}
 <path d="M200 470h1512l88 125H115z" fill="#d9bb86" stroke={I} strokeWidth="6"/>{rect(115,597,1685,31,'#876f51')}{rect(215,628,33,127,'#91795b')}{rect(1642,628,33,127,'#91795b')}
 {Array.from({length:10},(_,i)=>{const ninth=i===8,tax=i<8||(ninth&&cost);const xx=407+i*116+(i<8?-22:80)*p-(ninth?106*change:0);
 return <g key={i} transform={tr(xx,506-18*Math.sin(Math.PI*(ninth?change:p)))}><ellipse rx="44" ry="16" fill="#826644"/>{rect(-44,-15,88,15,tax?'#b69860':'#6b9d79')}<ellipse cy="-15" rx="44" ry="17" fill={tax?'#edc77a':'#96c8a6'} stroke={I} strokeWidth="3"/>{tx(0,-9,'1',21,I,'middle')}</g>})}
 {tx(493,804,'Giá vốn: '+(cost?'9':'8')+' đồng',56)}{tx(1148,804,'Còn '+(cost?'1':'2')+' đồng',56,'#27664d')}<Person x={1705} y={754} flip={-1} role="keeper" scale={.92} gesture={.34+.52*Math.sin(Math.PI*e(local,0,55))}/></svg>
}
export function Cal({s,f,k}:{s:Shot;f:number;k:number}){
 const anchor=s.id==='one'?s.parts.find(q=>q.text.includes('nhấc kẹp'))?.fromFrame:s.parts.find(q=>q.text.startsWith('Người nhìn một tháng'))?.fromFrame;
 const p=e(f,anchor??s.frames,(anchor??s.frames)+50),end=1530,start=430+712*p;
 return <svg width="1920" height="1080"><rect width="1920" height="1080" fill="#e5ede3"/>{tx(92,145,'Giữ nguyên điểm cuối',70)}{tx(95,228,'Bảng ACBS · 10/11/2026',36)}
 {rect(285,405,1350,280,'#fdf8ea',9)}{Array.from({length:19},(_,i)=><path key={i} d={'M'+(430+i*61)+' 481v95'} stroke={i%6===0?'#758e86':'#c8d3c8'} strokeWidth={i%6===0?5:2}/>)}
 <path d={'M'+start+' 603H'+end} stroke="#236d69" strokeWidth="14"/>{[start,end].map((x,i)=><g key={i}>{rect(x-17,468,34,120,i?'#394f5c':'#c08640',8)}<circle cx={x} cy="469" r="20" fill={i?'#394f5c':'#c08640'}/></g>)}
 {tx(431,776,p>.8?'1 tháng':'3 tháng',58)}{tx(1510,776,p>.8?'+6,0%':'−5,8%',65,p>.8?'#217655':'#a55348','end')}{tx(956,926,'Cùng hàng “Tuyệt đối”',38,I,'middle')}</svg>
}
