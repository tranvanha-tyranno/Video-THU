import {clock,lerp} from '../vingroup-clarity/common';
import {Reveal,Day,CashBox,Person,Paper,Transfer,Project} from '../vingroup-hybrid';
import {Canvas,Footage,Photograph,Report,Amount,House,P,T,localAt,type ShotProps} from './shared';
export function CostScenes({s,time}:ShotProps){const c=clock(s,time),l=c.local,p=c.p;
 switch(s.id){
 case 'u01':return <>
  <Canvas title="Tiền về và tiền phải trả: có gặp nhau đúng lúc?" sub="Hai lịch khác nhau · không phải sáng nào cũng trừ cùng một khoản" ground>
   <CashBox x={885} y={555} level={.6}/><Reveal p={p('lịch tiền về',.35)}><Day x={370} y={240} month="LỊCH THU TIỀN" title="TIỀN VỀ KHI NÀO?" day="?" color={P.green}/></Reveal><Reveal p={p('lịch phải trả',.35)}><Day x={1330} y={240} month="LỊCH PHẢI TRẢ" title="NGHĨA VỤ ĐẾN HẠN" day="?" color={P.red}/></Reveal>
   <T x={1030} y={820} size={38}>Chia đều chi phí ≠ lịch chuyển tiền</T>
  </Canvas>
  <Photograph file="central-river" seconds={4.3} label="Vinhomes Central Park · ảnh tư liệu" headline="75,8 tỷ mỗi ngày?" sub="6T2025 · bình quân chi phí lãi vay + phí phát hành"/>
  <Footage file="calc-a" from={4.3} seconds={3.14}/>
  {l>=4.3&&l<7.44&&<div style={{position:'absolute',left:480,right:170,top:200,background:'#f4ecd9f5',padding:24,fontFamily:'ClarityBody',color:P.ink,textAlign:'center',fontSize:54}}>13.717 tỷ ÷ 181 ngày ≈ 75,8 tỷ/ngày</div>}
 </>;
 case 'u02':{const at=localAt(s,'Nhưng tòa nhà'),origin=p('Và có tiền',.4),attempt=p('Nhưng tòa nhà',1.7),due=p('Tiền phải',.45);return <>
  <Canvas title={origin>.5?'Có tiền trong tài khoản: tiền đến từ đâu?':'Tài sản lớn vẫn cần tiền đúng hạn'} sub="Minh họa mối quan hệ · không phải dự án hay lịch nợ cụ thể" ground>
   <Project x={400} y={750}/><CashBox x={1270} y={560} level={.12}/><Day x={1130} y={200} month="NGÀY ĐẾN HẠN" title="CẦN TIỀN ĐỂ THANH TOÁN" day="HẸN TRẢ" color={P.red} active={due>.5}/>
   <g transform={`translate(${lerp(650,1020,attempt)} 560) scale(.7)`}><Paper x={0} y={0} title="GIÁ TRỊ" stamp="TÀI SẢN"/></g>
   <Reveal p={attempt}><path d="M1190 535v205M1168 550l44 44m-44 0 44-44" stroke={P.red} strokeWidth="7"/><T x={1015} y={785} size={26} color={P.red}>Không tự chuyển thành tiền</T></Reveal>
   <T x={670} y={842} size={32}>Giá trị tài sản</T><T x={1420} y={842} size={32}>{origin>.5?'Chưa rõ nguồn từ số dư':'Tiền sẵn có đúng lúc'}</T>
  </Canvas><Photograph file="times-city" seconds={2.28} label="Times City · ảnh tư liệu"/>
  <Footage file="factory-work" from={2.28} seconds={Math.min(4.2,at-2.28)} label="Dây chuyền minh họa · không phải cơ sở VinFast/Vingroup"/>
 </>}
 case 'u03':return <Canvas title="Cùng mở báo cáo, lần theo câu hỏi" sub="Cú Đèn · Sự Thật Ẩn Giấu" dark>
  <House x={980} y={510} label="BÁO CÁO GỐC" color={P.gold} w={330}/><Reveal p={p('Nội dung mang',.35)}><T x={1135} y={300} size={37} color={P.paper}>Chia sẻ góc nhìn|Không phải lời khuyên đầu tư</T></Reveal><Reveal p={p('chỗ nào chưa đúng',.35)}><T x={1145} y={850} size={29} color={P.gold}>Bạn có thể góp ý ở phần bình luận</T></Reveal>
 </Canvas>;
 case 'u04':{const group=p('Tức là',.4),remove=p('đã loại trừ',.4);return <>
  <Canvas title="Đọc cả tập đoàn trong đúng phạm vi" sub="6 tháng đầu năm 2025 · hợp nhất đã soát xét">
   <House x={900} y={340} label="CÔNG TY MẸ" w={260}/><Reveal p={group}><House x={425} y={635} label="CÔNG TY CON A"/><House x={1370} y={635} label="CÔNG TY CON B"/><path d="M1020 600L535 550V555M1020 600l460-50v5" fill="none" stroke={P.blue} strokeWidth="7"/></Reveal>
   <Reveal p={remove}><path d="M690 740H1300" fill="none" stroke={P.red} strokeWidth="5" strokeDasharray="13 9"/><path d="M970 710l55 55m0-55-55 55" stroke={P.red} strokeWidth="8"/><T x={1000} y={870} size={32}>Loại trừ giao dịch nội bộ khi hợp nhất</T></Reveal>
  </Canvas><Footage file="read-a" seconds={4.5}/>
 </>}
 case 'u05':{const divide=p('Chia cho',.65),result=p('ra bảy',.6);return <>
  <Canvas title="Con số trên tiêu đề được dựng bằng một phép chia" sub="6T2025 · lãi vay + phí phát hành">
   <Amount x={780} y={430} value="13.717 tỷ" label="CHI PHÍ CẢ KỲ"/>
   <Reveal p={divide}><T x={1250} y={465} size={90}>÷</T><Day x={1400} y={300} month="6T2025" title="SỐ NGÀY TRONG KỲ" day="181"/></Reveal>
   <Reveal p={result}><T x={1100} y={770} size={82} color={P.green}>≈ 75,8 tỷ/ngày</T><T x={1100} y={845} size={31}>Bình quân ghi nhận, chưa phải lịch tiền ra</T></Reveal>
  </Canvas><Report file="expense" title="Dòng chi phí trong báo cáo gốc" seconds={localAt(s,'Chia cho')}/>
 </>}
 case 'u06':{const interest=p('riêng lãi vay',.65),fee=p('còn phí phát hành',.5),average=p('Chỉ lấy lãi vay',.5);return <>
  <Canvas title="Tách lãi vay ra khỏi phí phát hành" sub="Cùng kỳ 6T2025 · không gộp hai khái niệm thành một">
   <Reveal p={interest}><rect x="385" y="410" width={1050*interest} height="125" fill={P.blue}/><T x={900} y={365} size={39}>LÃI VAY ≈ 12.650 TỶ</T></Reveal>
   <Reveal p={fee}><rect x="1450" y="410" width="95" height="125" fill={P.gold}/><T x={1570} y={600} size={28}>PHÍ PHÁT HÀNH|HƠN1.000 TỶ</T><path d="M1500 545v20" stroke={P.gold} strokeWidth="6"/></Reveal>
   <Reveal p={average}><T x={1000} y={750} size={79} color={P.green}>Lãi vay riêng: ≈ 69,9 tỷ/ngày</T><T x={1000} y={830} size={30}>Cùng chia cho 181 ngày</T></Reveal>
  </Canvas><Footage file="calc-d" seconds={Math.min(2.8,localAt(s,'Trong thuyết minh'))}/>
 </>}
 case 'u07':{const paying=p('Còn trả tiền thật',.5),large=p('có kỳ trả',.75);return <>
  <Canvas title="Ghi chi phí đều không có nghĩa trả tiền đều" sub="Sơ đồ cơ chế hợp đồng · không phải lịch trả thực của Vingroup" ground>
   <Day x={390} y={250} month="GHI NHẬN TRONG KỲ" title="BÌNH QUÂN CHO DỄ HIỂU" day="CẢ KỲ"/>
   <CashBox x={920} y={590} level={.7-large*.35}/><Reveal p={paying}><Day x={1330} y={250} month="LỊCH THEO HỢP ĐỒNG" title={large>.5?'KỲ TRẢ MỘT KHOẢN':'CÓ NGÀY CHƯA TRẢ'} day={large>.5?'ĐẾN HẠN':'CHƯA TRẢ'} color={P.red}/></Reveal>
   <Reveal p={large}><Paper x={1530} y={590} title="KỲ THANH TOÁN" stamp="THEO HỢP ĐỒNG" color={P.red}/><Transfer x1={1220} y1={670} x2={1490} y2={670} p={large}/></Reveal>
  </Canvas><Footage file="calendar-a" seconds={3}/>
 </>}
 case 'u08':{const avg=p('Chia cùng',.6),contrast=p('Một bên',.4);return <>
  <Canvas title="Tiền đã trả: một chỉ tiêu khác" sub="6T2025 · tiền lãi vay đã trả, không gồm cùng phạm vi với chi phí kèm phí phát hành">
   <Amount x={1030} y={360} value="12.085 tỷ" label="TIỀN LÃI VAY ĐÃ TRẢ"/>
   <Reveal p={avg}><T x={1030} y={620} size={72} color={P.green}>÷ 181 ngày ≈ 66,8 tỷ/ngày</T></Reveal>
   <Reveal p={contrast}><T x={1040} y={780} size={36}>Chi phí ghi nhận ≠ tiền lãi đã thanh toán</T><T x={1040} y={845} size={29}>Khác cả phạm vi lẫn thời điểm</T></Reveal>
  </Canvas><Report file="paid" title="Sang báo cáo dòng tiền" seconds={localAt(s,'Chia cùng')}/>
 </>}
 case 'u10':{const cap=p('được cộng vào',1),amount=p('Báo cáo ghi',.5),obligation=p('Tiền vay',.5);return <>
  <Canvas title="Vốn hóa: chi phí đi vào tài sản đang làm" sub="Dự án đủ điều kiện · không phải chi phí được miễn" ground>
   <Person x={440} y={760} hat arm={cap*.6}/><Project x={1000} y={750}/>
   <g transform={`translate(${lerp(575,1120,cap)} ${lerp(400,465,cap)}) scale(.9)`}><Paper x={0} y={0} title="CHI PHÍ VAY" stamp="VÀO TÀI SẢN"/></g>
   <Reveal p={amount}><T x={755} y={330} size={62} color={P.blue}>≈ 1.153 tỷ trong kỳ</T></Reveal>
   <Reveal p={obligation}><T x={1070} y={860} size={34} color={P.red}>Khoản vay và nghĩa vụ trả vẫn còn</T></Reveal>
  </Canvas><Footage file="build-a" seconds={localAt(s,'Chi phí vay')} label="Công trình minh họa · không phải cơ sở Vingroup"/>
 </>}
 default:return null;
 }}
