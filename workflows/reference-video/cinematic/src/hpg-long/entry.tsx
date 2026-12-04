import React from 'react';
import {AbsoluteFill,Audio,Composition,Img,OffthreadVideo,registerRoot,Sequence,staticFile,useCurrentFrame} from 'remotion';
import {Ident,I,Owl,tx,e,P} from '../hpg-motion/art';
import {Mill,Value,type Beat} from '../hpg-motion/scenes';
import {Table,Floor,Tokens,Cal,type Shot} from './sets';
import timeline from './clock.json';
const tl:Shot[]=timeline;
const sf=(p:string)=>staticFile(p);
const captions:Record<string,[string,string,string]>={
 P01:['Điểm quan sát','Dung Quất','03/2024'],P02:['Cảng chuyên dùng','Hòa Phát Dung Quất','03/2024'],P03:['Thép cuộn cán nóng','Tập đoàn Hòa Phát','Bản tin 9T/2026'],P04:['Nhà máy cán QSP','Hòa Phát Dung Quất','03/2024'],P05:['Dây chuyền cán nóng','Hòa Phát Dung Quất','03/2024'],P06:['Thiết bị dây chuyền','Thép Hòa Phát Dung Quất','Tư liệu 2021'],P07:['Cuộn HRC','Thép Hòa Phát Dung Quất','Tư liệu 2021'],P08:['Trao đổi tại xưởng','Hòa Phát Dung Quất','03/2024'],P09:['Dấu mốc sản lượng','Thép Hòa Phát Dung Quất','12/2021'],P10:['Cuộc gặp nhà đầu tư','Tập đoàn Hòa Phát','03/2024'],P11:['Cuộn HRC đầu tiên','Hòa Phát Dung Quất','03/2024'],P12:['Ảnh lưu niệm','Tập đoàn Hòa Phát','03/2024']};
function Photo({s}:{s:Shot}){
 const [title,place,year]=captions[s.id];
 return <AbsoluteFill style={{background:'#102637'}}><Img src={sf('long/'+s.id+'.jpg')} style={{position:'absolute',left:364,top:40,width:1516,height:1000,objectFit:'contain'}}/><svg style={{position:'absolute',inset:0}} width="1920" height="1080"><path d="M48 345h135" stroke="#e3b952" strokeWidth="5"/>
 {tx(48,409,title,26,'#fff4d4')}{tx(48,458,place,21,'#dcece6')}{tx(48,501,year,25,'#e8c472')}{tx(48,1004,'Nguồn: Hòa Phát',21,'#dcece6')}</svg></AbsoluteFill>
}
function Report({s,f}:{s:Shot;f:number}){
 const market=['one','three','analyst'].includes(s.id),one=s.id==='one',base=s.id==='base',analyst=s.id==='analyst',xx=market?1100:600,yy=market?32:173,ww=market?660:1280,hh=market?934:720;
 const file=sf('hpg-r01/'+(market?'market':'issuer')+'.png'),ratio=ww/(market?595.32:1920);
 const cell=market?(one?[125,307,18,12]:[151,307,21,12]):base?[570,299,61,22]:[466,299,61,22],p=e(f,base||one?6:s.parts[1]?.fromFrame??0,(base||one?6:s.parts[1]?.fromFrame??0)+18);
 return <svg width="1920" height="1080"><rect width="1920" height="1080" fill="#f4f2e9"/><image href={file} x={xx} y={yy} width={ww} height={hh}/>
 {tx(76,285,market?(analyst?'ACBS · 10/11/2026':'Biến động giá HPG'):'LNST hợp nhất',38)}
 {tx(74,439,market?(analyst?'Nâng dự báo lãi':one?'+6,0%':'−5,8%'):base?'11.627':'23.746',analyst?78:104,market&&!one&&!analyst?'#a34c3b':'#226949')}
 {analyst?<g opacity={e(f,s.parts[2].fromFrame,s.parts[2].fromFrame+16)}>{tx(77,565,'Mục tiêu cuối 2027 thấp hơn',46)}{tx(77,628,'mục tiêu 2026',46)}</g>:tx(77,545,market?'Trong '+(one?'1':'3')+' tháng':'tỷ đồng · 9 tháng '+(base?'2025':'2026'),37)}
 {!analyst&&<rect x={xx+cell[0]*ratio-2} y={yy+cell[1]*ratio-2} width={cell[2]*ratio+4} height={cell[3]*ratio+4} fill="none" stroke="#c24629" strokeWidth="4" pathLength="1" strokeDasharray="1" strokeDashoffset={1-p}/>}
 {market&&!analyst&&<svg x="260" y="679" width="750" height="229" viewBox="26 279 178 55"><image href={file} width="595.32" height="841.92"/><rect x={cell[0]} y={cell[1]} width={cell[2]} height={cell[3]} fill="none" stroke="#bd492b" strokeWidth="1" opacity={p}/></svg>}
 {tx(xx,market?1024:947,market?'ACBS · Cập nhật HPG, 10/11/2026 · tr. 1':'Hòa Phát · Tổng quan kinh doanh quý III/2026 · trang PDF 3',23)}</svg>
}
const poseMap:Record<string,string[]>={desk:['05-questioning','11-point-right','06-idea'],ledger:['05-questioning','11-point-right'],profit:['14-point-up','11-point-right'],base:['13-point-left','16-confident'],three:['13-point-left','05-questioning'],one:['13-point-left','06-idea'],photo:['11-point-right','01-normal'],volume:['11-point-right','07-worried'],cost:['11-point-right','07-worried'],rate:['14-point-up','06-idea'],discount:['05-questioning','14-point-up']};
function Scene({s}:{s:Shot}){
 const f=useCurrentFrame(),k=Math.max(0,s.parts.filter(q=>q.fromFrame<=f).length-1),local=f-s.parts[k].fromFrame,id=s.id;
 if(id==='ident')return <Ident f={f}/>;
 const photo=s.kind==='photo'&&f<(s.photoFrames??0),list=poseMap[s.kind]??['11-point-right','06-idea'];
 const pose=id==='bye'?'12-waving':id==='host'&&k===0?'12-waving':list[Math.min(k,list.length-1)];
 const beat=s as unknown as Beat;
 let art;
 if(photo)art=<Photo s={s}/>;
 else if(s.kind==='bridge'){
 const num=Number(id.slice(1,3));
 art=[2,4,8,9].includes(num)?<Floor s={{...s,id:'order',kind:'volume',title:'Một cuộn chưa giao'}} f={f} k={k}/>:
 [5,6,7].includes(num)?<Floor s={{...s,id:'flow',kind:'flow',title:'Từ dây chuyền ra cuộn thép'}} f={f} k={k}/>:
 <Table s={{...s,id:'scope',title:num===3?'Một cuộn và cả tập đoàn':'Điều chưa thể biết từ ảnh'}} f={f} k={k}/>;
 }
 else if(id==='read')art=<OffthreadVideo muted src={sf('vingroup-upgrade/media/document-closeup-7646681-12s.mp4')} style={{width:'100%',height:'100%',objectFit:'contain',background:I}}/>;
 else if(['profit','base','three','one','analyst'].includes(id)){
 art=(id==='one'&&k>=3)?<Cal s={s} f={f} k={k}/>:<Report s={s} f={f}/>;
 }else if(id==='sale'||id==='cost'){const stop=s.parts[3].fromFrame;art=f<stop?<Mill s={beat} f={200*f/stop}/>:<Tokens s={s} f={f} k={k}/>}
 else if(s.kind==='flow'||s.kind==='volume')art=<Floor s={s} f={f} k={k}/>;
 else if(s.kind==='calendar')art=<Cal s={s} f={f} k={k}/>;
 else if(id==='discount'||id==='rate'){
 const anchor=s.parts[1].fromFrame;
 const adapted=id==='discount'?(f<anchor?68*f/anchor:69+(f-anchor)*.8):(f<anchor?110*f/anchor:114+(f-anchor)*.85);
 art=<Value s={beat} f={adapted}/>;
 }else art=<Table s={s} f={f} k={k}/>;
 return <AbsoluteFill>{art}<Owl pose={pose} x={photo?145:130} y={photo?925:1034} w={photo?207:180} angle={(k%2?-2.4:2)*Math.sin(Math.PI*e(local,0,20))}/></AbsoluteFill>
}
function Film(){return <AbsoluteFill style={{background:I}}><style>{'@font-face{font-family:Be;src:url("'+sf('samsung-energy/fonts/BeVietnamPro-Bold.ttf')+'");font-weight:700}'}</style>{tl.map(s=><Sequence key={s.id} from={s.fromFrame} durationInFrames={s.frames}><Scene s={s}/></Sequence>)}<Audio src={sf('long/mix.wav')}/></AbsoluteFill>}
registerRoot(()=> <Composition id="HoaPhat-r03" component={Film} width={1920} height={1080} fps={30} durationInFrames={17550}/>);
