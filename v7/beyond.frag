#version 330
in vec2 uv;
out vec4 col;
uniform sampler2D galaxy;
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
    float u=smoothstep(-5.,-.63,t);
    float ascent=smoothstep(-5.,-2.1,t);
    float after=smoothstep(.15,4.98,t);
    vec2 v=(uv-.5)*(.77+.22*u-.087*after)+.5+vec2(.05*(1.-u),.078*(1.-u)-.043*after);
    vec3 space=texture(galaxy,v).bgr;
    vec2 point=p+vec2(0.,.125);
    float r=length(point);
    float angle=atan(point.y,point.x);
    float cloudTex=cloud(p*vec2(4.,8.)+vec2(.17*t,-t*1.23));
    vec3 light=vec3(1.,.78,.46);
    vec3 blue=vec3(.22,.67,1.);
    float horizon=.68-uv.y+.048*p.x*p.x;
    vec3 veil=mix(vec3(.264,.483,.62),vec3(.027,.078,.184),ascent);
    veil+=blue*exp(-abs(horizon)*12.)*.42;
    float nearCloud=smoothstep(.27,.73,cloudTex+.18*uv.y);
    veil+=nearCloud*mix(vec3(.51,.474,.383),vec3(.113,.134,.171),u)*(1.-u);
    float opening=smoothstep(-.13,.01,t*.765-r+.023*cloudTex);
    vec3 c=mix(space,veil,smoothstep(.0,.063,horizon)*(1.-opening));
    c+=blue*.1*opening*exp(-abs(horizon)*16.);
    vec2 a=point;
    float head=.296*pow(clamp(-t*.198,0.,1.),1.39);
    a.y-=head;
    float beam=exp(-max(0.,t)*1.46);
    float streak=abs(a.x+.00089*sin(uv.y*388.-t*113.));
    float strength=smoothstep(-.017,.013,a.y)*(1.-smoothstep(.635,.806,uv.y));
    c+=beam*strength*(blue*exp(-streak*32.)+.7*light*exp(-streak*118.)+vec3(1.)*exp(-streak*460.));
    float h=length(a);
    c+=beam*(light*exp(-h*9.)*.65+vec3(1.)*exp(-h*88.)+blue*exp(-abs(a.y)*213.-abs(a.x)*4.));
    float front=r-.93*max(0.,t);
    float haze=cloud(vec2(point.x*12.-t,point.y*14.+t*1.4));
    float ripples=.041*(haze-.51)+.013*sin(11.*angle+t);
    c+=blue*exp(-abs(front+ripples)*64.)*smoothstep(-.07,.09,t)*(.19+.94*haze);
    c+=vec3(.27,.44,.67)*exp(-abs(front+.083+ripples)*17.)*haze*opening;
    c+=vec3(.52,.71,.97)*exp(-abs(front+.038+ripples)*204.)*smoothstep(.51,.72,haze)*opening;
    float flare=exp(-abs(t)*6.3);
    c+=flare*(.66+.34*noise(vec2(angle*110.,t)))*exp(-1.1*r)*vec3(1.,.98,.91)*1.73;
    c+=exp(-abs(t)*1.46)*light*exp(-abs(a.y-.076*a.x)*84.-abs(a.x));
    float dust=hash(floor(v*vec2(1536,864)));
    c+=vec3(.64,.82,1.)*opening*smoothstep(.9984,1.,dust)*(.43+.4*sin(dust*74403.+2.*t))*smoothstep(.068,.21,horizon);
    c+=vec3(.79,.13,.05)*smoothstep(4.12,5.2,t)*cloudTex*cloudTex;
    col=vec4(c*(1.-.19*dot(p,p)),1.);
}
