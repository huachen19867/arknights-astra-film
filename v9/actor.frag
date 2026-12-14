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
#include paint
// The wet front is anchored to paper fibres even when the leaf turns.
vec3 newsprint(vec2 p){
    vec3 paper=texture(printPage,p).rgb;
    vec2 cell=p*vec2(18.,12.);
    float salt=fract(dot(fract(floor(cell)*vec2(.134,.87)),vec2(5.78,6.32)));
    vec2 local=(fract(cell)-.5)*vec2(1.,1.03)+.22*vec2(sin(salt*53.),cos(salt*91.));
    float size=fract(43.67*salt+.329);
    float time=t*60.-96.-salt*1100.;
    if(all(equal(floor(cell),vec2(13,2)))){time=t*60.-338.;size=1.;local=fract(cell)-vec2(.34,.32);}
    local.y*=.86+.15*salt;
    float d=length(local);
    float front=.215*sqrt(clamp(time/31.,0.,1.))*(.22+.84*size*size);
    float fuzz=.012*sin(local.x*86.)+.008*sin(local.y*137.)+.007*sin(360.*(local.x+local.y));
    float wet=(1.-smoothstep(front-.018,front+.037,d+fuzz))*smoothstep(0.,3.,time);
    float meniscus=exp(-abs(d-front)*144.)*wet;
    vec3 bleed=textureLod(printPage,p+local*.007*wet,2.).rgb;
    paper=mix(paper,bleed,.62*wet);
    paper*=1.-.21*wet;
    paper+=vec3(.19,.22,.26)*meniscus;
    float bead=exp(-sq(length(local+.061)*40.))*wet;
    paper+=vec3(.73,.82,.94)*bead*(1.-smoothstep(5.,25.,time));
    float crease=abs(p.y-.5+.003*sin(p.x*12.));
    return paper*(1.-.13*exp(-crease*127.)-.063*cos(p.x*23.+p.y*4.));
}
#include folio
void main(){
    if(type==15){original();return;}
    if(type==18){company();return;}
    if(shadows){col=vec4(1.);return;}
    if(type==16||type==17){
        float u=clamp(P.y/431.,0.,1.);
        float x=sin(3.141593*uv.x);
        vec2 at=type==16?vec2(828.+19.*u+x*(60.-26.*u),622.+346.*u):
                        vec2(1212.+16.*u+x*(28.-8.*u),551.+316.*u);
        vec3 cloth=texture(illustration,at/2048.).bgr;
        cloth*=.74+.24*abs(normalize(N).z);
        cloth+=vec3(.051,.074,.103)*smoothstep(.51,.93,normalize(N).x);
        col=vec4(cloth,1.);return;
    }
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
    if(type==14||type==3){
        c=locks(c,n,shadow);
    }else if(type==13){
        // Flamed maple, longitudinal grain and a tall window reflected in the varnish.
        float x=P.x+2.*sin(.014*P.y)+.005*P.y;
        float streak=stipple(vec2(x*.63,P.y*.009));
        float bevel=stipple(vec2(.039*x,.075*P.y+1.2*sin(x*.035)));
        float knot=.012*sin(x*2.3+2.6*bevel)+.076*(streak-.5)+.042*(bevel-.5);
        float gloss=smoothstep(.29,.77,key+knot);
        c*=.54+.37*key+knot;
        c+=vec3(.245,.097,.025)*gloss;
        float band=abs(n.x+.51+.07*sin(.008*P.y+.35*t));
        float window=exp(-band*12.)*(.54+.46*smoothstep(.08,.21,fract((n.y+.53)*5.)));
        c+=vec3(.27,.193,.106)*window;
        c+=vec3(.194,.139,.07)*glint;
        c+=vec3(.21,.082,.014)*smoothstep(.61,.84,n.x);
        c*=1.-.25*shadow;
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
        c+=vec3(.072,.061,.039)*edgeLight;
    }else if(type==2){
        float u=sin(uv.x*3.1416);
        c=mix(c*vec3(.87,.747,.696),c,smoothstep(.51,.65,abs(u)));
        c*=1.-.18*(1.-smoothstep(.08,.11,abs(u+.26)));
        c+=vec3(.07,.045,.019)*sun;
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
        c=textile(c,n,key,shadow);
    }
    vec3 occlusion=type==1?vec3(.073,.106,.104):type==5?vec3(.091,.133,.17):vec3(.106,.119,.135);
    c*=1.-shadow*occlusion;
    if(style==1){
        if(type==3)c=mix(C*.65,c,.63);
        vec3 cool=(type==1||type==7||type==5)?vec3(.856,.818,.86):vec3(.69,.746,.821);
        float fire=smoothstep(.68,.77,n.x-.165*n.y)*(.87+.13*sin(9.*t));
        if(type!=10)c*=cool;
        float closeLight=smoothstep(.45,1.7,t)*(1.-smoothstep(2.73,3.71,t))*exp(-length((W-vec3(0.,304.,459.))*vec3(.85,.92,1.))*.0031);
        c+=vec3(.006,.092,.142)*closeLight;
        if(type==7){
            c*=vec3(.91,.899,.887);
            c*=.83+.17*smoothstep(-.21,.31,key);
            c+=vec3(.02,.072,.132)*closeLight*smoothstep(.31,.79,n.y);
        }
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
        if(type==12)c=newsprint(uv)*(.85+.14*key-.26*exp(-abs(uv.x-.5)*66.));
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
            if(type==14)c*=vec3(1.12,1.087,1.065);
            float rain=1.-smoothstep(14.7,16.4,t);
            float night=1.-smoothstep(-.12,.16,key+.073*sin(t+.005*W.y));
            if(type==1)night=.45*smoothstep(-.19,.51,n.x);
            c*=mix(vec3(1.),vec3(.708,.766,.934),night*rain);
            c+=vec3(.124,.156,.174)*rain*smoothstep(.52,.76,n.x-.23*n.y)*smoothstep(.29,.66,-key);
            c+=vec3(.156,.093,.047)*flash*smoothstep(.42,.77,-n.x-.41*n.y);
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
        float side=smoothstep(-.48,-.34,key+.09*P.y/260.);
        c*=mix(vec3(.91,.859,.886),vec3(1.,.994,.998),side);
        c+=vec3(.028,.009,.003)*exp(-sq((P.y-61.)*.021));
    }
    if(style==0){
        if(type==1)c=mix(c,vec3(1.,.861,.693),.088);
        if(type==5)c*=vec3(.968,.931,.877);
    }
    if(style==4&&type==1){
        // The nose and eyebrow planes are drawn on the face. A cel boundary
        // from the temple to the chin replaces the circular cheek reflection.
        vec3 paint=veteran();
        float u=P.x-19.+.37*max(P.y-82.,0.)+.12*min(P.y,0.);
        float edge=129.-99.*skull[0].z;
        float plane=smoothstep(edge-2.,edge+3.,u);
        float lock=smoothstep(.28,.79,shadow);
        float brow=1.-smoothstep(-47.,10.,P.y+.33*abs(P.x));
        float beat=exp(-sq((t*60.-471.+W.x*.137)/32.));
        float raise=smoothstep(14.64,16.14,t);
        vec3 lit=mix(vec3(.912,.894,.91),vec3(1.01,.934,.869),raise);
        lit+=vec3(.071,.054,.021)*beat;
        c=paint*lit;
        c*=1.-vec3(.147,.165,.143)*max(plane,brow*.42);
        c*=1.-vec3(.127,.137,.126)*lock;
        c+=vec3(.097,.128,.177)*smoothstep(.71,.84,n.x);
        c+=vec3(.151,.111,.051)*smoothstep(.31,.74,-n.x)*raise;
        c+=vec3(.057,.041,.032)*edgeLight;
    }
    if(style==4&&type==14){
        c=mix(c,locks(C,n,shadow)*vec3(1.018,.985,.956),.69);
        c+=vec3(.17,.23,.36)*smoothstep(.70,.91,n.x)*smoothstep(.32,.73,(skull*normalize(P)).x);
        c+=vec3(.15,.113,.063)*flash*edgeLight;
    }
    col=vec4(c,1.);
}
