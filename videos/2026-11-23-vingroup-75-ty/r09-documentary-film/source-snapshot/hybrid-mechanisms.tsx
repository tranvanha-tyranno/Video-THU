import type {ReactNode} from 'react';
import {AbsoluteFill,OffthreadVideo,Sequence} from 'remotion';
import {C,sf,clamp,ease,type DocScene,type Asset} from './core';
import {spoken,Photo,Words,Source} from './art';

// Economic states, rather than decorative arrows. These six sequences use one
// fictional apartment and named roles; footage never purports to prove a trade.
type View={scene:DocScene;time:number;assets?:Record<string,Asset>};
const go=(t:number,start:number,duration=.9)=>ease((t-start)/duration);
const lerp=(a:number,b:number,p:number)=>a+(b-a)*clamp(p);
function Text({x,y,children,size=32,color=C.paper,anchor='start',bold=false}:{x:number;y:number;children:ReactNode;size?:number;color?:string;anchor?:'start'|'middle'|'end';bold?:boolean}){
 return <text x={x} y={y} fill={color} stroke="none" fontFamily={bold?'DocDisplay, DocSans':'DocSans'} fontWeight={bold?800:600} fontSize={size} textAnchor={anchor}>{children}</text>;
}
function Ground({children,id}:{children:ReactNode;id:string}){
 return <svg viewBox="0 0 1920 1080" width="1920" height="1080" style={{position:'absolute',inset:0}}>
  <defs><linearGradient id={id+'sky'} x2="0" y2="1"><stop stopColor="#16345C"/><stop offset="1" stopColor="#081628"/></linearGradient><linearGradient id={id+'wall'} x2="1" y2="1"><stop stopColor="#f8f3df"/><stop offset="1" stopColor="#c5d4df"/></linearGradient></defs>
  <rect width="1920" height="1080" fill={`url(#${id}sky)`}/>
  <path d="M160 800L1010 510L1860 800L1010 1045Z" fill="#1d3b57"/>
  {Array.from({length:7},(_,i)=><path key={i} d={`M${290+i*140} ${845-i*48}L${1150+i*100} ${555+i*34}`} fill="none" stroke="#31516e" strokeWidth="1.5" opacity=".5"/>)}
  <path d="M100 855H1820" stroke="#648099" strokeWidth="2" opacity=".35"/>
  {children}
 </svg>;
}
function Person({x,y,role='buyer',reach=0,walk=0,label}:{x:number;y:number;role?:'buyer'|'developer'|'worker'|'lender';reach?:number;walk?:number;label:string}){
 const worker=role==='worker',buyer=role==='buyer',suit=role==='developer'||role==='lender';
 const shirt=worker?'#D9A93A':buyer?'#f4f2df':'#16345C';
 const angle=walk?Math.sin(walk*Math.PI*4)*14:0;
 return <g transform={`translate(${x} ${y})`} stroke="#081628" strokeWidth="5" strokeLinejoin="round" strokeLinecap="round">
  <ellipse cx="0" cy="6" rx="55" ry="12" fill="#071222" opacity=".45" stroke="none"/>
  <path d={`M-22-68L${-23+angle}-8M22-68L${23-angle}-8`} stroke={suit?'#1b2637':'#314f6b'} strokeWidth="24"/>
  <path d="M-42-139Q0-158 42-139L36-63H-36Z" fill={shirt}/>
  {suit&&<path d="M-12-142L0-108L12-142" fill="#fff7df" strokeWidth="3"/>}
  {buyer&&<path d="M-7-143H7L4-132L11-95L0-84L-11-95L-4-132Z" fill="#bf4e43" strokeWidth="2"/>}
  <path d="M-41-130Q-59-100-52-77" fill="none" stroke={shirt} strokeWidth="21"/>
  <path d={`M41-130Q${53+reach*20}-${112+reach*20} ${49+reach*62}-${76+reach*65}`} fill="none" stroke={shirt} strokeWidth="21"/>
  <circle cx={49+reach*62} cy={-76-reach*65} r="11" fill="#eebd92" strokeWidth="3"/>
  <ellipse cy="-191" rx="48" ry="53" fill="#f0c49a"/>
  {worker?<><path d="M-52-198Q-47-254 0-254Q47-254 52-198Z" fill="#f3cd5e"/><path d="M-61-198H61" stroke="#f3cd5e" strokeWidth="12"/><path d="M0-251V-211" stroke="#d9a93a" strokeWidth="5"/></>:<path d="M-48-190Q-59-245-9-248Q35-260 48-209L29-217Q-5-201-34-212Z" fill="#182635"/>}
  <circle cx="-16" cy="-188" r="4" fill="#152639" stroke="none"/><circle cx="17" cy="-188" r="4" fill="#152639" stroke="none"/>
  <path d="M-11-165Q0-159 11-165" fill="none" strokeWidth="3"/>
  <Text x={0} y={62} anchor="middle" size={27}>{label}</Text>
 </g>;
}
function Building({x,y,progress=1,id,scale=1}:{x:number;y:number;progress?:number;id:string;scale?:number}){
 const levels=4;
 return <g transform={`translate(${x} ${y}) scale(${scale})`} stroke="#0b1a30" strokeWidth="4" strokeLinejoin="round">
  <path d="M-190 5L32 78L230-2L5-77Z" fill="#6d889a"/>
  {[0,1,2,3].map(i=>{const p=clamp(progress*levels-i);const top=-i*97;return <g key={i} opacity={p} transform={`translate(0 ${top-35*(1-p)})`}>
    <path d="M-170-18L25 46V-50L-170-114Z" fill={`url(#${id}wall)`}/>
    <path d="M25 46L207-26V-122L25-50Z" fill="#87a4b9"/>
    <path d="M-180-115L25-48L218-125L12-191Z" fill="#dde5e7"/>
    {[0,1,2].map(k=><g key={k}><path d={`M${-143+k*55}-${89-k*18}l31 10v46l-31-10Z`} fill="#326d8c" strokeWidth="3"/><path d={`M${55+k*47} ${-43-k*19}l27-11v46l-27 11Z`} fill="#cde5e9" strokeWidth="3"/></g>)}
    <path d="M-174-24L25 42L211-32" fill="none" stroke="#f3cd5e" strokeWidth="7"/>
   </g>})}
  {progress<.98&&<g><path d="M253 0V-490H-110M253-470L-90-490M70-490V-315" fill="none" stroke="#D9A93A" strokeWidth="8"/><path d="M253-490L346-460H253" fill="#d9a93a"/><path d="M53-310H88" stroke="#f3cd5e" strokeWidth="12"/></g>}
 </g>;
}
function Account({x,y,level,label='CHỦ ĐẦU TƯ',state}:{x:number;y:number;level:number;label?:string;state?:string}){
 return <g transform={`translate(${x} ${y})`}>
  <rect x="-190" y="-70" width="380" height="170" rx="18" fill="#10273f" stroke="#f3cd5e" strokeWidth="3"/>
  <Text x={-165} y={-30} size={24}>{'TÀI KHOẢN · '+label}</Text>
  <rect x="-165" y="-5" width="330" height="70" rx="7" fill="#29445c"/>
  <rect x="-165" y="-5" width={330*clamp(level)} height="70" rx="7" fill="#77c6b0"/>
  <path d="M-83 5V55M0 5V55M83 5V55" stroke="#10273f" strokeWidth="3" opacity=".5"/>
  {state&&<Text x={0} y={145} size={29} anchor="middle" color="#f3cd5e">{state}</Text>}
 </g>;
}
function Notes({x,y,count=3,scale=1}:{x:number;y:number;count?:number;scale?:number}){
 // Not a real denomination or currency reproduction: blank illustrative packets.
 return <g transform={`translate(${x} ${y}) scale(${scale})`}>{Array.from({length:count},(_,i)=><g key={i} transform={`translate(${-i*5} ${-i*6})`}><rect x="-39" y="-21" width="78" height="42" rx="5" fill="#93d4c4" stroke="#10273f" strokeWidth="3"/><ellipse rx="12" ry="13" fill="none" stroke="#377d74" strokeWidth="3"/><path d="M-29-10V10M29-10V10" stroke="#377d74" strokeWidth="3"/></g>)}</g>;
}
function Transfer({from,to,p}:{from:[number,number];to:[number,number];p:number}){
 if(p<=0||p>=1)return null;
 const x=lerp(from[0],to[0],p),y=lerp(from[1],to[1],p)-85*Math.sin(p*Math.PI);
 return <Notes x={x} y={y} scale={1.1}/>;
}
function Invoice({x,y,state,p=1,label='NHÀ THẦU',scale=1}:{x:number;y:number;state:'future'|'due'|'paid';p?:number;label?:string;scale?:number}){
 const paid=state==='paid';return <g opacity={p} transform={`translate(${x} ${y}) scale(${scale})`}>
  <path d="M-112-105H83L112-76V116L84 104L56 116L28 104L0 116L-28 104L-56 116L-84 104L-112 116Z" fill="#faf4df" stroke="#16345c" strokeWidth="4"/>
  <Text x={0} y={-57} color="#16345c" size={23} anchor="middle">{label}</Text>
  <path d="M-77-22H77M-77 0H77M-77 22H30" stroke="#9bb0bb" strokeWidth="5"/>
  {paid?<><path d="M-50 66L-15 94L52 37" fill="none" stroke="#348b74" strokeWidth="12" strokeLinecap="round"/><Text x={0} y={161} size={28} anchor="middle" color="#8ad9c2">ĐÃ TRẢ</Text></>:<><path d="M-76 70H76" stroke="#d9a93a" strokeWidth={state==='due'?17:6}/><Text x={0} y={161} size={28} anchor="middle" color="#f3cd5e">{state==='due'?'ĐẾN HẠN':'HẸN KỲ SAU'}</Text></>}
 </g>;
}
function Key({x,y,p=1}:{x:number;y:number;p?:number}){
 return <g opacity={p} transform={`translate(${x} ${y}) rotate(20)`} stroke="#f3cd5e" strokeWidth="11" fill="none"><circle r="20"/><path d="M20 0H90V16M70 0V18"/></g>;
}
function Obligation({x,y,delivered=false}:{x:number;y:number;delivered?:boolean}){
 return <g><path d={`M${x} ${y}h490`} stroke={delivered?'#77c6b0':'#d9a93a'} strokeWidth="5"/><Text x={x} y={y+46} size={29} color={delivered?'#77c6b0':'#f3cd5e'}>{delivered?'CĂN HỘ: ĐÃ BÀN GIAO':'CÒN NGHĨA VỤ GIAO NHÀ'}</Text></g>;
}
function Actual({scene,time,assets,until,phrase,title}:{scene:DocScene;time:number;assets?:Record<string,Asset>;until:number;phrase?:string;title:string}){
 const video=scene.secondary?.endsWith('.mp4')?scene.secondary:scene.asset.endsWith('.mp4')?scene.asset:undefined;
 const sourceOffset=video==='slab.mp4'?1:0; // Skip provider's dark fade-in, preserve raw bytes.
 const duration=video?(assets?.[video]?.duration??2)-sourceOffset:0;
 const from=phrase?spoken(scene,phrase,0):0;
 const frames=Math.floor(Math.min(duration,until-from)*30);
 return <AbsoluteFill style={{background:C.navy}}><Photo file={scene.asset}/>{video&&frames>0&&<Sequence from={Math.round(from*30)} durationInFrames={frames}><OffthreadVideo muted startFrom={Math.round(sourceOffset*30)} src={sf('media/'+video)} style={{width:'100%',height:'100%',objectFit:'cover'}}/></Sequence>}<div style={{position:'absolute',inset:0,background:'linear-gradient(0deg,#0b1a30 0%,transparent 65%)'}}/><Words x={315} y={655} width={1450} size={68}>{title}</Words><Source scene={scene} extra={time>=from&&time<from+duration?'Cảnh thực minh họa · không phải giao dịch Vingroup':'Tình huống minh họa · không phải giao dịch Vingroup'}/></AbsoluteFill>;
}
function Header({kicker,title}:{kicker:string;title:string}){
 return <><Words x={95} y={67} size={27} color="#f3cd5e" width={1730}>{kicker}</Words><Words x={95} y={122} size={68} width={1730} style={{fontFamily:'DocDisplay,DocSans'}}>{title}</Words></>;
}
function Simulation({scene,children,title,kicker='THẾ GIỚI THU NHỎ · CĂN HỘ MINH HỌA'}:{scene:DocScene;children:ReactNode;title:string;kicker?:string}){
 return <><Ground id={'hyb-'+scene.id}>{children}</Ground><Header kicker={kicker} title={title}/><Source scene={scene} extra="Mô phỏng nguyên lý · số dư chỉ minh họa · không phải giao dịch Vingroup"/></>;
}

function ContextIntro({scene,time,assets}:View){
 const example=spoken(scene,'ví dụ minh họa',.47),roles=spoken(scene,'Mỗi bên có một ngày hẹn',.63);
 if(time<example-1.3)return <><Ground id={'hyb-'+scene.id}><Building x={1470} y={730} scale={.85} progress={.64} id={'hyb-'+scene.id}/></Ground><Words x={655} y={190} width={1120} size={86} style={{fontFamily:'DocDisplay,DocSans'}}>Mình là Cú Đèn.</Words><Words x={660} y={340} width={1000} size={45}>Cùng nhìn vào điều ẩn sau một con số.</Words><Words x={660} y={500} width={670} size={35} color="#f3cd5e">Thông tin tổng hợp từ nhiều nguồn.<br/>Bạn góp ý khi thấy điều chưa đúng nhé.</Words></>;
 if(time<roles)return <Actual scene={scene} time={time} assets={assets} until={roles} phrase="ví dụ minh họa" title="Một căn hộ minh họa. Ba bên, ba ngày hẹn."/>;
 return <Simulation scene={scene} title="Người mua, chủ đầu tư, nhà thầu: mỗi bên một ngày hẹn.">
  <Person x={440} y={715} role="buyer" label="NGƯỜI MUA · CHỜ GIAO NHÀ"/>
  <Building x={970} y={685} scale={.78} progress={.62} id={'hyb-'+scene.id}/>
  <Text x={970} y={805} anchor="middle" size={29} color="#f3cd5e">CHỦ ĐẦU TƯ · CẦN TIỀN XÂY</Text>
  <Person x={1550} y={715} role="worker" label="NHÀ THẦU · CHỜ THANH TOÁN"/>
 </Simulation>;
}

function Advance({scene,time,assets}:View){
 const receive=spoken(scene,'chuyển trước một phần tiền',.28),switchAt=Math.max(2.6,receive-.6);
 if(time<switchAt)return <Actual scene={scene} time={time} assets={assets} until={switchAt} title="Tiền vào trước. Công trình đang xây."/>;
 const moving=go(time,receive,1.25),credit=go(time,receive+.85,.65),build=go(time,spoken(scene,'căn hộ vẫn đang xây',.5),2.7),obligation=go(time,spoken(scene,'còn phải hoàn thành và giao nhà',.72));
 return <Simulation scene={scene} title={obligation>.1?'Nhận ứng trước, vẫn phải giao căn hộ.':'Người mua ứng trước → tiền trong tài khoản tăng.'}>
  <Person x={390} y={700} label="ANH LƯƠNG · NGƯỜI MUA" role="buyer" reach={.7+.3*Math.sin(moving*Math.PI)}/>
  <Notes x={488} y={585} count={moving>.05?2:3} scale={.62}/>
  <Account x={860} y={625} level={.32+.48*credit} state={credit>.9?'ĐÃ NHẬN TIỀN ỨNG TRƯỚC':'CHƯA NHẬN KHOẢN ỨNG'}/>
  <Building x={1410} y={690} progress={.62+.22*build} id={'hyb-'+scene.id} scale={.94}/>
  <Transfer from={[490,585]} to={[860,610]} p={moving}/>
  <g opacity={obligation}><Obligation x={1160} y={785}/></g>
  <Text x={1160} y={278} size={30} color="#f3cd5e">CÔNG TRÌNH CHƯA HOÀN THÀNH</Text>
 </Simulation>;
}
function ExpensePayment({scene,time,assets}:View){
 const incurred=spoken(scene,'lãi đã phát sinh',.27),pay=spoken(scene,'tiền mới rời tài khoản',.78),inc=go(time,incurred),moving=go(time,pay,1.25),paid=go(time,pay+.9,.6);
 const write=go(time,spoken(scene,'ghi chi phí',.46),1.2);
 if(time<Math.max(2.5,incurred-.4))return <Actual scene={scene} time={time} assets={assets} until={Math.max(2.5,incurred-.4)} title="Công trình đang xây. Lãi bắt đầu phát sinh."/>;
 return <Simulation scene={scene} title={moving>.1?'Đến hạn, tiền mới chuyển cho bên cho vay.':'Ghi nhận chi phí chưa làm tiền rời tài khoản.'}>
  <Building x={430} y={715} progress={.62} id={'hyb-'+scene.id} scale={.72}/>
  <Account x={900} y={620} level={.78-.46*paid} state={paid>.9?'SỐ DƯ ĐÃ GIẢM':'TIỀN VẪN TRONG TÀI KHOẢN'}/>
  <Person x={1570} y={710} role="lender" label="SẾP LÃI · BÊN CHO VAY" reach={Math.sin(moving*Math.PI)}/>
  <g opacity={inc}><Invoice x={1130} y={380} state={paid>.9?'paid':moving>0?'due':'future'} label="LÃI PHẢI TRẢ" scale={.8}/></g>
  {write>0&&<g><Text x={315} y={295} size={30} color="#f3cd5e">CHI PHÍ ĐÃ GHI NHẬN</Text><path d="M315 330H700M315 357H700" stroke="#d9a93a" strokeWidth="5" pathLength="1" strokeDasharray="1" strokeDashoffset={1-write}/>{write<1&&<path d={`M${315+385*write} 357l30-40 13 11-30 40Z`} fill="#faf4df" stroke="#081628" strokeWidth="3"/>}</g>}
  <Transfer from={[930,610]} to={[1530,595]} p={moving}/>
  <Text x={300} y={800} size={32} color="#f3cd5e">CÔNG TRÌNH CÒN ĐANG LÀM</Text>
 </Simulation>;
}
function Payables({scene,time,assets}:View){
 const future=spoken(scene,'kỳ sau mới thanh toán',.35),switchAt=Math.min(3.2,future-.6),delivery=go(time,switchAt,1.45),invoice=go(time,Math.max(switchAt+.6,spoken(scene,'nhà thầu gửi hóa đơn',.24)),.6),obligation=go(time,spoken(scene,'khoản phải trả đã ở đó',.5));
 if(time<switchAt)return <Actual scene={scene} time={time} assets={assets} until={switchAt} title="Vật tư đã tới công trường."/>;
 return <Simulation scene={scene} title={obligation>.2?'Vật tư đã nhận. Khoản phải trả vẫn còn.':'Nhận vật liệu hôm nay, hẹn thanh toán kỳ sau.'}>
  <Building x={1440} y={695} progress={.84} id={'hyb-'+scene.id} scale={.83}/>
  <Person x={400} y={715} role="worker" label="NHÀ THẦU" reach={delivery}/>
  <g transform={`translate(${lerp(510,1250,delivery)} 595)`}>{[0,1,2].map(r=>[0,1,2].map(k=><path key={r+'-'+k} d={`M${k*47-r*9}-${r*30}l45-14 0-24-45 14Z`} fill="#d9a93a" stroke="#10273f" strokeWidth="3"/>))}</g>
  <Account x={870} y={345} level={.8} state="TIỀN CHƯA CHI · SỐ DƯ CHƯA GIẢM"/>
  <Invoice x={780} y={690} state="future" p={invoice}/>
  <g opacity={obligation}><Obligation x={1185} y={790}/><Text x={335} y={420} size={29} color="#f3cd5e">ĐÃ GIAO VẬT TƯ</Text></g>
 </Simulation>;
}
function Receivable({scene,time,assets}:View){
 const delivered=spoken(scene,'khách nhận chìa khóa',.18),pending=spoken(scene,'một phần tiền hẹn trả sau',.32),switchAt=Math.min(scene.duration*.43,Math.max(delivered+3.2,pending)),dueAt=spoken(scene,'hóa đơn nhà thầu đến hạn',.68);
 if(time<switchAt)return <Actual scene={scene} time={time} assets={assets} until={switchAt} phrase="khách nhận chìa khóa" title="Bàn giao nhà, vẫn còn một khoản phải thu."/>;
 const key=go(time,switchAt,1),due=go(time,dueAt,.6);
 return <Simulation scene={scene} title={due>.5?'Nhà thầu đến hạn, khách vẫn còn tiền chưa trả.':'Đã giao chìa khóa. Tiền chưa thu đủ.'}>
  <Building x={505} y={695} id={'hyb-'+scene.id} progress={1} scale={.8}/>
  <Person x={1020} y={700} role="buyer" label="NGƯỜI MUA" reach={1-key}/>
  <Key x={lerp(740,1020,key)} y={lerp(535,580,key)}/>
  <Account x={1490} y={350} level={.8} state="CHƯA THU ĐỦ · TIỀN CHƯA VÀO THÊM"/>
  <Invoice x={1480} y={690} state={due>.5?'due':'future'}/>
  <Obligation x={320} y={790} delivered/>
  <g opacity={go(time,switchAt+.8)}><Notes x={1120} y={410}/><path d="M1170 410H1270" stroke="#f3cd5e" strokeWidth="4" strokeDasharray="10 10"/><Text x={1080} y={300} size={28} anchor="middle" color="#f3cd5e">KHOẢN CÒN PHẢI THU</Text></g>
 </Simulation>;
}
function Timing({scene,time}:View){
 const lateAt=spoken(scene,'khách trả muộn hơn',.38),late=go(time,lateAt,1.5),reserveAt=spoken(scene,'dùng tiền dự trữ',.5),moving=go(time,reserveAt,1.3),paid=go(time,reserveAt+1,.55);
 const dueX=1200,receiptX=lerp(1010,1620,late);
 return <Simulation scene={scene} title={paid>.8?'Dự trữ trả hóa đơn, khoản thu vẫn tới sau.':'Ngày thu trượt đi, hạn trả không tự lùi.'}>
  <Building x={425} y={635} progress={1} id={'hyb-'+scene.id} scale={.65}/>
  <Account x={870} y={690} level={.6-.43*paid} label="TIỀN DỰ TRỮ" state={paid>.9?'DỰ TRỮ ĐÃ GIẢM':'NGUỒN CÓ THỂ DÙNG HÔM NAY'}/>
  <Invoice x={1550} y={690} state={paid>.85?'paid':'due'} scale={.9}/>
  <path d="M730 350H1750" stroke="#7891a4" strokeWidth="5"/>
  <path d={`M${dueX} 280V465`} stroke="#d9a93a" strokeWidth="5"/>
  <Text x={dueX} y={250} anchor="middle" size={30}>HẠN TRẢ · KHÔNG ĐỔI</Text>
  <g transform={`translate(${receiptX} 350)`}><circle r="18" fill="#77c6b0"/><path d="M0 25V100" stroke="#77c6b0" strokeWidth="3"/><Text x={0} y={143} anchor="middle" color="#8ad9c2" size={30}>{late>.5?'KHÁCH TRẢ MUỘN':'DỰ KIẾN KHÁCH TRẢ'}</Text></g>
  {late>.5&&<path d={`M${dueX} 390H${receiptX}`} stroke="#d9a93a" strokeWidth="9"/>}
  <Transfer from={[920,680]} to={[1540,660]} p={moving}/>
  <Text x={315} y={760} size={28} color="#f3cd5e">CĂN HỘ VẪN LÀ TÀI SẢN</Text>
 </Simulation>;
}
function Refinance({scene,time,assets}:View){
 const payAt=spoken(scene,'trả nhà thầu',.13),switchAt=Math.max(1.7,payAt-.9);
 if(time<switchAt)return <Actual scene={scene} time={time} assets={assets} until={switchAt} title="Tìm nguồn tiền để nối khoảng chờ."/>;
 const loan=go(time,switchAt,.95),pay=go(time,Math.max(payAt,switchAt+.9),1.15),settled=go(time,Math.max(payAt+.85,switchAt+1.75),.55),due=go(time,spoken(scene,'ngày trả khoản vay mới',.34)),late=go(time,spoken(scene,'Nếu về chậm',.62),1.35);
 const collected=go(time,spoken(scene,'tiền bán về đúng dự kiến',.48),1.1);
 if(late>.03)return <Simulation scene={scene} title="Cùng khoản vay, hai kết quả của ngày thu.">
  <Text x={600} y={310} size={37} anchor="middle" color="#8ad9c2">NẾU KHÁCH TRẢ ĐÚNG DỰ KIẾN</Text>
  <Text x={1390} y={310} size={37} anchor="middle" color="#f3cd5e">NẾU KHÁCH TRẢ CHẬM</Text>
  <Account x={600} y={500} level={.7} state="ĐÃ THU · CÓ TIỀN CHO HẠN TRẢ VAY"/>
  <Account x={1390} y={500} level={.25} state="CHƯA THU · NGHĨA VỤ VAY VẪN CÒN"/>
  <path d="M290 735H940M1080 735H1730" stroke="#7891a4" strokeWidth="4"/>
  <path d="M650 685V785M1440 685V785" stroke="#f3cd5e" strokeWidth="5"/>
  <circle cx="500" cy="735" r="16" fill="#77c6b0"/><circle cx={lerp(1300,1680,late)} cy="735" r="16" fill="#77c6b0"/>
  <Text x={500} y={690} size={28} anchor="middle" color="#8ad9c2">TIỀN VỀ TRƯỚC</Text>
  <Text x={lerp(1300,1680,late)} y={690} size={28} anchor="middle" color="#8ad9c2">{late>.4?'TIỀN VỀ SAU':'NGÀY THU DỜI ĐI'}</Text>
  <Text x={650} y={825} size={28} anchor="middle">HẠN TRẢ VAY</Text><Text x={1440} y={825} size={28} anchor="middle">CÙNG HẠN TRẢ VAY</Text>
  <Text x={1000} y={246} size={29} anchor="middle">Nhà thầu đã được trả bằng vốn vay ở cả hai trường hợp.</Text>
 </Simulation>;
 return <Simulation scene={scene} title={late>.5?'Tiền bán về chậm hơn, nghĩa vụ vay vẫn tới.':'Vay mới trả nhà thầu, tạo một hạn trả mới.'}>
  <Person x={360} y={660} role="lender" label="SẾP LÃI · BÊN CHO VAY" reach={Math.sin(loan*Math.PI)}/>
  <Account x={860} y={550} level={.15+.65*loan-.55*settled+.45*collected} state={collected>.9?'ĐÃ THU TIỀN KHÁCH TRẢ':settled>.9?'ĐÃ TRẢ NHÀ THẦU':'VỐN VAY VÀO TÀI KHOẢN'}/>
  <Person x={1560} y={660} role="worker" label="" reach={Math.sin(pay*Math.PI)}/><Text x={1560} y={360} size={30} anchor="middle">NHÀ THẦU</Text>
  <Transfer from={[465,550]} to={[860,540]} p={loan}/><Transfer from={[900,540]} to={[1510,545]} p={pay}/>
  <Transfer from={[1200,760]} to={[860,540]} p={collected}/>
  <Invoice x={1260} y={490} state={settled>.9?'paid':'due'} scale={.72}/>
  <g opacity={due}><path d="M600 760H1730" stroke="#7891a4" strokeWidth="4"/><path d="M1390 690V825" stroke="#f3cd5e" strokeWidth="5"/><Text x={1390} y={865} size={28} anchor="middle">HẠN TRẢ VAY MỚI</Text><circle cx={lerp(1200,1650,late)} cy="760" r="17" fill="#77c6b0"/><Text x={lerp(1200,1650,late)} y={708} anchor="middle" size={28} color="#8ad9c2">TIỀN KHÁCH TRẢ</Text></g>
 </Simulation>;
}
export function HybridMechanism(props:View){
 const modes:Record<string,(p:View)=>ReactNode>={n02:ContextIntro,n05:ExpensePayment,n07:Advance,n08:Payables,n09:Receivable,n10:Timing,n17:Refinance};
 const draw=modes[props.scene.id];if(!draw)throw new Error('No hybrid mechanism '+props.scene.id);
 return <AbsoluteFill style={{background:'#0B1A30'}}>{draw(props)}</AbsoluteFill>;
}
