import {AbsoluteFill,staticFile,useCurrentFrame} from 'remotion';
import {Video} from '@remotion/media';
import {Back,Title,gold,cyan,snow,ramp,show,Layer,Picture,pos} from './common';
export const Evidence=()=>{
 const t=useCurrentFrame(),f=t+1140;
 const reveal=ramp(f,1432,1454);const size=1080-reveal*575;const y=513+reveal*220;
 return <AbsoluteFill><Back f={1140} t={t}/>
 {t<240?<div style={{...pos(0,513,1080,1080),maskImage:'linear-gradient(transparent,#000 12%,#000 88%,transparent)'}}><Video muted src={staticFile('beta.mp4')} style={{width:1080,height:1080}} /></div>:<>
 <Picture name="before.png" x={31} y={733} w={505} h={505} alpha={ramp(f,1443,1458)}/>
 <Picture name="after.png" x={543*reveal} y={y} w={size} h={size}/></>}
 {f<1380?<><Title y={373} size={91} color={snow}>Beta Carinae</Title><Title y={493} size={46} color={cyan} track={.025} opacity={show(f,1148,1379,11)}>NASA  ·  07.12.2026</Title>
 <Layer><circle cx={540} cy={1053} r={275} fill="none" stroke="#bbedff" opacity={.5} strokeWidth={2} strokeDasharray="2 21" strokeDashoffset={-t*.55}/>
 {[0,90,180,270].map(a=><path key={a} d="M540 772 v31" stroke={cyan} strokeWidth={4} transform={'rotate('+a+' 540 1053)'}/>)}</Layer>
 <Title y={1456} size={56} opacity={show(f,1140,1264,14)}>Ánh sao mờ dần</Title>
 <div style={{...pos(84,1393,880,82),textAlign:'center',color:'#d6e5ef',fontFamily:'Georgia,serif',fontSize:44,opacity:show(f,1260,1380,10)}}>“blocking more than <span style={{padding:'4px 8px',border:'3px solid '+gold,color:snow}}>99.9999%</span> of its light”</div>
 <Title y={1494} size={53} opacity={show(f,1267,1380,10)}>Ánh sao còn lại</Title><Title y={1563} size={82} color={gold} opacity={show(f,1311,1380,12)} dy={25*(1-ramp(f,1294,1314))}>Dưới 1 phần triệu</Title>
 <Title y={1713} size={31} color="#b3c9df" track={.02}>NASA  ·  JPL  ·  Caltech/IPAC  ·  STScI</Title></>:null}
 {f>=1380?<><Title y={416} size={90} opacity={show(f,1378,1435,7)}>Hành tinh đâu?</Title>
 <Title y={410} size={80} opacity={ramp(f,1436,1448)}>Beta Carinae</Title>
 <Title y={1284} size={47} x={18} w={516} opacity={ramp(f,1450,1462)} color={snow}>Trước</Title><Title y={1284} size={47} x={540} w={503} opacity={ramp(f,1450,1462)} color={cyan}>Sau khi che</Title>
 <Title y={1440} size={68} opacity={show(f,1440,1526,12)} color={gold}>Chưa xác nhận</Title><Title y={1526} size={71} opacity={show(f,1448,1526,11)}>hành tinh nào</Title>
 <Title y={1440} size={72} opacity={show(f,1526,1626,14)} color={cyan}>Sao sáng</Title><Title y={1532} size={55} opacity={show(f,1535,1626,12)}>giúp thử nghiệm nhanh hơn</Title>
 <Title y={1713} size={31} color="#b3c9df" track={.02}>NASA  ·  JPL  ·  Caltech/IPAC  ·  STScI</Title>
 <Layer opacity={show(f,1380,1435,8)}><circle cx={540} cy={1053} r={310-52*ramp(t,239,281)} fill="none" stroke={gold} strokeWidth={4} strokeDasharray="90 32" strokeDashoffset={t*3}/></Layer>
 <Layer opacity={show(f,1524,1625,14)}><circle cx={283} cy={985} r={132+ramp(f,1524,1561)*30} fill="none" stroke={gold} strokeWidth={3} strokeDasharray="80 20" strokeDashoffset={t*3}/><path d="M468 988 H591 m-23 -25 l23 25 -23 25" fill="none" stroke={snow} strokeWidth={6} strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray="1 1" strokeDashoffset={1-ramp(f,1550,1594)}/></Layer></>:null}
 </AbsoluteFill>;
};
