#version 330
in vec2 uv;
out vec4 col;
uniform sampler2D galaxy,climb;
uniform float t;
float hash(vec2 p){
 vec3 s=fract(p.xyx*vec3(.1031,.103,.0973));s+=dot(s,s.yzx+33.33);
 return fract((s.x+s.y)*s.z);
}
float noise(vec2 p){
 vec2 i=floor(p),u=fract(p);u=u*u*(3.-2.*u);
 return mix(mix(hash(i),hash(i+vec2(1,0)),u.x),mix(hash(i+vec2(0,1)),hash(i+1.),u.x),u.y);
}
float cloud(vec2 p){
    float n=0.,a=.56;
    for(int i=0;i<6;i++){
        n+=a*noise(p);p=mat2(1.94,.72,-.72,1.94)*p+8.51;a*=.49;
    }
    return n;
}
void main(){
    vec2 p=(uv-.5)*vec2(1.778,1.);
    if(t< -2.57){
        vec2 e=.67/vec2(textureSize(climb,0));
        col=.42*texture(climb,uv)+.145*(texture(climb,uv+e)+texture(climb,uv-e)+texture(climb,uv+e*vec2(1,-1))+texture(climb,uv+e*vec2(-1,1)));
        return;
    }
    float u=smoothstep(-5.,-.63,t);
    float ascent=smoothstep(-5.,-2.1,t);
    float after=smoothstep(.15,4.98,t);
    vec2 v=(uv-.5)*(.77+.22*u-.087*after)+.5+vec2(.05*(1.-u),.078*(1.-u)-.043*after);
    vec3 space=texture(galaxy,v).bgr;
    vec2 point=p+vec2(0.,.125);
    float r=length(point);
    float incident=exp(-abs(t)*3.1);
    v+=vec2(.007*sin(48.*t),.004*cos(69.*t))*incident;
    v+=vec2(.016,-.017)*after;
    space=texture(galaxy,v).bgr;
    float angle=atan(point.y,point.x);
    float cloudTex=cloud(p*vec2(4.,8.)+vec2(.17*t,-t*1.23));
    vec3 light=vec3(1.,.78,.46);
    vec3 blue=vec3(.22,.67,1.);
    float horizon=.68-uv.y+.048*p.x*p.x;
    vec3 veil=mix(vec3(.264,.483,.62),vec3(.027,.078,.184),ascent);
    veil+=blue*exp(-abs(horizon)*12.)*.42;
    float nearCloud=smoothstep(.27,.73,cloudTex+.18*uv.y);
    veil+=nearCloud*mix(vec3(.51,.474,.383),vec3(.113,.134,.171),u)*(1.-u);
    float opening=smoothstep(-.13,.01,t*.765-r+.064*cloudTex);
    vec3 c=mix(space,veil,smoothstep(.0,.063,horizon)*(1.-opening));
    c+=blue*.1*opening*exp(-abs(horizon)*16.);
    vec2 a=point;
    float head=.318*pow(clamp(-t*.44,0.,1.),1.43);
    a.y-=head;
    float beam=exp(-max(0.,t)*1.46);
    float streak=abs(a.x+.00089*sin(uv.y*388.-t*113.));
    float strength=smoothstep(-.017,.013,a.y)*(1.-smoothstep(.635,.806,uv.y));
    c+=beam*strength*(blue*exp(-streak*32.)+.7*light*exp(-streak*118.)+vec3(1.)*exp(-streak*460.));
    float h=length(a);
    c+=beam*(light*exp(-h*9.)*.65+vec3(1.)*exp(-h*88.)+blue*exp(-abs(a.y)*213.-abs(a.x)*4.));
    float front=r-.93*max(0.,t);
    float haze=cloud(vec2(point.x*12.-t,point.y*14.+t*1.4));
    float ripples=.083*(haze-.51)+.016*sin(11.*angle+t);
    c+=blue*exp(-abs(front+ripples)*64.)*smoothstep(-.07,.09,t)*(.19+.94*haze);
    c+=vec3(.27,.44,.67)*exp(-abs(front+.083+ripples)*17.)*haze*opening;
    c+=vec3(.52,.71,.97)*exp(-abs(front+.038+ripples)*204.)*smoothstep(.51,.72,haze)*opening;
    float flare=exp(-abs(t)*6.3);
    c+=flare*(.756+.13*noise(vec2(angle*67.,t)))*exp(-1.61*r)*vec3(1.,.98,.91)*1.25;
    c+=exp(-abs(t)*1.46)*light*exp(-abs(a.y-.076*a.x)*84.-abs(a.x));
    float dust=hash(floor(v*vec2(1536,864)));
    c+=vec3(.64,.82,1.)*opening*smoothstep(.9984,1.,dust)*(.43+.4*sin(dust*74403.+2.*t))*smoothstep(.068,.21,horizon);
    // With the veil gone, long curtains of charged dust are visible edge-on.
    float latitude=horizon+.008;
    float ridge=latitude-.038-.013*sin(p.x*7.4+.49*t)-.018*haze;
    float bands=noise(vec2(uv.x*21.-.81*t+1.6*haze,uv.y*2.))+.41*noise(vec2(uv.x*156.-2.3*t,uv.y*4.));
    vec3 aurora=mix(vec3(.08,.89,.853),vec3(.644,.229,.598),smoothstep(.01,.22,ridge));
    float ion=exp(-5.1*abs(ridge))*smoothstep(-.012,.019,ridge)*(1.-smoothstep(.12,.36,ridge));
    c+=aurora*bands*bands*(ion*.31+.08*exp(-abs(ridge)*104.))*smoothstep(.51,3.14,t);
    for(int i=0;i<9;i++){
        float j=float(i);
        float age=t-1.44-.337*j;
        if(age<0.||age>1.46)continue;
        vec2 birth=vec2(hash(vec2(j,91.))-.394,-.54+.26*hash(vec2(26.,j)));
        vec2 v=normalize(vec2(.87,.37+.45*hash(vec2(113.,j))));
        vec2 drift=p-birth-v*age*(.27+.57*hash(vec2(829.,j)));
        float path=dot(v,drift);
        float side=abs(dot(vec2(v.y,-v.x),drift));
        float meteor=exp(-side*984.-abs(path)*14.)*step(path,0.)+.58*exp(-length(drift)*157.);
        c+=mix(vec3(.68,.826,1.),vec3(1.,.716,.445),fract(j*.29))*meteor*sin(2.151*age)*.88;
    }
    c+=vec3(.79,.13,.05)*smoothstep(4.12,5.2,t)*cloudTex*cloudTex;
    float crossFade=smoothstep(-2.39,-2.12,t);
    c*=1.-.19*dot(p,p);
    c+=vec3(.65,.808,1.)*exp(-abs(t+2.27)*16.)*.39;
    col=vec4(mix(texture(climb,uv).rgb,c,crossFade),1.);
}

