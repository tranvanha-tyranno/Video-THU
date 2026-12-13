import React from 'react';
import {AbsoluteFill,CanvasImage,Easing,interpolate,staticFile,delayRender,continueRender,cancelRender} from 'remotion';
export const gold='#ffca62', cyan='#79f3ff', snow='#f5f9ff', ink='#071127';
export const clamp=(t:number)=>Math.max(0,Math.min(1,t));
export const ramp=(t:number,a:number,b:number)=>interpolate(t,[a,b],[0,1],{extrapolateLeft:'clamp',extrapolateRight:'clamp',easing:Easing.bezier(.38,.02,.20,1)});
export const show=(t:number,a:number,b:number,d=9)=>ramp(t,a,a+d)*(1-ramp(t,b-d,b));
export const pos=(left:number,top:number,width:number,height:number):React.CSSProperties=>({position:'absolute',left,top,width,height});
const fontHandle=delayRender('Be Vietnam Pro');
new FontFace('Be', 'url('+staticFile('bold.ttf')+')',{weight:'700'}).load().then(face=>{document.fonts.add(face);continueRender(fontHandle)}).catch(cancelRender);
export const Picture=({name,x=0,y=0,w=1080,h=2160,alpha=1}:{name:string,x?:number,y?:number,w?:number,h?:number,alpha?:number})=><div style={{...pos(x,y,w,h),opacity:alpha}}><CanvasImage src={staticFile(name)} width={w} height={h} style={{width:w,height:h,display:'block'}}/></div>;
export const Plate=({f}:{f:number})=><Picture name={'plates/'+f+'.jpg'}/>;
export const Brand=()=> <div style={{...pos(77,221,102,112),filter:'drop-shadow(0 0 2px #bde4ff) drop-shadow(0px 4px 16px #001325)'}}><CanvasImage src={staticFile('v.png')} width={102} height={112} style={{width:102,height:112}} /></div>;
export const Title=({y,size=86,children,color=snow,opacity=1,dy=0,track=-.032,align='center',x=60,w=930}:{y:number,size?:number,children:React.ReactNode,color?:string,opacity?:number,dy?:number,track?:number,align?:'center'|'left'|'right',x?:number,w?:number})=><div style={{position:'absolute',left:x,top:y+dy,width:w,textAlign:align,fontFamily:'Be',fontWeight:700,fontSize:size,lineHeight:1.18,letterSpacing:track+'em',color,opacity,whiteSpace:'nowrap',textShadow:'0 3px 14px #010e22cc,0 6px 40px #031022aa'}}>{children}</div>;
export const Layer=({children,opacity=1}:{children:React.ReactNode,opacity?:number})=><svg width={1080} height={2160} viewBox="0 0 1080 2160" style={{position:'absolute',inset:0,opacity,overflow:'hidden'}}>{children}</svg>;
export const Glow=({x,y,r=36,fill=gold,opacity=1}:{x:number,y:number,r?:number,fill?:string,opacity?:number})=><g opacity={opacity}>{[1,.76,.5,.34,.22,.125].map((s,i)=><circle key={i} cx={x} cy={y} r={r*s} fill={i===5?'#fff':fill} opacity={[.045,.066,.115,.22,.5,.96][i]}/>)}</g>;
export const Back=({f,t}:{f:number,t:number})=><AbsoluteFill style={{backgroundColor:ink}}><div style={{...pos(-25+t*.032,-25,1080,2160),scale:1.08}}><Plate f={f}/></div></AbsoluteFill>;
export const Mark=({x,y,r,k,color=gold}:{x:number,y:number,r:number,k:number,color?:string})=><g transform={'translate('+x+' '+y+')'} opacity={k}>{[-1,1].map(i=>[-1,1].map(j=><path key={i*2+j} d={'M'+i*(r-27)+' '+j*r+' H'+i*r+' V'+j*(r-27)} stroke={color} strokeWidth={5} strokeLinecap="round" strokeLinejoin="round" fill="none"/>))}</g>;

