#version 330
in vec3 P,N,C,W;
in vec2 uv;
flat in int type;
flat in float seed;
out vec4 col;
uniform float t;
uniform int style;
uniform float flash;
uniform sampler2D shade;
uniform bool shadows;
in vec3 stone;
uniform vec3 irisTone,accent;
uniform sampler2D printPage;
#include face
void main(){
    if(shadows){col=vec4(1.);return;}
    vec3 light=stone*.5+.5;
    float shadow=0.;
    for(int i=0;i<12;i++){
        float j=float(i)+.5;
        vec2 p=vec2(cos(j*2.4),sin(j*2.4))*sqrt(j)*.00058;
        float d=light.z-texture(shade,light.xy+p).r;
        shadow+=smoothstep(.002,.0045,d)/12.;
    }
    shadow=smoothstep(.22,.81,shadow);
    vec3 n=normalize(N);
    if(n.z<0.)n=-n;
    vec3 c=C;
    float key=dot(n,normalize(vec3(-.78,-.54,.32)));
    float sun=smoothstep(.67,.72,key);
    float glint=smoothstep(.921,.947,key);
    float edgeLight=(1.-smoothstep(.07,.34,n.z))*smoothstep(.21,.76,key);
    float f=seed*16.971;
    if(type==14){
        float phase=uv.x*17.+sin(uv.y*6.1+f)*.51;
        float strand=cos(phase)+.27*cos(phase*5.);
        float band=P.y+160.+32.*n.x*n.x-5.*strand+12.*sin(.45*f);
        float soft=exp(-sq(band/55.));
        float shine=smoothstep(.68,.8,soft+.08*sin(phase*2.+uv.y*9.));
        c*=.931+.06*key+.043*strand;
        c*=.73+.27*smoothstep(-.33,-.23,key+.09*strand);
        c+=vec3(.13,.11,.095)*soft+vec3(.084,.071,.064)*shine;
        c+=vec3(.13,.107,.097)*sun;
        c*=1.-.27*smoothstep(.79,.99,abs(uv.x));
        c*=1.-.29*smoothstep(.62,.97,uv.y);
    }else if(type==13){
        float grain=sin(231.*uv.x+1.4*sin(43.*uv.x+uv.y*14.));
        c*=.63+.23*key+.054*grain;
        c+=vec3(.27,.114,.032)*smoothstep(.44,.46,key+.043*grain);
        c+=vec3(.51,.39,.21)*glint;
    }else if(type==10){
        float on=smoothstep(.45,1.8,t)*(1.-smoothstep(3.1,4.7,t));
        c=mix(C*.38+.12*sun,vec3(.32,.92,1.),on*pow(max(0.,n.z),2.2));
        c*=.71+.29*smoothstep(.14,.24,uv.y)*(1.-smoothstep(.76,.88,uv.y));
        c+=vec3(.14,.34,.71)*on*sun;
    }else if(type==8){
        c*=.68+.32*smoothstep(.14,.17,key);
        c+=vec3(.18,.13,.11)*glint+.13*edgeLight;
    }else if(type==7){
        float lightness=dot(n,normalize(vec3(-.24,-.83,.49)));
        c*=mix(vec3(.823,.735,.698),vec3(.985,.98,.967),smoothstep(-.04,.057,lightness));
        c+=.054*sun;
    }else if(type==1){
        vec3 base=c-vec3(.042,.046,.036)+.016*key;
        float sha=smoothstep(.52,.83,abs(P.x)/207.)*.42;
        sha+=.63*(1.-smoothstep(-23.,12.,P.y));
        base=mix(base,vec3(.86,.61,.47),.3*sha);
        c=complexion(base);
        c+=vec3(.13,.13,.105)*edgeLight;
    }else if(type==2){
        float u=sin(uv.x*3.1416);
        c=mix(c*vec3(.87,.747,.696),c,smoothstep(.51,.65,abs(u)));
        c*=1.-.18*(1.-smoothstep(.08,.11,abs(u+.26)));
        c+=vec3(.07,.045,.019)*sun;
    }else if(type==3){
        float u=uv.x;
        float w=18.*u+.7*sin(uv.y*9.+f);
        float stroke=.025*smoothstep(.4,.53,sin(w*.84+f))+.013*sin(w*2.);
        float streak=sin(w*1.7)+.42*sin(w*7.74);
        float h=P.y+163.+27.*n.x*n.x-7.*streak-8.*sin(f)-8.*cos(9.*u);
        float shine=exp(-sq(h/43.));
        float level=smoothstep(.63,.73,shine);
        float lit=smoothstep(-.64,-.54,key);
        float inner=smoothstep(-178.,121.,P.z);
        c*=.798+.053*key+.049*lit+.077*inner;
        c+=vec3(.066,.053,.028)*(.5+.5*streak)*smoothstep(-.31,.41,key);
        c+=vec3(.124,.097,.071)*shine+vec3(.133,.121,.084)*level*inner;
        float facet=smoothstep(.58,.62,key+.07*streak+.1*sin(w-.87*uv.y));
        c+=.076*facet*vec3(1.,.93,.81)+(.126*glint+.353*edgeLight)*vec3(1.,.89,.64);
        c+=vec3(.115,.106,.09)*smoothstep(.76,.805,key+.12*streak)*inner;
        c+=vec3(.39,.326,.239)*smoothstep(.864,.89,key+.087*streak)*smoothstep(120.,180.,P.y);
        c+=vec3(.086,.07,.044)*smoothstep(.61,.73,cos(w*.39+uv.y*3.8))*inner;
        c-=vec3(.091,.088,.074)*smoothstep(.9,.99,sin(w*.8+f))*smoothstep(.3,.79,abs(n.x));
        c+=vec3(.3,.24,.17)*exp(-abs(P.y+268.)*.045)*smoothstep(.2,.93,key);
        c+=stroke;
        c*=.9+.1*smoothstep(.17,.27,n.z);
        c*=.83+.17*smoothstep(0.,.21,1.-uv.y);
    }else if(type==4){
        float band=sin(uv.x*14.+uv.y*7.+f);
        c*=.915+.082*key+.07*band;
        if(P.y<140.){
            float ridge=sin(uv.x*3.14159)+.12*uv.y;
            c*=.83+.21*smoothstep(-.041,.017,ridge);
            c+=vec3(.18,.155,.12)*smoothstep(.67,.72,uv.y+.18*ridge);
        }
        c+=vec3(.28,.269,.253)*sun+vec3(.24,.28,.43)*glint;
        c+=vec3(.26,.25,.23)*smoothstep(.42,.46,key-.12*band);
        c+=vec3(.53,.49,.57)*smoothstep(.56,.59,cos(uv.x*6.+uv.y*2.7))*smoothstep(.47,.52,uv.y);
        c+=vec3(.48,.46,.44)*edgeLight;
    }else if(type==5){
        float shadow=1.-smoothstep(288.,391.,P.y-.25*P.x);
        c*=1.-vec3(.31,.4,.45)*shadow;
        float ax=abs(P.x);
        float collar=abs(P.y-389.+.18*ax+7.*sin(ax/48.));
        c+=vec3(.144,.125,.1)*exp(-collar*.36)*smoothstep(28.,71.,ax);
        c+=vec3(.13,.13,.11)*edgeLight;
    }else{
        float fold=.065*sin(11.*uv.x+4.*uv.y+f)+.026*sin(24.*uv.x+11.*uv.y);
        c*=.754+.071*key+.085*smoothstep(.16,.22,key+fold)+.52*fold;
        if(P.y>325.){
            float crease=uv.x+sin(uv.y*6.+f)*.13;
            c-=vec3(.068,.063,.06)*smoothstep(.41,.44,cos(crease*5.+f+.73*uv.y));
            c+=vec3(.092,.078,.069)*smoothstep(.71,.75,key+sin(15.*uv.x+f)*.27);
        }
        float pen=sin(5.*P.y+P.x*.47+sin(P.x*.32))*.013+sin(1.7*P.x+P.y*.24)*.012;
        float seam=sin(uv.y*21.+sin(uv.x*7.+f)+uv.x*6.4);
        float weave=smoothstep(.41,.85,seam+.16*sin(uv.y*41.+uv.x*7.));
        c*=.95+.075*weave;
        c+=.47*pen+.031*weave*smoothstep(.14,.85,key);
        c+=vec3(.137,.12,.114)*sun+vec3(.19,.179,.171)*edgeLight;
    }
    vec3 occlusion=type==1?vec3(.052,.105,.116):type==5?vec3(.091,.133,.17):vec3(.18,.188,.175);
    c*=1.-shadow*occlusion;
    if(style==1){
        if(type==3)c=mix(C*.65,c,.63);
        vec3 cool=(type==1||type==7||type==5)?vec3(.856,.818,.86):vec3(.69,.746,.821);
        float fire=smoothstep(.68,.77,n.x-.165*n.y)*(.87+.13*sin(9.*t));
        if(type!=10)c*=cool;
        float closeLight=smoothstep(.45,1.7,t)*(1.-smoothstep(2.73,3.71,t))*exp(-length((W-vec3(0.,304.,459.))*vec3(.85,.92,1.))*.0031);
        c+=vec3(.026,.166,.247)*closeLight;
        c+=vec3(.285,.108,.044)*fire*(.62+.38*smoothstep(2.41,3.47,t));
        c+=vec3(.21,.255,.28)*edgeLight;
    }
    if(style==2||style==3){
        bool skinTone=type==1||type==5||type==7;
        if(type==3)c=mix(C*.7,c,.52)+vec3(.006,.028,.073)*exp(-sq((P.y+158.)/44.));
        if(type==6)c=mix(C*.73,c,.67);
        c*=skinTone?vec3(.76,.731,.831):vec3(.66,.734,.946);
        c+=vec3(.19,.29,.39)*edgeLight;
        float right=smoothstep(.65,.79,n.x-.27*n.y);
        c+=vec3(.15,.087,.12)*right;
        float streak=exp(-abs(P.y-46.+.19*P.x)*.073);
        vec3 hue=style==2?vec3(1.,.075,.131):vec3(.17,.71,1.);
        c+=flash*hue*(.15+.18*right+.31*streak+.21*edgeLight);
    }
    if(style>=4){
        bool warm=style==5||style==8||style==9;
        bool skin=type==1||type==7||type==5;
        if(type==12)c=texture(printPage,uv).rgb*(.85+.14*key-.26*exp(-abs(uv.x-.5)*66.));
        if(type==3){
            c=mix(C*.71,c,.65);
            if(style==6||style==8||style==11)c=mix(C*.77,c,.61);
            c+=vec3(.14,.12,.091)*smoothstep(.66,.91,key)*exp(-sq((P.y+174.)/56.));
        }
        if(type==4)c=mix(C*.75,c,.61);
        vec3 castTone=warm?vec3(.971,.922,.915):vec3(.679,.729,.848);
        if(skin)castTone=mix(castTone,vec3(1.,.948,.951),.52);
        c*=castTone;
        float rim=smoothstep(.66,.78,n.x-.29*n.y);
        c+=vec3(.18,.21,.26)*edgeLight;
        c+=accent*(.08+.11*flash)*rim;
        c+=accent*flash*(.044+.16*edgeLight+.06*sun);
        if(style==5)c*=vec3(.893,.853,.863);
        if(style==4){
            if(type==14)c*=vec3(1.176,1.085,1.01);
            float passing=exp(-sq((t*60.-475.+W.x*.13)/31.));
            c*=mix(vec3(.98,.964,1.0),vec3(1.09,1.01,.96),passing);
            c+=vec3(.105,.181,.237)*smoothstep(.81,.98,n.x);
            if(type==1)c*=mix(vec3(.97,.951,.95),vec3(.795,.766,.789),shadow*.41);
            float edge=smoothstep(.42,.61,-n.x-.31*n.y);
            c+=vec3(.118,.094,.081)*edge*(.54+.46*sun);
        }
    }
    // Emulate the broad local value groups and narrow glints of gouache.
    if(type==1){
        float side=smoothstep(-.36,-.24,key+.09*P.y/260.);
        c*=mix(vec3(.91,.859,.886),vec3(1.,.994,.998),side);
        c+=vec3(.028,.009,.003)*exp(-sq((P.y-61.)*.021));
    }
    if(type==3){
        vec3 dye=C*vec3(1.04,1.,.98);
        float brush=sin(uv.x*98.+cos(19.*uv.y+seed)*.7)+.52*sin(179.*uv.x+sin(32.*uv.y));
        float s=exp(-sq((P.y+159.+29.*n.x*n.x-7.*brush-9.*sin(f))/49.));
        c=mix(c,dye*(.67+.17*key+.085*brush)+vec3(.243,.207,.16)*s,.31);
        c+=vec3(.068,.060,.055)*smoothstep(.63,.8,s+.14*brush);
        c*=1.-.06*shadow;
    }
    col=vec4(c,1.);
}
