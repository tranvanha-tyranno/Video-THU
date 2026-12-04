import {useEffect,useState} from 'react';
import {AbsoluteFill,Audio,Img,cancelRender,continueRender,delayRender,staticFile,useCurrentFrame} from 'remotion';
import {TransitionSeries,linearTiming} from '@remotion/transitions';
import type {TransitionPresentationComponentProps} from '@remotion/transitions';
import {C,Stage} from './common';
import type {Plan,Scene} from './common';
import {Intro} from './Intro';
import {Cost} from './Cost';
import {Profit} from './Profit';
import {Cash} from './Cash';
import {Funding} from './Funding';
import {Risk} from './Risk';
export type {Plan,Scene} from './common';
export type Props={plan:Plan;square?:boolean;previewAudio?:boolean};
const titles:Record<string,string>={u01:'GẦN 76 TỶ MỖI NGÀY LÀ KHOẢN GÌ?',u02:'TÀI SẢN LỚN, TIỀN VẪN PHẢI VỀ ĐÚNG LÚC',u03:'CÙNG MỞ BÁO CÁO GỐC',u04:'ĐỌC ĐÚNG KỲ, ĐÚNG PHẠM VI',u05:'PHÉP CHIA ĐỨNG SAU TIÊU ĐỀ',u06:'TÁCH LÃI VAY KHỎI PHÍ PHÁT HÀNH',u07:'GHI CHI PHÍ KHÁC VỚI CHUYỂN TIỀN',u08:'THEO DẤU TIỀN LÃI ĐÃ TRẢ',u09:'CÙNG KHOẢN LÃI, HAI THÁNG KHÁC NHAU',u10:'VỐN HÓA: CHI PHÍ ĐI VÀO TÀI SẢN',u11:'LÃI VAY ĐÃ NẰM TRONG PHÉP TÍNH',u12:'LỢI NHUẬN CUỐI BẢNG ĐẾN TỪ ĐÂU?',u13:'MỞ ĐÚNG KHOẢN THU NHẬP TÀI TRỢ',u14:'GHI NHẬN THU NHẬP KHÁC NHẬN TIỀN',u16:'BÁN CHỊU: CÓ LÃI, TIỀN CÓ THỂ CHƯA VỀ',u17:'DÒNG TIỀN KINH DOANH ĐÃ LÀ SỐ THUẦN',u18:'PHẢI TRẢ CŨNG LÀM DÒNG TIỀN THAY ĐỔI',u19:'NHẬN TIỀN TRƯỚC, NGHĨA VỤ VẪN CÒN',u20:'TIỀN ĐẦU TƯ ĐI RA LỚN HƠN',u21:'HAI CỬA: VAY MỚI VÀ TRẢ GỐC',u22:'THÊM TIỀN HÔM NAY, THÊM HẠN TRẢ SAU',u23:'NỐI SỐ DƯ ĐẦU KỲ TỚI CUỐI KỲ',u24:'NỢ PHẢI TRẢ RỘNG HƠN KHOẢN VAY',u25:'TIỀN VỀ CHẬM, HẠN TRẢ CÓ THỂ KHÔNG LÙI',u26:'TÁI CẤP VỐN PHỤ THUỘC ĐIỀU KIỆN',u28:'SỐ CỦA KỲ NÀO, GIỮ ĐÚNG KỲ ĐÓ',u29:'TRỞ LẠI CON SỐ 75,8 TỶ',u30:'BA CÂU HỎI ĐỂ ĐỌC SÂU HƠN',u31:'ĐÈN MÌNH VẪN ĐỂ SÁNG Ở ĐÂY'};
const chapterNames=['MỞ ĐẦU','CON SỐ TRÊN TIÊU ĐỀ','CHI PHÍ VÀ TIỀN ĐÃ TRẢ','NGUỒN LỢI NHUẬN','DÒNG TIỀN KINH DOANH','VAY VÀ NGHĨA VỤ','TIỀN VỀ / HẠN TRẢ','ĐỌC SÂU HƠN'];
const body={fontFamily:'ClarityBody',fontWeight:700};
// An opaque paper edge replaces the old diagram; numeric states never blend.
function PaperReveal({children,presentationProgress:p,presentationDirection}:TransitionPresentationComponentProps<Record<string,never>>){
 if(presentationDirection==='exiting')return <AbsoluteFill>{children}</AbsoluteFill>;
 const t=1-Math.pow(1-p,2);
 return <AbsoluteFill style={{clipPath:`inset(0 0 0 ${100*(1-t)}%)`}}>{children}{p>0&&p<1&&<div style={{position:'absolute',left:`${100*(1-t)}%`,top:205,bottom:205,width:18,background:'linear-gradient(90deg, #172b4725, transparent)',borderLeft:'2px solid #c8c1b0'}}/>}</AbsoluteFill>;
}
function Fonts(){
 const [h]=useState(()=>delayRender('Bundled Vietnamese fonts'));
 useEffect(()=>{Promise.all([['ClarityBody','BeVietnamPro-Bold.ttf','700'],['ClarityTitle','Baloo2-ExtraBold.ttf','800']].map(async([family,file,weight])=>{const font=new FontFace(family,`url("${staticFile('vingroup-clarity/'+file)}")`,{weight});document.fonts.add(await font.load());})).then(()=>continueRender(h)).catch(cancelRender)},[h]);return null;
}
function Art({s,time}:{s:Scene;time:number}){
 if(['u01','u02','u03','u04'].includes(s.id))return <Intro s={s} time={time}/>;
 if(['u05','u06','u07','u08','u09','u10'].includes(s.id))return <Cost s={s} time={time}/>;
 if(['u11','u12','u13','u14','u16'].includes(s.id))return <Profit s={s} time={time}/>;
 if(['u17','u18','u19','u20'].includes(s.id))return <Cash s={s} time={time}/>;
 if(['u21','u22','u23','u24'].includes(s.id))return <Funding s={s} time={time}/>;
 return <Risk s={s} time={time}/>;
}
function SceneSurface({s}:{s:Scene}){
 const f=useCurrentFrame();const time=Math.min(s.start+s.duration-.001,s.start+f/30);
 return <AbsoluteFill style={{background:C.paper,overflow:'hidden'}}>
  <Stage><Art s={s} time={time}/></Stage>

 </AbsoluteFill>;
}
function World({plan,square}:{plan:Plan;square:boolean}){
 const duration=plan.transitionFrames;
 const time=useCurrentFrame()/30;
 const current=plan.scenes.find(s=>time>=s.start&&time<s.start+s.duration)??plan.scenes[plan.scenes.length-1];
 return <AbsoluteFill style={{background:C.paper}}>
  <TransitionSeries>{plan.scenes.flatMap((s,i)=>[
   ...(i?[<TransitionSeries.Transition key={'t'+s.id} presentation={{component:PaperReveal,props:{}}} timing={linearTiming({durationInFrames:duration})}/>]:[]),
   <TransitionSeries.Sequence key={s.id} durationInFrames={Math.round(s.duration*30)+(i<plan.scenes.length-1?duration:0)}><SceneSurface s={s}/></TransitionSeries.Sequence>
  ])}</TransitionSeries>
  {!square&&<><div style={{position:'absolute',left:310,top:35,...body,fontSize:18,color:C.muted,letterSpacing:1.6}}>{chapterNames[current.chapter]} · {current.id.slice(1)}</div><div style={{position:'absolute',left:310,top:75,right:90,fontFamily:'ClarityTitle',fontWeight:800,fontSize:51,color:C.ink,lineHeight:1.35}}>{titles[current.id]}</div><div style={{position:'absolute',left:310,top:167,width:140,height:5,background:C.gold}}/></>}
  <div style={{position:'absolute',left:310,top:879,right:80,...body,fontSize:18,color:C.muted,lineHeight:1.35}}>{current.source}</div>
  {/* The canonical mascot is outside all page transitions. No logo layers. */}
  <Img src={staticFile('vingroup-clarity/owl.png')} style={{position:'absolute',left:60,top:600,width:200,height:275,objectFit:'contain'}}/>
 </AbsoluteFill>;
}
export function Film({plan,square=false,previewAudio=false}:Props){
 const frame=useCurrentFrame(),time=frame/30;
 const s=plan.scenes.find(s=>time>=s.start&&time<s.start+s.duration)??plan.scenes[plan.scenes.length-1];
 const caption=s.captions.find(c=>time>=c.start&&time<c.end);
 return <AbsoluteFill style={{background:square?C.ink:C.paper,overflow:'hidden'}}>
  <Fonts/>
  {square?<><div style={{position:'absolute',left:65,right:65,top:40,height:170,display:'flex',alignItems:'center',justifyContent:'center',textAlign:'center',fontFamily:'ClarityTitle',fontWeight:800,fontSize:45,color:C.paper,lineHeight:1.35}}>{titles[s.id]}</div><div style={{position:'absolute',left:0,top:236,width:1920,height:1080,transform:'scale(.5625)',transformOrigin:'top left'}}><World plan={plan} square/></div></>:<World plan={plan} square={false}/>}
  {caption&&<div style={{position:'absolute',left:square?65:310,right:square?65:90,bottom:square?65:48,textAlign:'center',...body,color:'#ffe184',fontSize:square?37:44,lineHeight:1.4}}><span style={{background:C.ink,boxDecorationBreak:'clone',padding:'7px 16px',borderRadius:4}}>{caption.text}</span></div>}
  {previewAudio&&<Audio src={staticFile('vingroup-clarity/final-mix.wav')}/>}
 </AbsoluteFill>;
}
