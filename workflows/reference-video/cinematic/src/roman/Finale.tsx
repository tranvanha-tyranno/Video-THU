import {AbsoluteFill,useCurrentFrame} from 'remotion';
import {Plate,Title,gold,cyan,ramp,show,Layer,Mark} from './common';
export const Finale=()=>{
 const t=useCurrentFrame(),f=t+1625;
 return <AbsoluteFill><Plate f={f}/>
 <Title y={427} size={77} opacity={show(t,-2,98,14)}>Ở một <span style={{color:cyan}}>hệ sao khác</span></Title>
 <Layer><Mark x={760} y={995+22*Math.sin(t*.051)} r={61} k={show(t,46,87,8)}/></Layer>
 <Title y={1490} size={64} color={gold} opacity={show(t,41,97,11)}>Một đốm sáng…</Title>
 <Title y={396} size={75} opacity={ramp(t,99,114)}>Có thể là cả</Title><Title y={498} size={115} color={gold} opacity={ramp(t,111,131)} dy={41*(1-ramp(t,111,131))}>một hành tinh</Title>
 <Title y={1658} size={40} track={.02} color="#bad8e8" opacity={ramp(t,2,13)}>Hình mô phỏng</Title></AbsoluteFill>;
};
