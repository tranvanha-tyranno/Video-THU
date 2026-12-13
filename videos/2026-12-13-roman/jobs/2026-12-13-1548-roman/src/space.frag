#version 330
out vec4 fin;
uniform float f;
#define V vec2
#define C vec3
#define PI 3.14159265
float ss(float a,float b,float x){return smoothstep(a,b,x);}
float ease(float a,float b){return ss(a,b,f);}
float sat(float x){return clamp(x,0.,1.);}
mat2 R(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
float hash(V v){C q=fract(v.xyx*vec3(.1031,.1030,.0973));q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float noise(V v){V i=floor(v),d=fract(v);d=d*d*(3.-2.*d);return mix(mix(hash(i),hash(i+V(1,0)),d.x),mix(hash(i+V(0,1)),hash(i+1.),d.x),d.y);}
float fb(V q){float z=0.,w=.54;for(int i=0;i<6;i++){z+=w*noise(q);w*=.49;q=mat2(1.72,-1.15,1.15,1.72)*q+V(17.8,70.7);}return z;}
float bell(float x){return exp(-abs(x));}
float soft(float x){return exp(-x*x);}
float ring(float x,float w){return 1.-ss(w,w+1.2,abs(x));}
C stars(V p,float sc){V q=p/sc,id=floor(q);float h=hash(id);V t=(fract(q)-.1-.8*V(hash(id+23.),hash(id+47.)))*sc;float r=length(t);float e=pow(h,9.);float br=(.5+.5*e)*(.9+.1*sin(h*537.+f*.034));float spot=soft(r/(.55+1.15*e))+e*.28*bell(r*.2);spot+=e*e*.42*(bell(abs(t.x)*2.+abs(t.y)*.245)+bell(abs(t.y)*2.+abs(t.x)*.245));return mix(C(.5,.74,1.),C(1.,.84,.62),hash(id-14.))*br*spot;}
C space(V p,float t){V u=(p-V(540,1080))/1080.;V q=R(.64)*u*2.+V(-.05,.12)+t*.00013;float m=fb(q*1.8+V(.1,4.2));float n=fb(q*3.+1.7*m);float band=soft(2.15*(q.x+.68*(m-.4)));float neb=pow(sat(1.32*(n-.15)),2.)*band;
 C c=C(.012,.027,.073)+.5*C(.026,.053,.092)*(1.-u.y)+C(.055,.17,.33)*neb+C(.06,.047,.17)*soft(1.5*(q.y-.5))*m;
 c+=mix(C(.032,.13,.19),C(.23,.106,.032),ss(.4,.85,m))*soft((n-.62)*10.)*band*.42;
 c+=stars(p+V(t*.035,t*.011)+69.,24.)*.48+stars(p+V(t*.054,-t*.027),59.)+stars(p-V(t*.013,0.),12.)*.19;
 return c;}
C ignite(V q,float rad,float t){float r=length(q);V d=q/(r+.0001);float theta=atan(q.y,q.x);float field=fb(d*4.+q*.002+t*.005);float a=fb(q*.009+d*.9+field+V(t*.01,0));float jets=pow(noise(d*310.+5.*field),3.);float plume=pow(fb(d*12.+a+V(t*.003,3.)),3.);
 float edge=r-rad;float k=ss(-1.,1.,edge);C chrom=mix(C(1,.43,.17),C(.37,.77,1.),.97);
 float spikes=0.;for(int i=0;i<3;i++){V l=R(.26+float(i)*PI/3.)*q;spikes+=bell(l.y*.45)*bell(l.x*.0028)+.33*bell(l.y*.057)*bell(l.x*.004);}
 C col=chrom*((.48+plume+.17*jets)*bell(edge*.0053)+(.7*jets+plume*1.2)*bell(edge*.019)+.8*bell(edge*.037)+spikes*.96);
 col+=C(.28,.5,.96)*.36*soft(r/480.)+C(.35,.55,.85)*bell(q.y*.65)*bell(q.x*.002);
 C sun=C(.72,.86,1.)+.49*a-.12*pow(sat(r/rad),3.)+.25*soft(edge/10.);return mix(sun,col,k);}
C globe(C sky,V p,float rad,float t){V uv=R(.29)*p/rad;float r=length(uv);float z=sqrt(max(0.,1.-r*r));C n=C(uv,z);C light=normalize(C(-.82,-.44,.18));float li=dot(n,light);
 if(r<1.02){V u=V(atan(n.x,n.z)+t*.003,asin(clamp(n.y,-1.,1.)));float w=fb(u*V(3.,6.)+7.124);float v=fb(u*V(4.,28.)+w);float storm=length((u-V(.16,.23))*V(.7,1.8));float lat=u.y+.065*w+.022*v+.03*soft(storm*5.);float n1=fb(V(u.x*1.9,lat*38.)+v*.7);float a=ss(.24,.68,n1+.21*sin(lat*15.)+.11*sin(lat*37.));
 C rock=mix(C(.07,.3,.43),C(.42,.75,.79),a);rock=mix(rock,mix(C(.63,.29,.12),C(1.,.8,.56),w),ss(.2,.8,.29+.22*sin(lat*13.)+.16*sin(lat*33.)+.28*n1));rock+=.29*(v-.37)+.12*soft((storm-.125)*54.);
 C col=rock*(.05+.97*pow(max(0.,li),.57))+C(.009,.02,.055)+C(.1,.44,.72)*pow(1.-z,3.)*(.33+max(0.,li));col+=C(.58,.89,1.)*soft((r-.995)*110.)*(.24+.86*sat(li));sky=mix(sky,col,1.-ss(1.-1.5/rad,1.,r));}
 sky+=C(.067,.31,.48)*bell((r-1.)*25.)*sat(.33+li);return sky;}
C occult(C sky,V v,float r){float d=length(v)-r;float ang=atan(v.y,v.x);C c=C(.016,.032,.067)+C(.025,.048,.08)*pow(sat(1.+d/r),3.)+C(.055,.095,.12)*soft((d+5.)/3.);c+=C(.67,.93,1.)*ring(d+1.,.65)*(.65+.29*sin(ang*3.+.8));c+=C(.13,.24,.31)*ring(d+13.,.28);return mix(sky,c,1.-ss(-1.,1.,d));}
C headlamp(V p,float on){
 V q=p-V(373.,1110.);q=R(.105)*q;float r=length(q);float a=atan(q.y,q.x);float x=q.x;float y=q.y;float layer=y-.15*x+.00004*x*x;C c=C(.009,.021,.052);
 float g=ss(-970.,-120.,layer);c+=C(.01,.047,.074)*g+C(.1,.26,.32)*soft((layer+442.)/87.);
 c+=C(.04,.18,.26)*soft((layer+397.)/6.);c=mix(c,c*.24,ring(layer+383.,5.));float cover=length(V(q.x*.79,q.y))+.066*q.x;
 if(cover<375.){c=C(.006,.014,.031)+C(.068,.11,.15)*soft((cover-356.)/7.);c+=C(.29,.41,.54)*ring(cover-365.,3.);c+=C(.044,.073,.145)*soft((cover-333.)/15.);}
 if(r<321.){
 float rid=fract(a*22.91831);float slats=smoothstep(.0,.98,rid);float glint=pow(.5+.5*cos(3.7*a-1.),4.);float mech=sin(r*.77)*.04;
 c=C(.067,.10,.16)*(.68+.7*sin(a*3.))+C(.32,.52,.68)*(.1+glint*.95+mech)*(.6*soft((r-271.)/27.)+.98*soft((r-312.)/6.));
 c+=C(.49,.81,.96)*(.21+.79*slats)*soft((r-283.)/9.)*(.5+glint);c+=C(.43,.77,.99)*(.36+.24*cos(4.*a)+.72*on)*(ring(r-302.,1.)+ring(r-260.,2.)+ring(r-242.,1.));
 if(r<231.){float gg=.56+.44*cos(a*2.+1.9);c=C(.017,.035,.075)+C(.10,.27,.44)*(.28+gg*slats)*(.65+.35*sin(r*.21))+.41*on;
 c+=C(.54,.84,1.)*(.48+.44*gg)*(ring(r-208.,1.)+ring(r-146.,2.)+soft((r-158.)/6.)+.52*ring(r-122.,4.));}
 if(r<130.){c=C(.023,.058,.091)+C(.24,.43,.66)*soft((r-120.)/7.)*(.68+.32*cos(a*3.))+.1*soft((q.y-66.)/25.);c+=C(.61,.82,1.)*(.55*soft(length((q-V(-42,-60.))/V(59.,22.)))+.47*soft(length((q-V(72.,27.))/V(12.,34.))));}
 c+=C(.61,.85,1.)*soft((y+.47*x+154.)/34.)*.13;}
 c+=C(.18,.57,.88)*soft((layer-410.)/48.)*.42+C(.3,.8,.96)*soft((layer-396.)/3.)*.39;
 c*=.38+.62*soft(y/540.);c+=C(.17,.4,.58)*soft((layer-492.)/9.)*.18;
 float lamp=(3.24+.24*cos(f*.21))*soft(r/324.)+.39*bell(r/490.)+.82*bell(y*.029)+.63*bell(abs(y+.14*x)*.19)+.20*soft(r/650.);c+=C(.79,.91,1.)*on*lamp;c=mix(c,C(.79,.92,.99)+.018*sin(36.*a)*soft((r-270.)/135.),ss(.49,1.45,lamp)*on*.96);
 c+=C(.22,.11,.02)*on*soft(r/217.)+C(.02,.085,.15)*on*soft((r-310.-17.*cos(.16*f))/13.);
 V lens=q-V(566.+sin(f*.045)*48.,266.-f*.2);c+=on*C(.075,.25,.34)*(.47*soft(length(lens)/119.)+.39*soft((length(lens)-102.)/6.)+.65*soft(length(lens-V(53.,17.))/35.));return c;}
C nightbug(C c,V p,float t,float hide){float fly=ease(83.,147.);float rtr=ease(256.,315.);V cen=V(mix(230.,786.,fly)+sin(.097*t)*26.,mix(764.,1044.,fly)+cos(.096*t)*41.-rtr*59.);float blink=(.77+.23*cos(t*.31));V w=(p-cen)/mix(1.45,.88,fly);float glow=length(w);
 float vis=(1.-hide);C b=c+C(1.,.64,.034)*blink*(.81*bell(glow/59.)+.26*soft(glow/131.));
 w=R(.48+.22*sin(t*.05))*w;
 for(int side=-1;side<=1;side+=2){V q=V(w.x,w.y*float(side));V z=R(1.03+.38*cos(t*2.41))*(q-V(-37,1));float wing=length((z-V(47,0))/V(50,18));b=mix(b,C(.69,.88,.93),.32*(1.-ss(.84,1.,wing))+.54*ring((wing-1.)*17.,.62));float antenna=length((q-V(-78,31))/V(40.,28.));b=mix(b,C(1.,.84,.45),ring((antenna-1.)*28.,.86)*ss(0.,7.,q.y)*(1.-ss(26.,29.,q.y))*(1.-ss(-75.,-66.,q.x)));}
 b=mix(b,C(.019,.027,.034),1.-ss(.96,1.,length((w+V(29.,0))/V(47.,24.))));b=mix(b,C(.036,.088,.09),1.-ss(.92,1.,length((w+V(77.,0))/V(16.,15.))));b+=C(.8,.49,.12)*ring(length((w+V(40.,0))/V(1.8,1.))-19.,1.4)*ss(-70.,-44.,w.x);b+=C(1.,.88,.5)*soft(length(w+V(81.,6.))/4.);
 float ab=length(w/V(31.,21.));b=mix(b,C(1.,1.,.68),1.-ss(.87,1.,ab));b+=C(.74,.54,.018)*blink*soft(ab*.62);return mix(c,b,vis);}
C base(V p){C sky=space(p,f);V q=p-V(534.,1088.);
 if(f<78.){float k=ease(21.,49.);V off=V(805.,-287.)*(1.-k);float r=length(q-off);C c=sky+ignite(q,185.+8.*sin(.028*f),f)*(1.-.94*ease(38.,51.));c+=C(.22,.67,1.)*bell((r-228.)*.041)*k*(.25+.52*noise(normalize(q-off)*27.));c=occult(c,q-off,228.);c+=C(1.,.71,.25)*soft(length(q-V(331.,-102.))/11.)*ease(47.,57.);return c;}
 if(f<316.){float on=ease(172.,179.)*(1.-.986*ease(239.,254.));C c=headlamp(p,on);c=nightbug(c,p,f,ss(.12,.86,on));float k=ease(225.,253.);V off=V(373.,1110.)+V(-871.,414.)*(1.-k);c=occult(c,p-off,318.);return c;}
 if(f<410.){V a=p-V(310.,1090.);V point=V(788.-.57*(f-316.),983.+(f-316.)*1.6);float lost=ease(353.,390.);C c=globe(sky,p-point,62.+16.*ease(316.,346.),f);c+=ignite(a,134.,f)*(.64+.56*lost)+C(.73,.81,1.)*lost*2.16*soft(length(a)/511.);return mix(c,C(.84,.95,1.),lost*.88*ss(.50,1.45,c.b));}
 if(f>=1625.){float zoom=ease(1702.,1778.);float k=ease(1630.,1672.);V a=p-V(308.-573.*zoom,1107.-203.*zoom);C c=sky+ignite(a,120.,f)*(1.-.94*k);c=occult(c,a-V(-620.,-120.)*(1.-k),169.);V pl=V(760.-212.*zoom,995.+108.*zoom+22.*sin((f-1625.)*.051));float rad=10.+369.*zoom;c=globe(c,p-pl,rad,f-1411.);c+=C(1.,.69,.18)*(.8*bell(length(p-pl)*.026)+soft(length(p-pl)*.093))*k*(1.-ss(.015,.32,zoom));return c;}
 return sky*.72+C(.02,.083,.16)*soft(length(q)/732.);
}
void main(){V p=gl_FragCoord.xy;C c=base(p);c*=1.-.26*ss(.59,1.31,length((p-V(535,1080))/V(876,1110)));c+=(hash(p+31.)-.5)*.012;fin=vec4(c,1.);}

