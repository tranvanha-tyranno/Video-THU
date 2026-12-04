import React from 'react';
import {AbsoluteFill,Audio,Img,OffthreadVideo,Sequence,staticFile,useCurrentFrame} from 'remotion';

export const C={night:'#0B1A30',ink:'#16345C',gold:'#F3CD5E',cream:'#F7F0DD',blue:'#80BCD0',teal:'#77B5A2',coral:'#DA8065',white:'#fffdf5'};
const sf=(s:string)=>staticFile('samsung-energy/'+s);
export const clamp=(n:number)=>Math.max(0,Math.min(1,n));
export const ease=(n:number)=>{const x=clamp(n);return x*x*(3-2*x)};
export const lerp=(a:number,b:number,p:number)=>a+(b-a)*ease(p);
type Cue={time:number;phrase:string;action:string;wordIndex:number};
export type Scene={id:string;chapter:number;kind:string;title:string;text:string;start:number;duration:number;cues:Cue[];poseCues:{time:number;pose:string}[];wordTimes:number[];mediaShots?:{start:number;duration:number;asset:string;offset:number;label:string}[]};
type Evidence={file:string;ratio:number;box:number[];source:string;page:number;unit:string;label:string;value:string};
export type Plan={title:string;fps:number;width:number;height:number;durationFrames:number;scenes:Scene[];evidence:Record<string,Evidence>;assets:Record<string,{file:string;kind:string}>};
export function Txt({x,y,size=42,fill=C.ink,children,anchor='start'}:{x:number;y:number;size?:number;fill?:string;children:React.ReactNode;anchor?:'start'|'middle'|'end'}){return <text x={x} y={y} stroke="none" fill={fill} fontSize={size} fontFamily={size>=48?"OvaTitle":"OvaSans"} fontWeight="700" textAnchor={anchor}>{children}</text>}
export function Chip({x,y,size=110,fill=C.ink,angle=0}:{x:number;y:number;size?:number;fill?:string;angle?:number}){return <g transform={`translate(${x} ${y}) rotate(${angle})`}><rect x={-size/2} y={-size/2} width={size} height={size} rx={size*.13} fill={fill} stroke={C.ink} strokeWidth={5}/><rect x={-size*.32} y={-size*.32} width={size*.64} height={size*.64} rx={8} fill={C.blue} stroke={C.ink} strokeWidth={3}/>{[0,1,2,3,4].map(i=><g key={i} stroke={C.gold} strokeWidth={size*.055}><path d={`M ${-size*.35+i*size*.175} ${-size*.5} v${-size*.13} M ${-size*.35+i*size*.175} ${size*.5} v${size*.13} M ${-size*.5} ${-size*.35+i*size*.175} h${-size*.13} M ${size*.5} ${-size*.35+i*size*.175} h${size*.13}`}/></g>)}</g>}
export function Phone({x,y,scale=1,angle=0}:{x:number;y:number;scale?:number;angle?:number}){return <g transform={`translate(${x} ${y}) scale(${scale}) rotate(${angle})`}><rect x={-44} y={-82} width={88} height={164} rx={15} fill={C.ink} stroke={C.night} strokeWidth={6}/><rect x={-34} y={-68} width={68} height={134} rx={8} fill={C.blue}/><path d="M-34 43 Q0-35 34-2 V66 H-34Z" fill={C.teal}/><circle cx={0} cy={-60} r={3} fill={C.ink}/></g>}
export function Person({x,y,scale=1,role='buyer',walk=0,reach=0,face='normal',direction=1,hand}:{x:number;y:number;scale?:number;role?:string;walk?:number;reach?:number;face?:string;direction?:number;hand?:[number,number]}){
 const female=role==='wife',tech=role==='tech',seller=role==='seller',shirt=female?C.gold:tech?C.teal:seller?C.blue:C.white;
 const foot=Math.sin(walk*Math.PI*6)*28*(walk>0&&walk<1?1:0),handX=hand?.[0]??60+reach*95,handY=hand?.[1]??-123-reach*80;
 return <g transform={`translate(${x} ${y}) scale(${scale*direction} ${scale})`} stroke={C.ink} strokeWidth={7} strokeLinejoin="round" strokeLinecap="round">
  <ellipse cx={0} cy={12} rx={80} ry={14} fill={C.ink} opacity={.13} stroke="none"/>
  <path d={`M-24-50 L${-30+foot}-25 L${-44-foot*.2} 0 M24-50 L${34-foot}-25 L${52+foot*.2} 0`} fill="none" strokeWidth={20}/>
  <path d="M-46-154 Q0-176 46-154 L37-53 Q0-40-37-53Z" fill={shirt}/>
  {!tech&&!female&&<path d="M-8-154 H8 L14-96 0-79-14-96Z" fill={seller?C.gold:C.coral} strokeWidth={3}/>}
  <path d={`M-44-140 Q-76-111-65-81 M44-140 Q${handX-26} ${handY+35} ${handX} ${handY}`} fill="none" stroke={shirt} strokeWidth={19}/>
  <circle cx={handX} cy={handY} r={11} fill="#E8B799" strokeWidth={4}/><circle cx={-65} cy={-81} r={10} fill="#E8B799" strokeWidth={4}/>
  <rect x={-14} y={-198} width={28} height={39} rx={10} fill="#E8B799"/>
  <ellipse cx={0} cy={-229} rx={60} ry={66} fill="#F0C5A5"/>
  {tech?<path d="M-61-241 Q-56-307 0-305 Q59-306 63-240 L48-240 Q0-264-48-240Z" fill={C.white}/>:<path d={female?'M-60-205 Q-83-299-10-300 Q74-306 63-196 L43-239 Q-6-260-41-230Z':'M-59-235 Q-68-298-12-299 Q58-310 61-245 L43-259 Q-5-250-35-265 L-45-233Z'} fill={C.ink}/>}
  <circle cx={-20} cy={-224} r={5} fill={C.ink} stroke="none"/><circle cx={20} cy={-224} r={5} fill={C.ink} stroke="none"/>
  <path d={face==='question'?'M-17-196 Q0-205 17-196':face==='happy'?'M-18-203 Q0-185 18-203':'M-12-196 Q0-190 12-196'} fill="none" strokeWidth={4}/>
  {face==='question'&&<path d="M-30-245 L-12-250 M12-249 L30-241" strokeWidth={4}/>}
 </g>;
}
export function Room({night=false,variant='shop'}:{night?:boolean;variant?:string}){return <g><rect width={1920} height={1080} fill={night?C.night:C.cream}/>{variant!=='model'&&<><path d="M0 850H1920V1080H0Z" fill={night?'#132F46':'#E6D8BB'}/><path d="M0 850H1920" stroke={night?'#284759':'#D1C09E'} strokeWidth={3}/></>}{variant==='shop'&&<><rect x={95} y={130} width={410} height={360} rx={16} fill={night?'#23425B':'#C1DCE1'} stroke={C.ink} strokeWidth={8}/><path d="M95 335H505 M300 130V490" stroke={C.ink} strokeWidth={6}/><circle cx={410} cy={215} r={38} fill={C.gold}/><path d="M95 452 L190 380 250 421 370 355 505 428V490H95Z" fill={night?C.ink:C.teal}/></>}{variant==='lab'&&<><path d="M120 150H400 M120 180H400 M120 210H400" stroke="#284759" strokeWidth={12}/><path d="M100 35H1820" stroke="#345669" strokeWidth={5}/><path d="M520 35V80 M1100 35V80 M1680 35V80" stroke={C.gold} strokeWidth={9}/></>}</g>}
