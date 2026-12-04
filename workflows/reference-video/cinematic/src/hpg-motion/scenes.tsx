import React from 'react';
import {staticFile} from 'remotion';
import {e,I,Y,M,P,tx,tr,Person,Night,Lamp} from './art';
import clock from './clock.json';
export type Beat=typeof clock[number];
const box=(x:number,y:number,w:number,h:number,color:string,r=0)=><rect x={x} y={y} width={w} height={h} rx={r} fill={color}/>;
function wheel(x:number,y:number,turn:number){return <g transform={tr(x,y)+' rotate('+turn+')'}><circle r="26" fill={I}/><circle r="13" fill="#bcd3cb"/><path d="M-9 0h18M0-9v18" stroke="#576a74" strokeWidth="4"/></g>}
function Steel({x,y}:{x:number;y:number}){return <g transform={tr(x,y)} stroke={I} strokeWidth="5"><path d="M-83-5q2-80 72-80l57-1q90 12 69 99-14 75-90 78l-34-5z" fill="#899ca6"/><circle r="83" fill="#b9c9c9"/>{[67,54,40,26].map(r=><circle key={r} r={r} fill={r===26?'#344859':'none'} strokeWidth={r===26?5:2}/>)}<path d="M-5-81l39-1m-22 7 47-1" stroke="#e4ece8"/></g>}
export function Mill({s,f}:{s:Beat;f:number}){
 const second=s.id==='cost',land=143,depart=e(f,155,200), truck=930*(depart+(second?1-e(f,0,67):0)), lift=e(f,34,57),cross=e(f,57,117),down=e(f,117,land);
 const x=610+621*cross, y=650-207*lift+187*down;
 const trolley=x-621*e(f,168,200),magnetY=650-83-115*(1-e(f,3,31))-207*lift+187*down-95*e(f,148,168);
 const value=second?e(f,81,117):0,ready=e(f,129,153);
 return <svg width="1920" height="1080"><rect width="1920" height="1080" fill="#dee7de"/>
 {Array.from({length:8},(_,i)=><g key={i}>{box(i*270-25,190,224,188,'#b7d1cd')}<path d={'M'+(i*270+80)+' 192v185m-102-92h223'} stroke="#e4ebe3" strokeWidth="12"/></g>)}
 {box(0,389,1920,362,'#c5d5ca')}{box(0,749,1920,331,'#eae1c9')}
 <path d="M0 228H1920m-1920 37H1920" stroke="#354e59" strokeWidth="12"/>{Array.from({length:21},(_,i)=><path key={i} d={'M'+(i*96)+' 262l46-35 49 35'} stroke="#678389" strokeWidth="6" fill="none"/>)}
 {tx(96,110,second?'Cuộn kế tiếp':'Một cuộn thép',66)}{tx(1470,100,'Giá bán: 10 đồng',37)}
 <Person x={940} y={724} role="buyer" flip={-1} scale={.66} gesture={.16+.72*e(f,108,139)-.55*e(f,161,182)} nod={7*Math.sin(Math.PI*e(f,140,160))}/>
 <g transform={tr(truck,0)}>{box(1076,697,370,22,'#9d694b',5)}{box(1084,716,435,14,I,3)}<path d="M1410 698v-102q0-12 13-12h69l45 66v62h-104z" fill="#ae5747" stroke={I} strokeWidth="6"/><path d="M1424 597h55l30 44h-85z" fill="#bbd8d6"/>{wheel(1122,740,truck*1.7)}{wheel(1469,740,truck*1.7)}<path d="m1144 701 21-21 23 21m94 0 23-21 20 21" fill="#725645" stroke={I} strokeWidth="5"/></g>
 {box(450,732,332,18,'#58727a',3)}<path d="m515 735 28-29 25 29m77 0 29-29 27 29" fill="#8e7156" stroke={I} strokeWidth="5"/>
 <Person x={280} y={756} scale={.96} role="operator" gesture={.14+.67*e(f,4,30)-.5*e(f,138,155)} nod={5*e(f,12,32)-8*e(f,55,88)}/>
 {box(344,621,47,111,'#526b71',7)}<path d="M340 622h64l-8-22h-46z" fill={I}/><circle cx="373" cy="604" r="7" fill={f>31&&f<148?Y:M}/>
 <defs><clipPath id="mill-floor"><rect width="1920" height="731"/></clipPath></defs>
 <g clipPath="url(#mill-floor)"><Steel x={x+(f>=land?truck:0)} y={y+(second?172*(1-e(f,0,28)):0)}/></g>
 <g transform={tr(trolley,0)}>{box(-63,237,126,41,'#d7aa48',9)}{[-41,41].map(v=><circle key={v} cx={v} cy="242" r="12" fill={I}/>)}<path d={'M-12 275V'+(magnetY-15)+'m24 0V275'} fill="none" stroke="#3c5361" strokeWidth="6"/>{box(-38,magnetY-19,76,20,'#d5a648',4)}{box(-29,magnetY-4,58,6,I)}</g>
 {tx(338,835,'Giá vốn',31)}{tx(1360,835,'Lãi gộp',31)}
 {Array.from({length:10},(_,i)=><g key={i} opacity={second?1:.25+.75*e(f,20+i*4,33+i*4)}>{box(338+i*118,859,108,55,i<8?'#59777c':i===8&&value>.5?'#59777c':'#288167',6)}</g>)}
 {tx(338,980,second&&value>.5?'9 đồng':'8 đồng',44)}{tx(1398,980,second&&value>.5?'1 đồng':'2 đồng',44,'#166653')}
 </svg>
}
export function Desk({s,f}:{s:Beat;f:number}){
 const hook=s.id==='hook',host=s.id==='host',bye=s.id==='bye',ending=s.id==='end';
 const p=host?e(f,38,94):hook?e(f,8,69):ending?1:0;
 const n=hook?e(f,82,130):host?e(f,135,190):e(f,75,140);
 return <svg width="1920" height="1080"><Night/>
 {tx(96,135,hook?(f<81?'Hòa Phát lãi gấp đôi':'Vì sao HPG giảm trong 3 tháng?'):host?'Hòa Phát':ending?'Lô thép kế tiếp':'Hẹn bạn ở sự thật tiếp theo.',67,'#fff4d0')}
 <path d="M0 750H1920v330H0z" fill="#203c4b"/><path d="M0 752h1920" stroke="#d6aa67" strokeWidth="8"/>
 <Person x={442} y={863} role="buyer" scale={1.56} gesture={.1+.85*p-.36*n} nod={-4+9*n}/><Person x={1530} y={866} flip={-1} role="keeper" scale={1.55} gesture={.1+.7*n} nod={4*Math.sin(Math.PI*e(f,64,118))}/>
 <g transform={tr(913,702)}><path d="M-340 0h733l58 44h-842z" fill="#cfa877" stroke={I} strokeWidth="7"/>{box(-365,44,784,26,'#976e4d')}{box(-340,69,22,145,'#7b604b')}{box(369,69,22,145,'#7b604b')}</g>
 <g transform={tr(948,698)+' rotate('+(-4+4*p)+')'}>{box(-233,-190,507,192,'#9a724c',7)}{box(-226,-185,493,178,'#ffedc7',4)}
 {host?<image href={staticFile('hpg-r01/port.jpg')} x="-208" y="-181" width="457" height="174" preserveAspectRatio="xMidYMid meet"/>:
 bye?<g><image href={staticFile('hpg-r01/port.jpg')} x="-205" y="-180" width="454" height="173" preserveAspectRatio="xMidYMid meet"/><g transform={'translate(-225,-185) scale('+e(f,43,104)+' 1)'}><rect width="493" height="178" rx="5" fill="#324e5c"/><path d="M19 0v178" stroke="#76949b" strokeWidth="4"/><Lamp x={244} y={90} lit={.3+.7*e(f,102,141)}/></g></g>:<>
 {tx(-185,-147,ending?'Giá bán':'Lợi nhuận',26)}{tx(59,-147,ending?'Giá vốn':'Giá HPG',26)}
 <path d="M-177-33v-65m51 65v-91" stroke={M} strokeWidth="28" strokeDasharray="130" strokeDashoffset={130*(1-p)}/>
 {ending?<g opacity={n}>{tx(70,-60,'?',64,'#aa523c')}</g>:<g opacity={n}>{tx(70,-63,'−5,8%',34,'#ad503d')}{tx(76,-24,'3 tháng',20)}</g>}</>}
 </g><Lamp x={1310} y={665} lit={bye?e(f,105,135):1}/></svg>
}
export function Value({s,f}:{s:Beat;f:number}){
 const rate=s.id==='rate',future=rate?1:e(f,69,135),offer=rate?e(f,3,52):0, revise=rate?e(f,114,150):0;
 return <svg width="1920" height="1080"><Night/>{tx(105,134,'Cùng một khoản tiền',70,P)}
 <Person x={349} y={819} scale={1.45} role="buyer" gesture={.16+.7*offer-.47*revise} nod={7*revise}/><Person x={1585} y={819} scale={1.45} role="keeper" flip={-1} gesture={.75*future}/>
 <path d="M463 664H1474" stroke={M} strokeWidth="7"/>{Array.from({length:13},(_,i)=><path key={i} d={'M'+(480+80*i)+' 652v27'} stroke={P} strokeWidth="4"/>)}
 {tx(496,767,'Hôm nay',43,P)}{tx(1198,767,'Sau 1 năm',43,P)}
 <g opacity={future} transform={tr(1310,600+25*(1-future))}>{box(-159,-126,318,107,'#f2d197',8)}{tx(0,-55,'110 đồng',58,I,'middle')}</g>
 {rate&&<><path d="M1261 572Q900 270 600 554" fill="none" stroke="#e0bb72" strokeWidth="5" strokeDasharray="750" strokeDashoffset={750*(1-offer)}/><g opacity={offer} transform={tr(610,584+30*(1-offer))}>{box(-190,-91,380,96,M,8)}{tx(0,-27,revise>.48?'91,67 đồng':'100 đồng',52,I,'middle')}</g>{tx(949,902,'Mức sinh lời yêu cầu: '+(revise>.48?'20%':'10%'),41,P,'middle')}</>}
 </svg>
}
