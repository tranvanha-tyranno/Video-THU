import React from 'react';
import {Back,Heading,Text,Block,Worker,Phone,Die,Monitor,Belt,Path,seq,ramp,between as mix,ink,paper,green,mint,gold,red,white,blue} from './world';
const A=(f:number,a:number,b:number)=>ramp(f,a,b);
export function Compare({f}:{f:number}){
 const p=.86+.14*A(f,0,34),q=p;
 return <><Back dark/><Heading dark label="SAMSUNG ELECTRONICS  /  LÃI HOẠT ĐỘNG" title="Một quý vượt cả năm"/><Text x={74} y={228} color={mint} size={25}>NGHÌN TỶ WON</Text>
 {[[340,57.2,p,mint,'Quý I/2026','57,2'],[545,43.6,q,gold,'Cả năm 2025','43,6']].map(([y,v,s,c,label,n]:any)=><g key={y}><Text x={286} y={y-18} size={31} color={white}>{label}</Text><path d={`M286 ${y+56}h900`} stroke="#54736C" strokeWidth="2"/><Block x={286} y={y+13} w={v*13*(.1+.9*s)} h={42} d={24} front={c} top={white} side={green}/><Text x={1260} y={y+57} size={85} display align="end" color={c}>{n}</Text></g>)}</>
}
function Shopfront({x,y,open=0}:any){return <g transform={`translate(${x} ${y})`}><Block x={0} y={0} w={310} h={221} d={55} front="#F1DAB9" top={white} side="#BCBFA2"/><rect x={22} y={55} width={153} height={118} fill={blue} stroke={ink} strokeWidth="4"/><Phone x={98} y={118} k={.76}/><rect x={195} y={48} width={91} height={171} fill={ink}/><rect x={195} y={48} width={91*(1-open)} height={171} fill={green}/><g>{seq(8,i=><path d={`M${i*39} 0h39l-10 32h-39Z`} fill={i%2?white:red} stroke={ink} strokeWidth="2.5"/>)}</g></g>}
function Foundry({x,y}:any){return <g transform={`translate(${x} ${y})`}><Block x={0} y={0} w={270} h={160} d={48} front={mint} side={green}/>{seq(3,i=><path d={`M${i*88} -1v-37l87 36Z`} fill={blue} stroke={ink} strokeWidth="3"/>)}{seq(4,i=><rect x={20+i*58} y={36} width="38" height="32" fill={ink}/>)}<rect x="85" y="97" width="94" height="63" fill={ink}/></g>}
export function Street({f,intro=false,end=false}:any){
 const start=end?6459:intro?423:788;
 const open=A(f,start,start+43), p=A(f,start+28,start+102), evening=end?A(f,6837,7032):0;
 return <><Back/><Heading label={end?'CÚ ĐÈN  /  LỜI KẾT':intro?'SAMSUNG  /  SAU QUẦY HÀNG':'HAI PHÍA KHÁCH HÀNG'} title={end?(f<6770?'Điện thoại hay bộ nhớ?':f<6920?'Một góc nhìn khác':'Hẹn gặp lại bạn'):intro?'Sau cánh cửa ấy':f<967?'Một chiếc máy hoàn chỉnh':'Một đơn hàng linh kiện'}/>
 <path d="M210 557l194-110h840l-193 110Z" fill="#D6E8DE"/><path d="M196 571h906l198-115" fill="none" stroke="#AFC7B8" strokeWidth="3"/>
 <Shopfront x={310} y={304} open={open}/><Foundry x={934} y={352}/><Worker x={613} y={568} k={.88} shirt={red} look={5*p} reach={p}/><Worker x={910} y={567} k={.88} dir={-1} cap reach={p}/><g transform={`translate(${mix(707,848,p)} 532)`}><Block x={-36} y={0} w={75} h={25} d={13}/><Die x={3} y={-17} k={.45}/><circle cx="-22" cy="31" r="8" fill={ink}/><circle cx="26" cy="31" r="8" fill={ink}/></g>
 <Text x={470} y={638} size={31} align="middle">Thiết bị</Text><Text x={1080} y={638} size={31} align="middle">Linh kiện</Text>
 {end&&<g opacity={evening}><path d="M669 548V316q0-28 31-28h18" fill="none" stroke={ink} strokeWidth="7"/><path d="M700 301q13-38 36 0Z" fill={gold} stroke={ink} strokeWidth="3"/><path d="M704 311l-35 83h102l-39-83" fill={gold} opacity=".25"/></g>}</>
}
export function Retail({f}:any){
 const slide=A(f,794,838),pay=A(f,835,864);
 return <><Back/><Heading label="THIẾT BỊ HOÀN CHỈNH" title="Giao máy tại quầy"/><Worker x={636} y={610} k={1.94} shirt={red} reach={A(f,788,812)-A(f,842,864)} /><Worker x={921} y={610} k={1.94} dir={-1} reach={A(f,810,835)-A(f,862,884)} />
 <Block x={478} y={478} w={640} h={111} d={43} front="#D3E2D6" top={white}/><Phone x={mix(725,834,slide)} y={420} k={.88}/><rect x={mix(835,742,pay)} y={465} width="40" height="13" rx="2" fill={gold} stroke={ink} strokeWidth="2"/><Text x={802} y={658} align="middle" size={31}>Anh Lương mua điện thoại</Text></>
}
export function Share({f,recap=false}:any){
 const p=recap?A(f,6239,6289):A(f,1194,1245),w=840,n=53.7/57.2;
 return <><Back dark/><Heading dark label="QUÝ I/2026  /  LÃI HOẠT ĐỘNG" title="Động cơ là bán dẫn"/><Text x={280} y={342} size={115} display color={mint}>53,7</Text><Text x={575} y={327} size={37} color={white}>/ 57,2 nghìn tỷ won</Text><Block x={285} y={430} w={w} h={96} d={42} front="#66817D" top="#90AAA3"/><rect x={285} y={430} width={Math.max(0,n*w*p)} height={96} fill={mint}/><Path d={`M${285+w*n} 537v32h-95`} color={mint}/><Text x={285} y={618} size={30} color={white}>Bán dẫn trong kết quả hợp nhất</Text></>
}
export function Flow({f,fast=false}:any){
 const base=fast?2590:2312,t=f-base,stack=fast?A(f,2640,2768):0,lanes=fast&&f>=2742?3:1;
 const period=fast?53:90, travel=fast?46:62,age=((t%period)+period)%period;
 const running=fast&&lanes===3||age>=travel-2&&age<travel+19;
 return <><Back/><Heading label={fast?'BỘ NHỚ  /  BĂNG THÔNG':'MÔ PHỎNG  /  DÒNG NGUYÊN LIỆU'} title={fast?(stack>.45?'Nhiều lớp, nhiều dữ liệu':'Đưa dữ liệu đến kịp'):'Máy sẵn sàng, hàng chưa tới'}/>
 <Belt x={337} y={516} w={826}/><Worker x={1180} y={522} dir={-1} k={1.25} cap look={running?4:0} reach={running?.82:.12}/>
 <Monitor x={1034} y={412} waiting={!running}/><Block x={358} y={447} w={144} h={53} d={28} front={blue}/>{seq(fast?4:1,i=><g opacity={i===0?1:A(f,2626+i*20,2652+i*20)}><Die x={430} y={432-i*(10+12*stack)} k={.95} face={i%2?blue:mint}/></g>)}
 {seq(lanes,i=>{const a=(t+i*17)%period,vis=a<travel,p=Math.max(0,a/travel);return vis?<Die x={mix(529,989,p)} y={477-i*19} k={.36} face={i%2?gold:mint}/>:null})}
 <Text x={432} y={652} align="middle" size={27}>{fast?'Bộ nhớ':'Đầu vào'}</Text><Text x={1040} y={652} align="middle" size={27}>{fast?'Bộ xử lý':running?'Đang chạy':'Chờ nguyên liệu'}</Text></>
}
export function Queue({f,reverse=false}:any){
 const ship=(i:number)=>A(f,3212+i*17,3238+i*17);
 const rise=A(f,3336,3430),fall=A(f,5450,5540);
 return <><Back/><Heading label="CUNG VÀ CẦU  /  TÌNH HUỐNG MINH HỌA" title={reverse?(f<5380?'Khi hàng về nhiều hơn':'Ba đơn được rút lại'):f<3240?'Ba khay, bốn người mua':f<3336?'Người thứ tư vẫn chờ':'Khi người bán có lợi thế'}/>
 <Block x={260} y={486} w={906} h={104} d={54} front="#C3DACA"/>
 {seq(4,i=>{const x=387+i*219,withdraw=reverse&&i!==3?A(f,5360+i*18,5406+i*18):0;return <g><Worker x={x} y={480} k={1.12} shirt={[green,red,blue,gold][i]} dir={i%2?-1:1} look={withdraw?-7:0} reach={reverse?1-withdraw:ship(Math.min(i,2))*(i!==3?1:.3)}/><rect x={x-30} y={mix(452,398,withdraw)} width="52" height="27" fill={withdraw>.65?paper:gold} stroke={ink} strokeWidth="2"/>{withdraw>.65&&<Path d={`M${x-22} 402l32 18m-32 0l32-18`} color={red}/>}</g>})}
 {seq(reverse?5:3,i=>{const p=reverse?A(f,5219+i*13,5265+i*13):ship(i);return <Die x={reverse?365+i*156:mix(497+i*137,390+i*219,p)} y={reverse?mix(572,505,p):mix(542,485,p)} k={.63}/>})}
 {!reverse&&f>=3275&&<g opacity={A(f,3275,3301)}><Path d="M1029 484h72v29h-72Z" width={3} strokeDasharray="7 6"/><Text x={1061} y={558} align="middle" size={22}>Chờ</Text></g>}
 {(reverse?f>5450:f>3336)&&<g opacity={reverse?fall:rise}><Path d={reverse?'M1185 367l65 55 51 29m-29 0h29v-30':'M1185 430l65-55 51-29m-29 0h29v30'} color={reverse?red:green} width={8}/><Text x={1280} y={480} align="middle" size={26}>Giá bán</Text></g>}</>
}
export function Ledger({f}:any){
 const add=A(f,3760,3826),cost=A(f,4093,4162),rep=f>=4002,rev=100+20*add,expense=80+15*cost,profit=rev-expense;
 const unit=7.15,start=294,bar=440,deposit=A(f,3620,3670),split=A(f,3676,3732);
 return <><Back/><Heading label="SỔ HÀNG  /  VÍ DỤ GIẢ ĐỊNH" title={rep?'Khi chi phí cũng tăng':f<3759?'Một lô hàng, còn lại bao nhiêu?':'Cùng lô hàng, giá bán cao hơn'}/>
 <Text x={start} y={330} size={32}>Doanh thu</Text><Text x={1180} y={350} size={91} display align="end">{f<3659?'?':Math.round(rev)}</Text>
 <g opacity={.25+.75*deposit}><Block x={start} y={bar} w={rev*unit} h={90} d={27} front={gold} top="#FFE1A0" side="#B99454"/><rect x={start} y={bar} width={expense*unit*split} height="90" fill="#9FB6BA" stroke={ink} strokeWidth="3"/><rect x={start} y={bar} width={expense*unit*split} height="90" fill="url(#hatch)"/><Path d={`M${start+expense*unit*split} ${bar-12}v114`} width={5}/></g>
 <Text x={start} y={611} size={34}>Chi phí: {f<3683?'?':Math.round(expense)}</Text><Text x={1180} y={611} align="end" size={47} color={green} display>Lãi: {f<3732?'?':Math.round(profit)}</Text>
 {f>=3915&&f<4002&&<Text x={1180} y={678} align="end" size={30} color={green}>20 → 40 · gấp đôi</Text>}</>
}
export function Plant({f}:any){
 const install=f>=5008&&f<5217, mixed=f>=4202&&f<4461, build=f>=4461&&f<4655;
 const t=install?f-5008:mixed?f-4202:build?f-4461:f-4699;
 const p=A(t,0,install?21:42),scan=A(t,install?21:42,install?43:68),accept=A(t,install?43:68,install?47:88),out=A(t,install?48:88,install?82:145);
 const rejected=!install&&!mixed&&!build&&f>=4772,divert=A(f,4785,4854);
 const raise=install?A(t,82,103):0,iy=mix(413,476,p)-37*raise;
 const x=install?mix(719,943,out):mix(mix(440,719,p),1020,out);
 return <><Back/><Heading label={install?'KHÁCH HÀNG  /  NGHIỆM THU':mixed?'SẢN XUẤT  /  CƠ CẤU SẢN PHẨM':'XƯỞNG MINH HỌA  /  KIỂM ĐỊNH'} title={install?(accept>.5?'Xác nhận rồi mới nhận hàng':'Lắp đúng, kiểm tra đủ'):mixed?'Giá trị cao, yêu cầu cũng cao':build?'Xây xưởng chưa phải có hàng':'Đạt mới được giao'}/>
 <Worker x={517} y={548} k={1.36} cap reach={p*(1-out)} look={4*scan}/><Worker x={1018} y={548} dir={-1} shirt={red} k={1.32} reach={install?A(t,50,83):accept} look={6*out}/><Belt x={340} y={548} w={850}/>
 {install&&<g><path d="M625 523V287h94v42" fill="none" stroke={ink} strokeWidth="15"/><path d={`M719 326v${mix(55,118,p)-84*A(t,23,37)}`} stroke={green} strokeWidth="12"/><path d={`M694 ${mix(384,447,p)-84*A(t,23,37)}h50m-50 0v17m50-17v17`} stroke={ink} strokeWidth="6" fill="none"/><path d="M708 506h298" stroke={ink} strokeWidth="8"/></g>}
 <Block x={657} y={492} w={132} h={38} d={26} front={blue}/><Monitor x={806} y={360} ok={!rejected&&!build&&accept>.4} waiting={rejected||!build&&scan<=.02}/>
 {install&&<g><Block x={x-51} y={495} w={100} h={11} d={8} front={gold}/><circle cx={x-35} cy="511" r="6" fill={ink}/><circle cx={x+35} cy="511" r="6" fill={ink}/></g>}
 {build?<g><Block x={653} y={mix(347,468,A(t,34,86))} w={145} h={47} d={24} front={mint}/><g opacity={A(t,83,120)}><Path d="M683 459v-63h65v-17" color={green} width={8}/></g><Die x={mix(445,599,A(t,102,165))} y={519} k={.56}/></g>:<><Die x={x} y={install?iy:mix(511,474,Math.sin(Math.PI*p/2)*(1-out))} k={.78}/>{mixed&&seq(3,i=><Die x={x} y={453-i*12} k={.73} face={blue}/>)}{scan>0&&scan<1&&<path d={`M${656+scan*137} 425v74`} stroke={green} strokeWidth="6"/>}</>}
 {rejected&&<g><path d="M671 559l-65 55h-92" fill="none" stroke={red} strokeWidth="9"/><Die x={mix(697,541,divert)} y={mix(515,602,divert)} face={red} k={.6}/><Text x={435} y={644} size={24} color={ink}>Xử lý lại</Text></g>}
 <Text x={790} y={674} size={29} align="middle">{install?(out>.5?'Khách nhận linh kiện':accept>.4?'Đã xác nhận':'Bàn kiểm tra của khách'):mixed?'Bộ nhớ nhiều lớp':build?'Lắp thiết bị → chạy thử':'Kiểm tra từng khay'}</Text></>
}
export function MapEnd({f}:any){
 const p=A(f,5938,5993),q=A(f,5993,6047),r=A(f,6047,6088);
 return <><Back dark/><Heading dark label="SAU KẾT QUẢ ĐÃ CÔNG BỐ" title="Ba việc phải nhìn lại"/>
 <path d="M355 439H1110" stroke="#718E84" strokeWidth="5"/>{[p,q,r].map((a,i)=><g key={i}><circle cx={365+i*352} cy="439" r="72" fill={a>.45?mint:'#43605B'} stroke={white} strokeWidth="3"/><Text x={365+i*352} y={460} align="middle" display size={56} color={a>.45?ink:white}>{'0'+(i+1)}</Text><Text x={365+i*352} y={583} align="middle" size={35} color={white}>{['Đơn hàng','Giá bán','Giao hàng'][i]}</Text></g>)}</>
}
