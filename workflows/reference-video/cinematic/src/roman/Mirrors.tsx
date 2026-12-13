import {AbsoluteFill,useCurrentFrame} from 'remotion';
import {Back,Title,gold,cyan,snow,ramp,show,Layer,Glow} from './common';
const steps=(n:number)=>Array.from({length:n},(_,i)=>i);
const Cell=({f,i}:{f:number,i:number})=>{
 const focus=ramp(f,866,897);const k=ramp(f,806+i*10,834+i*11);const x=i===0?290+233*focus:778+815*focus;
 const s=(.50+.48*focus)*(.84+.16*k);const t=(f-876)*.06;
 const pt=(x:number,z:number,base=false)=>{
  const a=ramp(f,891+12*(x+1),962+4*z);const dip=base?0:-a*(77*Math.exp(-3*((x+.14)**2+z*z)) + 24*Math.sin(4.6*x+.62*t)*Math.cos(2.83*z)+18*Math.sin(z*4.4+t*.63));
  return [x*351+z*90,z*121+dip] as const;
 };
 const line=(list:(readonly [number,number])[])=>'M'+list.map(p=>p.join(',')).join(' L');
 const mesh=steps(21).map(i=>i/10-1);const edge=mesh.map(x=>pt(x,-1)).concat(mesh.map(z=>pt(1,z)),mesh.map(x=>pt(-x,1)),mesh.map(z=>pt(-1,-z)));
 const tilt=(1-k)*14+(i?5:-5)*(1-focus);
 return <g transform={'translate('+x+' '+(1004+(1-k)*260-18*focus)+') scale('+s+') rotate('+tilt+')'} opacity={k}>
 <g transform="translate(0,360)"><path d="M-441 -121 L261 -121 441 121 441 174 243 213 -285 213 -441 -68Z" fill="#092041" stroke="#58839e" strokeWidth={4}/>
 <path d="M-441 -121 L261 -121 441 121 -261 121Z" fill="#244561" stroke="#b9dcf5" strokeWidth={4}/><path d="M-261 121 H441 V176 H-261Z" fill="url(#steel)" stroke="#a5edff" strokeWidth={3}/>
 {steps(16).map(i=><circle key={i} cx={-234+i*43.8} cy={149} r={8} fill="#0a1430" stroke="#97bcd8" strokeWidth={2}/>)}
 </g>
 {steps(6).map(j=>steps(12).map(i=>{const u=(i/11-.5)*1.9,z=(j/5-.5)*1.87;const [x,y]=pt(u,z);const bottom=360+z*121;const progress=ramp(f,885+i*3+j,919+i*3+j);return <g key={j*20+i}>
 <rect x={x-11} y={y+6} width={22} height={bottom-y} fill="url(#pin)"/>
 <rect x={x-21} y={bottom-149} width={42} height={149} fill="url(#steel)" rx={6} stroke="#52789b" strokeWidth={1.5}/>
 <ellipse cx={x} cy={bottom-145} rx={21} ry={7} fill="#304b60" stroke={gold} strokeWidth={3}/><rect x={x-20} y={bottom-124} width={40} height={11} fill={gold} opacity={.22+.65*progress}/>
 <ellipse cx={x} cy={y+10} rx={21} ry={10} fill={progress>.4?gold:cyan} stroke="#11365b" strokeWidth={3}/>
 </g>}))}
 <path d={line(edge)+'Z'} transform="translate(0 16)" fill="#355d87" stroke="#8cb7e5" strokeWidth={6}/><path d={line(edge)+'Z'} fill="url(#glass)" stroke={snow} strokeWidth={5}/>
 {mesh.map((v,j)=><g key={j} fill="none" stroke="#dbfeff" strokeWidth={j%2?1.2:2.2} opacity={.47}><path d={line(mesh.map(u=>pt(u,v)))}/><path d={line(mesh.map(u=>pt(v,u)))}/></g>)}
 {[-.64,-.25,.14,.53].map((a,i)=>{const [x,y]=pt(a,.035);const dx=(.5+.26*(Math.cos(4.6*a+t*.62)) * ramp(f,900,960));const tip=x+dx*281;return <g key={i} opacity={ramp(f,829,859)}><path d={'M'+(x-118)+' -298 L'+x+' '+y+' L'+tip+' -326'} stroke={i%2?gold:cyan} strokeWidth={5} fill="none" opacity={.7} strokeDasharray="18 12" strokeDashoffset={-f*4}/><Glow x={x} y={y} r={52} fill={i%2?gold:cyan}/></g>})}
 </g>;
};
const Waves=({f}:{f:number})=>{
 const join=ramp(f,1032,1088);const phase=f*.224;const wave=(amp:number,sy:number,offset=0)=>'M'+steps(260).map(i=>{const u=i/259;return (132+u*789)+','+(sy+amp*Math.sin(u*7.5*Math.PI-phase+offset)*Math.sin(Math.PI*u)**.32)}).join(' L');
 return <g opacity={ramp(f,991,1006)}><ellipse cx={525} cy={1073} rx={437} ry={437} fill="#040c20" stroke="#175275" strokeWidth={2}/><circle cx={525} cy={1073} r={402} stroke="#6693a9" strokeWidth={2} strokeDasharray="2 19" fill="none"/>
 {steps(58).map(i=>{const d=345*Math.sqrt((i%21)/21);return <Glow key={i} x={525+d*Math.cos(i*2.46)} y={1073+d*Math.sin(i*2.46)} fill={i%3?cyan:gold} r={21+9*Math.sin(phase+i)} opacity={.63*(1-join)}/>})}
 {[0,1].map(i=>{const p=wave(84,1073+(i?160:-160)*(1-join),i*Math.PI);return <g key={i} fill="none" stroke={i?gold:cyan} opacity={1-ramp(f,1083,1101)}><path d={p} strokeWidth={35} opacity={.09}/><path d={p} strokeWidth={16} opacity={.2}/><path d={p} strokeWidth={6}/><path d={p} stroke={snow} strokeWidth={8} strokeDasharray="7 69" strokeDashoffset={-f*8} strokeLinecap="round"/></g>})}
 <g opacity={ramp(f,1042,1087)}><path d={wave(85*(1-join),1073)} stroke={snow} strokeWidth={6} fill="none" opacity={1-ramp(f,1097,1122)}/><circle cx={525} cy={1073} r={95+198*ramp(f,1072,1113)} fill="none" stroke={cyan} strokeWidth={3} opacity={show(f,1072,1138,16)}/></g></g>;
};
export const Mirrors=()=>{const f=useCurrentFrame()+807;return <AbsoluteFill><Back f={807} t={f-807}/><Layer>
 <defs><linearGradient id="pin"><stop stopColor="#7e4723"/><stop offset=".37" stopColor="#fff2bd"/><stop offset=".57" stopColor="#eeb55d"/><stop offset="1" stopColor="#7a3e16"/></linearGradient><linearGradient id="steel"><stop stopColor="#132638"/><stop offset=".24" stopColor="#517695"/><stop offset=".39" stopColor="#b3d4df"/><stop offset=".56" stopColor="#416786"/><stop offset=".91" stopColor="#0f2341"/><stop offset="1" stopColor="#3f657a"/></linearGradient><linearGradient id="glass" x2=".89" y2=".66"><stop stopColor="#11284d"/><stop offset=".32" stopColor="#448cb3"/><stop offset=".53" stopColor="#b5ecf8"/><stop offset=".66" stopColor="#5f99c1"/><stop offset="1" stopColor="#0a3c59"/></linearGradient></defs>
 {f<1007?<g opacity={1-ramp(f,984,1006)} transform={'translate(0 '+(ramp(f,983,1008)*305)+')'}><Cell f={f} i={0}/>{f<902?<Cell f={f} i={1}/>:null}</g>:null}
 {f>=991?<Waves f={f}/>:null}</Layer>
 {f<886?<><Title y={451} size={88} opacity={show(f,807,886)}>Hai chiếc gương</Title><Title y={554} size={89} color={cyan} opacity={show(f,821,886)}>biến dạng</Title></>:null}
 {f>=876&&f<999?<><Title y={437} size={77} opacity={show(f,876,997)}><span style={{color:gold}}>Hàng nghìn</span> chốt</Title><Title y={535} size={64} opacity={show(f,893,997)}>đẩy mặt gương</Title><Title y={1632} size={39} color="#c8deeb" opacity={show(f,877,997)}>Độ cong được phóng đại</Title></>:null}
 {f>=992?<><Title y={437} size={76} opacity={show(f,992,1140)}>Hai sóng ánh sáng</Title><Title y={536} size={71} color={cyan} opacity={show(f,1014,1140)}>ngược pha</Title><Title y={1581} size={71} color={gold} opacity={show(f,1051,1140,13)}>Triệt tiêu nhau</Title></>:null}
 </AbsoluteFill>};
