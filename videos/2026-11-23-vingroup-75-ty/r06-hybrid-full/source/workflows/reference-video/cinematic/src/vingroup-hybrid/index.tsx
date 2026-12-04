import {useEffect,useState,type ReactNode} from 'react';
import {AbsoluteFill,Audio,Img,OffthreadVideo,Sequence,cancelRender,continueRender,delayRender,staticFile,useCurrentFrame} from 'remotion';
import {clock,clamp,ease,lerp,type Scene} from '../vingroup-clarity/common';

// Original assets and frame-driven staging. Source-film footage is never reused.
const P={ink:'#17283d',cream:'#f4ecd9',paper:'#fffcf0',gold:'#e3b445',blue:'#436c91',pale:'#a9c8d6',red:'#bd5949',green:'#4e8676',road:'#65717a'};
const face='#f0cbaa';
const sf=(file:string)=>staticFile('vingroup-real/'+file);
const outline={stroke:P.ink,strokeWidth:7,strokeLinejoin:'round' as const,strokeLinecap:'round' as const};
export type HybridPlan={scenes:Scene[];durationFrames:number};
export const proofIds=['u09','u19','u25'];
export function proofDuration(plan:HybridPlan){return plan.scenes.filter(s=>proofIds.includes(s.id)).reduce((n,s)=>n+Math.round(s.duration*30),0)}
function T({x,y,children,size=32,color=P.ink,anchor='middle'}:{x:number;y:number;children:string;size?:number;color?:string;anchor?:'start'|'middle'|'end'}){return <text x={x} y={y} textAnchor={anchor} fill={color} stroke="none" strokeWidth={0} fontFamily="ClarityBody" fontWeight={700} fontSize={size}>{children.split('|').map((l,i)=><tspan x={x} dy={i?size*1.32:0} key={i}>{l}</tspan>)}</text>}
function Reveal({p,children}:{p:number;children:ReactNode}){return <g opacity={clamp(p)}>{children}</g>}
function Person({x,y,shirt=P.blue,arm=0,hat=false,look=1}:{x:number;y:number;shirt?:string;arm?:number;hat?:boolean;look?:number}){
 return <g transform={`translate(${x} ${y})`} {...outline}>
  <ellipse cx="0" cy="9" rx="54" ry="11" fill="#24364a20" stroke="none"/>
  <path d="M-23-58l-3 55h-20m68-55 3 55h20" fill="none"/>
  <path d="M-46-146Q-61-126-49-65Q0-50 49-65L47-143Z" fill={shirt}/>
  <path d={`M43-134Q${72+arm*20} ${-125-arm*34} ${74+arm*48} ${-96-arm*85}`} fill="none" strokeWidth="24" stroke={P.ink}/>
  <path d={`M43-134Q${72+arm*20} ${-125-arm*34} ${74+arm*48} ${-96-arm*85}`} fill="none" strokeWidth="12" stroke={face}/>
  <path d="M-45-133Q-74-120-66-87" fill="none" strokeWidth="24"/>
  <path d="M-45-133Q-74-120-66-87" fill="none" strokeWidth="12" stroke={face}/>
  <path d="M-58-229Q-72-279 0-284Q71-278 62-222L52-162Q0-127-49-163Z" fill={face}/>
  <path d="M-61-221Q-75-286 0-290Q69-282 63-222L39-244Q-4-218-44-242Z" fill={P.ink}/>
  <circle cx={-23+look*3} cy="-204" r="5" fill={P.ink} stroke="none"/><circle cx={25+look*3} cy="-204" r="5" fill={P.ink} stroke="none"/>
  <path d="M-13-178q15 13 29-1" fill="none" strokeWidth="4"/>
  {hat&&<><path d="M-67-251Q-65-308 0-311Q65-308 67-251Z" fill={P.gold}/><path d="M-82-248H83M0-307V-258" fill="none"/></>}
 </g>;
}
function Project({x=790,y=740,progress=.6}:{x?:number;y?:number;progress?:number}){
 return <g transform={`translate(${x} ${y})`} {...outline}>
  <rect x="-30" y="-25" width="460" height="30" fill="#a8aaa1"/>
  <path d="M0-12V-305H365V-12" fill="#d6cab2"/>
  {[0,1,2].map(r=><g key={r}>{[0,1,2,3].map(c=><rect key={c} x={25+c*88} y={-280+r*88} width="55" height="58" fill={r>0||progress>.9?P.pale:'#c6bca5'} strokeWidth="5"/>)}</g>)}
  <path d="M-10-305H380M-10-217H380M-10-129H380" fill="none"/>
  <path d="M320-330V-520M225-508H570M330-520l-95 12 95 15 230-15-230-12M520-508v166" fill="none" strokeWidth="6"/>
  <rect x="503" y="-342" width="34" height="24" fill={P.gold}/>
  <path d="M-52 -26V-340H400V-26M-52 -244H400M-52 -148H400M-52 -340L400 -26M400 -340L-52 -26" stroke="#756e60" strokeWidth="4" fill="none"/>
  <rect x="105" y="-63" width="170" height="63" fill={P.blue}/><T x={190} y={-24} size={23} color={P.paper}>DỰ ÁN MINH HỌA</T>
 </g>;
}
function Paper({x,y,title,stamp,color=P.blue,rotation=0}:{x:number;y:number;title:string;stamp:string;color?:string;rotation?:number}){
 return <g transform={`translate(${x} ${y}) rotate(${rotation})`} {...outline}><path d="M0 0h142l35 35v185H0Z" fill={P.paper}/><path d="M142 0v35h35" fill="none"/>{[0,1,2].map(i=><path key={i} d={`M23 ${78+i*20}h${126-i*14}`} stroke="#aea99a" strokeWidth="4"/>)}<T x={88} y={55} size={23}>{title}</T><g transform="rotate(-6 88 173)"><rect x="12" y="148" width="152" height="49" rx="3" fill="none" stroke={color} strokeWidth="4"/><T x={88} y={180} size={20} color={color}>{stamp}</T></g></g>;
}
function Coin({x,y,r=23}:{x:number;y:number;r?:number}){return <g transform={`translate(${x} ${y})`}><circle r={r} fill={P.gold} stroke={P.ink} strokeWidth="4"/><circle r={r*.72} fill="none" stroke={P.paper} strokeWidth="2"/><path d={`M${-r*.3} 0h${r*.6}M0 ${-r*.3}v${r*.6}`} stroke={P.ink} strokeWidth="3"/></g>}
function Transfer({x1,y1,x2,y2,p}:{x1:number;y1:number;x2:number;y2:number;p:number}){
 const angle=Math.atan2(y2-y1,x2-x1)*180/Math.PI;
 return <g opacity={p>0?1:0}><path d={`M${x1} ${y1}L${x2} ${y2}`} stroke={P.gold} strokeWidth="10" fill="none" pathLength={1} strokeDasharray={1} strokeDashoffset={1-p}/><g opacity={clamp((p-.9)*10)} transform={`translate(${x2} ${y2}) rotate(${angle})`}><path d="M-24-18 0 0-24 18" fill="none" stroke={P.gold} strokeWidth="8"/></g>{p>0&&p<1&&<Coin x={lerp(x1,x2,p)} y={lerp(y1,y2,p)} r={29}/>}</g>;
}
function CashBox({x,y,level=.45,title='TIỀN TRONG TÀI KHOẢN'}:{x:number;y:number;level?:number;title?:string}){return <g transform={`translate(${x} ${y})`} {...outline}><T x={145} y={-26} size={27}>{title}</T><rect width="290" height="175" rx="11" fill={P.paper}/><rect x="18" y="18" width="254" height="137" fill="#d9e2dd" stroke="none"/><rect x="18" y={155-level*137} width="254" height={level*137} fill={P.gold} stroke="none"/>{[0,1,2].map(i=><Coin key={i} x={85+i*57} y={130-i*12} r={21}/>)}</g>}
function Day({x,y,month,title,day,active=false,color=P.blue}:{x:number;y:number;month:string;title:string;day:string;active?:boolean;color?:string}){return <g transform={`translate(${x} ${y})`} {...outline}><rect width="355" height="260" rx="9" fill={P.paper}/><path d="M0 57V9Q0 0 9 0h337q9 0 9 9v48Z" fill={color}/><path d="M56-15v33M298-15v33" fill="none" strokeWidth="10"/><T x={177} y={39} size={28} color={P.paper}>{month}</T><T x={177} y={139} size={65} color={color}>{day}</T><T x={177} y={211} size={26}>{title}</T>{active&&<rect x="-9" y="-9" width="373" height="278" rx="12" fill="none" stroke={P.gold} strokeWidth="7"/>}</g>}
function Ground(){return <><path d="M0 771H1920V1080H0Z" fill="#dfdac9"/><path d="M0 771H1920" stroke="#b4b7a7" strokeWidth="5"/>{[0,1,2,3].map(i=><path key={i} d={`M${390+i*430} 808h250`} stroke="#c4c3b3" strokeWidth="4"/>)}</>}
function Media({file,video=false,from,duration,style}:{file:string;video?:boolean;from:number;duration:number;style?:React.CSSProperties}){
 return <Sequence from={from} durationInFrames={duration}><AbsoluteFill style={{overflow:'hidden',...style}}>{video?<OffthreadVideo src={sf(file)} muted style={{width:'100%',height:'100%',objectFit:'cover'}}/>:<Img src={sf(file)} style={{width:'100%',height:'100%',objectFit:'cover'}}/>}</AbsoluteFill></Sequence>;
}
function Heading({title,sub}:{title:string;sub:string}){return <><T x={960} y={113} size={52}>{title}</T><T x={960} y={166} size={25} color="#5b655f">{sub}</T></>}
function Accrual({s,time}:{s:Scene;time:number}){
 const c=clock(s,time),l=c.local,june=c.p('tháng sáu đã có chi phí',.4),july=ease((l-7)/1.2),scope=c.p('Muốn nối',.35);
 return <>
  <svg viewBox="0 0 1920 1080" style={{position:'absolute',width:'100%',height:'100%'}}>
   <Ground/><Heading title="Ghi chi phí và trả tiền: hai thời điểm" sub="Ví dụ giả định · không phải đối chiếu toàn bộ chênh lệch của Vingroup"/>
   <Day x={380} y={230} month="THÁNG SÁU" day="30" title="GHI NHẬN CHI PHÍ" active={l<7}/>
   <Day x={1170} y={230} month="THÁNG BẢY" day="Kỳ trả" title="THANH TOÁN THEO HẸN" active={l>=7} color={P.green}/>
   <path d="M760 353H1120l-28-20m28 20-28 20" stroke={P.ink} strokeWidth="6" fill="none"/>
   <T x={947} y={314} size={27}>Một khoản lãi, hai mốc</T>
   <Person x={440} y={765} arm={june*(1-july)} shirt={P.blue}/><T x={440} y={825} size={28}>DOANH NGHIỆP</T>
   <g transform={`translate(${lerp(690,808,june)} ${lerp(580,598,june)}) rotate(${lerp(-9,0,june)})`} opacity={clamp((l-2.9)/.3)}><Paper x={0} y={0} title="LÃI THÁNG 6" stamp="ĐÃ GHI CHI PHÍ"/></g>
   <CashBox x={1070} y={590} level={.75-july*.35}/>
   <Person x={1660} y={765} look={-1} shirt={P.green}/><T x={1660} y={825} size={28}>BÊN CHO VAY</T>
   <Transfer x1={1360} y1={671} x2={1574} y2={671} p={july}/>
   {june>0&&<T x={1215} y={878} size={31} color={P.green}>{l<7?'Tháng Sáu: tiền chưa đi':'Tháng Bảy: tiền được chuyển'}</T>}
  </svg>
  <Media file="calendar-b.mp4" video from={0} duration={36}/>
  {l<1.2&&<div style={{position:'absolute',top:55,left:80,padding:'14px 22px',background:'#17283de8',color:P.paper,fontFamily:'ClarityBody',fontSize:29}}>Thao tác lịch minh họa · không phải hồ sơ Vingroup</div>}
  {scope>0&&<AbsoluteFill style={{background:P.cream,fontFamily:'ClarityBody',color:P.ink}}>
   <div style={{position:'absolute',left:300,right:80,top:70,fontSize:48,textAlign:'center'}}>Muốn nối hai số: đối chiếu từng khoản</div>
   <div style={{position:'absolute',left:300,right:80,top:145,fontSize:26,textAlign:'center'}}>BCTC hợp nhất soát xét 6T2025 · đơn vị gốc: triệu VND</div>
   {[['expense.png','CHI PHÍ LÃI VAY VÀ PHÁT HÀNH',245],['paid.png','TIỀN LÃI VAY ĐÃ TRẢ',555]].map(([file,label,y])=><div key={file} style={{position:'absolute',left:350,right:100,top:Number(y)}}><div style={{fontSize:27,marginBottom:18}}>{label}</div><div style={{height:200,background:P.paper,padding:15,border:`3px solid ${P.ink}`}}><Img src={sf(String(file))} style={{width:'100%',height:'100%',objectFit:'contain'}}/></div></div>)}
  </AbsoluteFill>}
 </>;
}
function Advance({s,time}:{s:Scene;time:number}){
 const c=clock(s,time),l=c.local,money=c.p('nhận tiền trước',1.6),balance=c.p('Tài khoản',.7),deliver=c.p('công trình vẫn',.35),invoice=c.p('hóa đơn vẫn',.35),scope=c.p('Đây là mô hình',.4),resolve=c.p('Tiền có mặt',.4);
 return <>
  <svg viewBox="0 0 1920 1080" style={{position:'absolute',width:'100%',height:'100%'}}>
   <Ground/><Heading title="Có tiền hôm nay, còn việc phải làm ngày mai" sub="Mô hình minh họa nhận ứng trước · không đại diện cơ cấu mọi khoản phải trả của Vingroup"/>
   <Project x={780} y={744}/><Person x={380} y={750} arm={money*(1-money)} shirt={P.green}/><T x={380} y={805} size={28}>NGƯỜI MUA</T>
   <CashBox x={560} y={300} level={.2+.65*money} title={balance>.5?'SỐ DƯ MÔ HÌNH TĂNG':'TIỀN TRONG TÀI KHOẢN'}/><Transfer x1={450} y1={660} x2={565} y2={430} p={money}/>
   <Person x={1365} y={750} hat arm={invoice*.6}/><T x={1365} y={805} size={28}>NHÀ CUNG CẤP</T>
   <Reveal p={c.p('hóa đơn chưa',.4)}><Paper x={1530} y={460} title="HÓA ĐƠN" stamp={invoice>.5?'VẪN PHẢI TRẢ':'CHƯA ĐẾN HẠN'} color={P.red}/></Reveal>
   <Reveal p={deliver}><Day x={1050} y={209} month="LỊCH BÀN GIAO" day="CÒN VIỆC" title="CÔNG TRÌNH CHƯA XONG" color={P.red}/></Reveal>
   <Reveal p={invoice}><path d="M1510 695h205" stroke={P.red} strokeWidth="7"/><T x={1620} y={745} size={27} color={P.red}>NGHĨA VỤ VẪN CÒN</T></Reveal>
   <Reveal p={resolve}><rect x="340" y="864" width="1450" height="69" rx="6" fill={P.ink}/><T x={1065} y={909} size={34} color={P.paper}>Tiền đã nhận ≠ nghĩa vụ đã hoàn thành</T></Reveal>
   <Reveal p={scope*(1-resolve)}><T x={1090} y={885} size={30} color={P.red}>Không suy mô hình này thành cơ cấu thực tế của doanh nghiệp</T></Reveal>
  </svg>
  <Media file="build-b.mp4" video from={0} duration={28}/>
  {l<28/30&&<div style={{position:'absolute',top:55,left:80,padding:'14px 22px',background:'#17283de8',color:P.paper,fontFamily:'ClarityBody',fontSize:29}}>Công trình minh họa · không phải cơ sở Vingroup</div>}
  {/* A small real handover insert identifies the remaining delivery action. The project and invoice stay visible. */}
  <Media file="handover.mp4" video from={Math.round(7.8*30)} duration={90} style={{left:1450,top:210,width:390,height:225,border:`6px solid ${P.ink}`,borderRadius:5}}/>
  {l>=7.8&&l<10.8&&<div style={{position:'absolute',left:1456,top:392,width:378,background:'#17283dee',color:P.paper,textAlign:'center',fontFamily:'ClarityBody',fontSize:18,padding:'8px 0'}}>Bàn giao chìa khóa · minh họa</div>}
 </>;
}
function Delay({s,time}:{s:Scene;time:number}){
 const c=clock(s,time),l=c.local,receipt=c.p('Một lịch',.4),due=c.p('Lịch kia',.4),late=c.p('Một bên lùi',1.5),reserve=c.p('dùng tiền dự phòng',.7),capital=c.p('thu xếp vốn',.5),negotiate=c.p('thương lượng',.5),actual=c.p('Tài sản lớn',.4);
 const receiptX=1000+late*510,dueX=1290;
 return <>
  <Media file="build-c.mp4" video from={0} duration={75}/>
  <svg viewBox="0 0 1920 1080" style={{position:'absolute',width:'100%',height:'100%'}}>
   <rect width="1920" height={l<2.5?195:1080} fill={P.cream} opacity={l<2.5?.97:1}/>{l>=2.5&&<Ground/>}
   <Heading title="Tiền về lùi, hạn trả có thể không lùi" sub="Mô hình thời điểm · không phải lịch nợ thực tế của Vingroup"/>
   {l>=2.5&&<Project x={350} y={745}/>}
   <g opacity={l>=2.5?1:0}><rect x="900" y="260" width="870" height="440" rx="10" fill={P.paper} {...outline}/><T x={1335} y={310} size={28}>CÙNG MỘT TRỤC THỜI GIAN →</T>
    <path d="M970 430H1700M970 590H1700" stroke="#a5b2b7" strokeWidth="5"/>
    {[0,1,2,3,4].map(i=><path key={i} d={`M${1000+i*170} 370v280`} stroke="#ddd9cb" strokeWidth="2"/>)}
    <Reveal p={receipt}><rect x={receiptX-77} y="368" width="154" height="100" rx="5" fill={P.gold} {...outline}/><T x={receiptX} y={409} size={25}>THU TIỀN</T><T x={receiptX} y={445} size={23}>{late>.5?'VỀ CHẬM':'DỰ KIẾN'}</T></Reveal>
    <Reveal p={due}><rect x={dueX-76} y="538" width="152" height="100" rx="5" fill={P.red} {...outline}/><T x={dueX} y={581} size={25} color={P.paper}>ĐẾN HẠN</T><T x={dueX} y={615} size={23} color={P.paper}>TRẢ NỢ</T></Reveal>
    <Reveal p={late}><path d={`M${dueX} 489H${Math.max(dueX,receiptX)}`} stroke={P.red} strokeWidth="10"/><T x={1510} y={520} size={25} color={P.red}>KHOẢNG LỆCH</T></Reveal>
   </g>
   <Reveal p={reserve}><CashBox x={1040} y={750} level={.7-.4*reserve} title="DỰ PHÒNG"/><Transfer x1={1338} y1={815} x2={1630} y2={815} p={reserve}/><g transform="translate(1660 755) scale(.55)"><Paper x={0} y={0} title="HẠN NỢ" stamp={reserve>.95?'DÙNG DỰ PHÒNG':'ĐẾN HẠN'} color={P.red}/></g></Reveal>
   <Reveal p={capital}><T x={1570} y={733} size={26} color={P.green}>THU XẾP VỐN KHÁC</T></Reveal>
   <Reveal p={negotiate}><T x={1570} y={941} size={24} color={P.blue}>HOẶC THƯƠNG LƯỢNG KỲ HẠN</T></Reveal>
  </svg>
  {/* Preserve the two-calendar mechanism when returning to a verified real asset. */}
  {actual>0&&<div style={{position:'absolute',left:280,top:215,width:570,height:540,opacity:actual,border:`6px solid ${P.ink}`,overflow:'hidden'}}><Img src={sf('times-city.jpg')} style={{width:'100%',height:'100%',objectFit:'cover'}}/><div style={{position:'absolute',bottom:0,width:'100%',background:'#17283dee',color:P.paper,fontFamily:'ClarityBody',fontSize:24,padding:'12px 16px'}}>Times City · ảnh tư liệu, không cho biết lịch nợ</div></div>}
 </>;
}
function Fonts(){const[h]=useState(()=>delayRender('Hybrid fonts'));useEffect(()=>{Promise.all([['ClarityBody','BeVietnamPro-Bold.ttf','700'],['ClarityTitle','Baloo2-ExtraBold.ttf','800']].map(async([family,file,weight])=>{const f=new FontFace(family,`url("${sf(file)}")`,{weight});document.fonts.add(await f.load())})).then(()=>continueRender(h)).catch(cancelRender)},[h]);return null}
function Shot({s,square=false}:{s:Scene;square?:boolean}){
 const f=useCurrentFrame(),time=s.start+f/30,cap=s.captions.find(c=>time>=c.start&&time<c.end);
 return <AbsoluteFill style={{background:P.cream}}>
  <div style={square?{position:'absolute',left:0,top:218,width:1920,height:1080,transform:'scale(.5625)',transformOrigin:'top left'}:{position:'absolute',inset:0}}>
   {s.id==='u09'?<Accrual s={s} time={time}/>:s.id==='u19'?<Advance s={s} time={time}/>:<Delay s={s} time={time}/>}
   <Img src={sf('owl.png')} style={{position:'absolute',left:35,top:720,width:205,height:282,objectFit:'contain'}}/>
   {!square&&cap&&<div style={{position:'absolute',left:285,right:80,bottom:37,textAlign:'center',fontFamily:'ClarityBody',fontSize:36,lineHeight:1.4,color:P.paper}}><span style={{background:'#17283df2',padding:'5px 13px',boxDecorationBreak:'clone'}}>{cap.text}</span></div>}
  </div>
  {square&&<><div style={{position:'absolute',top:45,left:50,right:50,fontFamily:'ClarityTitle',fontSize:49,lineHeight:1.25,textAlign:'center',color:P.ink}}>{s.id==='u09'?'GHI CHI PHÍ KHÁC TRẢ TIỀN':s.id==='u19'?'CÓ TIỀN, VẪN CÒN NGHĨA VỤ':'TIỀN VỀ CHẬM, HẠN NỢ VẪN TỚI'}</div>{cap&&<div style={{position:'absolute',left:55,right:55,bottom:65,fontFamily:'ClarityBody',fontSize:37,lineHeight:1.4,textAlign:'center',color:P.ink}}>{cap.text}</div>}</>}
 </AbsoluteFill>;
}
export function HybridProof({plan,sceneId,square=false,previewAudio=true}:{plan:HybridPlan;sceneId?:string;square?:boolean;previewAudio?:boolean}){
 let from=0;const selected=plan.scenes.filter(s=>sceneId?s.id===sceneId:proofIds.includes(s.id));
 return <AbsoluteFill><Fonts/>{selected.map(s=>{const start=from,duration=Math.round(s.duration*30);from+=duration;return <Sequence key={s.id} from={start} durationInFrames={duration}><Shot s={s} square={square}/>{previewAudio&&<Audio src={sf('final-mix.wav')} startFrom={Math.round(s.start*30)} endAt={Math.round((s.start+s.duration)*30)}/>}</Sequence>})}</AbsoluteFill>;
}
// The full-film renderer uses these exact approved components without changing their staging.
export {P,sf,T,Reveal,Person,Project,Paper,Coin,Transfer,CashBox,Day,Ground,Media,Heading,Accrual,Advance,Delay,Fonts};
