import {useEffect,useState} from 'react';
import {AbsoluteFill,Audio,Img,Sequence,useCurrentFrame,delayRender,continueRender,cancelRender} from 'remotion';
import {sf,ease,type DocScene,type DocPlan} from './core';
import {DocumentaryScene} from './scenes';
import {spoken} from './art';

function Fonts(){
  const[h]=useState(()=>delayRender('Local Vietnamese documentary fonts'));
  useEffect(()=>{Promise.all([...([400,600,700,800].map(w=>document.fonts.load(`${w} 36px DocSans`))),document.fonts.load('800 50px DocDisplay'),document.fonts.load('800 50px DocTitle')]).then(()=>continueRender(h)).catch(cancelRender)},[h]);
  return <style>{`@font-face{font-family:DocSans;src:url('${sf('BeVietnamPro-Regular.ttf')}');font-weight:400}@font-face{font-family:DocSans;src:url('${sf('BeVietnamPro-SemiBold.ttf')}');font-weight:600}@font-face{font-family:DocSans;src:url('${sf('BeVietnamPro-Bold.ttf')}');font-weight:700 900}@font-face{font-family:DocDisplay;src:url('${sf('Baloo2-ExtraBold.ttf')}');font-weight:800}@font-face{font-family:DocTitle;src:url('${sf('Baloo2-ExtraBold.ttf')}');font-weight:800}`}</style>;
}
function Scene({scene,plan}:{scene:DocScene;plan:DocPlan}){
  const time=useCurrentFrame()/30;
  return <DocumentaryScene scene={scene} time={time} assets={plan.assets}/>;
}
export function DocumentaryFilm({plan,previewAudio=false}:{plan:DocPlan;previewAudio?:boolean}){
  const t=useCurrentFrame()/30;
  const scene=plan.scenes.find(s=>t>=s.start&&t<s.start+s.duration)??plan.scenes.at(-1);
  if(!scene)return <AbsoluteFill style={{background:'#0b1726'}}/>;
  const local=t-scene.start;
  const pose=[...scene.poses].reverse().find(p=>local>=p.time)??scene.poses[0];
  const caption=scene.captions.find(c=>local>=c.start&&local<c.end);
  const settle=1-ease((local-pose.time)/.18);
  const host=scene.id==='n02'?1-ease((local-(spoken(scene,'ví dụ minh họa',.47)-1.5))/.35):0;
  return <AbsoluteFill style={{background:'#0b1726',overflow:'hidden',fontFamily:'DocSans'}}>
    <Fonts/>
    {plan.scenes.map(s=><Sequence key={s.id} from={Math.round(s.start*30)} durationInFrames={Math.round(s.duration*30)} premountFor={6}><Scene scene={s} plan={plan}/></Sequence>)}
    <div style={{position:'absolute',left:25+100*host,top:800-440*host+settle*7,width:250+150*host,height:255+215*host,filter:'drop-shadow(0 8px 12px #0005)'}}><Img src={sf('owl/'+pose.pose+'.png')} style={{width:'100%',height:'100%',objectFit:'contain'}}/></div>
    {caption&&<div style={{position:'absolute',bottom:35,left:305,right:75,textAlign:'center',fontSize:35,lineHeight:1.45,fontWeight:600,color:'#fff'}}><span style={{background:'rgba(7,17,29,.94)',padding:'7px 14px',boxDecorationBreak:'clone',borderRadius:4}}>{caption.text}</span></div>}
    {previewAudio&&<Audio src={sf('final-mix.wav')}/>}
  </AbsoluteFill>;
}
