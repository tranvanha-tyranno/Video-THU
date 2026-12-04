import {A,Account,Building,C,Check,Cross,Doc,Flow,Photo,Receipt,Text,clock,lerp} from './common';
import type {Scene} from './common';
export function Intro({s,time}:{s:Scene;time:number}){
 const q=clock(s,time),p=q.p;
 if(s.id==='u01')return <>
  <Text x={750} y={45} size={30} color={C.muted}>6 THÁNG ĐẦU 2025 · LÃI VAY + PHÍ PHÁT HÀNH</Text>
  <Doc name="expense.png" x={35} y={130} w={720} h={140}/>
  <A p={p('mỗi ngày')}><Text x={1130} y={190} size={86} color={C.red}>GẦN 76 TỶ</Text><Text x={1130} y={251} size={32}>BÌNH QUÂN / NGÀY</Text></A>
  <A p={p('Nhưng tiền')}><Receipt x={105} y={420} title="CHI PHÍ TRÊN SỔ" h={205} w={350}/><Account x={1040} y={415} label="TIỀN PHẢI TRẢ" fill={.5}/><Flow x1={500} y1={510} x2={970} y2={510} p={p('tiền không rời tài khoản')} color={C.line} cash={false}/><Cross x={735} y={510} p={p('theo phép chia ấy')}/></A>
  <A p={p('Một bên là lịch tiền về')}><Text x={750} y={325} size={37}>CHI PHÍ BÌNH QUÂN ≠ LỊCH CHUYỂN TIỀN</Text></A>
 </>;
 if(s.id==='u02')return <>
  <Photo name="times-city.jpg" x={25} y={70} w={665} h={395} label="Times City · ảnh chụp có nguồn"/>
  <A p={p('tòa nhà có giá trị')}><Building x={785} y={465} w={185} label="TÀI SẢN"/><Account x={1110} y={260} label="TÀI KHOẢN" question fill={.35}/><Flow x1={980} y1={365} x2={1090} y2={365} p={p('không tự biến thành tiền')} color={C.line} cash={false}/><Cross x={1040} y={415} p={p('không tự biến thành tiền')}/></A>
  <A p={p('Tiền phải về đúng lúc')}><Receipt x={lerp(845,880,p('Tiền phải về đúng lúc'))} y={55} w={265} h={130} title="ĐÚNG NGÀY HẸN" color={C.red}/><Text x={790} y={585} size={42}>CÓ TÀI SẢN → VẪN CẦN ĐÚNG NGUỒN, ĐÚNG LÚC</Text></A>
 </>;
 if(s.id==='u03')return <>
  <Text x={790} y={100} size={67} color={C.ink}>MỞ BÁO CÁO, LẦN THEO DÒNG TIỀN</Text>
  <Doc name="results-page.png" x={85} y={190} w={440} h={370}/>
  <A p={p('tổng hợp từ nhiều nguồn')}><Receipt x={660} y={230} title="NGUỒN GỐC" stamp="ĐỐI CHIẾU" color={C.blue}/><Flow x1={545} y1={360} x2={630} y2={360} p={p('tổng hợp từ nhiều nguồn')} cash={false} color={C.blue}/></A>
  <A p={p('chia sẻ góc nhìn')}><Text x={1190} y={330} size={37}>TÌM HIỂU CƠ CHẾ</Text><Text x={1190} y={395} size={27} color={C.muted}>Không khuyến nghị mua bán</Text><Check x={1190} y={480} p={p('Mình bắt đầu nhé')}/></A>
 </>;
 return <>
  <A p={p('con số bình quân')}><Text x={750} y={90} size={70} color={C.blue}>6 THÁNG ĐẦU NĂM 2025</Text><Text x={750} y={150} size={32}>BẢN HỢP NHẤT ĐÃ SOÁT XÉT</Text></A>
  <A p={p('công ty mẹ')}><Receipt x={110} y={250} title="CÔNG TY MẸ" color={C.blue} h={215}/></A>
  <A p={p('các công ty con')}><Receipt x={615} y={250} title="CÔNG TY CON" color={C.blue} h={215}/></A>
  <Flow x1={420} y1={340} x2={585} y2={340} p={p('phạm vi báo cáo')} color={C.blue} cash={false}/>
  <A p={p('đã loại trừ')}><Cross x={505} y={340}/><Text x={505} y={535} size={27} color={C.red}>LOẠI TRỪ GIAO DỊCH NỘI BỘ</Text></A>
  <A p={p('không riêng')}><Receipt x={1100} y={250} title="BÁO CÁO NHÓM" stamp="HỢP NHẤT" color={C.teal} h={215}/><Flow x1={915} y1={340} x2={1070} y2={340} p={p('không riêng')} color={C.teal} cash={false}/></A>
 </>;
}
