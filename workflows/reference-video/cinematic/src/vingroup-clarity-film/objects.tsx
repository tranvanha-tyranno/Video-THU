import type {ReactNode} from 'react';
import {C,clamp} from './core';
const lerp=(a:number,b:number,p:number)=>a+(b-a)*clamp(p);
export function Text({x,y,children,size=32,color=C.paper,anchor='start',bold=false}:{x:number;y:number;children:ReactNode;size?:number;color?:string;anchor?:'start'|'middle'|'end';bold?:boolean}){
 return <text x={x} y={y} fill={color} stroke="none" fontFamily={bold?'DocDisplay, DocSans':'DocSans'} fontWeight={bold?800:600} fontSize={size} textAnchor={anchor}>{children}</text>;
}
export function Ground({children,id}:{children:ReactNode;id:string}){
 return <svg viewBox="0 0 1920 1080" width="1920" height="1080" style={{position:'absolute',inset:0}}>
  <defs><linearGradient id={id+'sky'} x2="0" y2="1"><stop stopColor="#16345C"/><stop offset="1" stopColor="#081628"/></linearGradient><linearGradient id={id+'wall'} x2="1" y2="1"><stop stopColor="#f8f3df"/><stop offset="1" stopColor="#c5d4df"/></linearGradient></defs>
  <rect width="1920" height="1080" fill={`url(#${id}sky)`}/>
  <path d="M160 800L1010 510L1860 800L1010 1045Z" fill="#1d3b57"/>
  {Array.from({length:7},(_,i)=><path key={i} d={`M${290+i*140} ${845-i*48}L${1150+i*100} ${555+i*34}`} fill="none" stroke="#31516e" strokeWidth="1.5" opacity=".5"/>)}
  <path d="M100 855H1820" stroke="#648099" strokeWidth="2" opacity=".35"/>
  {children}
 </svg>;
}
export function Person({x,y,role='buyer',reach=0,walk=0,label}:{x:number;y:number;role?:'buyer'|'developer'|'worker'|'lender';reach?:number;walk?:number;label:string}){
 const worker=role==='worker',buyer=role==='buyer',suit=role==='developer'||role==='lender';
 const shirt=worker?'#D9A93A':buyer?'#f4f2df':'#16345C';
 const angle=walk?Math.sin(walk*Math.PI*4)*14:0;
 return <g transform={`translate(${x} ${y})`} stroke="#081628" strokeWidth="5" strokeLinejoin="round" strokeLinecap="round">
  <ellipse cx="0" cy="6" rx="55" ry="12" fill="#071222" opacity=".45" stroke="none"/>
  <path d={`M-22-68L${-23+angle}-8M22-68L${23-angle}-8`} stroke={suit?'#1b2637':'#314f6b'} strokeWidth="24"/>
  <path d="M-42-139Q0-158 42-139L36-63H-36Z" fill={shirt}/>
  {suit&&<path d="M-12-142L0-108L12-142" fill="#fff7df" strokeWidth="3"/>}
  {buyer&&<path d="M-7-143H7L4-132L11-95L0-84L-11-95L-4-132Z" fill="#bf4e43" strokeWidth="2"/>}
  <path d="M-41-130Q-59-100-52-77" fill="none" stroke={shirt} strokeWidth="21"/>
  <path d={`M41-130Q${53+reach*20}-${112+reach*20} ${49+reach*62}-${76+reach*65}`} fill="none" stroke={shirt} strokeWidth="21"/>
  <circle cx={49+reach*62} cy={-76-reach*65} r="11" fill="#eebd92" strokeWidth="3"/>
  <ellipse cy="-191" rx="48" ry="53" fill="#f0c49a"/>
  {worker?<><path d="M-52-198Q-47-254 0-254Q47-254 52-198Z" fill="#f3cd5e"/><path d="M-61-198H61" stroke="#f3cd5e" strokeWidth="12"/><path d="M0-251V-211" stroke="#d9a93a" strokeWidth="5"/></>:<path d="M-48-190Q-59-245-9-248Q35-260 48-209L29-217Q-5-201-34-212Z" fill="#182635"/>}
  <circle cx="-16" cy="-188" r="4" fill="#152639" stroke="none"/><circle cx="17" cy="-188" r="4" fill="#152639" stroke="none"/>
  <path d="M-11-165Q0-159 11-165" fill="none" strokeWidth="3"/>
  {label&&<Text x={0} y={62} anchor="middle" size={30}>{label}</Text>}
 </g>;
}
export function Building({x,y,progress=1,id,scale=1}:{x:number;y:number;progress?:number;id:string;scale?:number}){
 const levels=4;
 return <g transform={`translate(${x} ${y}) scale(${scale})`} stroke="#0b1a30" strokeWidth="4" strokeLinejoin="round">
  <path d="M-190 5L32 78L230-2L5-77Z" fill="#6d889a"/>
  {[0,1,2,3].map(i=>{const p=clamp(progress*levels-i);const top=-i*97;return <g key={i} opacity={p} transform={`translate(0 ${top-35*(1-p)})`}>
    <path d="M-170-18L25 46V-50L-170-114Z" fill={`url(#${id}wall)`}/>
    <path d="M25 46L207-26V-122L25-50Z" fill="#87a4b9"/>
    <path d="M-180-115L25-48L218-125L12-191Z" fill="#dde5e7"/>
    {[0,1,2].map(k=><g key={k}><path d={`M${-143+k*55}-${89-k*18}l31 10v46l-31-10Z`} fill="#326d8c" strokeWidth="3"/><path d={`M${55+k*47} ${-43-k*19}l27-11v46l-27 11Z`} fill="#cde5e9" strokeWidth="3"/></g>)}
    <path d="M-174-24L25 42L211-32" fill="none" stroke="#f3cd5e" strokeWidth="7"/>
   </g>})}
  {progress<.98&&<g><path d="M253 0V-490H-110M253-470L-90-490M70-490V-315" fill="none" stroke="#D9A93A" strokeWidth="8"/><path d="M253-490L346-460H253" fill="#d9a93a"/><path d="M53-310H88" stroke="#f3cd5e" strokeWidth="12"/></g>}
 </g>;
}
export function Account({x,y,level,label='',state}:{x:number;y:number;level:number;label?:string;state?:string}){
 return <g transform={`translate(${x} ${y})`}>
  <rect x="-190" y="-70" width="380" height="170" rx="18" fill="#10273f" stroke="#f3cd5e" strokeWidth="3"/>
  <Text x={-165} y={-30} size={28}>{label||'Chủ đầu tư'}</Text>
  <rect x="-165" y="-5" width="330" height="70" rx="7" fill="#29445c"/>
  <rect x="-165" y="-5" width={330*clamp(level)} height="70" rx="7" fill="#77c6b0"/>
  <path d="M-83 5V55M0 5V55M83 5V55" stroke="#10273f" strokeWidth="3" opacity=".5"/>
  {state&&<Text x={0} y={145} size={32} anchor="middle" color="#f3cd5e">{state}</Text>}
 </g>;
}
export function Notes({x,y,count=3,scale=1}:{x:number;y:number;count?:number;scale?:number}){
 // Not a real denomination or currency reproduction: blank illustrative packets.
 return <g transform={`translate(${x} ${y}) scale(${scale})`}>{Array.from({length:count},(_,i)=><g key={i} transform={`translate(${-i*5} ${-i*6})`}><rect x="-39" y="-21" width="78" height="42" rx="5" fill="#93d4c4" stroke="#10273f" strokeWidth="3"/><ellipse rx="12" ry="13" fill="none" stroke="#377d74" strokeWidth="3"/><path d="M-29-10V10M29-10V10" stroke="#377d74" strokeWidth="3"/></g>)}</g>;
}
export function Transfer({from,to,p}:{from:[number,number];to:[number,number];p:number}){
 if(p<=0||p>=1)return null;
 const x=lerp(from[0],to[0],p),y=lerp(from[1],to[1],p)-85*Math.sin(p*Math.PI);
 return <Notes x={x} y={y} scale={1.1}/>;
}
export function Invoice({x,y,state,p=1,label='NHÀ THẦU',scale=1}:{x:number;y:number;state:'future'|'due'|'paid';p?:number;label?:string;scale?:number}){
 const paid=state==='paid';return <g opacity={p} transform={`translate(${x} ${y}) scale(${scale})`}>
  <path d="M-112-105H83L112-76V116L84 104L56 116L28 104L0 116L-28 104L-56 116L-84 104L-112 116Z" fill="#faf4df" stroke="#16345c" strokeWidth="4"/>
  <Text x={0} y={-57} color="#16345c" size={23} anchor="middle">{label}</Text>
  <path d="M-77-22H77M-77 0H77M-77 22H30" stroke="#9bb0bb" strokeWidth="5"/>
  {paid?<><path d="M-50 66L-15 94L52 37" fill="none" stroke="#348b74" strokeWidth="12" strokeLinecap="round"/><Text x={0} y={161} size={28} anchor="middle" color="#8ad9c2">ĐÃ TRẢ</Text></>:<><path d="M-76 70H76" stroke="#d9a93a" strokeWidth={state==='due'?17:6}/><Text x={0} y={161} size={28} anchor="middle" color="#f3cd5e">{state==='due'?'ĐẾN HẠN':'HẸN KỲ SAU'}</Text></>}
 </g>;
}
export function Key({x,y,p=1}:{x:number;y:number;p?:number}){
 return <g opacity={p} transform={`translate(${x} ${y}) rotate(20)`} stroke="#f3cd5e" strokeWidth="11" fill="none"><circle r="20"/><path d="M20 0H90V16M70 0V18"/></g>;
}
export function Obligation({x,y,delivered=false}:{x:number;y:number;delivered?:boolean}){
 return <g><path d={`M${x} ${y}h490`} stroke={delivered?'#77c6b0':'#d9a93a'} strokeWidth="5"/><Text x={x} y={y+46} size={29} color={delivered?'#77c6b0':'#f3cd5e'}>{delivered?'CĂN HỘ: ĐÃ BÀN GIAO':'CÒN NGHĨA VỤ GIAO NHÀ'}</Text></g>;
}
