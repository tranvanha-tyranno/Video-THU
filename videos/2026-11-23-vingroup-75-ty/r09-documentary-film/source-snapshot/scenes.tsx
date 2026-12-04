import type {ReactNode} from 'react';
import {C, ease, clamp, type DocScene, type Asset} from './core';
import {HybridMechanism} from './hybrid-mechanisms';
import {Frame, Layer, Subject, Photo, PhotoPlane, Words, Eyebrow, Svg, Ink, Stroke, Arrow, Mark,
  Source, EvidenceCrop, TimeRelation, spoken, beat, mix, isVideo, type SceneView} from './art';

// Main owns the world clock, source receipts, captions and continuous owl. This layer
// contains only scene artwork and accepts local seconds, including at random seeks.
function Backdrop({scene, time, assets, side = 'left', phrase, fallback = .1, seconds = 6}: SceneView & {
  side?: 'left' | 'right' | 'bottom' | 'none'; phrase?: string | string[]; fallback?: number; seconds?: number;
}) {
  return <Subject scene={scene} time={time} assets={assets} side={side}
    actionAt={phrase ? spoken(scene, phrase, fallback) : 0} actionFor={seconds}/>;
}
function Tag({children, x, y, color = C.gold, p = 1, width = 690}: {
  children: ReactNode; x: number; y: number; color?: string; p?: number; width?: number;
}) {
  return <Words x={x} y={y} size={37} width={width} color={color} p={p}
    style={{lineHeight: 1.25, width: 'max-content', maxWidth: width, background: C.navy, padding: '10px 16px'}}>{children}</Words>;
}
function PlaceBracket({p, x = 1010, y = 200, w = 660, h = 520, color = C.gold}: {
  p: number; x?: number; y?: number; w?: number; h?: number; color?: string;
}) {
  const d = 62;
  return <Svg><Stroke p={p} color={color} width={6} d={`M${x} ${y+d}v-${d}h${d}M${x+w-d} ${y}h${d}v${d}M${x+w} ${y+h-d}v${d}h-${d}M${x+d} ${y+h}h-${d}v-${d}`}/></Svg>;
}
function Illustration({scene, extra}: {scene: DocScene; extra?: string}) {
  return <Source scene={scene} extra={extra ?? 'Tình huống minh họa · không mô tả giao dịch Vingroup'}/>;
}
/** A working balance, not a safe icon or an invented bank screenshot. Fill is
 * explicitly qualitative; the persistent outline is the company account. */
export function Ledger({x,y,width=660,credit=0,debit=0,label='TÀI KHOẢN CHỦ ĐẦU TƯ',state=''}:{x:number;y:number;width?:number;credit?:number;debit?:number;label?:string;state?:string}) {
  const fill=clamp(.14+.68*credit-.55*debit);
  return <Svg><g><Ink x={x} y={y} size={32}>{label}</Ink><path d={`M${x} ${y+35}v150h${width}v-150`} fill="none" stroke={C.paper} strokeWidth="3"/>
    <rect x={x+8} y={y+43+134*(1-fill)} width={width-16} height={134*fill} fill={C.green}/>
    <Ink x={x} y={y+244} size={32} color={C.gold}>SỐ DƯ MINH HỌA · KHÔNG PHẢI SỐ THỰC</Ink>
    {state&&<Ink x={x} y={y+310} size={38}>{state}</Ink>}
  </g></Svg>;
}
export function WorkSlice({scene,time,assets,from=0,seconds=4,width=860}:{scene:DocScene;time:number;assets?:Record<string,Asset>;from?:number;seconds?:number;width?:number}) {
  return <div style={{position:'absolute',left:0,top:0,width,height:855,overflow:'hidden'}}><div style={{position:'absolute',width:1920,height:1080,left:-380,top:-90}}><Subject scene={scene} time={time} assets={assets} side="none" actionAt={from} actionFor={seconds}/></div></div>;
}
function ReportRead({scene, time, assets, phrase, fallback = .22, number = true}: SceneView & {
  phrase?: string | string[]; fallback?: number; number?: boolean;
}) {
  const p = beat(scene, time, phrase ?? scene.cues[0]?.text ?? '', fallback, .45);
  const focus = ease((time - spoken(scene, phrase ?? scene.cues[0]?.text ?? '', fallback) - .5) / .65);
  const consequence = beat(scene,time,'không giải thích toàn bộ',.72,.7);
  return <>
    <Backdrop scene={scene} time={time} assets={assets} side="bottom" seconds={3}/>
    <Layer style={{background: `rgba(11,23,38,${.89 * p * (1-consequence*.6)})`}}/>
    <Eyebrow>VINGROUP · HỢP NHẤT SOÁT XÉT · 6T2025</Eyebrow>
    <Words x={100} y={145} width={1650} size={66}>{scene.title}</Words>
    <EvidenceCrop scene={scene} x={mix(330,930,consequence)} y={mix(320,250,consequence)} width={mix(1475,880,consequence)} height={mix(320,240,consequence)} p={p} focus={focus}/>
    {scene.evidence && <Words x={350} y={250} width={1430} size={29} color={C.paper} p={p*(1-clamp(consequence*4))}>{scene.evidence.label} · {scene.evidence.unit}</Words>}
    {number && <Words x={340} y={690} width={1400} size={90} color={C.gold} p={focus}>{scene.evidence?.value ?? ''}</Words>}
    <Words x={110} y={370} width={750} size={60} p={consequence}>Khác ngày.<br/>Còn khác phạm vi khoản chi.</Words>
    <Source scene={scene}/>
  </>;
}

function Hero({scene, time, assets}: SceneView) {
  if(time<4)return <>
    <Backdrop scene={scene} time={time} assets={assets} side="left"/>
    <Eyebrow>VINGROUP · 6 THÁNG ĐẦU 2025</Eyebrow>
    <Words x={100} y={200} width={1100} size={188} color={C.gold}>75,8 tỷ</Words>
    <Words x={110} y={420} width={850} size={70}>mỗi ngày?</Words>
    <Words x={110} y={580} width={900} size={38}>Bình quân chi phí lãi vay + phí phát hành</Words>
  </>;
  if(time<10.5)return <>
    <Eyebrow>ĐỌC DÒNG GỐC · 6T2025 · TRANG 10</Eyebrow>
    <Words x={100} y={165} width={1650} size={68}>Chi phí của cả kỳ, không phải lệnh chuyển mỗi ngày.</Words>
    <EvidenceCrop scene={scene} x={100} y={340} width={1720} height={310} focus={ease((time-4.3)/.7)}/>
    <Words x={320} y={720} width={1400} size={47} color={C.gold}>Lãi vay + phí phát hành · báo cáo hợp nhất đã soát xét</Words>
    <Source scene={scene}/>
  </>;
  return <>
    <Photo file={scene.secondary&&!isVideo(scene.secondary)?scene.secondary:scene.asset}/>
    <Layer style={{background:'linear-gradient(90deg,rgba(11,23,38,.9),transparent)'}}/>
    <Words x={100} y={160} width={1050} size={90}>Vậy khi nào<br/>tiền phải đi?</Words>
    <PlaceBracket x={1120} y={220} w={580} h={500} p={ease((time-10.5)/.55)}/>
    <Tag x={340} y={690} width={1250}>Theo một căn hộ: xây → nhận tiền → giao chìa khóa</Tag>
    <Illustration scene={scene}/>
  </>;
}

function Context({scene, time, assets}: SceneView) {
  const example = beat(scene, time, 'ví dụ minh họa', .12);
  const investor = beat(scene, time, 'Chủ đầu tư cần tiền xây', .32);
  const buyer = beat(scene, time, 'người mua muốn nhận nhà', .4);
  const contractor = beat(scene, time, 'nhà thầu cần được thanh toán', .48);
  const appointments = beat(scene, time, 'Mỗi bên có một ngày hẹn', .58);
  return <>
    <Backdrop scene={scene} time={time} assets={assets} side="bottom" phrase="Chủ đầu tư cần tiền xây" fallback={.3} seconds={9}/>
    <Eyebrow>CÙNG THEO MỘT CĂN HỘ</Eyebrow>
    <Words x={105} y={155} width={1000} size={mix(82,48,investor)}>Đang xây. Chờ ngày hẹn.</Words>
    <Tag x={1100} y={170} p={example} width={680}>Một tình huống minh họa</Tag>
    <Svg>
      <g opacity={investor}><Ink x={350} y={590} size={40}>CHỦ ĐẦU TƯ</Ink><Ink x={350} y={650} size={35} color={C.gold}>Cần tiền xây</Ink></g>
      <g opacity={buyer}><Ink x={920} y={590} size={40}>NGƯỜI MUA</Ink><Ink x={920} y={650} size={35} color={C.gold}>Chờ giao nhà</Ink></g>
      <g opacity={contractor}><Ink x={1440} y={590} size={40}>NHÀ THẦU</Ink><Ink x={1440} y={650} size={35} color={C.gold}>Chờ thanh toán</Ink></g>
      <Stroke d="M350 720H1740" p={appointments} color={C.paper} width={3}/>
      {[380,1000,1660].map((x,i)=><path key={x} d={`M${x} 705v30`} stroke={[C.blue,C.gold,C.red][i]} strokeWidth="8" opacity={appointments}/>)}
    </Svg>
    <Illustration scene={scene}/>
  </>;
}

function Average({scene, time, assets}: SceneView) {
  const total = beat(scene, time, 'mười ba nghìn bảy trăm mười bảy', .2);
  const days = beat(scene, time, 'một trăm tám mươi mốt ngày', .4);
  const result = beat(scene, time, 'bảy mươi lăm phẩy tám', .56);
  const limit = beat(scene, time, 'Nhưng nó chưa nói', .72);
  if(time<spoken(scene,'một trăm tám mươi mốt ngày',.4)) return <>
    <Eyebrow>TRANG 10 · CHI PHÍ CỦA CẢ KỲ</Eyebrow>
    <EvidenceCrop scene={scene} x={100} y={210} width={1720} height={330} focus={total}/>
    <Words x={340} y={640} width={1400} size={91} color={C.gold} p={total}>{scene.evidence?.value??'≈13.717 tỷ'}</Words>
    <Source scene={scene}/>
  </>;
  if(time>=spoken(scene,'Nhưng nó chưa nói',.72)) return <>
    <Backdrop scene={scene} time={time} assets={assets} side="right"/>
    <Words x={930} y={150} width={880} size={76}>Phép chia chưa cho biết<br/>ngày đến hạn.</Words>
    <Words x={930} y={450} width={880} size={76} color={C.gold}>75,8 tỷ/ngày</Words>
    <Svg><Stroke d="M940 620H1770" color={C.paper} width={3}/><Mark x={1350} y={620} size={35} p={limit}/></Svg>
    <Words x={930} y={730} width={880} size={43}>Không phải lịch chuyển tiền</Words>
    <Source scene={scene}/>
  </>;
  return <>
    <Backdrop scene={scene} time={time} assets={assets} side="left"/>
    <Layer style={{background:'linear-gradient(90deg, rgba(11,23,38,.96) 0%, rgba(11,23,38,.88) 58%, rgba(11,23,38,.3))'}}/>
    <Eyebrow>TRANG 10 · MỘT TỔNG CỦA CẢ KỲ</Eyebrow>
    <EvidenceCrop scene={scene} x={mix(100,1140,days)} y={mix(180,170,days)} width={mix(1080,680,days)} height={mix(230,160,days)} focus={total}/>
    <Words x={mix(1300,110,days)} y={mix(200,220,days)} width={900} size={mix(68,95,days)} p={total}>{scene.evidence?.value ?? '≈13.717 tỷ'}</Words>
    <Svg><Stroke d="M340 530H1780" p={days} color={C.gold} width={5}/>
      {[0,1,2,3,4,5].map((m)=><g key={m} opacity={days}><path d={`M${365+m*235} 515v30`} stroke={C.paper} strokeWidth="4"/><Ink x={365+m*235} y={585} size={28}>{`THÁNG ${m+1}`}</Ink></g>)}
      <Ink x={1060} y={465} size={44} anchor="middle">{days>0?'÷ 181 ngày':''}</Ink>
    </Svg>
    <Words x={340} y={660} width={1350} size={88} color={C.gold} p={result}>≈ 75,8 tỷ/ngày</Words>
    <Tag x={1100} y={770} width={700} color={C.paper} p={limit}>Bình quân chi phí ≠ ngày trả tiền</Tag>
    <Source scene={scene}/>
  </>;
}

function InterestFees({scene, time, assets}: SceneView) {
  const interest = beat(scene,time,'mười hai nghìn sáu trăm năm mươi',.3);
  const fee = beat(scene,time,'ngoài ra còn có phí phát hành',.48);
  const named = beat(scene,time,'cả hai tên',.75);
  if(time<spoken(scene,'ngoài ra còn có phí phát hành',.48)) return <>
    <Eyebrow>THUYẾT MINH 32 · TRANG 80</Eyebrow>
    <Words x={100} y={155} width={1550} size={65}>Riêng chi phí lãi vay</Words>
    <EvidenceCrop scene={scene} x={150} y={300} width={1630} height={350} focus={interest}/>
    <Words x={340} y={720} width={1400} size={85} color={C.gold} p={interest}>{scene.evidence?.value??'≈12.650 tỷ'}</Words>
    <Source scene={scene}/>
  </>;
  return <>
    <Backdrop scene={scene} time={time} assets={assets} side="right"/>
    <Layer style={{background:'linear-gradient(0deg, rgba(11,23,38,.96), transparent 95%)'}}/>
    <Eyebrow>THUYẾT MINH 32 · TRANG 80</Eyebrow>
    <Words x={100} y={150} width={900} size={82}>Gọi đủ tên<br/>khoản chi.</Words>
    <EvidenceCrop scene={scene} x={920} y={170} width={900} height={285} focus={interest}/>
    <Svg><g opacity={interest}><path d={`M340 615h${1180*interest}`} stroke={C.gold} strokeWidth="40"/><Ink x={340} y={560} size={44}>LÃI VAY ≈ 12.650 TỶ</Ink></g>
      <g opacity={fee}><path d="M1555 615h100" stroke={C.blue} strokeWidth="40"/><Stroke d="M1605 650v45h-150" p={fee} color={C.paper} width={3}/><Ink x={1240} y={745} size={38}>PHÍ PHÁT HÀNH</Ink></g>
    </Svg>
    <Words x={340} y={770} width={1300} size={40} p={named}>Lãi vay + phí phát hành · hai phần khác nhau</Words>
    <Source scene={scene}/>
  </>;
}

function ExpensePayment({scene,time,assets}: SceneView) {
  const recognized=beat(scene,time,['lãi đã phát sinh','ghi chi phí'],.27);
  const paid=beat(scene,time,'tiền mới rời tài khoản',.78,1.15);
  return <>
    <Backdrop scene={scene} time={time} assets={assets} side="bottom" phrase="Chủ đầu tư vay tiền xây nhà" fallback={.06} seconds={9}/>
    <Eyebrow>TRỞ LẠI CÔNG TRÌNH MINHỌA</Eyebrow>
    <Words x={mix(100,1110,paid)} y={150} width={paid>.5?700:900} size={mix(76,62,paid)}>{paid>.5?'Đến hạn: tiền mới đi.':'Lãi đã phát sinh.'}</Words>
    <Tag x={1120} y={200} color={C.paper} p={recognized}>CHI PHÍ ĐÃ GHI</Tag>
    <TimeRelation x={550} y={575} width={1140} receipt={.15} due={.8} p={recognized} receiptLabel="CUỐI THÁNG" dueLabel="THÁNG SAU · KỲ TRẢ"/>
    <Svg><g opacity={recognized}><Stroke d="M730 575v160" p={recognized} color={C.gold}/><Ink x={405} y={790} size={35} color={C.gold}>ĐÃ CÓ CHI PHÍ</Ink></g>
      <Arrow x1={900} y1={830} x2={1690} y2={830} p={paid} color={C.green}/>
    </Svg>
    <Tag x={1170} y={725} color={paid>.9?C.green:C.paper} p={recognized}>{paid>.9?'LÃI PHẢI TRẢ: ĐÃ THANH TOÁN':'TIỀN: CHƯA CHUYỂN'}</Tag>
    <Illustration scene={scene}/>
  </>;
}

function Advance({scene,time,assets}: SceneView) {
  const transfer=beat(scene,time,'chuyển trước một phần tiền',.26,1.2);
  const received=beat(scene,time,'Tài khoản chủ đầu tư tăng lên',.4);
  const obligation=beat(scene,time,'còn phải hoàn thành và giao nhà',.72);
  return <>
    <Backdrop scene={scene} time={time} assets={assets} side="left" phrase="căn hộ vẫn đang xây" fallback={.4} seconds={8}/>
    <Eyebrow>CĂN HỘ MINH HỌA · TIỀN ĐẾN TRƯỚC</Eyebrow>
    <Words x={100} y={155} width={950} size={mix(84,57,received)}>{received>.5?'Còn công trình phải hoàn thành.':'Nhận tiền trước.'}</Words>
    <PlaceBracket x={1080} y={260} w={600} h={450} p={received}/>
    <Svg><Ink x={345} y={580} size={40}>NGƯỜI MUA</Ink><Arrow x1={355} y1={650} x2={1090} y2={650} p={transfer} color={C.green}/><g opacity={received}><Ink x={345} y={760} size={44} color={C.green}>ĐÃ NHẬN ỨNG TRƯỚC</Ink></g></Svg>
    <Tag x={1090} y={740} p={obligation} color={C.gold} width={700}>CÒN PHẢI HOÀN THÀNH + GIAO NHÀ</Tag>
    <Illustration scene={scene}/>
  </>;
}

function Payables({scene,time,assets}: SceneView) {
  const reported=Boolean(scene.evidence);
  const materials=beat(scene,time,['Vật tư đã tới công trường','Xe chở vật tư tới'],.02,.6);
  const due=beat(scene,time,['kỳ sau mới thanh toán','nghĩa vụ thanh toán về sau'],.35);
  const pending=beat(scene,time,['khoản phải trả đã ở đó','đã nằm trong tổng'],.48);
  const source=reported?beat(scene,time,'đã nằm trong tổng',.25):0;
  if(reported&&time<spoken(scene,'đã nằm trong tổng',.25)) return <>
    <Eyebrow>TRANG 12 · ĐIỀU CHỈNH PHẢI TRẢ</Eyebrow>
    <EvidenceCrop scene={scene} x={100} y={260} width={1720} height={350} focus={beat(scene,time,'tăng các khoản phải trả',.05)}/>
    <Words x={340} y={710} width={1450} size={57}>Đọc đúng dòng điều chỉnh</Words><Source scene={scene}/>
  </>;
  if(reported&&time<spoken(scene,'một cơ chế',.7))return <>
    <Eyebrow>ĐIỀU CHỈNH ĐÃ Ở TRONG TỔNG</Eyebrow>
    <Svg><path d="M350 230H1780V730H350Z" fill={C.navy} stroke={C.green} strokeWidth="4"/><Ink x={410} y={315} size={52}>DÒNG TIỀN KINH DOANH THUẦN</Ink>
      <g transform={`translate(${mix(-100,0,source)} 0)`}><path d="M450 440H1650V620H450Z" fill={C.blue}/><Ink x={510} y={550} size={44}>ĐIỀU CHỈNH TĂNG PHẢI TRẢ</Ink></g><Mark x={1730} y={780} size={28} p={source}/></Svg>
    <Words x={350} y={765} width={1300} size={44} color={C.gold}>Không có khoản thu mới để cộng thêm</Words><Source scene={scene}/>
  </>;
  return <>
    <Backdrop scene={scene} time={time} assets={assets} side="left" phrase={reported?'một cơ chế':['Vật tư đã tới công trường','Xe chở vật tư tới']} fallback={reported?.67:0} seconds={8}/>
    <Eyebrow>{reported?'TRANG 12 · ĐIỀU CHỈNH TRONG TỔNG':'CÙNG CÔNG TRÌNH · VẬT TƯ ĐÃ TỚI'}</Eyebrow>
    <Words x={100} y={155} width={1000} size={mix(76,52,pending)}>{reported?'Đã nằm trong tổng.':pending>.5?'Vật tư đã nhận. Nghĩa vụ vẫn còn.':'Vật tư đã tới công trường.'}</Words>
    {reported?<EvidenceCrop scene={scene} x={350} y={400} width={1420} height={245} focus={pending}/>:<PlaceBracket x={1040} y={270} w={670} h={420} p={materials}/>}
    <Svg><g opacity={pending}><Stroke d={reported?'M1200 690H1760':'M1190 480v200h520'} p={pending} color={C.red}/><Ink x={reported?350:1140} y={reported?760:740} size={40} color={C.paper}>CÒN NGHĨA VỤ THANH TOÁN</Ink></g></Svg>
    {!reported&&<Tag x={340} y={570} color={C.green} p={due} width={720}>TIỀN CÓ THỂ CHƯA CHUYỂN ĐI</Tag>}
    {reported?<Source scene={scene} extra="Điều chỉnh không phải khoản thu mới · chưa chứng minh trả chậm"/>:<Illustration scene={scene} extra="Đã nhận hàng ≠ đã thanh toán · mô hình không chứng minh trả chậm"/>}
  </>;
}

function Receivable({scene,time,assets}: SceneView) {
  const actionTime=spoken(scene,'khách nhận chìa khóa',.16);
  const delivery=beat(scene,time,'khách nhận chìa khóa',.16);
  const pending=beat(scene,time,'một phần tiền hẹn trả sau',.32);
  const due=beat(scene,time,'hóa đơn nhà thầu đến hạn',.66);
  return <>
    <Subject scene={scene} time={time} assets={assets} side="bottom" actionAt={Math.max(0,actionTime-2.5)} actionFor={4.4}/>
    <Eyebrow>CĂN HỘ MINH HỌA · NGÀY BÀN GIAO</Eyebrow>
    <Words x={100} y={150} width={1050} size={mix(80,54,pending)}>{delivery>.8?'Chìa khóa đã trao. Tiền chưa thu đủ.':'Tới ngày giao chìa khóa.'}</Words>
    <Tag x={1140} y={210} color={C.green} p={delivery}>NHÀ: ĐÃ GIAO</Tag>
    <Svg><g opacity={pending}><Stroke d="M1100 550H1770" p={pending} color={C.gold}/><path d="M1480 525v50" stroke={C.gold} strokeWidth="7"/><Ink x={1100} y={630} size={40}>PHẦN TIỀN CÒN PHẢI THU</Ink><Ink x={1100} y={690} size={36} color={C.gold}>Hẹn trả sau theo hợp đồng</Ink></g>
      <g opacity={due}><Stroke d="M500 550V770" p={due} color={C.red} width={7}/><Ink x={540} y={760} size={39}>NHÀ THẦU: ĐẾN HẠN TRẢ</Ink></g>
    </Svg>
    <Illustration scene={scene}/>
  </>;
}

function Timing({scene,time,assets}: SceneView) {
  const due=beat(scene,time,'tiền đúng ngày hẹn',.22);
  const late=beat(scene,time,'khách trả muộn hơn',.4,1.3);
  const reserve=beat(scene,time,'dùng tiền dự trữ',.51);
  const impossible=beat(scene,time,'không tự biến thành tiền',.76);
  return <>
    <Backdrop scene={scene} time={time} assets={assets} side="right"/>
    {scene.secondary&&!isVideo(scene.secondary)&&<PhotoPlane file={scene.secondary} x={-50} y={210} width={760} height={600} p={1} tilt={-4}/>}
    <Words x={760} y={150} width={1050} size={78}>Căn hộ có giá trị.<br/>Hạn trả vẫn tới.</Words>
    <TimeRelation x={770} y={490} width={960} receipt={mix(.2,.83,late)} due={.48} p={due} gap={late} receiptLabel={late>.5?'KHÁCH TRẢ MUỘN':'DỰ KIẾN THU'} dueLabel="NHÀ THẦU · HẠN KHÔNG ĐỔI"/>
    <Tag x={770} y={755} width={1050} p={reserve} color={C.gold}>Dự trữ / nguồn khác / thương lượng lại</Tag>
    <Svg><Mark x={650} y={635} size={35} p={impossible}/></Svg>
    <Illustration scene={scene}/>
  </>;
}

function Profit({scene,time,assets}: SceneView) {
  const positive=beat(scene,time,'vẫn dương',.22);
  const question=beat(scene,time,'lợi nhuận đến từ hoạt động nào',.55);
  if(time<spoken(scene,'lợi nhuận đến từ hoạt động nào',.55)) return <>
    <Eyebrow>TRANG 10 · KẾT QUẢ HỢP NHẤT</Eyebrow>
    <EvidenceCrop scene={scene} x={100} y={260} width={1720} height={310} focus={positive}/>
    <Words x={340} y={670} width={1400} size={100} color={C.green} p={positive}>Lợi nhuận sau thuế: vẫn dương</Words>
    <Source scene={scene}/>
  </>;
  if(question>.01) return <>
    <Backdrop scene={scene} time={time} assets={assets} side="left"/>
    <Words x={100} y={155} width={1000} size={85}>Dòng cuối chưa kể<br/>hết câu chuyện.</Words>
    <EvidenceCrop scene={scene} x={1110} y={590} width={700} height={160} focus={1}/>
    <Words x={340} y={650} width={740} size={53} color={C.gold}>Lợi nhuận đến từ đâu?</Words>
    <Source scene={scene}/>
  </>;
  return <>
    <Backdrop scene={scene} time={time} assets={assets} side="left"/>
    <Eyebrow>VINGROUP · KẾT QUẢ HỢP NHẤT · 6T2025</Eyebrow>
    <Words x={100} y={160} width={1000} size={82}>Lợi nhuận sau thuế</Words>
    <Words x={100} y={280} width={900} size={124} color={C.green} p={positive}>Vẫn dương.</Words>
    <EvidenceCrop scene={scene} x={340} y={500} width={1440} height={200} p={positive} focus={positive}/>
    <Words x={340} y={750} width={1400} size={52} color={C.gold} p={question}>Nhưng lợi nhuận đến từ hoạt động nào?</Words>
    <Source scene={scene}/>
  </>;
}

function ProfitSource({scene,time,assets}: SceneView) {
  const value=beat(scene,time,'hơn hai mươi ba nghìn',.22);
  const note=beat(scene,time,'Chú thích nói',.35);
  const limit=beat(scene,time,'chưa cho biết',.7);
  if(time<spoken(scene,'Chú thích nói',.35)) return <>
    <Eyebrow>THUYẾT MINH 34 · TRANG 81</Eyebrow>
    <EvidenceCrop scene={scene} x={100} y={205} width={1720} height={400} focus={value}/>
    <Words x={340} y={700} width={1400} size={88} color={C.gold} p={value}>Thu nhập từ tài trợ &gt;23.000 tỷ</Words>
    <Source scene={scene}/>
  </>;
  if(time<spoken(scene,'chưa cho biết',.7)&&scene.evidence?.notes) return <>
    <Eyebrow>ĐỌC CHÚ THÍCH (i) · CHỦ YẾU, KHÔNG PHẢI TOÀN BỘ</Eyebrow>
    <EvidenceCrop scene={scene} notes x={100} y={250} width={1720} height={300} focus={note}/>
    <Words x={340} y={645} width={1450} size={50}>Tài trợ không hoàn lại từ Chủ tịch HĐQT cho VinFast</Words>
    <Source scene={scene}/>
  </>;
  if(limit>0)return <>
    <Backdrop scene={scene} time={time} assets={assets} side="bottom"/>
    <Words x={100} y={155} width={1100} size={72}>Ghi nhận chưa trả lời<br/>lịch tiền.</Words>
    <Svg><Stroke d="M350 650H1750" p={limit} color={C.gold} width={4}/><Ink x={350} y={730} size={43}>NHẬN KHI NÀO?</Ink><Ink x={900} y={730} size={43}>CÒN BAO NHIÊU?</Ink><Ink x={1440} y={730} size={43}>DÙNG VÀO ĐÂU?</Ink></Svg>
    <Source scene={scene}/>
  </>;
  return <>
    <Backdrop scene={scene} time={time} assets={assets} side="left"/>
    <Eyebrow>THUYẾT MINH 34 · TRANG 81</Eyebrow>
    <Words x={100} y={145} width={900} size={74}>Thu nhập<br/>từ tài trợ</Words>
    <Words x={100} y={340} width={850} size={100} color={C.gold} p={value}>&gt;23.000 tỷ</Words>
    <EvidenceCrop scene={scene} x={1000} y={155} width={820} height={330} focus={value}/>
    {scene.evidence?.notes?<EvidenceCrop scene={scene} notes x={330} y={535} width={1480} height={235} p={note} focus={note}/>:<Words x={340} y={565} width={1400} size={43} p={note}>Chủ yếu: tài trợ không hoàn lại từ Chủ tịch HĐQT cho VinFast</Words>}
    <Tag x={340} y={780} width={1450} color={C.paper} p={limit}>Chưa biết ngày nhận · tiền còn lại · đã dùng trả khoản nào</Tag>
    <Source scene={scene}/>
  </>;
}

function OperatingCash({scene,time,assets}: SceneView) {
  const amount=beat(scene,time,'bảy mươi nghìn bảy trăm bốn mươi chín',.25);
  const included=beat(scene,time,'đã trừ tiền lãi thực trả',.48);
  const payable=beat(scene,time,'tăng các khoản phải trả',.64);
  const limit=beat(scene,time,'không thể coi',.84);
  if(time<spoken(scene,'đã trừ tiền lãi thực trả',.48))return <>
    <Eyebrow>TRANG 12 · LƯU CHUYỂN TIỀN TỆ</Eyebrow>
    <EvidenceCrop scene={scene} x={100} y={240} width={1720} height={300} focus={amount}/>
    <Words x={340} y={650} width={1400} size={105} color={C.green} p={amount}>{scene.evidence?.value??'+70.749 tỷ'}</Words>
    <Source scene={scene}/>
  </>;
  if(time>=spoken(scene,'tăng các khoản phải trả',.64))return <>
    <Backdrop scene={scene} time={time} assets={assets} side="right"/>
    <Words x={900} y={150} width={910} size={74}>Tiền thuần không phải<br/>tiền lời bán hàng.</Words>
    <Svg><path d="M950 430H1750V770H950Z" fill={C.navy} stroke={C.green} strokeWidth="3"/><Ink x={1000} y={490} size={35}>TỔNG TIỀN KINH DOANH</Ink><Ink x={1000} y={580} size={37}>Đã trừ lãi thực trả + thuế</Ink><Ink x={1000} y={680} size={37} color={C.gold}>Có điều chỉnh phải trả</Ink></Svg>
    <Source scene={scene}/>
  </>;
  return <>
    <Backdrop scene={scene} time={time} assets={assets} side="left"/>
    <Layer style={{background:'linear-gradient(90deg, rgba(11,23,38,.85), rgba(11,23,38,.3))'}}/>
    <Eyebrow>TRANG 12 · BÁO CÁO DÒNG TIỀN</Eyebrow>
    <Words x={100} y={150} width={1100} size={78}>Kinh doanh thuần</Words>
    <Words x={100} y={265} width={1100} size={122} color={C.green} p={amount}>{scene.evidence?.value??'+70.749 tỷ'}</Words>
    <EvidenceCrop scene={scene} x={940} y={430} width={870} height={210} focus={amount}/>
    <Tag x={340} y={480} width={580} p={included} color={C.paper}>Đã trừ lãi thực trả + thuế</Tag>
    <Svg><g opacity={included}><Stroke d="M345 605H860" color={C.green} p={included} width={8}/><Ink x={345} y={690} size={37}>CÁC KHOẢN ĐÃ TÍNH TRONG TỔNG</Ink></g></Svg>
    <Words x={345} y={735} width={1400} size={37} color={C.gold} p={payable}>Có điều chỉnh khoản phải trả · không phải khoản thu cộng thêm</Words>
    <Tag x={1100} y={790} width={710} color={C.paper} p={limit}>Tiền thuần ≠ tiền lời bán hàng</Tag>
    <Source scene={scene}/>
  </>;
}

function Investing({scene,time,assets}: SceneView) {
  const out=beat(scene,time,'chín mươi ba nghìn',.23);
  const gap=beat(scene,time,'lớn hơn phần kinh doanh bổ sung',.42);
  const funding=beat(scene,time,'huy động vốn',.8);
  if(time<spoken(scene,'lớn hơn phần kinh doanh bổ sung',.42))return <>
    <Eyebrow>TRANG 12 · ĐẦU TƯ THUẦN</Eyebrow>
    <EvidenceCrop scene={scene} x={100} y={250} width={1720} height={300} focus={out}/>
    <Words x={340} y={650} width={1400} size={100} color={C.red} p={out}>{scene.evidence?.value??'≈ −93.000 tỷ'}</Words><Source scene={scene}/>
  </>;
  if(time>=spoken(scene,'huy động vốn',.8)) return <>
    <Backdrop scene={scene} time={time} assets={assets} side="right"/>
    <Words x={930} y={155} width={880} size={76}>Còn phải xem<br/>cửa huy động vốn.</Words>
    <Words x={930} y={630} width={880} size={42}>Vốn vào — đồng thời trả vốn đã vay</Words><Source scene={scene}/>
  </>;
  return <>
    <Eyebrow>TRANG 12 · NHIỀU HOẠT ĐỘNG ĐẦU TƯ</Eyebrow>
    <Words x={100} y={150} width={850} size={72}>Đầu tư lấy ra<br/>nhiều hơn.</Words>
    <EvidenceCrop scene={scene} x={1030} y={180} width={790} height={200} focus={out}/>
    <Words x={1080} y={430} width={740} size={110} color={C.red} p={out}>{scene.evidence?.value??'≈ −93.000 tỷ'}</Words>
    <Svg><g opacity={gap}><Ink x={345} y={570} size={36}>KINH DOANH BỔ SUNG</Ink><Stroke d={`M345 620h${815*70748.727/93033.873}`} p={gap} color={C.green} width={28}/><Ink x={345} y={710} size={36}>ĐẦU TƯ LẤY RA</Ink><Stroke d="M345 755H1160" p={gap} color={C.red} width={28}/><Stroke d={`M${365+815*70748.727/93033.873} 620V755H1140`} p={gap} color={C.gold} width={4}/></g></Svg>
    <Tag x={1230} y={700} p={funding} width={560}>Còn cửa huy động vốn</Tag>
    <Source scene={scene} extra="Dòng đầu tư thuần · không phải chi phí xây một dự án"/>
  </>;
}

function Loans({scene,time,assets}: SceneView) {
  const incoming=beat(scene,time,'tiền thu từ đi vay',.12,.8);
  const repayment=beat(scene,time,'tiền trả gốc vay',.24,.8);
  const net=beat(scene,time,'năm mươi ba nghìn chín trăm lẻ bốn',.44,.6);
  const included=beat(scene,time,'Trả gốc đã nằm trong đó',.72);
  if(time<spoken(scene,'Trả gốc đã nằm trong đó',.72))return <>
    <Eyebrow>TRANG 13 · TỪ CÁC DÒNG VÀO/RA TỚI TỔNG THUẦN</Eyebrow>
    <EvidenceCrop scene={scene} x={100} y={190} width={1720} height={440} focus={0}/>
    <LoanCellHighlight scene={scene} incoming={incoming} repayment={repayment} net={net} x={100} y={190} width={1720} height={440}/>
    <Words x={340} y={700} width={1400} size={net>0?95:52} color={net>0?C.green:C.paper}>{net>0?(scene.evidence?.value??'≈ +53.904 tỷ'):'Có thu từ vay, cũng có trả gốc vay'}</Words>
    <Source scene={scene}/>
  </>;
  return <>
    <Eyebrow>SAU CÁC DÒNG VÀO VÀ RA</Eyebrow>
    <Words x={100} y={155} width={1650} size={76}>Trả gốc đã nằm trong tổng.</Words>
    <Svg><path d="M350 330H1140V730H350Z" fill={C.blue}/><Ink x={410} y={410} size={38}>TÀI CHÍNH THUẦN</Ink><Ink x={410} y={540} size={80} color={C.paper}>{scene.evidence?.value??'≈ +53.904 tỷ'}</Ink><Ink x={410} y={650} size={35}>ĐÃ TÍNH TIỀN TRẢ GỐC</Ink>
      <Ink x={1250} y={500} size={44}>TRỪ GỐC LẦN NỮA?</Ink><Mark x={1490} y={630} size={65} p={included}/></Svg>
    <Words x={350} y={780} width={1400} size={45} color={C.gold}>Một lần chi không trở thành hai lần.</Words>
    <Source scene={scene}/>
  </>;
}
function LoanCellHighlight({scene,incoming,repayment,net,x=1060,y=155,width=760,height=445}:{scene:DocScene;incoming:number;repayment:number;net:number;x?:number;y?:number;width?:number;height?:number}) {
  const e=scene.evidence;if(!e)return null;
  const iw=Math.min(width,height*e.ratio),ih=iw/e.ratio;
  return <svg width={width} height={height} style={{position:'absolute',left:x,top:y}}>{e.boxes.map(([x,y,w,h],i)=>{
    const p=i===0?incoming:i===1?repayment:net;
    return <rect key={i} x={(width-iw)/2+x*iw-4} y={(height-ih)/2+y*ih-4} width={w*iw+8} height={h*ih+8} fill="none" stroke={i===2?C.green:C.red} strokeWidth="4" pathLength={1} strokeDasharray={1} strokeDashoffset={1-p} opacity={p>0?1:0}/>;
  })}</svg>;
}

function Refinance({scene,time,assets}: SceneView) {
  const contractor=beat(scene,time,'trả nhà thầu',.15,.8);
  const loanDue=beat(scene,time,'ngày trả khoản vay mới',.34);
  const received=beat(scene,time,'tiền bán về đúng dự kiến',.48,.9);
  const risk=beat(scene,time,['Nếu về chậm','vốn mới đắt hơn'],.64,.85);
  return <>
    <Backdrop scene={scene} time={time} assets={assets} side="bottom" phrase="trả nhà thầu" fallback={.15} seconds={7}/>
    <Eyebrow>CÙNG CĂN HỘ MINH HỌA · NỐI KHOẢNG CHỜ</Eyebrow>
    <Words x={100} y={150} width={1100} size={76}>Vay để trả nhà thầu.<br/>Chờ tiền của khách.</Words>
    <Svg>
      <Ink x={350} y={450} size={36} color={C.gold}>KHOẢN VAY MỚI</Ink><Arrow x1={355} y1={515} x2={1070} y2={515} p={contractor} color={C.green}/>
      <g opacity={contractor}><Ink x={1110} y={525} size={42}>NHÀ THẦU</Ink><Ink x={1110} y={585} size={37} color={C.green}>ĐÃ THANH TOÁN</Ink></g>
      <g opacity={loanDue}><Stroke d="M1650 420V800" p={loanDue} color={C.red} dashed width={4}/><Ink x={1650} y={390} size={32} anchor="middle">HẠN TRẢ VAY MỚI</Ink></g>
      <g opacity={received}><Stroke d="M360 730H1650" p={received} color={C.paper} width={3}/><circle cx={mix(1300,1740,risk)} cy="730" r="18" fill={C.gold}/><Ink x={mix(1300,1740,risk)} y={800} size={33} anchor="middle" color={C.gold}>{risk>.5?'KHÁCH TRẢ CHẬM':'KHÁCH THANH TOÁN'}</Ink></g>
      <g opacity={risk}><Stroke d="M1650 730H1740" p={risk} color={C.red} width={15}/></g>
    </Svg>
    <Tag x={340} y={610} p={risk} color={C.paper} width={700}>Vốn đắt hơn / khó vay hơn → sức ép tăng</Tag>
    <Illustration scene={scene}/>
  </>;
}

function Recap({scene,time,assets}:SceneView) {
  const incoming=beat(scene,time,'kinh doanh và tài chính thuần bổ sung tiền',.15,.85);
  const outgoing=beat(scene,time,'đầu tư lấy tiền ra',.26,.85);
  const average=beat(scene,time,'bảy mươi lăm phẩy tám',.5);
  const due=beat(scene,time,'ngày phải trả',.85);
  if(time>=spoken(scene,'bảy mươi lăm phẩy tám',.5))return <>
    <Backdrop scene={scene} time={time} assets={assets} side="left"/>
    <Words x={100} y={170} width={1100} size={115} color={C.gold}>75,8 tỷ/ngày</Words>
    <Words x={100} y={350} width={1000} size={57}>Bình quân chi phí lãi vay<br/>+ phí phát hành · 6T2025</Words>
    <Svg><Stroke d="M350 650H1760" p={due} color={C.paper} width={4}/><Ink x={350} y={750} size={45}>NGUỒN TIỀN</Ink><Ink x={1300} y={750} size={45}>NGÀY PHẢI TRẢ</Ink></Svg>
    <Source scene={scene} extra="Dòng tổng hợp không truy từng đồng tới một hóa đơn"/>
  </>;
  return <>
    <Eyebrow>TRỞ LẠI CÂU HỎI MỞ ĐẦU · 6T2025</Eyebrow>
    <Words x={100} y={150} width={1000} size={83}>Tiền đến từ đâu?<br/>Có kịp ngày phải trả?</Words>
    <Svg><g opacity={incoming}><Ink x={345} y={500} size={39}>KINH DOANH + TÀI CHÍNH THUẦN</Ink><Arrow x1={345} y1={560} x2={1130} y2={560} p={incoming} color={C.green}/></g>
      <g opacity={outgoing}><Ink x={1180} y={650} size={39}>ĐẦU TƯ</Ink><Arrow x1={1180} y1={590} x2={1780} y2={590} p={outgoing} color={C.red}/></g>
    </Svg>
    <Words x={345} y={700} width={1000} size={69} color={C.gold} p={average}>75,8 tỷ/ngày: bình quân chi phí</Words>
    <Tag x={1150} y={780} p={due} color={C.paper} width={670}>Nguồn tiền + ngày phải trả</Tag>
    <Source scene={scene} extra="Các dòng tổng hợp không truy từng đồng tới một hóa đơn"/>
  </>;
}
function Outro({scene,time,assets}:SceneView) {
  const period=beat(scene,time,'kỳ nào',.17);
  const measure=beat(scene,time,'chi phí hay tiền đã trả',.26);
  const deadline=beat(scene,time,'nguồn tiền có về kịp hạn',.4);
  const comment=beat(scene,time,'bình luận',.68);
  const farewell=beat(scene,time,'Đèn mình',.86);
  if(time>=spoken(scene,'bình luận',.68))return <>
    <Backdrop scene={scene} time={time} assets={assets} side="right"/>
    <Words x={750} y={220} width={1070} size={78}>{farewell>.5?'Đèn mình vẫn để sáng ở đây.':'Bạn dễ nhầm ở đâu?'}</Words>
    <Words x={750} y={600} width={1030} size={45}>{farewell>.5?'Hẹn bạn ở sự thật tiếp theo.':'Kể mình nghe ở bình luận. Cùng đọc tiếp nhé.'}</Words>
  </>;
  return <>
    <Words x={710} y={145} width={1110} size={76}>{farewell>.5?'Đèn mình vẫn để sáng ở đây.':'Mang theo ba câu hỏi.'}</Words>
    <Words x={820} y={330} width={950} size={60} color={C.gold} p={period}>Kỳ nào?</Words>
    <Words x={820} y={445} width={950} size={54} p={measure}>Chi phí hay tiền đã trả?</Words>
    <Words x={820} y={560} width={950} size={54} p={deadline}>Nguồn tiền có về kịp hạn?</Words>
    <Words x={820} y={745} width={950} size={38} p={comment}>Bạn dễ nhầm ở đâu? Kể mình nghe.</Words>
    <Svg><Stroke d="M740 330V790" color={C.gold} p={comment} width={5}/></Svg>
  </>;
}

export function DocumentaryScene({scene,time,assets}:{scene:DocScene;time:number;assets?:Record<string,Asset>}) {
  const props={scene,time:Math.max(0,time),assets};
  if(['n02','n05','n07','n08','n09','n10','n17'].includes(scene.id)) return <HybridMechanism {...props}/>;
  const modes:Record<string,(props:SceneView)=>ReactNode>={
    hero:Hero,context:Context,evidence:ReportRead,average:Average,'expense-vs-payment':ExpensePayment,
    'interest-fees':InterestFees,profit:Profit,'profit-source':ProfitSource,receivable:Receivable,
    'operating-cash':OperatingCash,payables:Payables,advance:Advance,investing:Investing,loans:Loans,
    timing:Timing,refinance:Refinance,recap:Recap,outro:Outro,
  };
  const draw=modes[scene.kind];
  if(!draw)throw new Error(`DocumentaryScene: unsupported kind ${scene.kind} (${scene.id})`);
  return <Frame>{draw(props)}</Frame>;
}
