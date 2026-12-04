import {useEffect,useState} from 'react';
import {AbsoluteFill,Audio,Img,OffthreadVideo,Sequence,cancelRender,continueRender,delayRender,staticFile,useCurrentFrame} from 'remotion';
import type {Plan as OldPlan,Scene} from '../vingroup-clarity/common';
import {Info} from './Info';
export type Asset={id:string;kind:'video'|'photo'|'document'|'graphic';file:string;label:string;duration?:number};
export type Shot={id:string;scene:string;startFrame:number;endFrame:number;asset:string;overlay:string;phrase:string;role:string};
export type Plan=OldPlan&{assets:Record<string,Asset>;shots:Shot[]};
const ink='#0b1a30';
function Fonts(){const[h]=useState(()=>delayRender('Real-world edit fonts'));useEffect(()=>{Promise.all([['ClarityBody','BeVietnamPro-Bold.ttf','700'],['ClarityTitle','Baloo2-ExtraBold.ttf','800']].map(async([family,file,weight])=>{const f=new FontFace(family,`url("${staticFile('vingroup-real/'+file)}")`,{weight});document.fonts.add(await f.load())})).then(()=>continueRender(h)).catch(cancelRender)},[h]);return null}
function Picture({shot,asset}:{shot:Shot;asset:Asset}){
 const f=useCurrentFrame(),p=f/Math.max(1,shot.endFrame-shot.startFrame-1);
 if(asset.kind==='graphic')return <AbsoluteFill style={{background:'radial-gradient(ellipse at 70% 30%,#24446a,#0b1a30 70%)'}}/>;
 if(asset.kind==='document')return <AbsoluteFill style={{background:'#152a43'}}><Img src={staticFile('vingroup-real/'+asset.file)} style={{position:'absolute',left:80,top:90,width:1650,height:740,objectFit:'contain',transform:`scale(${1+p*.04})`}}/></AbsoluteFill>;
 return <AbsoluteFill style={{overflow:'hidden'}}>{asset.kind==='video'?<OffthreadVideo src={staticFile('vingroup-real/'+asset.file)} muted style={{width:'100%',height:'100%',objectFit:'cover'}}/>:<Img src={staticFile('vingroup-real/'+asset.file)} style={{width:'100%',height:'100%',objectFit:'cover',transform:`scale(${1.04+.045*p}) translateX(${(p-.5)*-.6}%)`}}/>}</AbsoluteFill>;
}
function World({plan,square}:{plan:Plan;square:boolean}){
 const frame=useCurrentFrame(),time=frame/30;const shot=plan.shots.find(x=>frame>=x.startFrame&&frame<x.endFrame)??plan.shots[plan.shots.length-1];
 const s=plan.scenes.find(x=>x.id===shot.scene) as Scene;const asset=plan.assets[shot.asset];
 const age=(frame-shot.startFrame)/30,duration=(shot.endFrame-shot.startFrame)/30;
 const persistent=['bridge','flows','timing','advance','late','profit-bars','evidence','support'].includes(shot.overlay);
 const informationOpacity=persistent||duration<4?1:Math.min(1,Math.max(0,(age-.4)/.3))*Math.min(1,Math.max(0,(5.1-age)/.45));
 return <AbsoluteFill style={{background:ink}}>
  {plan.shots.map(sh=><Sequence key={sh.id} from={sh.startFrame} durationInFrames={sh.endFrame-sh.startFrame} premountFor={12}><Picture shot={sh} asset={plan.assets[sh.asset]}/></Sequence>)}
  {asset.kind!=='graphic'&&<AbsoluteFill style={{opacity:asset.kind==='document'?1:informationOpacity,background:asset.kind==='document'?'linear-gradient(90deg,#08132105,#08132135)':'linear-gradient(90deg,#07132100 0%,#07132108 28%,#071321cc 63%,#071321dd 100%)'}}/>}
  <AbsoluteFill style={{background:'linear-gradient(180deg,#0713219c,transparent 16%,transparent 75%,#07132175)'}}/>
  <div style={{position:'absolute',left:70,right:70,top:35,color:'#fffdf5',fontFamily:'ClarityBody',fontWeight:700,fontSize:22,letterSpacing:.5,textShadow:'0 2px 8px #000',display:'flex',justifyContent:'space-between',gap:40}}><span style={{maxWidth:920}}>{asset.label}</span><span style={{color:'#ffe184',textAlign:'right',maxWidth:760}}>{s.source}</span></div>
  <AbsoluteFill style={{opacity:informationOpacity}}><Info s={s} time={time} mode={shot.overlay}/></AbsoluteFill>
  <div style={{position:'absolute',left:32,top:740,width:235,height:290,background:'radial-gradient(ellipse,#0b1a309c,transparent 70%)'}}/>
  <Img src={staticFile('vingroup-real/owl.png')} style={{position:'absolute',left:55,top:758,width:190,height:261,objectFit:'contain'}}/>
  {!square&&<Caption s={s} time={time}/>}
 </AbsoluteFill>;
}
function Caption({s,time,square=false}:{s:Scene;time:number;square?:boolean}){const cap=s.captions.find(c=>time>=c.start&&time<c.end);return cap?<div style={{position:'absolute',left:square?65:280,right:square?65:85,bottom:square?60:48,fontFamily:'ClarityBody',fontWeight:700,fontSize:square?37:44,lineHeight:1.4,color:'#ffe184',textAlign:'center'}}><span style={{padding:'7px 15px',background:'#071321e8',boxDecorationBreak:'clone',borderRadius:4}}>{cap.text}</span></div>:null}
export function Film({plan,square=false,previewAudio=true}:{plan:Plan;square?:boolean;previewAudio?:boolean}){
 const time=useCurrentFrame()/30,s=plan.scenes.find(s=>time>=s.start&&time<s.start+s.duration)??plan.scenes[plan.scenes.length-1];
 return <AbsoluteFill style={{background:ink,overflow:'hidden'}}><Fonts/>{square?<><div style={{position:'absolute',left:60,right:60,top:45,height:160,display:'flex',alignItems:'center',justifyContent:'center',fontFamily:'ClarityTitle',fontWeight:800,fontSize:48,lineHeight:1.3,textAlign:'center',color:'#fffdf5'}}>VINGROUP · PHÍA SAU<br/>75,8 TỶ MỖI NGÀY</div><div style={{position:'absolute',left:0,top:236,width:1920,height:1080,transform:'scale(.5625)',transformOrigin:'top left'}}><World plan={plan} square/></div><Caption s={s} time={time} square/></>:<World plan={plan} square={false}/>} {previewAudio&&<Audio src={staticFile('vingroup-real/final-mix.wav')}/>}</AbsoluteFill>;
}
