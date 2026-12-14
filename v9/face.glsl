// Local skin coordinates. Lids and sclera share a boundary throughout the blink.
uniform vec4 expression; // gaze xy, lid opening, smile
uniform vec2 acting; // jaw and brow
float edge(float v,float a){return 1.-smoothstep(a-.64,a+.64,v);}
float disc(vec2 p,float r){return edge(length(p),r);}
float oval(vec2 p,vec2 r){return 1.-smoothstep(.88,1.12,length(p/r));}
float gauss(vec2 p){return exp(-dot(p,p));}
float sq(float x){return x*x;}
#include features
vec3 complexion(vec3 Si){
    if(style==4)return veteran();
    vec2 p=P.xy;
    vec2 q=vec2(abs(p.x),p.y);
    vec3 skin=Si;
    skin+=vec3(.017,-.045,-.047)*gauss((q-vec2(110.,54.))/vec2(77.,36.));
    skin+=vec3(.045,.04,.037)*gauss((p-vec2(3.,92.))/vec2(139.,104.));
    if(P.z<50.)return skin;
    float smile=expression.w;
    bool young=style==1||style==3;
    float amp=acting.x;
    float lid=expression.z;
    float side=sign(p.x);
    float breathe=sin(t*2.83+float(style));
    // Lid shapes and the soft plane just below the orbit carry the expression.
    lid*=1.+.029*side*sin(t*1.41)+.023*breathe;
    skin-=vec3(.015,.049,.041)*gauss((q-vec2(111.,31.))/vec2(79.,41.));
    skin+=vec3(.035,.031,.03)*gauss((q-vec2(83.,65.))/vec2(50.,11.));
    float signX=sign(p.x);
    float X=(q.x-96.)/54.;
    float Y=q.y-18.;
    if(young)Y=(Y-7.)*.842;
    if(style==0){X=(q.x-98.)/56.;Y=(Y-4.)*1.06;}
    if(style==5){X=(q.x-96.)/56.;Y*=1.154;}
    if(style==6){X=(q.x-92.)/55.;Y=(Y+1.)*1.204;}
    if(style==7){X=(q.x-93.)/54.;Y=(Y-4.)*.951;}
    if(style==8){X=(q.x-97.)/57.;Y*=1.146;}
    if(style==9){X=(q.x-96.)/52.;Y=(Y-4.)*.973;}
    if(style==10){X=(q.x-93.)/57.;Y*=1.31;}
    if(style==11){X=(q.x-92.)/56.;Y*=1.072;}
    if(style==12){X=(q.x-92.)/55.;Y*=1.032;}
    float ix=clamp(X,-1.,1.);
    float curve=1.-ix*ix;
    float droop=5.*X;
    bool mature=style==4||style==11;
    if(mature){droop=-5.9*X;Y=(Y-2.)*(style==4?1.52:1.21);}
    if(style>=5&&!mature)droop=(style==8||style==9)?4.*X:-4.9*X;
    if(style==2){droop=-7.7*X;Y*=1.02;}
    if(style==0)droop=-1.6*X;
    if(style==6||style==10)droop=-7.2*X;
    if(style==12)droop=-9.9*X;
    if(style==7)droop=2.1*X;
    if(style==10)droop=-4.9*X+3.3*curve;
    if(style==11)droop=-6.4*X+3.8*curve;
    float lower=13.+5.*curve+droop-5.*smile;
    float shut=lower+6.*curve-5.;
    float upper=mix(shut,5.+droop-25.*pow(curve,.82)-2.*X-4.*acting.y,lid);
    if(style==10)upper+=lid*(2.1-3.4*curve);
    if(style==11)upper+=lid*(4.5*curve-1.);
    if(style==12)upper-=lid*3.*max(0.,X);
    lower=mix(shut,lower,lid);
    float dx=X*54.;
    vec3 dark=vec3(.209,.123,.109);
    vec3 red=vec3(.552,.288,.193);
    if(q.x>24. && q.x<185. && q.y>-88. && q.y<92.){
        float len=abs(X);
        float bound=1.-smoothstep(.945,1.014,len);
        float A=clamp(.5+X*.41,.03,1.);
        float under=Y-lower;
        float over=Y-upper;
        vec2 focus=vec2(signX*dx-9.*expression.x+4.*signX,Y-.67-clamp(expression.y,-.91,.91)*7.5);
        float r=length(focus*vec2(1.,.932))*(mature?1.12:young?.93:1.);
        float iris=1.-smoothstep(25.,26.,r);
        float scl=bound*smoothstep(-.8,.8,over)*edge(under,0.);
        vec3 white=mix(vec3(.758,.66,.607),vec3(.99,.958,.897),smoothstep(7.,14.,over));
        float ty=focus.y;
        vec3 amber=mix(vec3(.245,.169,.114),vec3(.904,.662,.283),smoothstep(-19.,8.,ty));
        float angle=atan(focus.y,focus.x);
        amber+=vec3(.074,.057,.037)*sin(17.*angle+cos(39.*angle))*smoothstep(9.,19.,r);
        amber=mix(amber,vec3(.304,.203,.139),.94*smoothstep(21.,25.,r));
        amber+=vec3(.216,.216,.163)*gauss((focus-vec2(0.,15.))/vec2(17.,7.));
        if(young){
            amber=mix(vec3(.062,.103,.209),vec3(.182,.658,.875),smoothstep(-17.,19.,ty));
            amber+=vec3(.033,.088,.12)*sin(21.*angle+cos(39.*angle))*smoothstep(9.,19.,r);
            amber*=1.-.71*smoothstep(20.,25.,r);
        }
        if(style==2){
            amber=mix(vec3(.19,.043,.139),vec3(1.,.25,.24),smoothstep(-15.,17.,ty));
            amber*=1.-.72*smoothstep(20.,25.,r);
            amber+=vec3(.27,.093,.036)*gauss((focus-vec2(0.,13.))/vec2(12.,5.));
        }
        if(style>=4){
            amber=mix(irisTone*.23,irisTone*1.29,smoothstep(-16.,15.,ty));
            amber+=irisTone*.12*sin(angle*19.+cos(11.*angle));
            amber*=1.-.68*smoothstep(20.,25.,r);
            amber+=vec3(.18,.15,.11)*gauss((focus-vec2(0.,13.))/vec2(12.,5.));
        }
        amber=mix(amber,vec3(.342,.211,.102),oval(focus-vec2(.5,0.),vec2(4.2,7.1)));
        if(young){
            amber=mix(amber,vec3(.033,.084,.168),oval(focus-vec2(0.,.5),vec2(7.,10.)));
            float horizon=12.+2.3*sin(1.3*focus.x)+1.8*sin(3.*focus.x+6.*t);
            if(style==1)amber+=vec3(.9,.41,.1)*smoothstep(2.11,3.09,t)*gauss((focus-vec2(10.,horizon))/vec2(12.,2.75));
        }
        amber+=vec3(.193,.2,.205)*oval(focus-vec2(-6.,-11.),vec2(14.,6.));
        amber+=vec3(.72,.67,.55)*disc(focus-vec2(-4.,-11.),3.7);
        amber+=vec3(.51,.52,.48)*oval(focus-vec2(11.,8.),vec2(2.2,1.4));
        amber+=vec3(.85,.8,.71)*oval(focus-vec2(-18.,7.),vec2(5.1,1.7));
        float lightBand=gauss((focus-vec2(2.,13.))/vec2(11.,3.));
        float pupil=oval(focus-vec2(.4,.8),vec2(5.5,11.3));
        amber=mix(amber,vec3(.114,.067,.079),.47*pupil);
        amber+=vec3(.175,.152,.096)*lightBand+.06*cos(37.*angle)*smoothstep(14.,23.,r);
        amber*=mix(.64,1.,smoothstep(1.,12.,over));
        amber+=vec3(.83,.76,.69)*disc(focus+vec2(6.,6.8),2.48);
        if(style==10){
            amber=mix(amber,vec3(.036,.094,.086),oval(focus,vec2(3.,15.)));
            amber+=vec3(.26,.42,.119)*gauss((focus-vec2(-8.,9.))/vec2(8.,2.6));
        }
        if(style==11){
            amber=mix(amber,vec3(.147,.095,.176),.37);
            amber+=vec3(.27,.39,.58)*gauss((focus-vec2(0.,8.))/vec2(12.,2.));
        }
        if(style==12){
            amber+=vec3(.57,.09,.025)*gauss((focus-vec2(8.,10.))/vec2(11.,7.));
            amber+=vec3(.58,.31,.18)*disc(focus+vec2(2.,4.),1.93);
        }
        skin=mix(skin,mix(white,amber,iris),scl);
        float w=1.15+3.71*curve+3.14*A;
        if(style==0||style==8)w+=1.17*A;
        float fold=gauss(vec2((over+6.)/8.,X*.92));
        skin-=vec3(.07,.081,.067)*fold;
        vec2 outerPoint=vec2(54.*X,Y-droop);
        float lashes=ink(outerPoint,vec2(37.,upper-droop-.9),vec2(66.,upper-droop-6.),4.1,.2);
        skin=mix(skin,dark,lashes*lid*.88);
        skin=mix(skin,red,.56*bound*edge(abs(over+7.+5.*curve),.78)*lid);
        skin=mix(skin,red,bound*edge(abs(under),.64)*lid*(.56+.29*smoothstep(.0,.88,len)));
        skin=mix(skin,dark,bound*edge(abs(over+1.2),w*.76));
        skin=mix(skin,red,bound*edge(abs(over+3.+.76*w),1.09)*.76);
        float lash=smoothstep(.64,.85,X)*(1.-smoothstep(.99,1.36,X));
        float outer=upper;
        skin=mix(skin,dark,ink(vec2(q.x,over),vec2(119.,-1.),vec2(161.,-6.),2.9,.1)*.79);
        skin=mix(skin,dark,edge(abs(Y-outer+6.+12.*(X-1.)),(1.32-X)*12.)*lash);
        for(int i=0;i<6;i++){
            float g=float(i);
            float f=(X-.49-g*.092);
            float y=upper-Y-2.;
            skin=mix(skin,dark,lid*edge(abs(54.*f-.57*y),1.8-y*.092)*smoothstep(1.,4.,y)*(1.-smoothstep(9.+2.*sin(g),18.+3.*cos(g*1.7),y)));
            skin=mix(skin,red,lid*edge(abs(54.*f-.91*under),.73-under*.064)*smoothstep(.2,1.5,under)*(1.-smoothstep(3.,8.,under))*.83);
        }
        float brow=Y+50.+15.*(1.-sq((X-.23)*.81))+7.*acting.y-7.*abs(acting.y)*X;
        if(style==2||mature)brow+=19.*X-15.;
        if(mature){
            skin=mix(skin,vec3(.29,.164,.13),bound*edge(abs(brow),3.6)*.81);
            skin=mix(skin,red,.52*bound*edge(abs(under-12.-3.*X),1.17));
            if(style==4)skin=mix(skin,red,.53*edge(abs(Y-14.+22.*(X-1.)),1.23)*smoothstep(.76,1.4,X));
        }
        float taper=1.-smoothstep(.6,1.22,abs(X-.06));
        skin=mix(skin,vec3(.39,.284,.209),edge(abs(brow),.34+2.37*taper)*taper);
    }
    if(style==0&&p.x>0.)skin=mix(skin,vec3(.321,.19,.166),disc(p-vec2(142.,58.),2.24));
    vec2 nose=p-vec2(-6.,53.);
    skin=mix(skin,vec3(1.,.985,.915),oval(nose-vec2(-.31*nose.y,0.),vec2(max(1.,8.+.21*nose.y),8.8)));
    skin=mix(skin,red,.41*edge(abs(nose.x-14.+.13*nose.y),.72)*edge(abs(nose.y-14.),5.));
    float x=(p.x+1.5)/(29.+7.*smile);
    if(style==0)x=p.x/(22.+8.*smile);
    if(style==12)x=(p.x+1.)/(33.+10.*smile+amp*11.);
    if(style==6||style==10)x=p.x/(34.+5.*smile);
    if(style==8)x=p.x/(30.+8.*smile);
    if(mature)x=p.x/(43.+amp*5.);
    if(style==4){
        skin*=1.-vec3(.023,.046,.046)*smoothstep(125.,216.,p.y);
        skin=mix(skin,red,.36*edge(abs(p.y-131.-1.2*(q.x-64.)),.87)*edge(abs(q.x-65.),11.));
    }
    if(style==2)x=p.x/(31.+amp*12.);
    float l=1.-smoothstep(.93,1.025,abs(x));
    float h=1.-sq(clamp(x,-1.,1.));
    float y=p.y-(mature?143.:134.)+smile*((style==0?3.7:6.3)*x*x)+.72*cos(x*5.)+x*(style==12?3.4:1.12);
    skin-=vec3(.047,.043,.034)*gauss(vec2(x*1.88,(y-17.-8.*amp)*.29));
    skin=mix(skin,vec3(.551,.282,.219),l*edge(abs(y-amp*4.*h),(style==0?.72:1.)+amp*7.*h));
    skin=mix(skin,vec3(.86,.507,.418),l*edge(abs(y-amp*8.*h),amp*2.5*h)*amp);
    if(style>=2&&amp>.01){
        float inside=l*edge(abs(y-amp*4.*h),.92+amp*12.*h);
        skin=mix(skin,vec3(.29,.084,.093),inside);
        skin=mix(skin,vec3(.83,.36,.38),inside*smoothstep(amp*8.,amp*14.,y));
        skin=mix(skin,vec3(.99,.916,.87),inside*edge(y+amp*8.*h,1.8)*smoothstep(.22,.67,amp));
    }
    skin=mix(skin,vec3(.47,.212,.12),disc(vec2(abs(x)*30.-28.,y),1.18)*.78);
    skin=mix(skin,vec3(1.,.973,.91),oval(vec2(x*.8,y-9.-amp*9.),vec2(.2,1.17))*.67);
    return skin;
}

