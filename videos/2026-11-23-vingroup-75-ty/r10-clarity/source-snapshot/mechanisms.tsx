import type {ReactNode} from 'react';
import {AbsoluteFill,Img} from 'remotion';
import {sf,ease,clamp,cue,type DocScene} from './core';
import {Text,Ground,Person,Building,Account,Notes,Transfer,Invoice,Key} from './objects';

type V={scene:DocScene;time:number};
const progress=(t:number,at:number,duration=1)=>ease((t-at)/duration);
const mix=(a:number,b:number,p:number)=>a+(b-a)*clamp(p);
function Canvas({scene,children,phrase}:{scene:DocScene;children:ReactNode;phrase?:string}){
 return <AbsoluteFill style={{background:'#0b1a30'}}><Ground id={scene.id}>{children}</Ground>{phrase&&<div style={{position:'absolute',left:310,right:150,top:100,fontFamily:'DocTitle',fontSize:78,lineHeight:1.25,color:'#fff6dd'}}>{phrase}</div>}<div style={{position:'absolute',right:80,bottom:65,fontFamily:'DocSans',fontSize:23,color:'#c2d1dd'}}>Ví dụ minh họa</div></AbsoluteFill>;
}
function Photo({file}:{file:string}){return <Img src={sf('media/'+file)} style={{width:'100%',height:'100%',objectFit:'cover'}}/>}
function Intro({scene,time}:V){
 const example=cue(scene,'ví dụ minh họa',.45),roles=cue(scene,'Mỗi bên có một ngày hẹn',.63);
 if(time<example)return <AbsoluteFill><Photo file="royal-entrance.jpg"/><div style={{position:'absolute',inset:0,background:'linear-gradient(90deg,#0b1a30e0,transparent)'}}/><div style={{position:'absolute',left:670,top:260,fontFamily:'DocTitle',fontSize:94,color:'#fff6dd'}}>Cùng Cú Đèn<br/>đọc báo cáo</div></AbsoluteFill>;
 if(time<roles)return <Canvas scene={scene} phrase="Theo một căn hộ"><Building x={1130} y={820} scale={1.15} progress={.62} id={scene.id}/></Canvas>;
 const p=progress(time,roles,1.6);
 return <Canvas scene={scene} phrase="Mỗi bên một ngày hẹn"><Person x={690} y={690} role="buyer" label="Người mua"/><Person x={1350} y={690} role="worker" label="Nhà thầu"/><path d="M820 530H1210" stroke="#f3cd5e" strokeWidth="4" pathLength="1" strokeDasharray="1" strokeDashoffset={1-p}/><circle cx={mix(820,1210,p)} cy="530" r="15" fill="#f3cd5e"/></Canvas>;
}
function Expense({scene,time}:V){
 const incurred=cue(scene,'lãi đã phát sinh',.27),entry=cue(scene,'ghi chi phí',.45),pay=cue(scene,'tiền mới rời tài khoản',.78),p=progress(time,pay,1.4);
 if(time<incurred)return <Canvas scene={scene}><Building x={1090} y={830} scale={1.2} progress={.62} id={scene.id}/></Canvas>;
 if(time<entry)return <Canvas scene={scene} phrase="Lãi đã phát sinh"><Invoice x={1060} y={565} state="future" label="LÃI PHẢI TRẢ" scale={1.65}/></Canvas>;
 if(time<pay-.5){const w=progress(time,entry,1.3);return <Canvas scene={scene} phrase="Ghi chi phí, chưa chi tiền"><Account x={1390} y={530} level={.8}/><g><path d="M440 370H960V720H440Z" fill="#f7efd9"/><Text x={500} y={435} color="#16345c" size={35}>Chi phí lãi</Text><path d="M500 500H900M500 545H900M500 590H780" stroke="#d9a93a" strokeWidth="8" pathLength="1" strokeDasharray="1" strokeDashoffset={1-w}/>{w<1&&<path d={`M${500+380*w} 550l45-55 18 14-45 55Z`} fill="#16345c"/>}</g></Canvas>}
 return <Canvas scene={scene} phrase={p>.9?'Đã trả lãi':'Đến hạn mới chuyển tiền'}><Account x={690} y={560} level={.8-.5*progress(time,pay+.8,.6)}/><Person x={1420} y={700} role="lender" label="Bên cho vay" reach={Math.sin(p*Math.PI)}/><Transfer from={[720,550]} to={[1370,580]} p={p}/></Canvas>;
}
function Advance({scene,time}:V){
 const send=cue(scene,'chuyển trước một phần tiền',.3),received=cue(scene,'Tài khoản chủ đầu tư tăng lên',.4),buildAt=cue(scene,'căn hộ vẫn đang xây',.5),owed=cue(scene,'còn phải hoàn thành và giao nhà',.75);const p=progress(time,send,1.3),balance=progress(time,send+.8,.7);
 if(time<buildAt)return <Canvas scene={scene} phrase={time<received?'Người mua ứng trước':'Tiền đã vào'}><Person x={620} y={710} label="Người mua" reach={.7}/><Notes x={720} y={585} count={p>0?2:3} scale={.8}/><Account x={1390} y={550} level={.32+.48*balance}/><Transfer from={[720,585]} to={[1390,550]} p={p}/></Canvas>;
 const build=progress(time,buildAt,2.8);
 return <Canvas scene={scene} phrase={time<owed?'Tiền tới, nhà chưa xong':'Vẫn phải giao nhà'}><Account x={660} y={540} level={.8}/><Building x={1340} y={820} progress={.62+.22*build} scale={1.1} id={scene.id}/></Canvas>;
}
function Payable({scene,time}:V){
 const bill=cue(scene,'nhà thầu gửi hóa đơn',.23),unpaid=cue(scene,'kỳ sau mới thanh toán',.35),owed=cue(scene,'khoản phải trả đã ở đó',.5),p=progress(time,.3,1.5);
 if(time<bill)return <Canvas scene={scene} phrase="Vật tư tới công trường"><Building x={1340} y={820} progress={.84} scale={1.1} id={scene.id}/><g transform={`translate(${mix(500,1100,p)} 620)`}>{[0,1,2].map(r=>[0,1,2].map(k=><path key={r+'-'+k} d={`M${k*65-r*14}-${r*40}l60-20v-32l-60 20Z`} fill="#d9a93a" stroke="#10273f" strokeWidth="4"/>))}</g></Canvas>;
 if(time<owed)return <Canvas scene={scene} phrase={time<unpaid?'Nhận hóa đơn':'Chưa tới hạn trả'}><Invoice x={700} y={550} state="future" scale={1.5}/><Account x={1390} y={550} level={.8}/></Canvas>;
 if(time>cue(scene,'tiền còn',.85))return <Canvas scene={scene} phrase="Tiền còn, nghĩa vụ cũng còn"><Account x={660} y={540} level={.8}/><Invoice x={1400} y={550} state="future" scale={1.55}/></Canvas>;
 return <Canvas scene={scene} phrase="Hai nghĩa vụ vẫn còn"><Building x={670} y={820} progress={.84} scale={1.04} id={scene.id}/><Invoice x={1410} y={550} state="future" label="NHÀ THẦU" scale={1.5}/></Canvas>;
}
function Handover({scene,time}:V){
 const keyAt=cue(scene,'khách nhận chìa khóa',.18),pending=cue(scene,'một phần tiền hẹn trả sau',.34),dueAt=cue(scene,'hóa đơn nhà thầu đến hạn',.7),key=progress(time,keyAt,1.1);
 if(time<pending)return <Canvas scene={scene} phrase={key>.9?'Chìa khóa đã trao':'Ngày bàn giao'}><Person x={640} y={740} role="developer" label="Chủ đầu tư" reach={1-key}/><Person x={1410} y={740} role="buyer" label="Người mua" reach={key}/><Key x={mix(750,1350,key)} y={mix(600,610,key)}/></Canvas>;
 if(time<dueAt)return <Canvas scene={scene} phrase="Còn tiền chưa thu"><Person x={650} y={730} role="buyer" label="Người mua" reach={.6}/><Notes x={750} y={605} scale={.9}/><Account x={1390} y={550} level={.8}/><path d="M850 570H1160" stroke="#7891a4" strokeDasharray="12 12" strokeWidth="4"/><path d="M1010 535V605" stroke="#f3cd5e" strokeWidth="6"/></Canvas>;
 return <Canvas scene={scene} phrase="Nhà thầu đến hạn"><Account x={650} y={530} level={.8}/><Invoice x={1400} y={550} state="due" scale={1.6}/></Canvas>;
}
function ClockLine({receipt,due,x=440,width=1250}:{receipt:number;due:number;x?:number;width?:number}){
 const r=x+width*receipt,d=x+width*due;return <><path d={`M${x} 530h${width}`} stroke="#7891a4" strokeWidth="5"/><path d={`M${d} 435V640`} stroke="#f3cd5e" strokeWidth="6"/><Text x={d} y={390} size={38} anchor="middle">Hạn trả</Text><circle cx={r} cy="530" r="23" fill="#77c6b0"/><Text x={r} y={730} size={38} anchor="middle" color="#8ad9c2">Tiền về</Text><path d={`M${r} 560V665`} stroke="#77c6b0" strokeWidth="4"/></>;
}
function Timing({scene,time}:V){
 const lateAt=cue(scene,'khách trả muộn hơn',.4),reserveAt=cue(scene,'dùng tiền dự trữ',.52),limitAt=cue(scene,'không tự biến thành tiền',.78);const late=progress(time,lateAt,1.4),p=progress(time,reserveAt,1.4),paid=progress(time,reserveAt+.9,.55);
 if(time<reserveAt)return <Canvas scene={scene} phrase={late>.5?'Ngày thu lùi, hạn trả giữ nguyên':'Hai ngày cần khớp'}><ClockLine receipt={mix(.2,.85,late)} due={.49}/></Canvas>;
 if(time<limitAt)return <Canvas scene={scene} phrase={paid>.9?'Dự trữ đã giảm':'Dùng tiền dự trữ'}><Account x={660} y={540} level={.6-.43*paid} label="Dự trữ"/><Invoice x={1410} y={550} state={paid>.9?'paid':'due'} scale={1.5}/><Transfer from={[680,530]} to={[1410,535]} p={p}/></Canvas>;
 return <Canvas scene={scene} phrase="Nhà chưa tự thành tiền"><Building x={1140} y={845} progress={1} scale={1.2} id={scene.id}/></Canvas>;
}
function Refinance({scene,time}:V){
 const payAt=cue(scene,'trả nhà thầu',.15),newDue=cue(scene,'ngày trả khoản vay mới',.34),collectAt=cue(scene,'tiền bán về đúng dự kiến',.48),lateAt=cue(scene,'Nếu về chậm',.62),payStart=Math.min(payAt+.6,newDue-1.6),p=progress(time,payStart,1.25),collect=progress(time,collectAt,1.2),borrow=progress(time,.25,1.3);
 if(time<payStart)return <Canvas scene={scene} phrase="Vốn vay vào tài khoản"><Person x={620} y={730} role="lender" label="Bên cho vay" reach={Math.sin(borrow*Math.PI)}/><Account x={1400} y={545} level={.25+.55*borrow}/><Transfer from={[720,600]} to={[1400,540]} p={borrow}/></Canvas>;
 if(time<newDue)return <Canvas scene={scene} phrase={p>.9?'Nhà thầu đã được trả':'Vay để trả nhà thầu'}><Account x={650} y={545} level={.8-.55*p}/><Invoice x={1400} y={545} state={p>.9?'paid':'due'} scale={1.5}/><Transfer from={[720,550]} to={[1400,540]} p={p}/></Canvas>;
 if(time<collectAt)return <Canvas scene={scene} phrase="Thêm một hạn trả mới"><ClockLine receipt={.3} due={.65}/></Canvas>;
 if(time<lateAt)return <Canvas scene={scene} phrase={collect>.9?'Tiền khách đã về':'Khách trả đúng dự kiến'}><Person x={620} y={730} label="Người mua" reach={.65}/><Account x={1400} y={550} level={.25+.45*collect}/><Transfer from={[725,600]} to={[1400,540]} p={collect}/></Canvas>;
 return <Canvas scene={scene} phrase="Nếu tiền khách về chậm"><ClockLine receipt={mix(.3,.86,progress(time,lateAt,1.5))} due={.65}/></Canvas>;
}
export function CleanMechanisms(props:V){const maps:Record<string,(p:V)=>ReactNode>={n02:Intro,n05:Expense,n07:Advance,n08:Payable,n09:Handover,n10:Timing,n17:Refinance};const fn=maps[props.scene.id];if(!fn)throw Error('Unknown mechanism');return <>{fn(props)}</>}
