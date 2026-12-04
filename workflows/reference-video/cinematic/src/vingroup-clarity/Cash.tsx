import {A,Account,Building,C,Check,Doc,Flow,Receipt,Text,clock} from './common';
import type {Scene} from './common';
export function Cash({s,time}:{s:Scene;time:number}){
 const q=clock(s,time),p=q.p;
 if(s.id==='u17')return <>
  <Doc name="cfo.png" x={50} y={30} w={1360} h={130} label="Bản gốc · dòng tiền kinh doanh thuần · triệu VND · trái: 6T2025" highlight/>
  <A p={p('dương khoảng')}><Account x={120} y={300} label="TIỀN KINH DOANH THUẦN" fill={.75} balance="≈ +70.749 TỶ"/></A>
  <A p={p('đã trừ')}><Receipt x={650} y={270} title="LÃI THỰC TRẢ" stamp="ĐÃ TRỪ" color={C.teal} w={310} h={235}/><Receipt x={1100} y={270} title="THUẾ ĐÃ NỘP" stamp="ĐÃ TRỪ" color={C.teal} w={310} h={235}/><Check x={805} y={560} p={p('đã trừ')}/><Check x={1255} y={560} p={p('thuế đã nộp')}/></A>
  <A p={p('Không được')}><Text x={1020} y={630} size={35} color={C.red}>GIỮ NGUYÊN SỐ THUẦN · KHÔNG TRỪ LẦN HAI</Text></A>
 </>;
 if(s.id==='u18')return <>
  <Text x={750} y={45} size={34}>TIỀN TRONG KỲ CÒN THAY ĐỔI VÌ NGHĨA VỤ THANH TOÁN</Text>
  <A p={p('tăng các khoản phải trả')}><Receipt x={80} y={155} title="CÁC KHOẢN PHẢI TRẢ" stamp="NGHĨA VỤ VẪN CÒN" w={385} h={315}/><Receipt x={110} y={175} title="THÊM KHOẢN PHẢI TRẢ" w={355} h={255}/></A>
  <A p={p('sáu mươi lăm nghìn')}><Text x={800} y={235} size={67} color={C.blue}>&gt; 65.000 TỶ</Text><Text x={800} y={300} size={28}>ĐIỀU CHỈNH TRONG DÒNG TIỀN</Text></A>
  <Account x={1110} y={220} label="TIỀN THUẦN" fill={.6}/>
  <Flow x1={495} y1={420} x2={1070} y2={420} p={p('biến động nghĩa vụ thanh toán',1.4)} cash={false} color={C.blue}/>
  <A p={p('chưa nói')}><Text x={780} y={565} size={34} color={C.red}>KHÔNG PHẢI LỢI NHUẬN BÁN HÀNG</Text><Text x={780} y={620} size={27} color={C.muted}>Chưa cho biết hạn từng khoản hoặc bằng chứng trả chậm</Text></A>
 </>;
 if(s.id==='u19'){
  const paid=p('nhận tiền trước',1.4),build=p('công trình vẫn phải giao',2),invoice=p('hóa đơn vẫn phải thanh toán');
  return <>
   <Text x={750} y={30} size={29} color={C.muted}>MÔ HÌNH NHẬN TIỀN TRƯỚC</Text>
   <Receipt x={35} y={180} title="NGƯỜI MUA ỨNG TRƯỚC" color={C.blue} w={350} h={240}/>
   <Flow x1={400} y1={290} x2={585} y2={290} p={paid}/>
   <Account x={620} y={190} label="TÀI KHOẢN DỰ ÁN" fill={.2+.6*paid}/>
   <A p={p('công trình vẫn phải giao')}><Building x={1100} y={445} p={.25+.75*build} label=""/></A>
   <A p={p('công trình vẫn phải giao')}><Text x={1225} y={95} size={31}>VẪN PHẢI GIAO</Text></A><A p={invoice}><Receipt x={970} y={480} title="HÓA ĐƠN PHẢI TRẢ" stamp="NGHĨA VỤ NGÀY MAI" w={440} h={150}/></A>
   <A p={p('nghĩa vụ ngày mai')}><Text x={500} y={590} size={42} color={C.red}>NHẬN TIỀN ≠ HẾT NGHĨA VỤ</Text></A>
  </>;
 }
 const out=p('âm khoảng',1.6),gap=p('chưa đủ');
 return <>
  <Text x={750} y={40} size={32}>ĐẶT DÒNG TIỀN KINH DOANH CẠNH DÒNG TIỀN ĐẦU TƯ</Text>
  <rect x={125} y={300-160} width={310} height={160} fill={C.teal}/><Text x={280} y={365} size={31}>KINH DOANH THUẦN +</Text>
  <A p={out}><rect x={640} y={300} width={310} height={210*out} fill={C.red}/><Text x={795} y={100} size={54} color={C.red}>≈ −93.000 TỶ</Text><Text x={795} y={155} size={29}>ĐẦU TƯ THUẦN</Text></A>
  <path d="M70 300H1035" stroke={C.ink} strokeWidth={3}/>
  <A p={gap}><Text x={1215} y={260} size={75} color={C.blue}>?</Text><Text x={1215} y={340} size={34}>NGUỒN BÙ VÀO?</Text><Flow x1={1070} y1={450} x2={1390} y2={450} p={p('huy động vốn')} color={C.blue} cash={false}/></A>
  <A p={p('nhiều hoạt động đầu tư')}><Text x={520} y={610} size={30} color={C.muted}>Gồm nhiều hoạt động đầu tư · không chỉ xây một nhà máy</Text></A>
 </>;
}
