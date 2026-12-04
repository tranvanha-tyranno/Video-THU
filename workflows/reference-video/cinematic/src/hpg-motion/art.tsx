import React from 'react';
import {Img,staticFile} from 'remotion';
export const I='#18283a',Y='#ffd366',M='#8ad3c2',P='#f9f2de';
export const e=(f:number,a:number,b:number)=>{let p=Math.min(1,Math.max(0,(f-a)/(b-a)));return p*p*(3-2*p)};
export const tr=(x:number,y:number)=>'translate('+x+' '+y+')';
export const tx=(x:number,y:number,t:string,n:number,c=I,anchor:'start'|'middle'|'end'='start')=><text x={x} y={y} fontFamily="Be,Arial" fontWeight="700" fontSize={n} fill={c} textAnchor={anchor}>{t}</text>;
export function Lamp({x,y,lit=1}:{x:number;y:number;lit?:number}){return <g transform={tr(x,y)}><ellipse rx="57" ry="49" fill="#ffda65" opacity={lit*.17}/><path d="M-17-21v-11q17-21 34 0v11" fill="none" stroke={Y} strokeWidth="5"/><rect x="-19" y="-22" width="38" height="47" rx="7" fill="#ffe8a8" stroke={I} strokeWidth="5"/><ellipse rx="6" ry="13" fill="#f5a831"/></g>}
// Limbs pivot in local coordinates; feet stay planted as the upper body follows the hand.
export function Person({x,y,scale=1,flip=1,role,gesture=0,nod=0}:{x:number;y:number;scale?:number;flip?:number;role:'buyer'|'keeper'|'operator';gesture?:number;nod?:number}){
 const woman=role==='keeper',worker=role==='operator',skin='#f3c9a5',coat=woman?'#f4c650':worker?'#83b6ba':'#e8eaf0';
 return <g transform={tr(x,y)+' scale('+scale*flip+' '+scale+')'} stroke={I} strokeWidth="6" strokeLinejoin="round" strokeLinecap="round">
 <ellipse cy="4" rx="67" ry="9" fill="#18283a" opacity=".2" stroke="none"/><path d="M-27 -63h20v56h-21zm33 0h21v56H6z" fill="#3d495b"/><path d="M-30-9q21 0 23 5v6h-33q-2-7 10-11zm34 0h22q17 1 17 11H4z" fill={I}/>
 <g transform={'rotate('+(-2.7*gesture)+' 0 -61)'}><path d="M-35-162q-15 29-23 67" fill="none" strokeWidth="13"/><circle cx="-58" cy="-95" r="10" fill={skin}/><path d="M-25-173q29-16 55 1l12 105h-85l6-86z" fill={coat}/>
 {!woman&&!worker&&<path d="m-6-165 9-1 5 12-8 42-7-41z" fill="#b43934"/>}
 <g transform={'rotate('+nod+' 0 -184)'}>{woman&&<circle cx="-8" cy="-267" r="19" fill="#503526"/>}<circle cx="-47" cy="-215" r="9" fill={skin}/><circle cx="49" cy="-214" r="9" fill={skin}/><ellipse cy="-219" rx="49" ry="48" fill={skin}/>
 <path d="M-48-225q-4-52 47-52 48 0 52 48-20-24-38-20-17-7-27 1-19-2-34 23z" fill={woman?'#513326':'#202330'}/>{worker&&<path d="M-54-232q-1-49 44-52 46-2 55 40l14 5v9z" fill="#eab539"/>}
 <path d="M-23-220q6-4 13-2m25 0q7-3 14 1" fill="none" strokeWidth="4"/><circle cx="-13" cy="-212" r="3"/><circle cx="24" cy="-212" r="3"/><path d="M-4-193q9 5 16-1" fill="none" strokeWidth="4"/></g>
 {worker?<g><path d={'M92-150L'+(75+18*gesture)+' '+(-171+18*gesture)} strokeWidth="7"/><path d={'M31-152Q46-123 54-144L'+(75+18*gesture)+' '+(-171+18*gesture)} stroke={coat} strokeWidth="12" fill="none"/><circle cx={75+18*gesture} cy={-171+18*gesture} r="9" fill={skin}/></g>:<g transform={'rotate('+(-65*gesture)+' 31 -153)'}><path d="M32-153q7 22 15 34l25 8" fill="none" strokeWidth="14"/><path d="M32-153q7 22 15 34l25 8" fill="none" stroke={coat} strokeWidth="8"/><circle cx="75" cy="-110" r="9" fill={skin}/></g>}</g></g>
}
export function Night(){return <><defs><linearGradient id="sky" x2="0" y2="1"><stop stopColor="#0c2036"/><stop offset="1" stopColor="#315579"/></linearGradient></defs><rect width="1920" height="1080" fill="url(#sky)"/><circle cx="1670" cy="157" r="47" fill="#f5d795"/>{[0,1].map(layer=><g key={layer}>{Array.from({length:21},(_,i)=>{const x=i*100-30+layer*30,y=610+((i*47+23*layer)%140)+layer*80;return <g key={i}><rect x={x} y={y} width={119} height={1080-y} fill={layer?'#112d46':'#203e5a'}/>{i%3!==0&&<rect x={x+28} y={y+28} width="11" height="16" fill="#d5b46b" opacity=".55"/>}</g>})}</g>)}</>}
export function Owl({pose,x,y,w,angle=0,move=0}:{pose:string;x:number;y:number;w:number;angle?:number;move?:number}){
 return <Img src={staticFile('samsung-energy/owl/'+pose+'.png')} style={{position:'absolute',left:x-w/2,top:y-w+move,width:w,height:w,objectFit:'contain',objectPosition:'center bottom',transformOrigin:'50% 94%',transform:'rotate('+angle+'deg)'}}/>
}
export function Ident({f}:{f:number}){
 const img='url("'+staticFile('motion/intro.jpg')+'")', q=e(f,0,23),bounce=Math.sin(Math.PI*e(f,0,34));
 const patch=(l:number,t:number,w:number,h:number,dx:number,dy:number,rot:number,style:React.CSSProperties={})=><div style={{position:'absolute',left:l,top:t,width:w,height:h,backgroundImage:img,backgroundSize:'1920px 1080px',backgroundPosition:-l+'px '+(-t)+'px',transform:'translate('+dx+'px,'+dy+'px) rotate('+rot+'deg)',...style}}/>;
 return <><div style={{position:'absolute',inset:0,backgroundImage:img,backgroundSize:'100% 100%'}}/>{patch(296,379,420,459,4*bounce,-17*bounce,-1.7*bounce,{maskImage:'radial-gradient(ellipse 68% 68%,black 65%,transparent 94%)'})}
 <div style={{position:'absolute',left:853,top:247,width:793,height:446,borderRadius:42,background:'#0d1c30',opacity:.85*(1-q)}}/>
 <svg width="1920" height="1080" style={{position:'absolute',inset:0,pointerEvents:'none'}}><defs><linearGradient id="ray"><stop stopColor="#ffdc78" stopOpacity=".47"/><stop offset="1" stopColor="#ffdb71" stopOpacity="0"/></linearGradient></defs><path d={'M620 '+(659-17*bounce)+' L880 405 L880 693Z'} fill="url(#ray)" opacity={Math.sin(Math.PI*e(f,2,30))}/></svg></>
}
