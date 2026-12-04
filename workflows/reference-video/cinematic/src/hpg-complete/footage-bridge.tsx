import React from 'react';import {Composition,registerRoot,useCurrentFrame} from 'remotion';import tl from '../hpg-long/clock.json';
import {Bay,Blueprint,Paper,Set,Page,Puck,Truck,Coil,Person,word,e,box,tr,ink,cream,gold} from './stage';
const ids=['P04-after','P05-after','P08-after','P09-after','P10-after','P12-after','read'];
function Scene({id}:{id:string}){const f=useCurrentFrame(),p=e(f,7,53),n=e(f,35,83);
 if(id==='P04-after'||id==='P05-after'||id==='P09-after'){const shift=id==='P04-after',sell=id==='P05-after';return <Set pose={shift?'14-point-up':sell?'11-point-right':'05-questioning'}><Bay/>{word(960,195,shift?'Thêm một ca sản xuất':sell?'Có hàng ≠ bán được hàng':'Một cuộn giao, một cuộn chờ',76,cream)}
 <Person role="operator" x={334} y={838} scale={1.06} gesture={.15+.68*p}/><Coil x={1340} y={731} s={1}/><Truck x={(sell?530:747)+(shift?0:sell?428:1100)*p} spin={shift?0:740*p} load={!shift&&!sell}/>
 {shift&&<g transform={tr(1000,351)}>{box(-171,-58,342,125,'#f7e9c6',6)}{word(0,25,p>.8?'Ca tiếp theo':'Hết ca',50)}</g>}{sell&&<Person role="buyer" x={1570} y={851} scale={1.06} flip={-1} gesture={n*.57}/>}</Set>}
 if(id==='P08-after')return <Set pose="11-point-right"><Paper/>{word(960,193,'Giá vốn nhích lên',83)}{box(228,359,809,410,'#dec5a2',6)}{box(1111,359,581,410,'#c4dac9',6)}{word(631,444,'Giá vốn',50)}{word(1393,444,'Lãi gộp',50)}{Array.from({length:10},(_,i)=><Puck key={i} x={i<8?343+(i%4)*153:i===8?1240-284*n:1497} y={i<8?550+Math.floor(i/4)*120:i===8?615+59*n:615}/>)}{word(958,911,'Giá bán không đổi',53)}</Set>;
 let read=id==='read',risk=id==='P12-after';return <Set pose={f<68?'05-questioning':'06-idea'}><Blueprint/>{word(960,201,read?'Giá hôm nay nhìn về đâu?':risk?'Mức giá có thể trả':'Kỳ vọng đã nằm trong giá?',80,cream)}
 <Page x={584} y={558} a={read?'Báo cáo đã công bố':risk?'Lợi nhuận dự báo':'Trước ngày công bố'} b={read?'Đã lãi':risk?'Tăng':'Kỳ vọng'} sc={1.33}/>
 <g opacity={read?e(f,111,151):p}><path d="M881 557h124m-25-22 26 22-26 22" stroke={gold} strokeWidth="10" fill="none"/><Page x={1335} y={564+58*(1-(read?e(f,111,151):p))} a={read?'Kỳ sắp tới':risk?'Mức sinh lời yêu cầu':'Khi có kết quả'} b={read?'Lãi bao nhiêu?':risk?'Cũng tăng':'Bất ngờ?'} sc={1.24} tone="#dce6d1"/></g></Set>}
registerRoot(()=> <>{tl.filter(s=>ids.includes(s.id)).map(s=><Composition key={s.id} id={'Cut-'+s.id} component={Scene} defaultProps={{id:s.id}} durationInFrames={s.frames} width={1920} height={1080} fps={30}/>)}</>);

