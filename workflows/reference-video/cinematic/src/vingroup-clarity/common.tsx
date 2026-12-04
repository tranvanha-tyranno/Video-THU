import type {ReactNode} from 'react';
import {Easing, Img, staticFile} from 'remotion';

export type Scene={id:string;chapter:number;start:number;duration:number;text:string;focus:string;source:string;wordTimes:number[];captions:{start:number;end:number;text:string}[];cues:{time:number;text:string}[]};
export type Plan={fps:number;durationFrames:number;title:string;scenes:Scene[];transitionFrames:number};
export const C={ink:'#172b47',paper:'#f6f1e5',white:'#fffefa',gold:'#dba62d',cash:'#dba62d',red:'#b94e43',blue:'#3c709d',teal:'#257a70',muted:'#53647a',line:'#ccd2d3'};
export const clamp=(x:number)=>Math.max(0,Math.min(1,x));
export const ease=(p:number)=>Easing.bezier(.22,1,.36,1)(clamp(p));
export const lerp=(a:number,b:number,p:number)=>a+(b-a)*clamp(p);
export function clock(s:Scene,time:number){
 const at=(phrase:string,last=false)=>{
  let ix=last?s.text.lastIndexOf(phrase):s.text.indexOf(phrase);
  if(ix<0)ix=s.text.toLocaleLowerCase('vi').indexOf(phrase.toLocaleLowerCase('vi'));
  if(ix<0)throw new Error(`${s.id}: visual phrase absent: ${phrase}`);
  return s.wordTimes[s.text.slice(0,ix).trim().split(/\s+/).filter(Boolean).length]??s.start;
 };
 return {at,p:(phrase:string,d=.75,offset=0,last=false)=>ease((time-at(phrase,last)-offset)/d),local:time-s.start,progress:clamp((time-s.start)/s.duration)};
}
export const A:React.FC<{p:number;children:ReactNode;dx?:number;dy?:number}> = ({p,children,dx=0,dy=16})=><g opacity={clamp(p)} transform={`translate(${dx*(1-p)} ${dy*(1-p)})`}>{children}</g>;
export function Text({x,y,children,size=36,color=C.ink,anchor='middle',weight=700}: {x:number;y:number;children:string;size?:number;color?:string;anchor?:'start'|'middle'|'end';weight?:number}){
 return <text x={x} y={y} fill={color} fontSize={size} textAnchor={anchor} fontFamily="ClarityBody" fontWeight={weight}>{children.split('|').map((line,i)=><tspan key={i} x={x} dy={i===0?0:size*1.35}>{line}</tspan>)}</text>;
}
export function Token({x,y,r=24,color=C.gold}:{x:number;y:number;r?:number;color?:string}){return <g transform={`translate(${x} ${y})`}><circle r={r} fill={color} stroke={C.ink} strokeWidth={2.5}/><circle r={r*.72} fill="none" stroke={C.white} opacity={.75} strokeWidth={2}/><path d={`M${-r*.27} 0h${r*.54}M0 ${-r*.27}v${r*.54}`} stroke={C.ink} strokeWidth={2.5}/></g>}
export function Flow({x1,y1,x2,y2,p,color=C.gold,label,cash=true,bend=0}:{x1:number;y1:number;x2:number;y2:number;p:number;color?:string;label?:string;cash?:boolean;bend?:number}){
 const mx=(x1+x2)/2,my=(y1+y2)/2+bend;const t=clamp(p),x=(1-t)*(1-t)*x1+2*(1-t)*t*mx+t*t*x2,y=(1-t)*(1-t)*y1+2*(1-t)*t*my+t*t*y2,angle=Math.atan2(y2-my,x2-mx)*180/Math.PI;
 return <g><path d={`M${x1} ${y1}Q${mx} ${my} ${x2} ${y2}`} fill="none" stroke={color} strokeWidth={5} strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1-t}/>{t>.9&&<g transform={`translate(${x2} ${y2}) rotate(${angle})`}><path d="M-14-10 0 0-14 10" stroke={color} strokeWidth={4} fill="none"/></g>}{t>0&&t<.98&&(cash?<Token x={x} y={y}/>:<rect x={x-13} y={y-18} width={26} height={36} fill={C.white} stroke={color} strokeWidth={3}/>)}{label&&<Text x={mx} y={my-24} size={25} color={color}>{label}</Text>}</g>;
}
export function Receipt({x,y,title,amount,stamp,color=C.red,w=280,h=310}:{x:number;y:number;title:string;amount?:string;stamp?:string;color?:string;w?:number;h?:number}){
 return <g transform={`translate(${x} ${y})`}><path d={`M0 0h${w}v${h}l-15-8-15 8-15-8-15 8-15-8-15 8-15-8-15 8-15-8-15 8-15-8-15 8-15-8-15 8H0Z`} fill={C.white} stroke={C.line} strokeWidth={2}/><rect width={w} height={9} fill={color}/><Text x={w/2} y={56} size={Math.min(27,(w-28)/(title.length*.61))} color={color}>{title}</Text>{[0,1,2].map(i=><path key={i} d={`M30 ${94+i*25}h${w-60-i*18}`} stroke={C.line} strokeWidth={4}/>)}{amount&&<Text x={w/2} y={h-85} size={35}>{amount}</Text>}{stamp&&<g transform={`rotate(-7 ${w/2} ${h-37})`}><rect x={24} y={h-64} width={w-48} height={47} rx={3} fill="none" stroke={color} strokeWidth={2}/><Text x={w/2} y={h-32} size={Math.min(22,(w-72)/(stamp.length*.61))} color={color}>{stamp}</Text></g>}</g>;
}
export function Account({x,y,label='TÀI KHOẢN',balance,fill=.5,question=false}:{x:number;y:number;label?:string;balance?:string;fill?:number;question?:boolean}){
 return <g transform={`translate(${x} ${y})`}><Text x={160} y={-28} size={30}>{label}</Text><rect width={320} height={225} rx={17} fill={C.ink}/><rect x={25} y={30} width={270} height={168} rx={4} fill="#233e5d"/><rect x={25} y={198-145*clamp(fill)} width={270} height={145*clamp(fill)} fill={C.gold} opacity={.9}/><path d="M130 13h60" stroke={C.paper} strokeWidth={5} strokeLinecap="round"/>{question?<Text x={160} y={145} size={90} color={C.white}>?</Text>:<><Token x={125} y={105} r={26}/><Token x={180} y={135} r={26}/></>}{balance&&<Text x={160} y={285} size={42}>{balance}</Text>}</g>;
}
export function Building({x,y,p=1,label='DỰ ÁN',w=250}:{x:number;y:number;p?:number;label?:string;w?:number}){
 return <g transform={`translate(${x} ${y})`}><path d={`M-20 0h${w+40}`} stroke={C.ink} strokeWidth={5}/>{[0,1,2,3].map(i=><g key={i} opacity={ease((p-i*.2)/.2)} transform={`translate(0 ${-80*(i+1)})`}><rect width={w} height={80} fill={i%2===0?'#d9e1e0':'#c2d0d1'} stroke={C.ink} strokeWidth={3}/>{[0,1,2].map(j=><rect key={j} x={24+j*(w-35)/3} y={18} width={37} height={42} fill={C.gold} stroke={C.ink} strokeWidth={1.5}/>)}</g>)}<Text x={w/2} y={52} size={30}>{label}</Text></g>;
}
export function Calendar({x,y,title,status,color=C.blue}:{x:number;y:number;title:string;status?:string;color?:string}){
 return <g transform={`translate(${x} ${y})`}><rect width={330} height={270} rx={10} fill={C.white} stroke={C.line} strokeWidth={2}/><path d="M0 55V10Q0 0 10 0h310q10 0 10 10v45Z" fill={color}/><Text x={165} y={38} size={29} color={C.white}>{title}</Text>{[0,1,2,3,4,5,6].map(i=><g key={i}>{[0,1,2].map(j=><rect key={j} x={25+i*42} y={85+j*38} width={22} height={22} rx={3} fill={C.line}/>)}</g>)}{status&&<Text x={165} y={239} size={26} color={color}>{status}</Text>}</g>;
}
export function Doc({name,x,y,w,h,label,highlight=false}:{name:string;x:number;y:number;w:number;h:number;label?:string;highlight?:boolean}){
 return <g><rect x={x-10} y={y-10} width={w+20} height={h+20} fill={C.white} stroke={highlight?C.gold:C.line} strokeWidth={highlight?5:2}/><foreignObject x={x} y={y} width={w} height={h}><Img src={staticFile(`vingroup-clarity/${name}`)} style={{width:'100%',height:'100%',objectFit:'contain'}}/></foreignObject>{label&&<Text x={x+w/2} y={y+h+43} size={23} color={C.muted}>{label}</Text>}</g>;
}
export function Photo({name,x,y,w,h,label}:{name:string;x:number;y:number;w:number;h:number;label:string}){
 return <g><foreignObject x={x} y={y} width={w} height={h}><Img src={staticFile(`vingroup-clarity/${name}`)} style={{width:'100%',height:'100%',objectFit:'cover',borderRadius:4}}/></foreignObject><Text x={x+w/2} y={y+h+42} size={23} color={C.muted}>{label}</Text></g>;
}
export const Cross=({x,y,p=1}:{x:number;y:number;p?:number})=><g opacity={p} stroke={C.red} strokeWidth={7} strokeLinecap="round"><path d={`M${x-22} ${y-22}l44 44m-44 0 44-44`}/></g>;
export const Check=({x,y,p=1}:{x:number;y:number;p?:number})=><path d={`M${x-24} ${y}l18 18 35-42`} fill="none" stroke={C.teal} strokeWidth={7} strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1-p}/>;
export function Stage({children}:{children:ReactNode}){return <svg viewBox="0 0 1500 650" style={{position:'absolute',left:310,top:215,width:1500,height:650,overflow:'visible'}}>{children}</svg>}
