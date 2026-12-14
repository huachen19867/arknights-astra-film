#version 330
in vec2 uv;
out vec4 col;
uniform sampler2D galaxy,dawn,carrier;
uniform float frame,scale;
uniform vec2 center;
uniform vec3 eye;
uniform float travel;
uniform mat4 unproject,solar;
uniform sampler2D shelter;
float hash(vec2 p){
 vec3 s=fract(p.xyx*vec3(.1031,.103,.0973));s+=dot(s,s.yzx+33.33);
 return fract((s.x+s.y)*s.z);
}
float noise(vec2 p){
 vec2 i=floor(p),u=fract(p);u=u*u*(3.-2.*u);
 return mix(mix(hash(i),hash(i+vec2(1,0)),u.x),mix(hash(i+vec2(0,1)),hash(i+1.),u.x),u.y);
}
float clouds(vec2 p){
 float a=.53,s=0.;
 for(int i=0;i<5;i++){
    s+=a*noise(p);
    p=mat2(1.91,.67,-.67,1.91)*p+2.77;a*=.51;
 }
 return s;
}
float sq(float x){return x*x;}
vec3 gold=vec3(1.,.653,.357);
vec3 pool(){
    vec2 p=(uv-vec2(.49,.58))*vec2(1.778,2.18);
    float age=max(0.,frame-61.)/60.;
    float r=length(p);
    float ring=r-age*.89;
    float power=exp(-abs(ring)*9.)*smoothstep(0.,.12,age);
    float wave=sin(ring*57.)*power;
    vec2 q=uv*vec2(.88,-.56)+vec2(.04,.585);
    q+=p*wave*.13+.016*noise(uv*vec2(67.,284.)-frame*.022);
    vec3 c=texture(galaxy,q).bgr*vec3(.83,1.,1.38)+vec3(.029,.061,.108);
    c+=vec3(.63,.76,.91)*power*(.24+.39*wave);
    c+=gold*exp(-abs(ring)*214.)*power;
    // The crown, receding capillary ripples and droplets kicked up by the impact.
    if(age>0.&&age<.93){
        float e=age*1.77;
        float fade=smoothstep(.0,.065,age)*(1.-smoothstep(.39,.89,age));
        float follow=r-.11*sqrt(age);
        c+=vec3(.35,.47,.61)*exp(-abs(follow)*27.)*sin(258.*follow)*.68*fade;
        for(int i=0;i<24;i++){
            float ix=float(i);
            vec2 h=vec2(hash(vec2(ix,7.)),hash(vec2(16.,ix)));
            vec2 at=vec2(cos(ix*2.4),sin(ix*2.4)*.14)*(.03+e*(.09+.16*h.x));
            at.y+=.61*e*e-e*(.24+.37*h.y);
            vec2 q0=p-at;
            float k=length(vec2(q0.x,q0.y*.53));
            c+=vec3(1.,.88,.74)*fade*(.45+.73*h.y)*exp(-k*(241.+511.*h.x));
        }
    }
    c+=vec3(.49,.36,.28)*exp(-abs(uv.y-.58)*6.)*exp(-sq((uv.x-.62)*5.));
    if(frame<63.){
        float y=.58-.51*(1.-sq(frame/62.));
        vec2 d=(uv-vec2(.49,y))*vec2(1.778,.84);
        float rad=length(d);
        vec3 bead=texture(galaxy,vec2(.68,.56)+d*6.).bgr;
        bead+=vec3(.81,.95,1.)*exp(-abs(rad-.048)*514.);
        bead+=gold*exp(-length(d-vec2(.023,-.031))*111.)*2.;
        c=mix(c,bead,1.-smoothstep(.048,.052,rad));
        c+=gold*.21*exp(-rad*14.);
    }
    return mix(c,vec3(.922,.958,.994),1.-smoothstep(0.,24.,frame));
}
vec3 morning(){
    float t=frame/60.;
    float u=smoothstep(114.,394.,frame);
    vec2 p=uv;
    float horizon=.51+.02*u;
    vec2 sun=vec2(.798-.053*u,horizon+.037-.095*u);
    float z=p.y-horizon;
    float distance=length((p-sun)*vec2(1.778,1.));
    vec3 c=texture(dawn,vec2(.25+.68*p.x,.387*p.y/horizon)).bgr;
    float fog=exp(-max(-z,0.)*8.);
    c=mix(c,vec3(.978,.652,.441),fog*.82);
    c+=gold*(.84*exp(-distance*6.)+exp(-distance*29.));
    c+=vec3(1.,.98,.82)*(1.-smoothstep(.036,.039,distance));
    for(int k=0;k<4;k++){
        float j=float(k);
        float h=z-.023*j+(.14-.015*j)*clouds(vec2(p.x*5.7+.028*t,j*1.61))-.027;
        c=mix(c,mix(vec3(.601,.411,.349),vec3(.249,.225,.252),j*.263),smoothstep(-.003,.001,h)*.71);
    }
    float plane=z-.073;
    if(plane>0.){
        vec4 farPt=unproject*vec4(2.*p.x-1.,1.-2.*p.y,0.,1.);
        vec3 ray=normalize(farPt.xyz/farPt.w-eye);
        vec3 spot=eye-ray*(eye.y/min(-.0001,ray.y));
        vec2 world=spot.xz*.087;
        vec2 footprint=spot.xz-vec2(travel,0.);
        vec3 proj=(solar*vec4(footprint.x,0.,footprint.y,1.)).xyz*.5+.5;
        float shade=0.;
        if(all(lessThan(abs(proj.xy-.5),vec2(.48)))){
            for(int j=0;j<9;j++){
                vec2 delta=vec2(j%3-1,j/3-1)*.0037;
                shade+=smoothstep(.001,.026,proj.z-texture(shelter,proj.xy+delta).r)/9.;
            }
        }
        shade*=1.-smoothstep(.37,.48,max(abs(proj.x-.5),abs(proj.y-.5)));
        shade*=1.-smoothstep(76.,129.,abs(footprint.y));
        vec2 edge=max(abs(footprint)-vec2(94.,23.),vec2(0.));
        float occlusion=exp(-length(edge)*.068);
        float path=abs(abs(spot.z)-18.);
        float tread=(1.-smoothstep(5.,9.,path))*(1.-smoothstep(156.,274.,-footprint.x))*step(footprint.x,78.);
        tread*=.72+.28*smoothstep(.17,.36,fract(spot.x*.427));
        float grit=noise(world*vec2(8.,30.));
        float rock=clouds(world*vec2(2.6,3.));
        float dust=noise(vec2(world.x*.12,world.y*1.38));
        vec3 ground=mix(vec3(.19,.164,.188),vec3(.47,.326,.258),rock+.18*grit);
        ground+=gold*(.13*dust-.054);
        ground=mix(vec3(.531,.369,.293),ground,smoothstep(0.,.39,plane));
        ground*=1.-.24*tread;
        ground*=mix(vec3(1.),vec3(.27,.31,.43),max(shade*.74,occlusion));
        c=mix(c,ground,smoothstep(.0,.011,plane));
    }
    vec4 ship=texture(carrier,vec2(p.x,1.-p.y));
    vec2 s=(p-center)*vec2(1.778,1.)/scale*.554;
    c*=1.-.13*exp(-sq(s.y/4.2)-sq(s.x/116.));
    c=mix(c,ship.rgb,ship.a);
    float trail=exp(-sq((s.x+113.)/135.)-sq((s.y+6.)/14.));
    float dust=clouds(vec2(s.x*.032+t*1.83,s.y*.083+t*.94));
    float plume=exp(-sq((s.y+3.)/8.)-sq(s.x/134.))*(.36+.33*sin(s.x*.14+3.*t));
    trail+=plume*dust*.82;
    c=mix(c,vec3(.84,.58,.39),trail*(.17+.84*dust));
    // Low sun lights the upper boundary of turbulent dust shed behind the treads.
    vec2 local=vec2(s.x*.024+t*.95,s.y*.095+t*.27);
    float billows=clouds(local+vec2(dust,dust*.83));
    float lightDust=exp(-sq((s.x+143.)/154.)-sq((s.y+11.+19.*billows)/18.));
    c=mix(c,mix(vec3(.47,.29,.231),vec3(1.,.761,.468),billows),lightDust*billows*.83);
    float lens=exp(-length((p-sun)*vec2(2.,11.))*4.);
    c+=vec3(1.,.63,.34)*lens*.54;
    c+=gold*(.23*exp(-distance*2.)+.15*exp(-abs(p.y-sun.y)*132.-abs(p.x-sun.x)*4.));
    c*=.79+.23*u;
    return c;
}
void main(){
    float transition=smoothstep(116.,162.,frame);
    vec3 c=frame<162.?pool():vec3(0.);
    if(frame>116.)c=mix(c,morning(),transition);
    c*=1.04-.52*dot(uv-.5,uv-.5);
    c*=1.-smoothstep(321.,396.,frame);
    col=vec4(c,1.);
}

