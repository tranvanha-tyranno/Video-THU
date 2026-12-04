import {A,Account,Building,C,Check,Doc,Flow,Photo,Receipt,Text,Token,clock,lerp} from './common';
import type {Scene} from './common';
export function Risk({s,time}:{s:Scene;time:number}){
 const q=clock(s,time),p=q.p;
 if(s.id==='u25'){
  const delay=p('Một bên lùi',1.8),x=lerp(900,1350,delay);
  return <>
   <Building x={35} y={420} w={210} p={1} label="CÙNG MỘT DỰ ÁN"/>
   <Text x={850} y={45} size={35}>BÁN → GIAO → THU TIỀN</Text>
   <path d="M400 210H1450M400 435H1450" stroke={C.line} strokeWidth={5}/>
   <Text x={450} y={175} size={27}>BÁN</Text><Text x={675} y={175} size={27}>GIAO</Text>
   <A p={p('thu được tiền')}><Token x={x} y={210} r={30}/><Text x={x} y={150} size={30} color={C.teal}>THU TIỀN</Text></A>
   <A p={p('Lịch kia')}><path d="M1100 270V465" stroke={C.red} strokeWidth={4} strokeDasharray="9 7"/><Receipt x={970} y={335} title="LÃI / GỐC ĐẾN HẠN" color={C.red} w={360} h={180}/></A>
   <A p={delay}><path d={`M1100 275H${Math.max(1100,x)}`} stroke={C.red} strokeWidth={7}/><Text x={1250} y={320} size={28} color={C.red}>HẠN TRẢ GIỮ NGUYÊN</Text></A>
   <A p={p('tiền dự phòng')}><Text x={750} y={605} size={30}>DỰ PHÒNG · THU XẾP VỐN KHÁC · THƯƠNG LƯỢNG LẠI</Text></A>
  </>;
 }
 if(s.id==='u26'){
  const renew=p('Tái cấp vốn',1.5),risk=p('vốn mới đắt hơn',2.5);
  return <>
   <Text x={750} y={35} size={29} color={C.muted}>KỊCH BẢN TÁI CẤP VỐN CÓ ĐIỀU KIỆN</Text>
   <Receipt x={45} y={170} title="HỢP ĐỒNG CŨ" stamp={renew>.85?'ĐÃ THU XẾP':'SẮP ĐẾN HẠN'} color={C.red} w={340} h={280}/>
   <A p={renew}><Receipt x={590} y={90} title="HỢP ĐỒNG MỚI" stamp="CÓ THỂ KÉO DÀI KỲ HẠN" color={C.blue} w={400} h={240}/><Flow x1={560} y1={275} x2={415} y2={275} p={renew}/></A>
   <Account x={1100} y={180} label="KHOẢNG ĐỆM" fill={.8-.65*risk}/>
   <A p={p('vốn mới đắt hơn')}><Text x={785} y={420} size={29} color={C.red}>CHI PHÍ VỐN ↑</Text></A>
   <A p={p('khó vay hơn')}><Text x={785} y={475} size={29} color={C.red}>KHÓ VAY HƠN</Text></A>
   <A p={p('tiền bán hàng về chậm')}><Text x={785} y={530} size={29} color={C.red}>TIỀN BÁN HÀNG VỀ CHẬM</Text></A>
   <A p={p('khoảng đệm sẽ mỏng đi')}><Text x={1130} y={610} size={38} color={C.red}>ĐỆM MỎNG ĐI</Text></A>
  </>;
 }
 if(s.id==='u28')return <>
  <Receipt x={100} y={130} title="6 THÁNG ĐẦU 2025" stamp="KỲ ĐANG GIẢI THÍCH" color={C.blue} w={440} h={340}/>
  <A p={p('báo cáo quý ba')}><Receipt x={970} y={130} title="QUÝ III / 2026" stamp="CHƯA SOÁT XÉT" color={C.teal} w={440} h={340}/><Flow x1={575} y1={295} x2={930} y2={295} p={p('báo cáo quý ba',1.6)} color={C.blue} cash={false}/></A>
  <A p={p('đọc lại kỳ mới')}><Text x={750} y={570} size={42}>KỲ · TÊN CHỈ TIÊU · TÌNH TRẠNG SOÁT XÉT</Text><Text x={750} y={630} size={27} color={C.red}>Không lấy số cũ nhân lên thành dự báo hôm nay</Text></A>
 </>;
 if(s.id==='u29')return <>
  <Receipt x={45} y={145} title="CHI PHÍ GHI NHẬN" amount="≈ 75,8 TỶ / NGÀY" stamp="6T2025 · LÃI VAY + PHÍ" color={C.red} w={410} h={330}/>
  <Account x={1015} y={200} label="XOAY TIỀN THEO KỲ" fill={.5}/>
  <A p={p('tiền kinh doanh thuần')}><Flow x1={650} y1={170} x2={985} y2={270} p={p('tiền kinh doanh thuần',1.0)} color={C.teal}/><Text x={740} y={135} size={28} color={C.teal}>KINH DOANH +</Text></A>
  <A p={p('đầu tư thuần âm')}><Flow x1={985} y1={335} x2={650} y2={335} p={p('đầu tư thuần âm',1.0)} color={C.red}/><Text x={750} y={390} size={28} color={C.red}>ĐẦU TƯ −</Text></A>
  <A p={p('hoạt động tài chính')}><Flow x1={650} y1={510} x2={985} y2={405} p={p('hoạt động tài chính',1.0)} color={C.blue}/><Text x={750} y={570} size={28} color={C.blue}>TÀI CHÍNH +</Text></A>
  <A p={p('hai lịch')}><Text x={750} y={640} size={35}>QUY MÔ CHI PHÍ ≠ KẾT LUẬN KHẢ NĂNG TRẢ NỢ</Text></A>
 </>;
 if(s.id==='u30'){
  const phrases=['Một:','Hai:','Ba:'],titles=['DÒNG NÀO, KỲ NÀO?','LỢI NHUẬN TỪ ĐÂU, TIỀN VỀ TỪ ĐÂU?','TIỀN VỀ CÓ KỊP NGHĨA VỤ ĐẾN HẠN?'];
  return <>{phrases.map((phrase,i)=><A key={i} p={p(phrase)}><circle cx={110} cy={125+i*180} r={35} fill={i===2?C.red:C.blue}/><Text x={110} y={137+i*180} size={34} color={C.white}>{String(i+1)}</Text><Text x={210} y={137+i*180} size={40} anchor="start">{titles[i]}</Text><Check x={1400} y={125+i*180} p={p(phrase,.8,.5)}/></A>)}</>;
 }
 return <>
  <Photo name="central-park.jpg" x={45} y={90} w={625} h={390} label="Vinhomes Central Park · ảnh chụp có nguồn"/>
  <Doc name="results-page.png" x={850} y={115} w={220} h={340}/><Doc name="cash-page.png" x={1190} y={115} w={220} h={340}/>
  <Text x={960} y={515} size={28}>NGUỒN LỢI NHUẬN</Text><Text x={1300} y={515} size={28}>LỊCH / NGUỒN TIỀN</Text>
  <A p={p('đăng ký')}><Text x={750} y={610} size={43} color={C.blue}>CÙNG MỞ NHỮNG BÁO CÁO KHÁC</Text></A>
 </>;
}
