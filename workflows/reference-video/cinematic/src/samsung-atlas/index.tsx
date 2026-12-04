import React from 'react';
import {AbsoluteFill,Img,OffthreadVideo,Sequence,staticFile,useCurrentFrame} from 'remotion';
import {Back,Block,Die,Heading,Path,Text,ramp,seq,ink,paper,white,mint,green,gold,red,blue} from './world';
import {Compare,Street,Retail,Share,Flow,Queue,Ledger,Plant,MapEnd} from './scenes';
const url=staticFile;
const figures:any={annual:['43,6','Cả năm 2025','Toàn công ty'],quarter:['57,2','Quý I/2026','Toàn công ty'],ds:['53,7','Quý I/2026','Bán dẫn'],mx:['2,8','Quý I/2026','Điện thoại & mạng'],latest:['107,4','Quý III/2026','Toàn công ty']};
function Document({f,e,id}:any){
 const [value,period,scope]=figures[id],b=e.sourceBoxPDF,l=f-e.fromFrame,focus=ramp(l,12,64);
 const w=1415+27*focus,h=w*9/16,x=1880-w,y=510-h/2;
 return <AbsoluteFill style={{background:paper,color:ink}}>
 <div style={{position:'absolute',left:58,top:85,fontSize:27,color:green}}>SAMSUNG ELECTRONICS</div>
 <div style={{position:'absolute',left:58,top:272,fontSize:35}}>{period}</div><div style={{position:'absolute',left:58,top:325,font:'800 115px Baloo',lineHeight:1.2}}>{value}</div>
 <div style={{position:'absolute',left:61,top:461,fontSize:33}}>nghìn tỷ won</div>
 <div style={{position:'absolute',left:61,top:563,fontSize:28,lineHeight:1.6}}>Lãi hoạt động<br/>{scope}</div>
 <div style={{position:'absolute',left:x,top:y,width:w,height:h,outline:'2px solid #BCCBC3'}}><Img src={url('pages/'+id+'.png')} style={{width:'100%',height:'100%'}}/><div style={{position:'absolute',left:b[0]/1440*w,top:b[1]/810*h,width:(b[2]-b[0])/1440*w,height:(b[3]-b[1])/810*h,outline:'4px solid #B54B32',opacity:.35+.65*focus}}/></div>
 <div style={{position:'absolute',right:40,top:930,fontSize:23,color:green}}>{e.source} · Trang {e.page} · {e.unit}</div></AbsoluteFill>
}
function Portrait({f}:any){const p=ramp(f,560,725);return <AbsoluteFill style={{background:ink,color:white}}><Img src={url('phone-full.jpg')} style={{position:'absolute',left:1050-8*p,top:75-7*p,width:627+16*p,height:784+20*p,objectFit:'contain'}}/><div style={{position:'absolute',left:115,top:209,color:mint,fontSize:31}}>SỰ THẬT ẨN GIẤU</div><div style={{position:'absolute',left:110,top:280,font:'800 92px Baloo'}}>Mình là Cú Đèn.</div><div style={{position:'absolute',left:116,top:445,fontSize:40}}>Từ chiếc máy trên tay<br/>đến linh kiện bên trong.</div><div style={{position:'absolute',left:1050,top:906,fontSize:22,color:mint}}>Điện thoại Samsung · ảnh tư liệu</div></AbsoluteFill>}
function Bench({f}:any){const close=f>=6619,t=close?f-6619:f-1971;
 const p=ramp(t,0,80),q=ramp(t,80,165),lit=close?ramp(t,350,415):1;
 return <><Back dark/><Heading dark label={close?'CÚ ĐÈN  /  LỜI KẾT':'BỘ NHỚ  /  LINH KIỆN'} title={close?(t<165?'Điện thoại hay bộ nhớ?':t<303?'Mình nghe bạn ở bình luận':'Đèn mình vẫn để sáng'):'Bên trong hệ thống'}/>
 <Block x={302} y={548} w={821} h={55} d={124} front="#A5BBB1" top="#D6E3D6"/><Block x={363} y={605} w={23} h={74} d={12}/><Block x={1062} y={605} w={23} h={74} d={12}/>
 <g transform={`rotate(${close?-9+9*ramp(t,289,352):0} 936 495)`}><path d="M879 495h118m-61 0l55-125-84-98" fill="none" stroke={mint} strokeWidth="13" strokeLinejoin="round"/><circle cx="992" cy="371" r="11" fill={gold}/><path d="M847 324q-4-61 55-66l27 30Z" fill={gold} stroke={ink} strokeWidth="4"/>
 <path d="M848 320l-169 182h242l-7-211Z" fill={gold} opacity={.035+.34*lit}/></g>
 <g transform={`translate(${520+80*p} ${493-16*p})`}><Die k={1.15} x={0} y={0}/></g>
 <g transform={`translate(${close?860-127*ramp(t,155,237):733} 468) rotate(${-6+6*q})`}><path d="M-49-27h97l-12 73h-97Z" fill={paper} stroke={ink} strokeWidth="3"/>{seq(3,i=><Path d={`M-36 ${-10+i*14}h${55-i*7}`} color={green} width={3}/>)}</g>
 {close&&t<160&&<g transform={`translate(${484+40*p} 420)`}><rect x="-33" y="-54" width="60" height="105" rx="8" fill={blue} stroke={ink} strokeWidth="6"/><circle cy="40" r="3" fill={ink}/></g>}</>}
function Calendar(){return <><Back/><Heading label="SAMSUNG ELECTRONICS  /  KẾT QUẢ ĐÃ CÔNG BỐ" title="Đến quý III/2026"/><Text display x={760} y={498} size={150} color={green} align="middle">Quý III/2026</Text></>}
function Scene({f}:any){
 if(f<188)return <Compare f={f}/>;if(f<788)return <Street f={f} intro/>;if(f<890)return <Retail f={f}/>;if(f<1194)return <Street f={f}/>;
 if(f<1633)return <Share f={f}/>;if(f<2312)return <Bench f={f}/>;if(f<3108)return <Flow f={f} fast={f>=2590}/>;
 if(f<3533)return <Queue f={f}/>;if(f<4202)return <Ledger f={f}/>;if(f<5217)return <Plant f={f}/>;if(f<5624)return <Queue f={f} reverse/>;
 if(f<5673)return <Calendar/>;if(f<6106)return <MapEnd f={f}/>;if(f<6459)return <Share f={f} recap/>;if(f<6619)return <Street f={f} end/>;return <Bench f={f}/>;
}
export function Atlas({plan}:any){const f=useCurrentFrame(),s=plan.scenes.findLast((s:any)=>f>=Math.round(s.start*30)),local=(f-Math.round(s.start*30))/30,pose=s.poseCues.findLast((p:any)=>p.time<=local)??s.poseCues[0],cap=plan.captions.find((c:any)=>c.startMs<=f/30*1000&&f/30*1000<c.endMs);
 const ev=Object.entries(plan.fullEvidence).find(([_,v]:any)=>v.fromFrame<=f&&f<v.toFrame),w=plan.liveWindows.find((w:any)=>f>=w.fromFrame&&f<w.toFrame);
 return <AbsoluteFill style={{background:ink,fontFamily:'Viet',fontWeight:700}}><style>{`@font-face{font-family:Viet;src:url('${url('fonts/BeVietnamPro-Bold.ttf')}');font-weight:700}@font-face{font-family:Baloo;src:url('${url('fonts/Baloo2-ExtraBold.ttf')}');font-weight:800}`}</style>
 {w?<><Sequence from={w.fromFrame} durationInFrames={w.toFrame-w.fromFrame} layout="none"><OffthreadVideo muted src={url('media/'+w.asset+'.mp4')} startFrom={Math.round(w.sourceOffset*30)} style={{width:'100%',height:'100%',objectFit:'contain'}}/></Sequence><div style={{position:'absolute',top:43,left:56,color:white,background:ink,padding:'9px 18px',fontSize:23}}>Tư liệu minh họa</div></>:ev?<Document f={f} id={ev[0]} e={ev[1]}/>:f>=528&&f<788?<Portrait f={f}/>:<svg width="1920" height="1080" viewBox="0 0 1440 810"><Scene f={f}/></svg>}
 <Img src={url('owl/'+pose.pose+'.png')} style={{position:'absolute',left:45,bottom:30,width:255,height:300,objectFit:'contain'}}/>
 {cap&&<div style={{position:'absolute',left:310,right:36,top:987,textAlign:'center',color:white,fontSize:40,lineHeight:'57px'}}><span style={{background:'rgba(14,33,34,.94)',padding:'7px 17px',borderRadius:7,whiteSpace:'nowrap'}}>{cap.text}</span></div>}
 </AbsoluteFill>;
}
