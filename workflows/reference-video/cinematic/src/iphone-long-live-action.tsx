import React from 'react';
import {e} from './hpg-complete/stage';

const outline='#142e36', milk='#fff4d3', green='#9acbb4', yellow='#f4c065';
const phone=(x:number,y:number)=> <g transform={`translate(${x} ${y}) rotate(-9)`}><rect x="-25" y="-42" width="50" height="84" rx="8" fill={green} stroke={outline} strokeWidth="5"/><path d="M-9 -34h18m-8 66h4" stroke={outline} strokeWidth="4"/></g>;
const parcel=(x:number,y:number)=> <g transform={`translate(${x} ${y})`}><path d="M-34-16L0-32l34 16v42L0 43l-34-17Z" fill="#d99761" stroke={outline} strokeWidth="4"/><path d="M-34-16L0 0l34-16M0 0v43" fill="none" stroke={outline} strokeWidth="4"/><path d="M-17-24L16-8v14" fill="none" stroke={milk} strokeWidth="7"/></g>;
const paper=(x:number,y:number,fold:number)=> <g transform={`translate(${x} ${y}) rotate(${fold})`}><path d="M-29-43h59v84l-7-5-8 5-7-5-8 5-8-5-7 5-6-5Z" fill={milk} stroke={outline} strokeWidth="4"/><path d="M-18-24h35m-35 12h25m-25 14h35m-35 16h20" stroke="#51756b" strokeWidth="4"/></g>;

// A miniature changes state inside the moving picture, on the same action frame as the Foley.
export function LiveActionTrace({scene,side,frame,hit,file}:{scene:string;side:string;frame:number;hit:number;file:string}){
  const t=e(frame,Math.max(0,hit-6),hit+29);
  const u=e(frame,hit+12,hit+47);
  const x=side==='left'?674:1218;
  const y=scene==='receipt'?727:225;
  let art:React.ReactNode;
  if(scene==='direct'||(scene==='logistics'&&file.startsWith('06-'))){
    art=<><path d="M-52 -4l52-23 51 23v43L0 65-52 40Z" fill="#cb9363" stroke={outline} strokeWidth="5"/>
      <path d={"M-52 -4l52 24 51-24L0 "+(-60+33*t)+"Z"} fill="#edc687" stroke={outline} strokeWidth="5"/>
      <path d="M-44 -1L0 19 44 -1" stroke={milk} strokeWidth="8" fill="none" pathLength="1" strokeDasharray="1" strokeDashoffset={1-u}/></>;
  }else if(scene==='hook'){
    art=<><path d="M-81 21l79-16 49 20-80 16Z" fill={milk} stroke={outline} strokeWidth="4"/>
      {phone(-28+70*t,3-46*t)}<path d={`M-39 23l79-16v${14+7*t}l-79 16Z`} fill={green} stroke={outline} strokeWidth="4"/></>;
  }else if(scene==='assembly'||scene==='rd'){
    art=<><rect x="-58" y="-33" width="114" height="70" rx="9" fill="#78b69a" stroke={outline} strokeWidth="5"/>
      <path d="M-47 14h21v-28h37m8 28h25V-8" stroke={outline} fill="none" strokeWidth="5"/>
      <circle cx="19" cy="-12" r="14" fill={yellow} stroke={outline} strokeWidth="4"/>
      {scene==='assembly'?<path d={"M19 "+(-75+53*t)+"v30"} stroke={milk} strokeWidth="11" strokeLinecap="round"/>:
        <path d="M25 9l14 11 24-34" stroke={milk} strokeWidth="8" fill="none" opacity={u}/>}</>;
  }else if(scene==='supply'){
    const f=scene==='supply'?t:1-t;
    art=<>{phone(27+13*f,-4-12*f)}<g transform={`translate(${23-64*f} ${3+13*f}) rotate(-9)`}><rect x="-20" y="-29" width="40" height="62" rx="5" fill="#d99c59" stroke={outline} strokeWidth="4"/><rect x="-11" y="-17" width="22" height="22" fill={outline}/><path d="M-9 16h19" stroke={milk} strokeWidth="3"/></g></>;
  }else if(scene==='logistics'||scene==='risk'){
    const reverse=file.includes('07-')||file.includes('13-');
    const v=reverse?1-t:t;
    art=<><path d="M6-41v82h77m-73-5h71" fill="none" stroke={milk} strokeWidth="8"/>{parcel(-44+91*v,6-18*Math.sin(v*Math.PI))}</>;
  }else if(scene==='twoBills'||scene==='receipt'||scene==='retail'||scene==='markdown'){
    art=<>{paper(-18-27*t,4-3*t,-9*t)}{paper(-14+64*t,4-11*t,12*t)}
      <path d={`M21 7l${12*u} ${12*u}l${24*u} ${-29*u}`} fill="none" stroke="#1d7060" strokeWidth="7" strokeLinecap="round"/></>;
  }else if(scene==='calendar'||scene==='services'){
    art=<><rect x="-66" y="-41" width="128" height="86" rx="7" fill={milk} stroke={outline} strokeWidth="5"/><path d="M-62-19H58" stroke={outline} strokeWidth="6"/>{[0,1,2].map(i=><rect key={i} x={-50+i*37} y="-4" width="28" height="29" rx="4" fill={t>(i+.1)/3?green:'#b5aca0'} stroke={outline} strokeWidth="2"/>)}</>;
  }else{
    art=<><rect x="-86" y="-18" width="172" height="38" rx="7" fill={milk} stroke={outline} strokeWidth="5"/><rect x="-82" y="-14" width={164*.393*t} height="30" fill={yellow}/><path d={`M${-82+164*.393*t} -25v51`} stroke={outline} strokeWidth="4"/></>;
  }
  return <g transform={`translate(${x} ${y}) scale(1.18)`}><ellipse cy="21" rx="106" ry="49" fill={outline} opacity=".28"/>{art}</g>;
}
