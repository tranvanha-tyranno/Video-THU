import {A,Account,C,Check,Cross,Doc,Flow,Receipt,Text,clock,lerp} from './common';
import type {Scene} from './common';
export function Profit({s,time}:{s:Scene;time:number}){
 const q=clock(s,time),p=q.p;
 if(s.id==='u11')return <>
  <Doc name="results-page.png" x={35} y={45} w={450} h={490} label="BCTC hợp nhất soát xét 6T2025"/>
  <A p={p('lãi sau thuế')}><Text x={1030} y={135} size={34}>LỢI NHUẬN SAU THUẾ</Text><Text x={1030} y={230} size={73} color={C.blue}>≈ 4.540 TỶ</Text></A>
  <A p={p('Chi phí lãi vay đã tham gia')}><Receipt x={605} y={310} title="CHI PHÍ LÃI VAY" stamp="ĐÃ TÍNH TRONG KẾT QUẢ" color={C.red} w={365} h={220}/><Check x={1040} y={420} p={p('đã tham gia')}/></A>
  <A p={p('không trừ thêm')}><Receipt x={1120} y={330} title="TRỪ THÊM LẦN NỮA" h={200} w={330}/><Cross x={1280} y={430}/></A>
  <Text x={970} y={610} size={33} color={C.muted}>TÌM NGUỒN TẠO RA LỢI NHUẬN</Text>
 </>;
 if(s.id==='u12')return <>
  <Text x={750} y={35} size={30} color={C.muted}>SỐ HỢP NHẤT · HOẠT ĐỘNG THUẦN ĐÃ GỒM THU NHẬP / CHI PHÍ TÀI CHÍNH</Text>
  <path d="M170 365H1350" stroke={C.ink} strokeWidth={3}/><Text x={1350} y={405} anchor="end" size={23} color={C.muted}>MỐC 0</Text>
  <A p={p('âm khoảng')}><Text x={405} y={115} size={31}>HOẠT ĐỘNG KD THUẦN</Text><rect x={285} y={365} width={240} height={90*p('âm khoảng',1.0)} fill={C.red}/><Text x={405} y={530} size={57} color={C.red}>≈ −9.006 TỶ</Text></A>
  <A p={p('lợi nhuận khác')}><Text x={1100} y={115} size={31}>LỢI NHUẬN KHÁC</Text><rect x={980} y={365-202*p('lợi nhuận khác',1.0)} width={240} height={202*p('lợi nhuận khác',1.0)} fill={C.gold}/><Text x={1100} y={530} size={57} color={C.blue}>&gt; 20.000 TỶ</Text></A>
  <A p={p('Khoản nào')}><Text x={750} y={610} size={44}>MỞ THUYẾT MINH ĐỂ TÌM NGUỒN</Text></A>
 </>;
 if(s.id==='u13')return <>
  <Doc name="support.png" x={15} y={20} w={720} h={535} label="Thuyết minh 34 · đơn vị gốc: triệu VND" highlight/>
  <A p={p('thu nhập từ tài trợ')}><Text x={1100} y={75} size={36}>THU NHẬP TỪ TÀI TRỢ</Text><Text x={1100} y={155} size={68} color={C.blue}>&gt; 23.000 TỶ</Text></A>
  <A p={p('Chủ tịch Hội đồng Quản trị')}><Receipt x={805} y={230} title="CHỦ TỊCH HĐQT" color={C.blue} w={275} h={205}/></A>
  <Flow x1={1095} y1={330} x2={1160} y2={330} p={p('cho công ty VinFast',1)} cash={false} color={C.blue}/>
  <A p={p('cho công ty VinFast')}><Receipt x={1175} y={230} title="VINFAST" color={C.blue} w={285} h={205} stamp="HỖ TRỢ KHÔNG HOÀN LẠI"/></A>
  <A p={p('chủ yếu gồm')}><Text x={1110} y={490} size={25} color={C.muted}>Báo cáo dùng từ “CHỦ YẾU”</Text></A>
  <A p={p('không phải tiền khách')}><Text x={1050} y={590} size={37} color={C.red}>KHÁC TIỀN KHÁCH MUA XE</Text></A>
 </>;
 if(s.id==='u14')return <>
  <Receipt x={70} y={105} title="NGUỒN LỢI NHUẬN" stamp="ĐÃ GHI NHẬN" color={C.blue} h={310} w={365}/>
  <A p={p('lợi nhuận được ghi nhận')}><Check x={252} y={480}/></A>
  <A p={p('đã nhận tiền lúc nào')}><Account x={1050} y={135} label="TIỀN THỰC CÓ" question fill={.4}/><Text x={760} y={195} size={55} color={C.red}>≠</Text></A>
  <A p={p('đã nhận tiền lúc nào')}><Text x={1210} y={460} size={30} color={C.red}>NHẬN LÚC NÀO?</Text></A>
  <A p={p('cuối kỳ còn bao nhiêu')}><Text x={1210} y={515} size={30} color={C.red}>CUỐI KỲ CÒN BAO NHIÊU?</Text></A>
  <A p={p('đã dùng vào đâu')}><Text x={1210} y={570} size={30} color={C.red}>ĐÃ DÙNG VÀO ĐÂU?</Text></A>
  <A p={p('hai câu hỏi')}><Text x={540} y={605} size={32}>LỢI NHUẬN ≠ THỜI ĐIỂM NHẬN TIỀN</Text></A>
 </>;
 // A sale on credit creates an amount due, not cash already in the account.
 const sale=p('bán chịu',1.1),due=p('hóa đơn đến trước',1.1);
 return <>
  <A p={p('Chị Tằn')}><Text x={750} y={40} size={40}>“CÓ LÃI MÀ THIẾU TIỀN ĐƯỢC À?”</Text></A>
  <Receipt x={35} y={160} title="HÀNG ĐÃ BÁN" stamp={sale>.8?'BÁN CHỊU':'LỢI NHUẬN TRÊN SỔ'} color={C.blue} w={330} h={270}/>
  <A p={sale}><Receipt x={550} y={160} title="KHÁCH CÒN PHẢI TRẢ" stamp="CHƯA THU TIỀN" color={C.blue} w={370} h={270}/><Flow x1={385} y1={285} x2={520} y2={285} p={sale} cash={false} color={C.blue}/></A>
  <Account x={1100} y={185} label="TÀI KHOẢN" question fill={.25}/>
  <g opacity={due} transform={`translate(0 ${lerp(100,0,due)})`}><Receipt x={990} y={395} title="HÓA ĐƠN ĐẾN HẠN" stamp="PHẢI THANH TOÁN" w={440} h={185}/></g>
  <A p={p('báo cáo dòng tiền')}><Text x={520} y={590} size={34} color={C.red}>HÓA ĐƠN ĐẾN TRƯỚC TIỀN KHÁCH TRẢ</Text></A>
 </>;
}
