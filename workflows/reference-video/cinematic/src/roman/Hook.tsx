import {AbsoluteFill,useCurrentFrame} from 'remotion';
import {Plate,Picture,Title,gold,cyan,ramp,show,Layer,Mark} from './common';
const PlateFade=({f}:{f:number})=><div style={{position:'absolute',inset:0,opacity:ramp(f,392,410)}}><Plate f={410}/><Picture name="lab.jpg" y={704} w={1080} h={720}/></div>;
export const Hook=()=>{
 const f=useCurrentFrame();const k=ramp(f,25,48);const bugx=786+Math.sin(.097*f)*26,bugy=1044+Math.cos(.096*f)*41-ramp(f,256,315)*59;
 return <AbsoluteFill><Plate f={f}/>{f>=392?<><PlateFade f={f}/></>:null}
 {f<78?<><Title y={388} size={110} opacity={1-ramp(f,70,78)} dy={22*(1-ramp(f,0,12))}>NASA <span style={{color:gold}}>“tắt”</span></Title>
 <Title y={528} size={133} opacity={1-ramp(f,70,78)} dy={39*(1-ramp(f,0,15))}>ngôi sao?</Title>
 <Layer><Mark x={865} y={986} r={46} k={show(f,52,78,7)}/></Layer><Title y={1475} color={cyan} size={58} dy={16*(1-k)} opacity={show(f,41,78)}>Bằng cách nào?</Title></>:null}
 {f>=78&&f<168?<><Title y={438} size={79} opacity={show(f,77,168)}>Tìm thử</Title><Title y={540} size={112} color={gold} opacity={show(f,84,168)} dy={24*(1-ramp(f,84,99))}>đom đóm</Title><Title y={1584} size={55} color={cyan} opacity={show(f,110,168)}>ngay cạnh đèn pha</Title></>:null}
 {f>=168&&f<230?<Title y={452} size={84} opacity={show(f,170,230,9)}>Còn thấy không?</Title>:null}
 {f>=230&&f<316?<><Title y={455} size={86} opacity={show(f,229,316)}>Che <span style={{color:cyan}}>vùng chói</span></Title><Layer><Mark x={bugx-10} y={bugy} r={99} k={show(f,256,316,12)}/></Layer><Title y={1590} size={79} color={gold} opacity={show(f,260,316)}>Thấy rồi!</Title></>:null}
 {f>=316?<><Title y={434} size={86} opacity={show(f,315,397,12)}>Còn <span style={{color:gold}}>hành tinh?</span></Title><Layer><Mark x={788-.57*(f-316)} y={983+(f-316)*1.6} r={104} k={show(f,315,365)}/></Layer><Title y={1585} size={59} opacity={show(f,350,397)}>Ánh sao lấn át</Title></>:null}
 </AbsoluteFill>;
};
