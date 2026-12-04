import {clock,lerp,ease} from '../vingroup-clarity/common';
import {Reveal,Day,CashBox,Person,Paper,Transfer,Project} from '../vingroup-hybrid';
import {Canvas,Footage,Photograph,Report,Amount,House,Bubble,P,T,localAt,type ShotProps} from './shared';
export function Tann({x,y,arm=0}:{x:number;y:number;arm?:number}){return <g><Person x={x} y={y} shirt={P.red} arm={arm}/><circle cx={x+43} cy={y-282} r="24" fill={P.ink}/><T x={x} y={y+55} size={27}>CHỊ TẰN</T><T x={x} y={y+89} size={21}>Nhân vật minh họa</T></g>}
export function CashScenes({s,time}:ShotProps){const c=clock(s,time),l=c.local,p=c.p;
 switch(s.id){
 case 'u11':{const result=p('Vingroup vẫn',.5),included=p('Chi phí lãi vay',.5),question=p('Điều cần',.4);return <>
  <Canvas title="Có lợi nhuận, còn phải tìm nguồn tạo ra nó" sub="Kết quả hợp nhất 6T2025 · lãi vay đã tham gia phép tính">
   <Reveal p={result}><Amount x={1070} y={360} label="LỢI NHUẬN SAU THUẾ" value="≈ 4.540 tỷ" color={P.green}/></Reveal>
   <Reveal p={included}><Paper x={490} y={615} title="CHI PHÍ LÃI" stamp="ĐÃ TÍNH"/><T x={1120} y={710} size={37}>Không trừ tiền lãi thêm lần nữa</T></Reveal>
   <Reveal p={question}><T x={1120} y={855} size={37} color={P.blue}>Khoản nào làm ra lợi nhuận ấy?</T></Reveal>
  </Canvas><Footage file="read-d" seconds={3}/>
 </>}
 case 'u12':{const operating=p('hoạt động kinh doanh thuần',.8),other=p('lợi nhuận khác',.8);return <Canvas title="Hai phần khác nhau trong kết quả hợp nhất" sub="6T2025 · hoạt động thuần đã gồm thu nhập và chi phí tài chính">
   <path d="M380 540H1790" stroke={P.ink} strokeWidth="3"/>
   <rect x="530" y="540" width="290" height={114*operating} fill={P.red}/><T x={675} y={710} size={48} color={P.red}>−9.006 tỷ</T><T x={675} y={770} size={29}>HOẠT ĐỘNG THUẦN</T>
   <rect x="1300" y={540-255*other} width="290" height={255*other} fill={P.green}/><Reveal p={other}><T x={1445} y={240} size={48} color={P.green}>&gt;20.000 tỷ</T><T x={1445} y={770} size={29}>LỢI NHUẬN KHÁC</T></Reveal>
   <T x={1065} y={890} size={30}>Không gán kết quả hợp nhất thành riêng lỗ bán ô tô</T>
  </Canvas>}
 case 'u13':{const explain=p('Báo cáo giải thích',.5);return <>
  <Canvas title="Thuyết minh 34: thu nhập từ tài trợ" sub="6T2025 · khoản mục chủ yếu theo thỏa thuận tài trợ vốn">
   <Amount x={1120} y={320} value=">23.000 tỷ" label="THU NHẬP TỪ TÀI TRỢ"/>
   <Reveal p={explain}><T x={1120} y={535} size={31}>Chủ yếu: tài trợ không hoàn lại|từ Chủ tịch HĐQT cho VinFast</T></Reveal>
   <g transform="translate(425 610) scale(.8)"><Paper x={0} y={0} title="THU NHẬP" stamp="ĐÃ GHI NHẬN"/></g>
   <T x={1160} y={760} size={34}>Khác tiền khách mua xe trả tại quầy</T>
  </Canvas><Report file="support" title="Mở đúng dòng giải thích trong thuyết minh" seconds={localAt(s,'Báo cáo giải thích')} height={540}/>
  <Photograph file="vf8-side-safe" from={localAt(s,'Đó không')} seconds={s.duration-localAt(s,'Đó không')} label="VF8 · ảnh tư liệu phần thân xe" headline="Tài trợ ≠ tiền khách mua xe" sub="Khoản mục thu nhập từ tài trợ · không phải doanh thu bán xe"/>
 </>}
 case 'u14':{const when=p('Còn đã nhận tiền lúc nào',.4),left=p('cuối kỳ còn bao nhiêu',.4),usage=p('đã dùng vào đâu',.4);return <>
  <Canvas title="Ghi nhận thu nhập chưa trả lời lịch tiền" sub="Không suy ra số dư tiền hoặc ngày nhận từ một dòng thu nhập" ground>
   <Paper x={450} y={390} title="THU NHẬP" stamp="ĐÃ GHI NHẬN"/>
   <path d="M720 500H1120" stroke={P.ink} strokeWidth="5" strokeDasharray="13 12"/><T x={920} y={460} size={53}>?</T>
   <rect x="1220" y="350" width="400" height="290" rx="12" fill={P.paper} stroke={P.ink} strokeWidth="7"/><T x={1420} y={410} size={29}>TIỀN THỰC TẾ</T><T x={1420} y={565} size={130}>?</T>
   <Reveal p={when}><T x={630} y={790} size={31}>Nhận lúc nào?</T></Reveal><Reveal p={left}><T x={1090} y={790} size={31}>Còn bao nhiêu?</T></Reveal><Reveal p={usage}><T x={1530} y={790} size={31}>Dùng vào đâu?</T></Reveal>
  </Canvas><Footage file="read-f" seconds={2.8}/>
 </>}
 case 'u16':{const ask=p('Chị Tằn',.35),answer=p('được chứ',.5),source=localAt(s,'Muốn xem');return <>
  <Canvas title="Có lãi mà vẫn thiếu tiền được không?" sub="Ví dụ bán chịu · không phải giao dịch cụ thể của Vingroup" ground>
   <Tann x={420} y={750} arm={ask*.6}/><Reveal p={ask*(1-answer)}><Bubble x={545} y={300} text="Có lãi mà|thiếu tiền được à?"/></Reveal>
   <Reveal p={answer}><Paper x={810} y={475} title="PHẢI THU" stamp="TIỀN CHƯA VỀ"/><Paper x={1410} y={475} title="HÓA ĐƠN" stamp="ĐẾN TRƯỚC" color={P.red}/><Day x={1110} y={210} month="THỜI ĐIỂM" title="HẠN TRẢ TRƯỚC KỲ THU" day="LỆCH" color={P.red}/><T x={1210} y={850} size={32}>Bán hàng ghi khoản phải thu; chưa đồng nghĩa thu được tiền</T></Reveal>
  </Canvas><Footage file="calendar-c" seconds={2.9}/><Report file="cash-page" title="Muốn xem khoảng lệch: mở báo cáo dòng tiền" from={source} seconds={s.duration-source} height={580}/>
 </>}
 case 'u17':{const included=p('Số này đã trừ',.4);return <>
  <Canvas title="Dòng tiền kinh doanh đã qua các khoản thực trả" sub="6T2025 · chỉ tiêu thuần, không phải lợi nhuận bán hàng">
   <Amount x={1065} y={350} value="+70.749 tỷ" label="DÒNG TIỀN KINH DOANH THUẦN" color={P.green}/>
   <Reveal p={included}><Paper x={600} y={600} title="LÃI ĐÃ TRẢ" stamp="ĐÃ TÍNH"/><Paper x={1300} y={600} title="THUẾ ĐÃ NỘP" stamp="ĐÃ TÍNH"/><T x={1045} y={900} size={33}>Không lấy 70.749 tỷ trừ tiền lãi thêm một lần</T></Reveal>
  </Canvas><Footage file="calc-d" start={2.9} seconds={3.1}/>
 </>}
 case 'u18':{const model=localAt(s,'Đọc nôm na'),move=ease((l-model)/1.3),pending=p('Bảng này',.4);return <>
  <Canvas title="Nghĩa vụ thay đổi cũng làm dòng tiền kỳ thay đổi" sub="Minh họa cơ chế · không phân rã toàn bộ khoản 65.000 tỷ thành một giao dịch" ground>
   <Project x={870} y={750}/><g transform={`translate(${lerp(420,720,move)} 650)`}><rect width="230" height="95" fill={P.blue} stroke={P.ink} strokeWidth="6"/><path d="M230 30h85v65h-85Z" fill={P.pale} stroke={P.ink} strokeWidth="6"/><circle cx="50" cy="100" r="24" fill={P.ink}/><circle cx="270" cy="100" r="24" fill={P.ink}/><T x={112} y={60} color={P.paper} size={27}>VẬT TƯ</T></g>
   <Reveal p={move}><Paper x={440} y={300} title="PHẢI TRẢ" stamp="CÒN NGHĨA VỤ" color={P.red}/><CashBox x={1430} y={550} level={.65} title="TIỀN CÓ THỂ CHƯA TRẢ"/><T x={1570} y={790} size={24}>Còn tiền, nhưng còn nghĩa vụ</T><T x={820} y={220} size={29}>Nhận hàng hôm nay; còn nghĩa vụ thanh toán</T></Reveal>
   <Reveal p={pending}><T x={1150} y={850} size={31} color={P.red}>Chưa biết từng hạn trả · chưa chứng minh trả chậm</T></Reveal>
  </Canvas><Report file="payables-row" title="Tăng các khoản phải trả: điều chỉnh hơn 65.000 tỷ" seconds={model} height={300}/>
 </>}
 case 'u20':{const invest=p('Trong đó',.8),finance=p('Chỗ này',.4);return <>
  <Canvas title="Đầu tư thuần có thể lớn hơn tiền kinh doanh tạo thêm" sub="6T2025 · nhiều hoạt động đầu tư, không chỉ xây một nhà máy" ground>
   <CashBox x={450} y={485} level={.75-.4*invest}/><House x={1320} y={430} label="NHIỀU HOẠT ĐỘNG ĐẦU TƯ" w={320}/><Transfer x1={770} y1={570} x2={1270} y2={570} p={invest}/>
   <T x={1450} y={760} size={60} color={P.red}>≈ −93.000 tỷ</T><T x={610} y={745} size={30}>Dòng kinh doanh đang dương</T>
   <Reveal p={finance}><T x={1060} y={880} size={37} color={P.blue}>Còn phải xem phía huy động vốn</T></Reveal>
  </Canvas><Footage file="build-a" start={2.6} seconds={Math.min(3.2,localAt(s,'Trong đó'))} label="Công trình minh họa · không phải cơ sở hay toàn bộ đầu tư Vingroup"/>
 </>}
 case 'u21':{const incoming=p('thu từ đi vay',.9),outgoing=p('Đồng thời',.9),net=p('Chênh riêng',.4);return <>
  <Canvas title="Một cửa tiền vào, một cửa tiền ra" sub="6T2025 · chênh hai dòng vay/trả gốc khác toàn bộ dòng tiền tài chính" ground>
   <House x={390} y={450} label="BÊN CHO VAY"/><CashBox x={1300} y={530} level={.2+.65*incoming-.38*outgoing}/>
   <Reveal p={incoming}><T x={1050} y={330} size={43} color={P.green}>Vay mới: +130.467 tỷ</T><Transfer x1={650} y1={520} x2={1285} y2={570} p={incoming}/></Reveal>
   <Reveal p={outgoing}><T x={1050} y={820} size={43} color={P.red}>Trả gốc: −78.158 tỷ</T><Transfer x1={1285} y1={680} x2={650} y2={620} p={outgoing}/></Reveal>
   <Reveal p={net}><T x={1080} y={920} size={38}>Chênh riêng hai dòng: +52.309 tỷ</T></Reveal>
  </Canvas><Footage file="read-e" seconds={Math.min(3,localAt(s,'thu từ đi vay'))}/>
 </>}
 case 'u22':{const money=p('Vay mới',1),term=p('đồng thời tạo thêm',.5),limit=p('Bảng tổng hợp',.4);return <>
  <Canvas title="Khoản vay mới: thêm tiền và thêm hạn trả" sub="Mô hình tác động · không truy từng khoản vay vào một dự án cụ thể" ground>
   <House x={390} y={470} label="BÊN CHO VAY"/><CashBox x={860} y={540} level={.25+.5*money}/><Transfer x1={650} y1={600} x2={830} y2={640} p={money}/>
   <Reveal p={term}><Day x={1360} y={300} month="NGHĨA VỤ MỚI" title="THÊM HẠN TRẢ VỀ SAU" day="ĐẾN HẠN" color={P.red}/><Paper x={1380} y={620} title="HỢP ĐỒNG VAY" stamp="CÒN NGHĨA VỤ" color={P.red}/></Reveal>
   <Reveal p={limit}><T x={1080} y={880} size={30}>Bảng tổng hợp chưa chỉ ra vay nào đi vào dự án nào</T></Reveal>
  </Canvas><Photograph file="ocean-water" seconds={4.7} label="Ocean Park3 · ảnh tư liệu bối cảnh tài sản"/><Footage file="contract-a" from={4.7} seconds={2}/>
 </>}
 case 'u23':return <Bridge s={s} time={time}/>;
 case 'u24':{const buyers=p('người mua trả trước',.4),supplier=p('nhà cung cấp',.4),different=p('Chúng không',.4),read=localAt(s,'Muốn biết');return <>
  <Canvas title="Nợ phải trả rộng hơn một khoản vay ngân hàng" sub="Đọc theo bản chất nghĩa vụ · không nhân tất cả với cùng một lãi suất" ground>
   <Reveal p={buyers}><Person x={470} y={730} shirt={P.green} arm={buyers*.5}/><T x={470} y={805} size={27}>NGƯỜI MUA ỨNG TRƯỚC</T><g transform={`translate(575 ${lerp(225,345,buyers)}) scale(.85)`}><Paper x={0} y={0} title="ỨNG TRƯỚC" stamp="CÒN PHẢI GIAO"/></g></Reveal>
   <Reveal p={supplier}><Person x={1000} y={730} hat arm={supplier*.5}/><T x={1000} y={805} size={27}>NHÀ CUNG CẤP</T><g transform={`translate(1100 ${lerp(225,345,supplier)}) scale(.85)`}><Paper x={0} y={0} title="HÓA ĐƠN" stamp="CÒN PHẢI TRẢ" color={P.red}/></g></Reveal>
   <House x={1510} y={450} label="KHOẢN VAY"/><Reveal p={different}><T x={1620} y={735} size={27}>LÃI + GỐC|THEO HỢP ĐỒNG</T></Reveal>
   <Reveal p={different}><T x={1060} y={890} size={33}>Nghĩa vụ khác nhau → hợp đồng và cách trả khác nhau</T></Reveal>
  </Canvas><Footage file="contract-c" from={read} seconds={Math.min(5,s.duration-read)}/>
 </>}
 default:return null;
 }}
function Bridge({s,time}:ShotProps){const c=clock(s,time),scales=[42582.366,113331.093,20297.22,74200.931,74759.825,74759.825],previous=[0,42582.366,113331.093,20297.22,74200.931,0];
 const phrases=['Tiền ban đầu','Kinh doanh bổ sung','đầu tư lấy ra','tài chính bổ sung','điều chỉnh tỷ giá','Cuối kỳ'],names=['ĐẦU KỲ','KINH DOANH','ĐẦU TƯ','TÀI CHÍNH','TỶ GIÁ','CUỐI KỲ'];
 return <>
  <Canvas title="Cầu tiền: phải nối được từ đầu kỳ tới cuối kỳ" sub="6T2025 · sơ đồ quy mô theo số đối chiếu; nhãn số làm tròn như lời dẫn">
   <path d="M340 790H1840" stroke={P.ink} strokeWidth="3"/>{names.map((n,i)=>{const x=395+i*240,p=c.p(phrases[i],.6),a=previous[i],b=scales[i],h=Math.abs(b-a)*.0039,y=790-Math.max(a,b)*.0039,col=i===2?P.red:i===0||i===5?P.blue:P.green;return <g key={n} opacity={p}><rect x={x} y={y+(1-p)*h} width="130" height={Math.max(3,p*h)} fill={col}/><T x={x+65} y={850} size={25}>{n}</T>{i===0&&<T x={x+65} y={y-25} size={29}>≈ 42.600</T>}{i===5&&<T x={x+65} y={y-25} size={29}>≈ 74.800</T>}{i>0&&i<5&&<T x={x+65} y={y-25} size={35}>{i===2?'−':'+'}</T>}</g>})}<T x={1050} y={925} size={28}>Tiền và tương đương tiền · tỷ VND</T>
  </Canvas><Report file="cash-page" title="Nối dòng tiền từ đầu tới cuối kỳ" seconds={localAt(s,'Tiền ban đầu')} height={580}/>
 </>;
}
