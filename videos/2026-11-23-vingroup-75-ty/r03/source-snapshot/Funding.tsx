import {A,Account,C,Check,Cross,Flow,Receipt,Text,clock,lerp} from './common';
import type {Scene} from './common';
export function Funding({s,time}:{s:Scene;time:number}){
 const q=clock(s,time),p=q.p;
 if(s.id==='u21')return <>
  <Text x={220} y={55} size={34}>NGUỒN VAY</Text><Text x={1260} y={55} size={34}>DOANH NGHIỆP</Text>
  <Receipt x={40} y={200} title="VAY / TRẢ GỐC" color={C.blue} w={350} h={270}/><Account x={1100} y={215} label="TÀI KHOẢN" fill={.25+.65*p('thu từ đi vay')-.35*p('trả nợ gốc')}/>
  <A p={p('thu từ đi vay')}><Text x={750} y={150} size={48} color={C.blue}>VAY MỚI ≈ 130.467 TỶ</Text><Flow x1={425} y1={240} x2={1060} y2={240} p={p('thu từ đi vay',2.1)}/></A>
  <A p={p('trả nợ gốc')}><Text x={750} y={450} size={46} color={C.red}>TRẢ GỐC ≈ 78.158 TỶ</Text><Flow x1={1060} y1={355} x2={425} y2={355} p={p('trả nợ gốc',1.7)} color={C.red}/></A>
  <A p={p('Chênh riêng')}><path d="M450 505H1040" stroke={C.line} strokeWidth={3}/><Text x={750} y={590} size={54} color={C.blue}>CHÊNH HAI DÒNG: +52.309 TỶ</Text><Text x={750} y={640} size={24} color={C.muted}>Chỉ hai dòng vay mới / trả gốc, không phải toàn bộ dòng tài chính</Text></A>
 </>;
 if(s.id==='u22'){
  const receive=p('số dư tiền tăng',1.4),obligation=p('đồng thời tạo thêm hạn trả');
  return <>
   <Text x={750} y={45} size={39}>MỘT KHOẢN VAY MỚI TẠO RA HAI THAY ĐỔI</Text>
   <Receipt x={45} y={180} title="HỢP ĐỒNG VAY MỚI" color={C.blue} w={350} h={270}/>
   <A p={receive}><Account x={650} y={120} label="TIỀN HÔM NAY" fill={.2+.6*receive}/><Flow x1={425} y1={270} x2={620} y2={240} p={receive}/></A>
   <A p={obligation}><Receipt x={1100} y={230} title="HẠN TRẢ MỚI" stamp="LÃI + GỐC" color={C.red} w={340} h={270}/><Flow x1={425} y1={390} x2={1070} y2={390} p={obligation} cash={false} color={C.red}/></A>
   <A p={p('chưa chỉ ra')}><Text x={750} y={585} size={36} color={C.muted}>BẢNG TỔNG HỢP CHƯA TRUY TỪNG KHOẢN VAY TỚI DỰ ÁN</Text></A>
  </>;
 }
 if(s.id==='u23'){
  const values=[42582.366,113331.093,20297.220,74200.931,74759.825];
  const names=['ĐẦU KỲ','KINH DOANH','ĐẦU TƯ','TÀI CHÍNH','TỶ GIÁ'];
  const phrases=['Tiền ban đầu','Kinh doanh bổ sung','đầu tư lấy ra','tài chính bổ sung','điều chỉnh tỷ giá'];
  const end=p('Cuối kỳ');
  return <>
   <Text x={750} y={35} size={35}>THEO CÙNG MỘT SỐ DƯ, TỪ ĐẦU ĐẾN CUỐI KỲ</Text>
   <path d="M80 470H1440" stroke={C.ink} strokeWidth={3}/>
   {values.map((v,i)=>{
    const t=p(phrases[i],1.0),x=120+i*265,prior=i?values[i-1]:0;
    const a=470-prior*.0027,b=470-v*.0027;
    return <g key={i} opacity={t}>
     <rect x={x} y={Math.min(a,lerp(a,b,t))} width={150} height={Math.max(3,Math.abs(b-a)*t)} fill={i===2?C.red:i===0?C.blue:C.teal}/>
     {i<4&&<path d={`M${x+150} ${b}h115`} stroke={C.muted} strokeWidth={2} strokeDasharray="5 6"/>}
     <Text x={x+75} y={525} size={27}>{names[i]}</Text>
     {i===0&&<Text x={x+75} y={b-35} size={39} color={C.blue}>≈ 42.600 TỶ</Text>}
    </g>;
   })}
   <A p={end}><Text x={1300} y={190} size={52} color={C.blue}>≈ 74.800 TỶ</Text><Text x={1300} y={245} size={29}>CUỐI KỲ</Text><Check x={1300} y={600} p={end}/></A>
   <Text x={650} y={620} size={27} color={C.muted}>Cây cầu số dư · tiền và tương đương tiền · tỷ đồng, nhãn đọc làm tròn</Text>
  </>;
 }
 const isolate=p('cùng một khoản vay ngân hàng');
 return <>
  <path d="M60 100v-25h1350v25" stroke={C.ink} strokeWidth={4} fill="none"/><Text x={750} y={45} size={41}>TỔNG NỢ PHẢI TRẢ</Text>
  <A p={.45+.55*p('người mua trả trước')}><Receipt x={55} y={170} title="NGƯỜI MUA TRẢ TRƯỚC" color={C.blue} w={390} h={280}/></A>
  <A p={.45+.55*p('nhà cung cấp')}><Receipt x={555} y={170} title="NHÀ CUNG CẤP" color={C.blue} w={390} h={280}/></A>
  <A p={.45+.55*isolate}><Receipt x={1060} y={170} title="KHOẢN VAY" stamp="ĐỌC HỢP ĐỒNG" color={C.red} w={390} h={280}/><Text x={1255} y={525} size={30} color={C.red}>LÃI SUẤT · KỲ HẠN</Text></A>
  <A p={p('nhân tất cả')}><Text x={495} y={555} size={37} color={C.muted}>NHÂN TẤT CẢ VỚI MỘT LÃI SUẤT?</Text><Cross x={495} y={590}/></A>
  <A p={p('tài sản bảo đảm')}><Text x={1210} y={605} size={29} color={C.red}>CÒN CẦN ĐỌC TÀI SẢN BẢO ĐẢM</Text></A>
 </>;
}
