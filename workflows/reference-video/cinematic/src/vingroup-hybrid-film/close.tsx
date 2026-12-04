import {clock} from '../vingroup-clarity/common';
import {Reveal,Day,Paper,Project,CashBox} from '../vingroup-hybrid';
import {Canvas,Footage,Photograph,Bubble,P,T,type ShotProps} from './shared';
import {Tann} from './cash';
export function CloseScenes({s,time}:ShotProps){const c=clock(s,time),p=c.p;
 switch(s.id){
 case 'u26':{const answer=p('Cú Đèn đáp',.3),extend=p('Tái cấp vốn',1),risk=p('Nhưng nếu',.5),thin=p('khoảng đệm',.8);return <>
  <Canvas title="Tái cấp vốn: theo dõi các điều kiện" sub="Mô hình có điều kiện · chưa thể kết luận chỉ từ việc vay mới trả cũ" ground>
   <Tann x={420} y={755} arm={.5}/><Reveal p={1-answer}><Bubble x={580} y={240} text="Cứ vay mới trả cũ|là nguy hiểm à?"/></Reveal>
   <Reveal p={answer}><Project x={880} y={760}/><Day x={760+extend*260} y={250} month="HẠN TRẢ" title={extend>.5?'CÓ THỂ KÉO DÀI':'CẦN THU XẾP'} day={extend>.5?'DỜI SAU':'KỲ CŨ'} color={P.blue}/></Reveal>
   <Reveal p={risk}><T x={1620} y={280} size={29} color={P.red}>VỐN ĐẮT HƠN|KHÓ VAY HƠN|TIỀN BÁN VỀ CHẬM</T></Reveal>
   <Reveal p={thin}><rect x="775" y="845" width="880" height="37" rx="4" fill="#d2d7ce"/><rect x="775" y="845" width={880-650*thin} height="37" rx="4" fill={P.red}/><T x={1210} y={930} size={30}>Khoảng đệm mỏng đi khi điều kiện xấu hơn</T></Reveal>
  </Canvas>
  <Footage file="contract-b" from={5.3} seconds={2.3} style={{left:1450,top:430,width:390,height:240,border:`5px solid ${P.ink}`}} label="Hợp đồng · thao tác minh họa"/>
 </>}
 case 'u28':{const newer=p('Khi mình kiểm tra',.5),check=p('Phải đọc lại',.4);return <>
  <Canvas title="Con số cũ không phải hóa đơn của hôm nay" sub="So đúng kỳ, tên chỉ tiêu và tình trạng soát xét">
   <Day x={420} y={300} month="6T2025" title="HỢP NHẤT ĐÃ SOÁT XÉT" day="181 ngày"/>
   <Reveal p={newer}><Day x={1320} y={300} month="QUÝ III/2026" title="ĐỌC LẠI TÌNH TRẠNG|SOÁT XÉT" day="KỲ KHÁC" color={P.green}/><path d="M840 445H1240l-28-20m28 20-28 20" stroke={P.ink} strokeWidth="7" fill="none"/></Reveal>
   <Reveal p={check}><T x={1090} y={735} size={37}>Kỳ mới · tên chỉ tiêu mới · mức kiểm tra báo cáo</T><T x={1090} y={830} size={31}>Không lấy bình quân 6T2025 đóng đinh cho hiện tại</T></Reveal>
  </Canvas><Footage file="read-g" seconds={3}/>
 </>}
 case 'u29':{const operating=p('tiền kinh doanh thuần dương',.5),investment=p('đầu tư thuần âm',.5),finance=p('hoạt động tài chính',.5),recap=p('Con số',.4),two=p('Khả năng',.4);return <>
  <Canvas title={recap>.5?'75,8 tỷ nói về quy mô chi phí ghi nhận':'Lần theo các nguồn, không chọn riêng một số đẹp'} sub="6T2025 · các dòng tổng hợp không truy được từng đồng trả lãi">
   <Reveal p={operating}><CashBox x={400} y={400} level={.7} title="KINH DOANH DƯƠNG"/></Reveal>
   <Reveal p={investment}><Paper x={970} y={410} title="ĐẦU TƯ THUẦN" stamp="ÂM LỚN HƠN" color={P.red}/></Reveal>
   <Reveal p={finance}><CashBox x={1440} y={400} level={.6} title="TÀI CHÍNH BỔ SUNG"/></Reveal>
   <Reveal p={two}><Day x={680} y={655} month="LỊCH THU" title="TIỀN VỀ KHI NÀO?" day="?"/><Day x={1180} y={655} month="LỊCH TRẢ" title="CÓ KỊP HẠN KHÔNG?" day="?" color={P.red}/></Reveal>
  </Canvas>
  <Photograph file="landmark-dusk" seconds={c.at('tiền kinh doanh thuần dương')-s.start+.4} label="Landmark81 · ảnh tư liệu bối cảnh tài sản"/>
 </>}
 case 'u30':{const one=p('Một:',.35),two=p('Hai:',.35),three=p('Ba:',.35);return <>
  <Canvas title="Ba câu hỏi để đọc một tiêu đề" sub="Tìm câu trả lời trong báo cáo thay vì chỉ sợ một con số">
   <rect x="365" y="240" width="1430" height="670" rx="9" fill={P.paper} stroke={P.ink} strokeWidth="5"/>
   <Reveal p={one}><T x={435} y={345} size={42} anchor="start" color={P.blue}>01</T><T x={1130} y={345} size={39}>Dòng nào, kỳ nào?</T></Reveal>
   <Reveal p={two}><path d="M420 420H1740" stroke="#c7c7bb" strokeWidth="2"/><T x={435} y={530} size={42} anchor="start" color={P.blue}>02</T><T x={1130} y={515} size={36}>Lợi nhuận từ đâu?|Hoạt động nào đưa tiền thực về?</T></Reveal>
   <Reveal p={three}><path d="M420 640H1740" stroke="#c7c7bb" strokeWidth="2"/><T x={435} y={760} size={42} anchor="start" color={P.blue}>03</T><T x={1130} y={760} size={38}>Tiền về có kịp lúc nghĩa vụ đến hạn?</T></Reveal>
  </Canvas><Footage file="read-h" seconds={2.8}/>
 </>}
 case 'u31':return <>
  <Canvas title="Bạn muốn mở trang nào tiếp theo?" sub="Nguồn lợi nhuận hay lịch trả nợ?" dark>
   <Reveal p={p('Kể mình',.35)}><T x={1180} y={345} size={42} color={P.paper}>Kể mình nghe ở bình luận</T></Reveal>
   <Reveal p={p('Bạn có thể',.35)}><T x={1180} y={480} size={37} color={P.gold}>Đăng ký để cùng mở những báo cáo khác</T></Reveal>
   <Reveal p={p('Đèn mình',.35)}><T x={1180} y={660} size={43} color={P.paper}>Đèn mình vẫn để sáng ở đây.</T><T x={1180} y={745} size={36} color={P.gold}>Hẹn bạn ở sự thật tiếp theo.</T></Reveal>
  </Canvas><Footage file="saigon-a" seconds={5} label="TP.HCM · tư liệu quay thật"/>
 </>;
 default:return null;
 }}
