import {AbsoluteFill,useCurrentFrame} from 'remotion';
import {Back,Picture,Title,gold,cyan,snow,ramp,show,Layer,Glow,Mark} from './common';
const Rail=({f}:{f:number})=>{
 const lock=ramp(f,534,582),shift=-208*(1-lock),lid=ramp(f,451,487)*(1-ramp(f,506,535)),scan=ramp(f,456,517);
 return <g transform="translate(731 840)">
 <path d="M-260 -23 L207 -23 M-260 76 L207 76" stroke="#7ad8fa" strokeWidth={2} opacity={.43} strokeDasharray="12 10"/>
 <g fill="none" strokeLinecap="round" strokeLinejoin="round"><path d="M-9 -68 L45 -93 L190 -93 L190 42 L139 77 L-7 77 L-7 -68 L139 -68 L190 -93 M139 -68 V77 M-7 77 L45 42 L190 42 M45 -93 V42" stroke="#173854" strokeWidth={19}/><path d="M-9 -68 L45 -93 L190 -93 L190 42 L139 77 L-7 77 L-7 -68 L139 -68 L190 -93 M139 -68 V77 M-7 77 L45 42 L190 42 M45 -93 V42" stroke={cyan} strokeWidth={4}/></g>
 <g transform={'translate('+shift+' 0)'} strokeLinejoin="round"><path d="M2 -48 L46 -74 L171 -74 V32 L128 58 H2Z" fill="#415975" stroke={snow} strokeWidth={3}/><path d="M128 -48 L171 -74 V32 L128 58" fill="#25334d" stroke="#9bb3ce" strokeWidth={3}/><path d="M2 -48 H128 V58 H2Z" fill="#142946" stroke="#eff5ff" strokeWidth={3}/>
 {[0,1,2].map(i=><g key={i}><ellipse cx={27+i*35} cy={4} rx={11} ry={33} fill="#0e485b" stroke={cyan} strokeWidth={4}/><path d={'M'+(22+i*35)+' -12 v19'} stroke="#f4fdff" strokeWidth={4}/></g>)}
 <path d="M-15 4 H143" stroke={gold} strokeWidth={3}/><Glow x={-12+153*scan} y={4} r={47} opacity={lid}/>
 <g transform={'translate(0 '+(-101*lid)+')'}><path d="M2 -48 L46 -74 H171 L128 -48 V58 H2Z" fill="url(#foil)" stroke="#f2fbff" strokeWidth={3}/><path d="M2 -48 H128 M3 -46 L43 28 L111 -43 L128 58 L43 28 L2 57 M2 -18 L67 0 L95 57 M43 -47 L69 -3 L89 -46" fill="none" stroke="#eff6ff" strokeWidth={3} opacity={.6}/></g></g>
 <path d="M-7 77 H139 V-68" fill="none" stroke={lock>.97?gold:cyan} strokeWidth={6}/><Glow x={139} y={77} r={55} opacity={ramp(f,579,586)}/>
 </g>;
};
const Beam=({f}:{f:number})=>{
 const block=ramp(f,614,646),leak=ramp(f,700,763),a=f<687?1300:818;
 return <g transform={'translate(0 '+a+')'}>
 <path d="M119 0 H929" stroke="#c6e5ff" strokeWidth={2} opacity={.32} strokeDasharray="6 12"/>
 <Glow x={157} y={0} r={112} fill={cyan}/><circle cx={157} r={21} fill="white"/>
 {[-2,-1,0,1,2].map(i=>{const y=i*23;const x=158+((f*9+45*i+1800)%337);return <g key={i}><path d={'M157 0 L260 '+y+' H510'} fill="none" stroke={cyan} strokeWidth={5} opacity={.76}/><Glow x={x} y={y*Math.min((x-158)/102,1)} r={27} fill={cyan}/><path d={'M505 '+y+' L865 '+(i*28)} fill="none" stroke={cyan} strokeWidth={4} opacity={(1-block)*.9}/></g>})}
 <ellipse cx={260} cy={0} rx={22} ry={93} fill="#56e7fd22" stroke="#a4f7ff" strokeWidth={4}/>
 <g transform={'translate(503 '+(-168*(1-block))+')'}><ellipse rx={28} ry={84} fill="#143a56" stroke="#99dffa" strokeWidth={3}/><ellipse cx={-9} rx={27} ry={84} fill="#071327" stroke={snow} strokeWidth={4}/><path d="M-25 -60 Q-47 0 -25 60" fill="none" stroke={gold} strokeWidth={6} opacity={block}/></g>
 {[-1,1].map(i=><g key={i} transform={'scale(1 '+i+')'} opacity={leak}><path d="M257 70 Q377 74 474 93 Q563 110 654 60 T862 43" fill="none" stroke={gold} strokeWidth={5} pathLength={1} strokeDasharray="1 2" strokeDashoffset={1-ramp(f,696,751)}/>
 {[0,1,2].map(j=><path key={j} d={'M'+(522+((f*3+j*66)%210))+' 27 q43 38 30 94'} fill="none" stroke={gold} strokeWidth={3} opacity={.46}/>)}</g>)}
 <ellipse cx={864} cy={0} rx={36} ry={115} stroke="#c4e3ff" strokeWidth={4} fill="#061631"/>
 {[-2,-1,0,1,2].map(i=><Glow key={i} fill={gold} x={862+Math.cos(i*2.4)*12} y={i*28} r={29+6*Math.sin(f*.28+i)} opacity={ramp(f,744+Math.abs(i)*5,765+Math.abs(i)*5)}/>)}
 <Glow x={863} y={0} r={139} fill={cyan} opacity={1-block}/>
 </g>;
};
export const Assembly=()=>{
 const f=useCurrentFrame()+410;const photo=f<447;const wide=f>=599&&f<687;
 return <AbsoluteFill><Back f={410} t={f-410}/>
 <Picture name={photo?'lab.jpg':'real/'+f+'.jpg'} y={photo?704:794} w={1080} h={photo?720:570}/>
 <Layer><defs><linearGradient id="foil" x1="0" x2="1" y1="0" y2=".4"><stop stopColor="#fff"/><stop offset=".26" stopColor="#6e8495"/><stop offset=".4" stopColor="#ecf2f7"/><stop offset=".63" stopColor="#70859e"/><stop offset="1" stopColor="#f3fbff"/></linearGradient><linearGradient id="up" x2="0" y2="1"><stop stopColor="#06122c" stopOpacity={0}/><stop offset=".45" stopColor="#06122c" stopOpacity={.95}/><stop offset="1" stopColor="#06122c" stopOpacity={0}/></linearGradient></defs>
 {photo?<Mark x={472} y={918} r={183} k={ramp(f,410,421)}/>:<><rect x={0} y={wide?1136:616} width={1080} height={wide?392:347} fill="url(#up)"/>{f<599?<Rail f={f}/>:<Beam f={f}/>}</>}
 </Layer>
 {f<599?<><Title y={415} size={80} opacity={show(f,402,599)}>Bộ che sáng</Title><Title y={513} size={79} color={cyan} opacity={show(f,418,599)}>của kính Roman</Title><Title y={1480} size={54} opacity={show(f,450,533,12)} color={gold}>Coronagraph</Title><Title y={1480} size={61} opacity={show(f,532,599,11)} color={gold}>Lắp vào khung đỡ</Title></>:null}
 {wide?<><Title y={468} size={89} opacity={show(f,597,687)}>Chặn <span style={{color:cyan}}>ánh sao</span></Title><Title y={1485} color={gold} size={53} opacity={show(f,610,687)}>Tấm chắn</Title></>:null}
 {f>=687?<><Title y={422} size={72} opacity={show(f,685,807)}>Ánh sáng vòng qua</Title><Title y={517} size={80} color={gold} opacity={show(f,695,807)}>mép tấm chắn</Title><Title y={1478} size={68} color={gold} opacity={show(f,752,807)}>Vẫn còn đốm chói</Title></>:null}
 <Title y={1653} size={33} track={.013} color="#afc6de">{photo?'NASA  /  Sydney Rohde':'NASA  /  Goddard Space Flight Center'}</Title>
 </AbsoluteFill>;
};
