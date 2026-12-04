import React from 'react';
import {Person,e,tr} from '../hpg-motion/art';
export const ink='#17283b', gold='#ffd25f', cream='#fff3d8';
export const word=(x:number,y:number,v:string,n:number,c=ink,a:'middle'|'start'|'end'='middle',display=true)=><text x={x} y={y} textAnchor={a} fontFamily={display?'Baloo':'Be'} fontWeight="800" fill={c} fontSize={n}>{v}</text>;
const rep=(n:number,fn:(i:number)=>React.ReactNode)=>Array.from({length:n},(_,i)=><React.Fragment key={i}>{fn(i)}</React.Fragment>);
export function Defs(){return <defs>
 <linearGradient id="sky" x2="0%" y2="100%"><stop stopColor="#102038"/><stop offset=".67" stopColor="#335477"/><stop offset="1" stopColor="#a48e89"/></linearGradient>
 <linearGradient id="pane" x2="24%" y2="100%"><stop stopColor="#ffe895"/><stop offset="1" stopColor="#e9a655"/></linearGradient>
 <pattern id="brick" patternUnits="userSpaceOnUse" width="78" height="36"><path d="M0 0H78M0 18H78M16 0v18m40 0v18" stroke="#fff1c7" opacity=".16" fill="none" strokeWidth="3"/></pattern>
 <pattern id="ridge" width="17" height="14" patternUnits="userSpaceOnUse"><path d="M2 0v14" stroke={ink} opacity=".3" strokeWidth="3"/></pattern>
 <pattern id="paper" width="156" height="120" patternUnits="userSpaceOnUse">{rep(34,i=><path d={'M'+((i*71)%155)+' '+((i*i*7)%118)+'l3 -1'} stroke="#ad774d" opacity=".2" strokeWidth="1.8"/>)}</pattern>
 <pattern id="blueprint" width="74" height="74" patternUnits="userSpaceOnUse"><path d="M74 0H0v74" stroke="#afc5d3" fill="none" opacity=".14" strokeWidth="2"/></pattern>
 </defs>}
function Window({x,y,w=110,h=115}:{x:number;y:number;w?:number;h?:number}){return <g transform={tr(x,y)} stroke={ink} strokeWidth="6"><rect width={w} height={h} rx="3" fill="#a67553"/><rect x="8" y="7" width={w-16} height={h-16} fill="url(#pane)" strokeWidth="3"/><path d={'M'+w*.52+' 7v'+(h-16)+'M8 '+h*.52+'h'+(w-16)} fill="none"/><path d={'M-7 '+h+'h'+(w+14)+'v9H-7Z'} fill="#b2a079"/></g>}
export function Street({door=0}:{door?:number}){return <>
 <rect width="1920" height="1080" fill="url(#sky)"/>{rep(64,i=><circle cx={(i*421+60)%1920} cy={(i*i*43+40)%470} r={i%5===0?2.5:1.35} fill="#fcf0c5" opacity={.25+(i%3)*.17}/>)}<circle cx="1610" cy="146" r="55" fill="#ffe4a2"/>
 <path d="M0 448l248-97 150 41 210-88 196 55 180-120 176 75 237-93 210 135 140-44 173 61v359H0z" fill="#293e57"/>
 <g fill="#21394d">{rep(26,i=><path d={'M'+(i*80)+' 700v-'+(165+(i*67)%180)+'h55v42h25v280Z'}/>)}</g>
 <g stroke={ink} strokeWidth="8" strokeLinejoin="round">
 <path d="M72 505l8-264h45l11 270m30-10 8-205h37l12 209" fill="#ac7770"/><path d="M78 304h50m-48-29h48m42 64h44" stroke="#dfaa88"/>
 <path d="M-34 555l166-104v64l145-92v68l161-99v66l163-89v83l90-2v363H-34Z" fill="#537b83"/>
 <path d="M-34 552l166-105v64l145-92v68l161-99v66l163-89v82h94" fill="none" stroke="#a1beb5" strokeWidth="14"/>
 <rect x="0" y="617" width="690" height="188" fill="url(#ridge)" stroke="none"/>{rep(5,i=><Window x={14+i*129} y={562} w={93} h={75}/>)}
 <path d="M676 466h350v340H676z" fill="#c77b5d"/><path d="M676 466h350v340H676z" fill="url(#brick)" stroke="none"/>
 <path d="M657 466l41-51h321l31 51z" fill="#526476"/><Window x={714} y={503} w={89} h={87}/><Window x={882} y={503} w={89} h={87}/>
 <path d="M710 654h257v152H710z" fill="#294251"/><path d="M682 654l33-46h258l31 46z" fill="#f4d99c"/>{rep(5,i=><path d={'M'+(710+i*54)+' 610h24l8 42h-33z'} fill="#b95347" stroke="none"/>)}
 <path d="M1044 387h508v420h-508z" fill="#d5aa79"/><path d="M1044 389h508v415h-508z" fill="url(#brick)" stroke="none"/>
 <path d="M1015 396l99-114h357l105 114z" fill="#924e48"/>{rep(13,i=><path d={'M'+(1118+i*26)+' 289l-44 99'} stroke="#c48162" strokeWidth="4"/>)}
 <path d="M1019 395h548v17h-548z" fill="#653e42"/><Window x={1083} y={468} w={121} h={131}/><Window x={1387} y={465} w={117} h={135}/>
 <rect x="1213" y="535" width="157" height="267" rx="65" fill="#5c4343"/><rect x="1225" y="550" width="134" height="253" rx="52" fill="#f5ce7f"/>
 <path d={'M1224 585q48 -65 '+(129-99*door)+' -13v230l-'+(129-99*door)+' 0z'} fill="#92634f"/><circle cx={1329-84*door} cy="711" r="5" fill="#ffdc81" stroke="none"/>
 <path d="M1547 575h384v231h-384z" fill="#617f7d"/><path d="M1520 580l80-90h326v90z" fill="#384f5c"/><Window x={1620} y={613} w={102} h={98}/><Window x={1770} y={613} w={98} h={98}/>
 </g><path d="M0 801h1920v81H0z" fill="#b2a383"/><path d="M0 838h1920v22H0z" fill="#7d7c71"/><path d="M0 859h1920v221H0z" fill="#415363"/><path d="M0 868h1920" stroke="#253a4e" strokeWidth="9"/>{rep(7,i=><path d={'M'+(i*340-80)+' 990h144l-13 9H-0'.replace('H-0','h-144z')} fill="#bbbdab" opacity=".65"/>)}
 </>}
export function Coil({x,y,s=1}:{x:number;y:number;s?:number}){return <g transform={tr(x,y)+' scale('+s+')'} stroke={ink} strokeWidth="6" strokeLinejoin="round"><path d="M-65-64q19-28 51-24l91 10q48 10 48 80 0 55-39 69l-94 10z" fill="#889eaa"/><path d="m46-79 8 148m12-145 8 144" stroke="#c0cfce"/><ellipse cx="-13" cy="0" rx="66" ry="81" fill="#ccd9d7"/>{[51,36,22].map(r=><ellipse key={r} cx="-13" rx={r} ry={r*1.22} fill={r===22?'#3c5668':'none'} stroke="#5a737e" strokeWidth="4"/>)}<path d="M-65 55l-53 20 11 10h94" fill="#acbfbd" /></g>}
export function Truck({x,load=true,spin=0}:{x:number;load?:boolean;spin?:number}){return <g transform={tr(x,805)} stroke={ink} strokeWidth="8" strokeLinejoin="round">
 <ellipse cx="35" cy="52" rx="293" ry="21" fill="#243846" opacity=".48" stroke="none"/><path d="M-251-37h378v35h-378z" fill="#d7a662"/>{load&&<Coil x={-83} y={-125} s={1.03}/>}
 <path d="M113-137h105l57 78v58H109z" fill="#c66d55"/><path d="M132-121h74l37 51H132z" fill="#a8d0cb"/><path d="M126-54h28m108 12h15" stroke="#f9d27e"/>
 <path d="M-246 0h526v25h-526z" fill="#354652"/>{[-159,188].map(i=><g key={i} transform={tr(i,23)+' rotate('+spin+')'}><circle r="38" fill="#2d3541"/><circle r="18" fill="#afbbb4"/><path d="M-8 0H8" strokeWidth="4"/></g>)}</g>}
export function Arrival({f}:{f:number}){const d=e(f,1,34),pass=e(f,43,87);return <><Street door={d}/><Person role="buyer" x={930} y={908} scale={1.28} gesture={.18+.8*e(f,0,37)} nod={4*Math.sin(Math.PI*e(f,18,55))}/><Person role="keeper" x={1220} y={896} scale={1.26} flip={-1} gesture={.88*e(f,28,72)} nod={-5*e(f,52,92)}/><g transform={tr(1052+54*pass,661+8*pass-10*Math.sin(Math.PI*pass))+' rotate('+(-7+14*pass)+')'} stroke={ink} strokeWidth="5"><path d="M-51-28h98v76h-98z" fill="#fff0d0"/><path d="M-35-10h65m-65 14h45m-45 13h54" strokeWidth="4" stroke="#72818b"/></g></>}

