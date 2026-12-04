import {A,Account,Building,C,Calendar,Cross,Doc,Flow,Receipt,Text,clock} from './common';
import type {Scene} from './common';
export function Cost({s,time}:{s:Scene;time:number}){
 const q=clock(s,time),p=q.p;
 if(s.id==='u05')return <>
  <Doc name="expense.png" x={50} y={35} w={1370} h={155} label="Bản gốc: triệu VND · cột trái 6T2025 · cột phải 6T2024" highlight/>
  <A p={p('mười ba nghìn')}><Text x={390} y={340} size={68} color={C.red}>≈ 13.717 TỶ</Text><Text x={390} y={405} size={30}>LÃI VAY + PHÍ PHÁT HÀNH</Text></A>
  <A p={p('Chia cho')}><Text x={810} y={340} size={85}>÷</Text><Text x={1140} y={340} size={85}>181</Text><Text x={1140} y={405} size={32}>NGÀY TRONG KỲ</Text></A>
  <A p={p('bảy mươi lăm phẩy tám')}><path d="M180 465H1320" stroke={C.line} strokeWidth={3}/><Text x={750} y={575} size={78} color={C.red}>≈ 75,8 TỶ / NGÀY</Text></A>
 </>;
 if(s.id==='u06')return <>
  <Text x={750} y={45} size={32}>CÙNG MỘT TỔNG CHI PHÍ, TÁCH ĐÚNG HAI PHẦN</Text>
  <rect x={90} y={145} width={1060} height={120} fill={C.line}/><g opacity={1-p('riêng lãi vay')}><Text x={620} y={220} size={40}>LÃI VAY + PHÍ PHÁT HÀNH</Text></g>
  <A p={p('riêng lãi vay')}><rect x={90} y={145} width={1060*.9223} height={120} fill={C.gold}/><Text x={570} y={222} size={56}>≈ 12.650 TỶ</Text><Text x={570} y={320} size={32}>LÃI VAY</Text></A>
  <A p={p('phí phát hành')}><g transform={`translate(${260*p('Chỉ lấy lãi vay')} 0)`}><rect x={90+1060*.9223} y={145} width={1060*.0777} height={120} fill={C.red}/><Text x={1200} y={320} size={33} color={C.red}>&gt; 1.000 TỶ</Text><Text x={1200} y={365} size={25} color={C.red}>PHÍ PHÁT HÀNH</Text></g></A>
  <A p={p('Chỉ lấy lãi vay')}><path d="M220 425H1060" stroke={C.line} strokeWidth={3}/><Text x={640} y={510} size={35}>LẤY RIÊNG LÃI VAY ÷ 181 NGÀY</Text></A>
  <A p={p('sáu mươi chín phẩy chín')}><Text x={640} y={600} size={72} color={C.blue}>≈ 69,9 TỶ / NGÀY</Text></A>
 </>;
 if(s.id==='u07')return <>
  <Text x={750} y={40} size={35}>HAI VIỆC KHÁC NHAU: GHI CHI PHÍ VÀ TRẢ TIỀN</Text>
  <Calendar x={90} y={135} title="GHI CHI PHÍ" status="Phân bổ trong kỳ" color={C.red}/>
  {[0,1,2,3,4,5,6].map(i=><g key={i} opacity={p('chia đều chi phí',1.7,i*.1)}><rect x={115+i*42} y={220} width={22} height={22} rx={3} fill={C.red}/></g>)}
  <A p={p('theo hợp đồng')}><Receipt x={590} y={135} title="HỢP ĐỒNG VAY" stamp="KỲ TRẢ TIỀN" color={C.blue} h={270}/><Calendar x={1080} y={135} title="CHUYỂN TIỀN" status="Đúng kỳ hợp đồng" color={C.gold}/></A>
  <Flow x1={885} y1={275} x2={1050} y2={275} p={p('có kỳ trả một khoản lớn',1.1)}/>
  <A p={p('lịch ghi chi phí')}><Text x={750} y={545} size={52} color={C.red}>KHÔNG PHẢI SÁNG NÀO CŨNG TRỪ ĐỀU</Text><Text x={750} y={605} size={27} color={C.muted}>Sơ đồ nguyên lý, không phải ngày trả thực tế của Vingroup</Text></A>
 </>;
 if(s.id==='u08')return <>
  <Doc name="paid.png" x={60} y={40} w={1360} h={145} label="Báo cáo dòng tiền · triệu VND · trái: 6T2025, phải: 6T2024" highlight/>
  <A p={p('tiền lãi vay đã trả')}><Account x={120} y={320} label="TÀI KHOẢN" fill={1-p('đã thanh toán')*.65}/><Receipt x={1040} y={290} title="LÃI ĐÃ TRẢ" amount="≈ 12.085 TỶ" stamp="ĐÃ THANH TOÁN" color={C.gold} w={350} h={270}/><Flow x1={475} y1={405} x2={1010} y2={405} p={p('khoảng mười hai nghìn',1.6)}/></A>
  <A p={p('sáu mươi sáu phẩy tám')}><Text x={750} y={320} size={65} color={C.blue}>≈ 66,8 TỶ / NGÀY</Text></A>
  <A p={p('khác cả phạm vi')}><Text x={750} y={630} size={31}>LÃI ĐÃ TRẢ ≠ CHI PHÍ LÃI VAY KÈM PHÍ PHÁT HÀNH</Text></A>
 </>;
 if(s.id==='u09')return <>
  <Text x={750} y={30} size={29} color={C.muted}>VÍ DỤ GIẢ ĐỊNH</Text>
  <Calendar x={70} y={100} title="THÁNG SÁU" status="Ghi chi phí" color={C.red}/>
  <A p={p('tháng sáu')}><Receipt x={95} y={410} title="LÃI THÁNG SÁU" stamp="ĐÃ GHI NHẬN" h={170}/></A>
  <A p={p('tháng bảy')}><Calendar x={1050} y={100} title="THÁNG BẢY" status="Đến kỳ trả tiền" color={C.gold}/></A>
  <Account x={580} y={250} label="TÀI KHOẢN" fill={.75-.45*p('Ví dụ này',1.2)}/>
  <Flow x1={920} y1={405} x2={1080} y2={460} p={p('Ví dụ này',1.2)}/>
  <A p={p('Ví dụ này',.7,.8)}><Receipt x={1080} y={410} title="CÙNG KHOẢN LÃI" stamp="ĐÃ THANH TOÁN" color={C.gold} h={170}/></A>
  <A p={p('còn phải đối chiếu')}><Text x={735} y={625} size={31}>GHI NHẬN TRƯỚC · CHUYỂN TIỀN SAU</Text></A>
 </>;
 // Borrowing cost is capitalized into work in progress, not erased.
 const alloc=p('được cộng vào',2.0),recognized=p('vốn hóa');
 return <>
  <Text x={750} y={35} size={33}>CHI PHÍ VAY ĐI VÀO ĐÂU?</Text>
  <Receipt x={70} y={145} title="CHI PHÍ VAY" color={C.red} h={270}/>
  <Building x={620} y={470} label="TÀI SẢN ĐANG LÀM" p={.25+.75*alloc}/>
  <Flow x1={380} y1={290} x2={600} y2={290} p={alloc} color={C.blue} cash={false} label="CỘNG VÀO GIÁ TRỊ"/>
  <A p={recognized}><Receipt x={1080} y={145} title="TÀI SẢN DỞ DANG" amount="≈ 1.153 TỶ" stamp="ĐƯỢC VỐN HÓA" color={C.blue} w={340} h={300}/></A>
  <A p={p('không biến thành miễn phí')}><Cross x={238} y={510}/><Text x={750} y={610} size={39}>VỐN HÓA KHÔNG LÀM KHOẢN VAY BIẾN MẤT</Text></A>
 </>;
}
