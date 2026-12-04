import React from 'react';
export {Evidence,Rule,Calendar,Forecast};
import {staticFile} from 'remotion';
import {Paper,Blueprint,Page,Set,Street,Bay,Coil,Truck,Person,Night,ink,cream,gold,mint,red,word,e,tr,box,ticks} from './stage';
const stroke=(x:number,y:number,w:number,h:number,t:number,sw:number)=> <rect x={x} y={y} width={w} height={h} fill="none" stroke="#bc4937" strokeWidth={sw} pathLength="1" strokeDasharray="1" strokeDashoffset={1-t}/>;
function Evidence({id,f}:{id:string;f:number}){const m=['three','one','analyst'].includes(id),a=id==='analyst',base=id==='base',one=id==='one';
 const W=m?595.32:1920,H=m?841.92:1080,src=staticFile('hpg-r01/'+(m?'market':'issuer')+'.png'),bx=m?1120:792,by=m?42:266,bw=m?639:1084,bh=bw*H/W;
 const cell=a?(f<181?[208,178,360,34]:[208,209,360,30]):m?(one?[124,307,18,12]:[151,307,22,12]):[base?568:464,299,67,23],v=e(f,(base||one)?2:a?68:m?40:82,(base||one)?30:a?98:m?75:115);
 const inner=m?(a?'200 175 374 70':'24 271 183 76'):'55 116 604 223',x=m?188:90,y=m?552:529,ww=m?838:682,hh=m?(a?213:349):273;
 const pic=<image href={src} width={W} height={H}/>;return <><Paper/>{box(bx-7,by-7,bw+14,bh+14,'#fffcf4',2,'#b8aa8a',3)}<svg x={bx} y={by} width={bw} height={bh} viewBox={'0 0 '+W+' '+H}>{pic}{stroke(cell[0],cell[1],cell[2],cell[3],v,m?1.5:4)}</svg>
 {word(m?592:424,m?200:185,m?(a?'Giả định của ACBS':'Biến động giá HPG'):'Lợi nhuận sau thuế',m?68:63)}
 {word(m?592:424,m?346:326,m?(a?(f<181?'Dự báo lợi nhuận ↑':'Giá mục tiêu'):(one?'+6,0%':'−5,8%')):base?'11.627':'23.746',a?69:112,m&&!one&&!a?'#af5141':'#2a725e')}
 {word(m?592:424,m?426:405,m?(a?(f<181?'Lãi suất chiết khấu ↑':'Cuối 2027 so với 2026'):(one?'Trong 1 tháng':'Trong 3 tháng')):'tỷ đồng · 9 tháng '+(base?'2025':'2026'),m?42:45)}
 <svg x={x} y={y} width={ww} height={hh} viewBox={inner} preserveAspectRatio="xMidYMid meet">{pic}{stroke(cell[0],cell[1],cell[2],cell[3],v,m?.8:3)}
 {!m&&f>=253&&!base&&<path d="M65 315H222" stroke="#cb923b" strokeWidth="4"/>}</svg>
 {word(m?1110:1310,994,m?'ACBS · Cập nhật HPG · 10/11/2026 · Trang 1':'Hòa Phát · Tổng quan quý III/2026 · Trang PDF 3',32,'#485e60')}</>}
function Rule({f}:{f:number}){const a=e(f,260,342),b=e(f,414,475);return <><Blueprint/>{word(962,218,'Gấp đôi có phải là kỷ lục?',79,cream)}
 {[0,1].map((v)=>{const x=390,y=410+195*v,w=v?420+646*b:554*a;return <g key={v}>{box(x,y,w,65,v?'#e8bd72':'#a2d7c2',4)}{ticks(27,i=>i*40<w-6?<path d={'M'+(x+4+i*40)+' '+y+'v'+(i%5?11:25)} stroke={ink} strokeWidth="4"/>:null)}{word(1540,y+50,v?'Nhiều năm':'Hai năm',47,cream)}</g>})}
 {f>=501&&word(952,909,'Hai năm chưa đủ để kết luận',60,gold)}</>}
function Calendar({f,id}:{f:number;id:string}){if(id==='path'&&f>=530)return <><Blueprint/>{word(960,195,'Điều bảng giá không cho biết',78,cream)}<Page x={610} y={536} a="3 tháng" b="−5,8%" sc={1.25}/><Page x={1310} y={534} a="1 tháng" b="+6,0%" sc={1.25}/>{word(960,874,f<680?'Không có giá từng phiên':f<755?'Cần thêm dữ liệu':'Không có động cơ từng lệnh',64,gold)}</>;const one=id==='one',start=one?339:197,p=e(f,start,start+45),x=406+766*p,hi=one?e(f,219,254):e(f,2,36);
 return <><Paper/>{word(957,177,'Giữ nguyên điểm cuối',84)}<g opacity={hi}>{box(280,356,1398,318,'#fff8e6',8)}{ticks(4,i=><g>{box(321+i*326,396,317,230,i===3?'#e0e7d5':'#f5e7cb',3,'#c6b79b',3)}{ticks(6,j=><path d={'M'+(346+i*326+j*50)+' 511v63'} stroke="#b9aa93" strokeWidth="3"/>)}</g>)}
 <path d={'M'+x+' 630H1544'} stroke="#497e76" strokeWidth="12"/>{[x,1544].map((v,i)=><g key={i} transform={tr(v,421-(i?0:51*Math.sin(Math.PI*p)))}>{box(-26,-24,52,119,i?'#405562':'#d39a4e',8)}<path d="M-12-25v-36q12-24 25 0v36" fill="none" stroke={ink} strokeWidth="7"/></g>)}</g>
 {word(504,821,p>.9?'1 tháng':'3 tháng',66)}{word(1426,821,p>.9?'+6,0%':'−5,8%',78,p>.9?'#32745b':red)}
 {f>(one?470:439)&&word(952,945,one?'Cùng hàng “Tuyệt đối”':'Tính từ đâu?',49,'#4b6666')}</>}
function Envelope({x,y,val,sc=1}:{x:number;y:number;val:string;sc?:number}){return <g transform={tr(x,y)+' scale('+sc+')'}><path d="M-169-106h338v209h-338z" stroke={ink} strokeWidth="7" fill="#eec88a"/><path d="m-166-102 165 117 166-117m-332 200 113-89m218 89-111-89" fill="none" stroke="#95734f" strokeWidth="5"/>{box(-101,-24,204,70,'#fff4cf',5)}{word(0,29,val,48)}</g>}
function Pricing({id,f}:{id:string;f:number}){const rate=id==='rate',r=e(f,rate?112:169,rate?147:207),p=rate?1:e(f,96,130);return <><Paper/>{word(960,155,rate?'Cùng một khoản nhận':'Một năm chờ đợi',88)}
 {box(216,329,1506,416,'#d7b99a',8)}<path d="M310 541h1240" stroke="#ac8a65" strokeWidth="6"/>
 {word(547,432,'Hôm nay',58)}{word(1390,432,'Sau 1 năm',58)}
 <g opacity={p}><Envelope x={rate?1390:973+417*r} y={591-52*Math.sin(Math.PI*r)} val="110 đồng" sc={1.01}/></g>
 {(rate||f>=264)&&<g transform={tr(526,575+70*(1-(rate?1:e(f,264,302))))}>{box(-199,-62,392,134,'#c4dbc6',5)}{word(0,25,rate?(r>.95&&(f<252||f>=576)?'91,67 đồng':'100 đồng'):'Trả bao nhiêu?',rate?57:44)}</g>}
 {rate?<>{word(552,864,f>=112&&(f<252||f>=368)?'Yêu cầu 20%':'Yêu cầu 10%',60,'#306d5b')}{f>=252&&word(1364,861,f<368?'100 × 1,10 = 110':f<520?'100 × 1,20 = 120':'Chỉ có 110 đồng',51,f>=368?red:ink)}</>:f>=363&&word(980,874,'Số tiền trong phong bì không đổi',59,'#6e604b')}</>}
function Close({id,f}:{id:string;f:number}){const bye=id==='bye';if(bye)return <><Night/>{word(1052,420,f<107?'Một góc nhìn':'Sự thật ẩn giấu',100,gold)}{word(1052,566,f<107?'Không phải lời khuyên đầu tư':f<161?'Đèn mình vẫn sáng':'Hẹn gặp lại bạn',54,cream)}<g opacity={.35+.65*e(f,106,135)}><path d="M585 641l280-111v173z" fill="#eac76b" opacity=".15"/></g></>;
 if(f<125||f>=734)return <><Street door={1}/><Person x={826} y={892} role="buyer" scale={1.22} gesture={.24+.56*e(f%735,6,56)} nod={-4*e(f%735,66,103)}/><Person x={1245} y={888} role="keeper" flip={-1} scale={1.25} gesture={.58} nod={5*e(f%735,20,54)}/>{word(960,191,f<125?'Trở về câu hỏi ban đầu':'Lô sau còn giữ được bao nhiêu?',72,cream)}</>;
 if(f<259)return <><Paper/>{word(960,186,'Cùng kỳ 9 tháng',84)}<Page x={598} y={526} a="2025 · tỷ đồng" b="11.627" sc={1.34}/><Page x={1318} y={525+47*(1-e(f,135,170))} a="2026 · tỷ đồng" b="23.746" sc={1.34}/>{word(960,873,'LNST hợp nhất · Hòa Phát, báo cáo quý III/2026, tr. 3',42)}</>;
 if(f<433)return <Calendar id="end" f={f-148}/>;
 return <><Bay/>{word(953,185,'Kỳ nào? Lô hàng nào?',83,cream)}<Truck x={719+199*e(f,512,594)} load/><Person x={1340} y={837} role="operator" scale={1.1} gesture={.67*e(f,545,605)}/>{f>593&&<g opacity={e(f,593,624)}><Page x={1416} y={470} a="Lô tiếp theo" b="Lãi còn lại?" sc={.8}/></g>}</>}
function Forecast({f}:{f:number}){return <><Blueprint/>{word(960,189,'Hai năm mục tiêu',81,cream)}<Page x={610} y={536} a="Cuối 2026" b="Mục tiêu" sc={1.24}/><Page x={1310} y={532+49*(1-e(f,322,363))} a="Cuối 2027" b="Mục tiêu" tone="#deead7" sc={1.24}/>
 <path d="M900 542h129m-22-22 23 22-23 22" fill="none" stroke={gold} strokeWidth="9"/>{word(960,868,f<466?'Theo giả định của nhóm phân tích':f<611?'Không phải giá đóng cửa':'Khác năm, khác mốc so sánh',57,gold)}</>}
export function Finance({id,f}:{id:string;f:number}){const end=id==='end'||id==='bye';let art=end?<Close id={id} f={f}/>:id==='base'&&f>=258?<Rule f={f}/>:id==='path'||(id==='one'&&f>=219)?<Calendar id={id} f={f}/>:['rate','discount'].includes(id)?<Pricing f={f} id={id}/>:id==='analyst'&&f>=320?<Forecast f={f}/>:<Evidence id={id} f={f}/>;
 const pose=id==='bye'?(f<107?'16-confident':f<161?'02-happy':'12-waving'):id==='end'?(f<125?'05-questioning':f<433?'11-point-right':'06-idea'):id==='base'&&f>=258?'05-questioning':id==='discount'?'05-questioning':id==='rate'&&f>111?'06-idea':id==='three'||id==='one'?'13-point-left':'11-point-right';
 return <Set pose={pose} ow={id==='bye'?320:187} ox={id==='bye'?500:110} oy={id==='bye'?850:1042}>{art}</Set>}

