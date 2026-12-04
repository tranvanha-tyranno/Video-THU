import type {ReactNode} from 'react';
import {AbsoluteFill, Img} from 'remotion';
import {C, sf, ease, clamp, cue, type DocScene} from './core';
import {Account,Invoice} from './objects';

// r10 is a fresh visual rewrite. No r09 artwork, stock footage, burned captions,
// permanent title/source furniture or old book/vault/coin system is imported.
const BODY='DocSans, sans-serif', TITLE='DocTitle, DocSans, sans-serif';
const lerp=(a:number,b:number,p:number)=>a+(b-a)*clamp(p);
type Props={scene:DocScene;time:number};
type ScanData={src:string;ratio:number;boxes:number[][]};
const PHOTOS=new Set(['times-city.jpg','royal-city.jpg','royal-entrance.jpg','central-river.jpg','landmark-night.jpg','vf8-side-safe.jpg']);
function progress(time:number,start:number,d=.7){return ease((time-start)/d)}
function When(s:DocScene,words:string,fallback:number){return cue(s,words,fallback)}
function Phrase({children,y=190,x=320,width=1460,size=82,color=C.paper,align='center',opacity=1}:{children:ReactNode;y?:number;x?:number;width?:number;size?:number;color?:string;align?:'left'|'center';opacity?:number}){
  return <div style={{position:'absolute',left:x,top:y,width,fontFamily:TITLE,fontWeight:800,fontSize:size,lineHeight:1.16,color,textAlign:align,opacity}}>{children}</div>;
}
function Drawing({children}:{children:ReactNode}){return <svg viewBox="0 0 1920 1080" width={1920} height={1080} style={{position:'absolute',inset:0}}>{children}</svg>}
function Label({x,y,children,color=C.paper,anchor='start'}:{x:number;y:number;children:string;color?:string;anchor?:'start'|'middle'}){return <text x={x} y={y} fontFamily={BODY} fontWeight={600} fontSize={38} fill={color} textAnchor={anchor}>{children}</text>}
function Trace({d,p=1,color=C.gold,width=7}:{d:string;p?:number;color?:string;width?:number}){return <path d={d} fill="none" stroke={color} strokeWidth={width} strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1-clamp(p)} opacity={p>0?1:0}/>}
function Cross({x,y,p=1,r=30}:{x:number;y:number;p?:number;r?:number}){return <g><Trace d={`M${x-r} ${y-r}l${r*2} ${r*2}`} p={p} color={C.red}/><Trace d={`M${x+r} ${y-r}l${-r*2} ${r*2}`} p={p} color={C.red}/></g>}
function Arrow({x1,y1,x2,y2,p=1,color=C.green}:{x1:number;y1:number;x2:number;y2:number;p?:number;color?:string}){
  const angle=Math.atan2(y2-y1,x2-x1)*180/Math.PI;
  return <g><Trace d={`M${x1} ${y1}L${x2} ${y2}`} p={p} color={color} width={10}/><g opacity={clamp((p-.85)/.15)} transform={`translate(${x2} ${y2}) rotate(${angle})`}><path d="M-26-18L0 0-26 18" fill="none" stroke={color} strokeWidth="8" strokeLinecap="round"/></g></g>;
}
function Context({scene}:{scene:DocScene}){
  // Fail closed: an unexpected stock/action asset must never silently become Vin context.
  if(!PHOTOS.has(scene.asset))throw new Error(`EditorialScene: unverified context asset ${scene.asset}`);
  return <><Img src={sf('media/'+scene.asset)} style={{position:'absolute',inset:0,width:'100%',height:'100%',objectFit:'cover'}}/><AbsoluteFill style={{background:'linear-gradient(90deg,rgba(11,26,48,.87),rgba(11,26,48,.24) 68%,transparent)'}}/></>;
}
function Footer({scene}:{scene:DocScene}){
  if(!scene.evidence)return null;
  return <div style={{position:'absolute',left:320,top:903,color:C.paper,fontFamily:BODY,fontWeight:600,fontSize:27}}>BCTC 6T2025 • tr.{scene.evidence.printedPage} • triệu VND</div>;
}
function bandFor(e:ScanData,index:number):[number,number]{
  const b=e.boxes[index];if(!b)return[0,1];
  const y=Math.max(0,b[1]-b[3]*.35),end=Math.min(1,b[1]+b[3]*1.35);
  return[y,end-y];
}
/** Fitted original pixels and their authored box share one exact mapping. A row
 * read is a viewport into the same bitmap, never text painted over the source. */
function Scan({scene,data,mark=1,active=[0],band=[0,1],cy=475,maxWidth=1640,maxHeight=620}:{scene:DocScene;data?:ScanData;mark?:number;active?:number[];band?:[number,number];cy?:number;maxWidth?:number;maxHeight?:number}){
  const e=data??scene.evidence;if(!e)throw new Error(`Missing source for ${scene.id}`);
  const [by,bh]=band,w=Math.min(maxWidth,maxHeight*e.ratio/bh),fullHeight=w/e.ratio,h=fullHeight*bh,x=(1920-w)/2,y=cy-h/2;
  return <><div style={{position:'absolute',left:x,top:y,width:w,height:h,overflow:'hidden',background:C.paper}}>
    <Img src={sf(e.src)} style={{position:'absolute',left:0,top:-by*fullHeight,width:w,height:fullHeight}}/>
    <svg width={w} height={h} style={{position:'absolute',inset:0}}>{e.boxes.map(([bx,yy,bw,hh],i)=>active.includes(i)?<rect key={i} x={bx*w-4} y={(yy-by)*fullHeight-4} width={bw*w+8} height={hh*fullHeight+8} fill="none" stroke={C.gold} strokeWidth={5} pathLength={1} strokeDasharray={1} strokeDashoffset={1-mark} opacity={mark>0?1:0}/>:null)}</svg>
  </div><Footer scene={scene}/></>;
}

function Hero({scene:s,time:t}:Props){
  const read=4,turn=When(s,'Vậy ngày nào',.65);
  if(t<read)return <><Context scene={s}/><Phrase x={110} y={230} width={1200} size={t<.62?90:158} align="left" color={t<.62?C.paper:C.gold}>{t<.62?'Vingroup · 6T2025':'75,8 tỷ/ngày'}</Phrase></>;
  if(t<turn)return <Scan scene={s} mark={progress(t,read+.2)} cy={470}/>;
  const follow=When(s,'Muốn hiểu',.79),q=t<follow;
  return <><Context scene={s}/><Phrase x={110} y={210} width={1100} size={88} align="left">{q?'Ngày nào cũng chuyển tiền?':'Theo một căn hộ'}</Phrase></>;
}

function Period(){
  return <Drawing><path d="M875 470h380v310H875Z" fill="none" stroke={C.paper} strokeWidth={6}/><path d="M875 535h380M945 440v65m240-65v65" fill="none" stroke={C.gold} strokeWidth={10} strokeLinecap="round"/><text x={1065} y={705} textAnchor="middle" fontFamily={TITLE} fontSize={135} fontWeight={800} fill={C.gold}>181</text></Drawing>;
}
function Average({scene:s,time:t}:Props){
  const days=When(s,'một trăm tám mươi mốt ngày',.4),result=When(s,'bảy mươi lăm phẩy tám',.55),limit=When(s,'Nhưng nó chưa nói',.74);
  if(t<days)return <Scan scene={s} mark={progress(t,When(s,'mười ba nghìn bảy trăm mười bảy',.25))}/>;
  if(t<limit)return <>{t<result&&<Period/>}<Phrase y={t<result?230:340} size={t<result?96:132} color={C.gold}>{t<result?'13.717 ÷ 181':'≈75,8 tỷ/ngày'}</Phrase></>;
  const p=progress(t,limit,1.2);
  return <><Phrase y={220} size={77}>Chưa phải lịch thanh toán</Phrase><Drawing>{[0,1,2,3,4,5].map(i=><g key={i}><path d={`M${400+i*240} 500v220`} stroke={C.paper} strokeWidth={3} opacity={.15}/><circle cx={lerp(400+i*240,400+[0,100,510,600,1040,1280][i],p)} cy={610} r={17} fill={C.gold}/></g>)}<Trace d="M360 610H1740" p={1} color={C.paper} width={3}/></Drawing></>;
}
function InterestFees({scene:s,time:t}:Props){
  const fee=When(s,'phí phát hành',.5),finish=When(s,'cả hai tên',.78),p=progress(t,fee,.85),ratio=12650.399/(12650.399+1066.159),w=1330;
  if(t<fee)return <Scan scene={s} mark={progress(t,When(s,'mười hai nghìn sáu trăm năm mươi',.3))}/>;
  return <><Phrase y={225} size={80}>{t<finish?'Còn có phí phát hành':'Giữ đủ hai tên'}</Phrase><Drawing><Label x={350} y={480}>Lãi vay</Label><rect x={350} y={520} width={w*ratio} height={115} fill={C.gold}/><rect x={350+w*ratio+55*p} y={520+95*p} width={w*(1-ratio)} height={115} fill={C.blue}/><Label x={350+w*ratio+55*p+w*(1-ratio)/2} y={790} anchor="middle">Phí</Label><Trace d={`M${350+w*ratio-5} 505v145`} p={p} color={C.paper} width={4}/></Drawing></>;
}
function Paid({scene:s,time:t}:Props){
  const value=When(s,'Đây mới là dòng',.43),limit=When(s,'không giải thích toàn bộ',.7),p=progress(t,value,1);
  if(t<value)return <Scan scene={s} mark={progress(t,When(s,'mười hai nghìn không trăm tám mươi lăm',.29))}/>;
  if(t<limit)return <><Phrase y={250} size={140} color={C.gold}>≈12.085 tỷ</Phrase><Drawing><Label x={350} y={505}>Tiền</Label><path d="M350 540v150h1200V540" stroke={C.paper} strokeWidth={4} fill="none"/><rect x={365} y={555} width={1170*(1-.65*p)} height={120} fill={C.blue}/><Arrow x1={1000} y1={615} x2={1740} y2={615} p={p} color={C.gold}/></Drawing></>;
  return <><Phrase y={250} size={80}>Khác ngày, khác phạm vi</Phrase><Drawing><Trace d="M350 535H1320" color={C.gold} width={24}/><Trace d="M670 680H1740" color={C.blue} width={24}/><Trace d="M1320 560v95" p={progress(t,limit)} color={C.paper} width={3}/><Cross x={1320} y={615} p={progress(t,limit)}/></Drawing></>;
}
function Profit({scene:s,time:t}:Props){
  const positive=When(s,'vẫn dương',.25),ask=When(s,'lợi nhuận đến từ hoạt động nào',.55);
  if(t<positive+1.2)return <Scan scene={s} mark={progress(t,positive)}/>;
  if(t<ask)return <><Phrase y={260} size={104} color={C.green}>Lợi nhuận vẫn dương</Phrase><Drawing><path d="M950 490v230m-115-115h230" stroke={C.green} strokeWidth={28} strokeLinecap="round"/></Drawing></>;
  return <><Context scene={s}/><Phrase x={110} y={220} width={1100} size={86} align="left">Lợi nhuận đến từ đâu?</Phrase></>;
}
function Support({scene:s,time:t}:Props){
  const e=s.evidence;if(!e)throw new Error('n12 requires support evidence');
  const note=When(s,'Chú thích nói',.28),limit=When(s,'chưa cho biết',.74);
  if(t<note)return <Scan scene={s} band={bandFor(e,0)} mark={progress(t,When(s,'hơn hai mươi ba nghìn',.18))}/>;
  if(t<limit)return e.notes?<Scan scene={s} data={e.notes} mark={progress(t,note,.8)} maxWidth={1720}/>:<Phrase y={300} size={76}>Chưa đủ chú thích nguồn</Phrase>;
  return <><Context scene={s}/><Phrase x={100} y={200} width={1200} size={84} align="left">Tiền nhận khi nào?</Phrase><Drawing><Trace d="M350 635H1760" color={C.paper} width={3}/><circle cx={1050} cy={635} r={47} stroke={C.gold} strokeWidth={6} fill={C.navy}/><path d="M1050 610v25l22 20" stroke={C.gold} strokeWidth={5} fill="none"/></Drawing></>;
}

/** A result boundary: deductions have already crossed it before the total. */
function NetBoundary({p=1,blocked=0,deduction='Lãi, thuế',result='Tiền thuần'}:{p?:number;blocked?:number;deduction?:string;result?:string}){
  return <Drawing><path d="M1010 410V810" stroke={C.paper} strokeWidth={4}/><path d="M390 555H1680" stroke={C.blue} strokeWidth={28}/><g transform={`translate(${lerp(810,650,p)} ${lerp(555,720,p)})`}><rect x={-55} y={-45} width={110} height={90} fill={C.red}/><Label x={0} y={104} anchor="middle">{deduction}</Label></g><path d="M1110 500h410v110h-410Z" fill={C.green}/><Label x={1315} y={465} anchor="middle">{result}</Label>{blocked>0&&<><path d="M1250 670v100" fill="none" stroke={C.red} strokeWidth={8}/><Cross x={1250} y={670} p={blocked} r={32}/><Label x={1460} y={735} anchor="middle">Trừ lần nữa?</Label></>}</Drawing>;
}
function Operating({scene:s,time:t}:Props){
  const deduction=When(s,'đã trừ tiền lãi thực trả',.43),adjust=When(s,'tăng các khoản phải trả',.63);
  if(t<deduction)return <Scan scene={s} mark={progress(t,When(s,'bảy mươi nghìn bảy trăm bốn mươi chín',.29))}/>;
  if(t<adjust)return <NetBoundary p={progress(t,deduction,.9)}/>;
  const p=progress(t,adjust,1);
  return <><Phrase y={200} size={76}>Chưa phải tiền lời bán hàng</Phrase><Drawing><circle cx={1090} cy={580} r={200} fill="none" stroke={C.green} strokeWidth={5}/><Label x={1090} y={350} anchor="middle">Tiền thuần</Label><g transform={`translate(${lerp(420,950,p)} 540)`}><path d="M0 0h280v100H0Z" fill={C.gold}/><Label x={140} y={65} anchor="middle" color={C.navy}>Phải trả</Label></g><Trace d="M400 750H1750" p={p} color={C.paper} width={3}/></Drawing></>;
}
function Payables({scene:s,time:t}:Props){
  const included=When(s,'đã nằm trong tổng',.24),scope=When(s,'Ví dụ công trình',.64),p=progress(t,included,1.1);
  if(t<included)return <Scan scene={s} mark={progress(t,When(s,'tăng các khoản phải trả',.05))}/>;
  if(t<scope)return <><Phrase y={200} size={88}>Đã nằm trong tổng</Phrase><Drawing><circle cx={1140} cy={570} r={210} fill="none" stroke={C.green} strokeWidth={6}/><Label x={1140} y={320} anchor="middle">Tiền kinh doanh</Label><g transform={`translate(${lerp(380,1000,p)} 515)`}><rect width={280} height={110} fill={C.gold}/><Label x={140} y={68} anchor="middle" color={C.navy}>Phải trả</Label></g></Drawing></>;
  return <Drawing><Account x={670} y={540} level={.8} label="Chủ đầu tư"/><Invoice x={1410} y={540} state="future" label="NHÀ THẦU" scale={1.5}/></Drawing>;
}
function Investing({scene:s,time:t}:Props){
  const compare=When(s,'lớn hơn phần kinh doanh bổ sung',.29),next=When(s,'huy động vốn',.82),p=progress(t,compare,1.1),w=1320,operating=70748.727/93033.873;
  if(t<compare)return <Scan scene={s} mark={progress(t,When(s,'chín mươi ba nghìn',.16))}/>;
  if(t<next)return <><Phrase y={190} size={82}>Đầu tư lấy ra nhiều hơn</Phrase><Drawing><Label x={350} y={425}>Kinh doanh</Label><rect x={350} y={460} width={w*operating} height={100} fill={C.green}/><Label x={350} y={615}>Đầu tư</Label><rect x={350} y={650} width={lerp(w*operating,w,p)} height={100} fill={C.red}/><Trace d={`M${350+w*operating+14} 580v200h${w*(1-operating)-14}`} p={p} color={C.gold} width={4}/></Drawing></>;
  return <><Context scene={s}/><Phrase x={110} y={240} width={1200} size={84} align="left">Nguồn bù vào từ đâu?</Phrase></>;
}
function Financing({scene:s,time:t}:Props){
  const e=s.evidence;if(!e)throw new Error('n16 requires full financing evidence');
  const incoming=When(s,'tiền thu từ đi vay',.12),repay=When(s,'tiền trả gốc vay',.2),net=When(s,'năm mươi ba nghìn chín trăm lẻ bốn',.44),included=When(s,'Trả gốc đã nằm trong đó',.71);
  if(t<net){const index=t<repay?0:1;return <Scan scene={s} active={t<incoming?[]:[index]} mark={progress(t,index===0?incoming:repay)} maxHeight={590}/>;}
  if(t<included)return <><Scan scene={s} band={bandFor(e,2)} active={[2]} mark={progress(t,net)} cy={390}/><Phrase y={645} size={122} color={C.green}>+53.904 tỷ</Phrase></>;
  return <><Phrase y={180} size={112} color={C.green}>+53.904 tỷ</Phrase><NetBoundary p={1} blocked={progress(t,included,.85)} deduction="Trả gốc" result="Tài chính thuần"/></>;
}

function Recap({scene:s,time:t}:Props){
  const inflow=When(s,'kinh doanh và tài chính thuần bổ sung tiền',.15),out=When(s,'đầu tư lấy tiền ra',.26),amount=When(s,'bảy mươi lăm phẩy tám',.5),turn=When(s,'Muốn hiểu',.79);
  if(t<amount){const a=progress(t,inflow,.8),b=progress(t,out,1.2),total=70748.727+53903.711,spent=93033.873/total;return <><Drawing><Label x={350} y={410}>Nguồn tiền</Label><rect x={350} y={450} width={1320*a} height={170} fill={C.green}/><g opacity={b}><Label x={350} y={lerp(410,650,b)}>Đầu tư</Label><rect x={350} y={lerp(450,670,b)} width={1320*spent} height={170*b} fill={C.red}/><path d={`M${350+1320*spent} 425v220`} stroke={C.paper} strokeWidth={4}/></g></Drawing></>;}
  return <><Context scene={s}/><Phrase x={110} y={240} width={1350} size={t<turn?150:84} align="left" color={t<turn?C.gold:C.paper}>{t<turn?'75,8 tỷ/ngày':'Nguồn tiền và ngày trả'}</Phrase></>;
}
function Farewell({scene:s,time:t}:Props){
  const period=When(s,'kỳ nào',.18),measure=When(s,'chi phí hay tiền đã trả',.25),deadline=When(s,'nguồn tiền có về kịp hạn',.35),comment=When(s,'bình luận',.62),bye=When(s,'Đèn mình',.78);
  if(t>=comment)return <><Context scene={s}/><Phrase x={710} y={230} width={1050} size={79} align="left">{t<bye?'Bạn dễ nhầm ở đâu?':'Đèn mình vẫn sáng'}</Phrase></>;
  const state=t<period?0:t<measure?1:t<deadline?2:3;
  return <><Phrase y={200} size={80}>{['Khi đọc một tiêu đề','Đang nói kỳ nào?','Chi phí hay tiền trả?','Tiền về có kịp hạn?'][state]}</Phrase><Drawing>{state<2?<><path d="M740 450h700v290H740Z" fill="none" stroke={C.blue} strokeWidth={6}/><path d="M740 520h700M840 420v60m500-60v60" stroke={C.gold} strokeWidth={9}/><path d="M1000 620h190" stroke={C.paper} strokeWidth={16}/></>:state===2?<><path d="M580 470h390v240H580Z" fill="none" stroke={C.gold} strokeWidth={6}/><path d="M1200 470h390v240h-390Z" fill={C.blue}/><Cross x={1080} y={590} r={30}/></>:<><Trace d="M500 610H1660" color={C.paper} width={4}/><path d="M1300 430v330" stroke={C.red} strokeWidth={7}/><circle cx={1150} cy={610} r={30} fill={C.gold}/></>}</Drawing></>;
}

export function EditorialScene({scene,time}:{scene:DocScene;time:number}){
  const p={scene,time:Math.max(0,time)};
  const draw:Record<string,(p:Props)=>ReactNode>={n01:Hero,n03:Average,n04:InterestFees,n06:Paid,n11:Profit,n12:Support,n13:Operating,n14:Payables,n15:Investing,n16:Financing,n18:Recap,n19:Farewell};
  const render=draw[scene.id];if(!render)throw new Error(`EditorialScene: unsupported scene ${scene.id}`);
  return <AbsoluteFill style={{background:C.navy,color:C.paper,fontFamily:BODY,overflow:'hidden'}}>{render(p)}</AbsoluteFill>;
}
