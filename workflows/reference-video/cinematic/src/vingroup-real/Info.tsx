import React from 'react';
import {Img,staticFile} from 'remotion';
import {clock} from '../vingroup-clarity/common';
import type {Scene} from '../vingroup-clarity/common';
const gold='#ffe184',red='#ffad9f',blue='#9dd7ff',white='#fffdf5';
const txt:React.CSSProperties={fontFamily:'ClarityBody',fontWeight:700,color:white,textShadow:'0 3px 12px #06101de0'};
function Copy({eyebrow,title,sub,small=false}:{eyebrow?:string;title:string;sub?:string;small?:boolean}){
 return <div style={{position:'absolute',left:735,top:200,right:95,...txt}}>{eyebrow&&<div style={{fontSize:26,letterSpacing:2,color:gold,marginBottom:20}}>{eyebrow}</div>}<div style={{fontFamily:'ClarityTitle',fontSize:small?64:92,lineHeight:1.25}}>{title.split('|').map((t,i)=><div key={i}>{t}</div>)}</div>{sub&&<div style={{fontSize:34,lineHeight:1.5,marginTop:25,color:'#f2f0e9'}}>{sub}</div>}</div>;
}
function Figure({amount,label,sub,color=gold}:{amount:string;label:string;sub?:string;color?:string}){return <div style={{position:'absolute',left:820,right:90,top:240,...txt}}><div style={{fontSize:29,letterSpacing:2,marginBottom:12}}>{label}</div><div style={{fontFamily:'ClarityTitle',fontSize:140,lineHeight:1.15,color}}>{amount}</div>{sub&&<div style={{fontSize:35,lineHeight:1.45,marginTop:22}}>{sub}</div>}</div>}
function Row({name}:{name:string}){return <div style={{position:'absolute',left:725,right:90,top:515,padding:18,background:'#fffdf5',boxShadow:'0 15px 45px #0005'}}><Img src={staticFile(`vingroup-real/${name}.png`)} style={{width:'100%',maxHeight:230,objectFit:'contain'}}/></div>}
export function Info({s,time,mode}:{s:Scene;time:number;mode:string}){
 const c=clock(s,time),local=time-s.start;
 const entered=(phrase:string)=>time>=c.at(phrase);
 if(mode==='hero')return <Figure label="CHI PHÍ BÌNH QUÂN · 6T2025" amount="75,8 tỷ/ngày" sub="Lãi vay + phí phát hành · không phải lịch chuyển tiền"/>;
 if(mode==='average')return <><Copy eyebrow="PHÉP CHIA CHO CẢ KỲ" title="13.717 tỷ ÷ 181 ngày" sub="≈ 75,8 tỷ/ngày · lãi vay và phí phát hành" small/><Row name="expense"/></>;
 if(mode==='recorded')return <Copy eyebrow="HAI VIỆC KHÁC NHAU" title="Ghi chi phí|≠ trả tiền" sub="Tiền về lúc nào? Nghĩa vụ đến hạn lúc nào?"/>;
 if(mode==='asset')return <Copy eyebrow="NHÌN TÀI SẢN HỮU HÌNH" title="Có tài sản…" sub="Tòa nhà và nhà máy không phải số dư tài khoản"/>;
 if(mode==='due')return <Copy eyebrow="ĐIỂM CẦN PHÂN BIỆT" title="…vẫn cần tiền|đúng hạn" sub="Giá trị tài sản không tự biến thành tiền sẵn có"/>;
 if(mode==='origin')return <Copy title="Tiền ấy|đến từ đâu?" sub="Đọc dòng tiền, thay vì chỉ nhìn số dư"/>;
 if(mode==='host')return <Copy eyebrow="CÚ ĐÈN" title="Cùng mở|báo cáo gốc" sub="Nguồn đầy đủ trong hồ sơ đính kèm"/>;
 if(mode==='scope')return <Copy title="Một góc nhìn|để cùng kiểm tra" sub="Nội dung chia sẻ góc nhìn, không phải lời khuyên đầu tư" small/>;
 if(mode==='period')return <Copy eyebrow="PHẠM VI PHÉP TÍNH" title="6 tháng đầu 2025" sub="Báo cáo hợp nhất đã soát xét"/>;
 if(mode==='group')return <Copy eyebrow="ĐỌC ĐÚNG PHẠM VI" title="Công ty mẹ|+ công ty con" sub="Hợp nhất, loại trừ giao dịch nội bộ" small/>;
 if(mode==='evidence'){
  const key=s.id==='u05'?'expense':s.id==='u08'?'paid':'cfo';
  return <><div style={{position:'absolute',left:100,top:110,...txt,fontSize:38,color:gold}}>DÒNG TRONG BÁO CÁO GỐC · 6T2025</div><div style={{position:'absolute',left:310,right:90,top:275,padding:25,background:white}}><Img src={staticFile(`vingroup-real/${key}.png`)} style={{width:'100%',height:260,objectFit:'contain'}}/></div><div style={{position:'absolute',left:310,top:600,...txt,fontSize:36}}>Đơn vị gốc: triệu VND · cột trái: 6T2025</div></>;
 }
 if(mode==='split'||mode==='interest'){
  const p=c.p('Trong thuyết minh',1.2);return <><Copy eyebrow="TÁCH ĐÚNG KHOẢN MỤC" title={mode==='interest'?'69,9 tỷ/ngày':'Lãi vay + phí'} sub={mode==='interest'?'Chỉ riêng lãi vay, chia cùng181ngày':'12.650 tỷ lãi vay · hơn1.000 tỷ phí phát hành'} small/><svg style={{position:'absolute',left:760,top:580,width:1020,height:180}} viewBox="0 0 1020 180"><rect x="0" y="20" width={840*Math.max(.1,p)} height="65" fill={gold}/><rect x={840*Math.max(.1,p)+12} y="20" width="80" height="65" fill={red}/><text x="0" y="145" fill={white} fontFamily="ClarityBody" fontSize="31">Hai phần, không đánh đồng</text></svg></>;
 }
 if(mode==='paid')return <Figure label="TIỀN LÃI VAY ĐÃ TRẢ · 6T2025" amount="≈ 66,8 tỷ/ngày" sub="12.085 tỷ đã trả ÷181ngày · khác chi phí ghi nhận" color={blue}/>;
 if(mode==='timing'){
  const example=s.id==='u09';let stage=0;
  if(example){stage=entered('đến tháng bảy')?1:0;}else stage=local>5?1:0;
  return <><Copy eyebrow={example?'VÍ DỤ GIẢ ĐỊNH · CÙNG MỘT KHOẢN LÃI':'CHI PHÍ VÀ KỲ CHUYỂN TIỀN'} title={example?(stage?'Tháng Bảy: trả tiền':'Tháng Sáu: ghi chi phí'):(stage?'Trả tiền theo|lịch hợp đồng':'Ghi chi phí|trong kỳ')} sub={stage?'Chi phí có thể đã ghi từ kỳ trước':'Tiền có thể chưa rời tài khoản'} small/><div style={{position:'absolute',left:760,right:100,top:620,...txt,display:'flex',alignItems:'center',fontSize:31,gap:25}}><span style={{color:stage?white:gold}}>GHI NHẬN</span><span style={{height:5,width:250,background:gold,transform:`scaleX(${Math.min(1,local/3)})`,transformOrigin:'left'}}/><span style={{color:stage?gold:white}}>THANH TOÁN</span></div></>;
 }
 if(mode==='capital')return <><Copy eyebrow="CHI PHÍ ĐI VÀO GIÁ TRỊ TÀI SẢN" title="Vốn hóa|≈ 1.153 tỷ" sub="6T2025 · khoản vay và nghĩa vụ trả vẫn còn" small/><div style={{position:'absolute',left:760,top:670,...txt,fontSize:32,color:gold}}>CHI PHÍ VAY → TÀI SẢN DỞ DANG</div></>;
 if(mode==='profit')return <Figure label="LỢI NHUẬN SAU THUẾ · 6T2025" amount="≈ 4.540 tỷ" sub="Lãi vay đã tham gia phép tính này · không trừ thêm lần hai" color={blue}/>;
 if(mode==='profit-bars'){
  const p=c.p('hoạt động kinh doanh thuần',1.5),q=c.p('lợi nhuận khác',1.5);return <><Copy eyebrow="PHẢI TÌM NGUỒN TẠO LỢI NHUẬN" title="Hai phần rất khác" sub="Hoạt động thuần gồm thu nhập và chi phí tài chính" small/><svg viewBox="0 0 1000 370" style={{position:'absolute',left:760,top:450,width:1000,height:370,...txt}}><path d="M0 150H990" stroke={white}/><rect x="70" y="150" width="220" height={p*95} fill={red}/><rect x="550" y={150-q*135} width="220" height={q*135} fill={gold}/><text x="180" y="290" fill={red} textAnchor="middle" fontSize="35">−9.006 tỷ</text><text x="660" y="290" fill={gold} textAnchor="middle" fontSize="35">&gt;20.000 tỷ</text><text x="180" y="335" fill={white} textAnchor="middle" fontSize="25">Hoạt động thuần</text><text x="660" y="335" fill={white} textAnchor="middle" fontSize="25">Lợi nhuận khác</text></svg></>;
 }
 if(mode==='support')return <><Copy eyebrow="THUYẾT MINH34 · THU NHẬP TỪ TÀI TRỢ" title="> 23.000 tỷ" sub="Chủ yếu: tài trợ không hoàn lại từ Chủ tịch HĐQT cho VinFast" small/><div style={{position:'absolute',left:90,top:165,width:530,height:580,background:white,padding:18}}><Img src={staticFile('vingroup-real/support.png')} style={{width:'100%',height:'100%',objectFit:'contain'}}/></div><div style={{position:'absolute',left:760,top:660,...txt,fontSize:32,color:gold}}>KHÁC TIỀN KHÁCH MUA XE</div></>;
 if(mode==='income')return <Copy eyebrow="KHOẢN ĐÃ GHI NHẬN" title="Nguồn lợi nhuận" sub="Muốn biết có lặp lại được: xem nguồn tạo ra nó"/>;
 if(mode==='unknown')return <Copy eyebrow="CHƯA THỂ SUY RA TỪ MỘT DÒNG THU NHẬP" title="Nhận tiền lúc nào?|Còn lại bao nhiêu?" sub="Ghi nhận thu nhập và lịch tiền về là hai câu hỏi" small/>;
 if(mode==='receivable'){
  const answer=entered('được chứ');return <Copy eyebrow="BÁN CHỊU · VÍ DỤ CƠ CHẾ" title={answer?'Hóa đơn đến trước|tiền khách trả':'Có lãi mà|thiếu tiền?'} sub={answer?'Bán hàng tạo khoản phải thu; tiền có thể chưa về':'Chưa thể kết luận từ con số lợi nhuận'} small/>;
 }
 if(mode==='cfo')return <Figure label="DÒNG TIỀN KINH DOANH THUẦN · 6T2025" amount="+70.749 tỷ" sub="Đã trừ lãi vay thực trả và thuế đã nộp · không trừ lại" color={blue}/>;
 if(mode==='payable')return <Figure label="TĂNG CÁC KHOẢN PHẢI TRẢ" amount=">65.000 tỷ" sub="Điều chỉnh dòng tiền · không phải lợi nhuận bán hàng hay bằng chứng trả chậm" color={blue}/>;
 if(mode==='advance'){
  const deliver=entered('công trình vẫn'),invoice=entered('hóa đơn vẫn');return <><Copy eyebrow="VÍ DỤ GIẢ ĐỊNH · NHẬN TIỀN TRƯỚC" title={invoice?'Hóa đơn vẫn|phải thanh toán':deliver?'Công trình vẫn|phải bàn giao':'Có thêm tiền|hôm nay'} sub="Tiền về không xóa nghĩa vụ còn lại" small/><div style={{position:'absolute',left:760,top:650,...txt,fontSize:32,color:gold}}>TIỀN ĐÃ NHẬN → {deliver?'CÒN NGHĨA VỤ':'CHƯA HẾT VIỆC'}</div></>;
 }
 if(mode==='investment')return <Figure label="DÒNG TIỀN ĐẦU TƯ THUẦN · 6T2025" amount="≈ −93.000 tỷ" sub="Nhiều hoạt động đầu tư · không chỉ xây một nhà máy" color={red}/>;
 if(mode==='flows'){
  const incoming=c.p('thu từ đi vay',1),outgoing=c.p('Đồng thời',1),net=c.p('Chênh riêng',.6);return <svg viewBox="0 0 1160 600" style={{position:'absolute',left:680,top:150,width:1160,height:600,...txt}}><text x="0" y="55" fill={gold} fontSize="31">VAY MỚI VÀ TRẢ GỐC · 6T2025</text><g opacity={incoming}><text x="0" y="155" fill={gold} fontSize="55">VAY MỚI: +130.467 TỶ</text><path d="M0 205H1030l-30-18m30 18-30 18" stroke={gold} fill="none" strokeWidth="6" pathLength="1" strokeDasharray="1" strokeDashoffset={1-incoming}/></g><g opacity={outgoing}><text x="0" y="330" fill={red} fontSize="55">TRẢ GỐC: −78.158 TỶ</text><path d="M1030 380H0l30-18m-30 18 30 18" stroke={red} fill="none" strokeWidth="6" pathLength="1" strokeDasharray="1" strokeDashoffset={1-outgoing}/></g><text opacity={net} x="0" y="510" fill={blue} fontSize="48">CHÊNH HAI DÒNG: +52.309 TỶ</text><text x="0" y="570" fill={white} fontSize="25">Không phải toàn bộ dòng tiền tài chính</text></svg>;
 }
 if(mode==='two-sides')return <Copy eyebrow="MỘT KHOẢN VAY MỚI, HAI THAY ĐỔI" title="Thêm tiền hôm nay|Thêm hạn trả sau" sub="Chưa truy được từng khoản vay tới từng dự án" small/>;
 if(mode==='bridge')return <Bridge s={s} time={time}/>;
 if(mode==='liability')return <Copy eyebrow="NỢ PHẢI TRẢ RỘNG HƠN KHOẢN VAY" title="Ứng trước|Nhà cung cấp|Khoản vay" sub="Đọc đúng hợp đồng, kỳ hạn và tài sản bảo đảm" small/>;
 if(mode==='late'){
  const p=c.p('Một bên lùi',2);return <><Copy eyebrow="MÔ HÌNH LỆCH THỜI ĐIỂM" title="Tiền về lùi…|hạn trả vẫn đứng" sub="Dự phòng · vốn khác · thương lượng kỳ hạn" small/><svg viewBox="0 0 1000 170" style={{position:'absolute',left:760,top:650,width:1000,height:170,...txt}}><path d="M0 40H1000M0 120H1000" stroke="#fff8" strokeWidth="3"/><circle cx={400+p*480} cy="40" r="15" fill={gold}/><circle cx="540" cy="120" r="15" fill={red}/><text x="0" y="30" fill={gold} fontSize="25">THU TIỀN</text><text x="0" y="110" fill={red} fontSize="25">TRẢ NỢ</text></svg></>;
 }
 if(mode==='refinance')return <Copy eyebrow={entered('Nhưng nếu')?'KỊCH BẢN CÓ ĐIỀU KIỆN':'TÁI CẤP VỐN'} title={entered('Nhưng nếu')?'Vốn đắt hơn|Khoảng đệm mỏng đi':'Có thể kéo dài|thời gian cho dự án'} sub="Theo dõi điều kiện vay và tiến độ tiền bán hàng" small/>;
 if(mode==='period-compare')return <Copy eyebrow="KHÔNG ĐÓNG ĐINH SỐ CŨ CHO HÔM NAY" title="6T2025 → Quý III/2026" sub="Đọc lại kỳ · tên chỉ tiêu · tình trạng soát xét" small/>;
 if(mode==='recap')return <Copy eyebrow="TRỞ LẠI CÂU HỎI MỞ ĐẦU" title="75,8 tỷ: chi phí|Xoay tiền: hai lịch" sub="Kinh doanh dương · đầu tư âm · tài chính bổ sung" small/>;
 if(mode==='questions'){
  const three=entered('Ba:'),two=entered('Hai:');return <Copy eyebrow={`${three?'03':two?'02':'01'} · LẦN SAU ĐỌC MỘT TIÊU ĐỀ`} title={three?'Tiền về có kịp|nghĩa vụ đến hạn?':two?'Lợi nhuận từ đâu?|Tiền thực từ đâu?':'Dòng nào?|Kỳ nào?'} sub="Tìm câu trả lời trong báo cáo, không chỉ ở tiêu đề" small/>;
 }
 return <Copy eyebrow="CÙNG MỞ NHỮNG BÁO CÁO KHÁC" title={entered('Đèn mình')?'Đèn mình|vẫn để sáng ở đây':'Bạn muốn đọc|trang nào tiếp?'} sub="Nguồn lợi nhuận hay lịch trả nợ? Kể mình nghe ở bình luận." small/>;
}
function Bridge({s,time}:{s:Scene;time:number}){
 const c=clock(s,time);const starts=[42582.366,42582.366,113331.093,20297.22,74200.931,0];const ends=[42582.366,113331.093,20297.22,74200.931,74759.825,74759.825];
 const labels=['ĐẦU KỲ','KINH DOANH','ĐẦU TƯ','TÀI CHÍNH','TỶ GIÁ','CUỐI KỲ'];const amounts=['42.582','+70.749','−93.034','+53.904','+559','74.760'];const phrases=['Tiền ban đầu','Kinh doanh bổ sung','đầu tư lấy ra','tài chính bổ sung','điều chỉnh tỷ giá','Cuối kỳ'];
 return <><div style={{position:'absolute',left:280,top:90,...txt}}><div style={{fontSize:28,color:gold}}>TIỀN VÀ TƯƠNG ĐƯƠNG TIỀN · 6T2025 · TỶ VND</div><div style={{fontFamily:'ClarityTitle',fontSize:75}}>Từ đầu kỳ tới cuối kỳ: phải khép kín</div></div><svg viewBox="0 0 1650 650" style={{position:'absolute',left:230,top:230,width:1650,height:650,...txt}}><path d="M10 520H1640" stroke="#fff7"/>{labels.map((label,i)=>{const x=70+i*264,p=c.p(phrases[i],.7),top=520-Math.max(starts[i],ends[i])*.0038,bot=520-Math.min(starts[i],ends[i])*.0038;const height=i===0||i===5?ends[i]*.0038:Math.abs(ends[i]-starts[i])*.0038;const color=i===2?red:i===0||i===5?blue:gold;return <g key={label} opacity={p}><rect x={x} y={top+(1-p)*height} width="145" height={Math.max(3,height*p)} fill={color}/><text x={x+72} y={top-22} textAnchor="middle" fill={color} fontSize="34">{amounts[i]}</text><text x={x+72} y="570" textAnchor="middle" fill={white} fontSize="24">{label}</text>{i<5&&<path d={`M${x+145} ${bot}H${x+264}`} stroke="#ffffff66" strokeDasharray="6 6"/>}</g>})}</svg></>;
}
