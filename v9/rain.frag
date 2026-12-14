#version 330
in vec2 uv;
out vec4 frag;
uniform sampler2D sky,pic,zbuf;
uniform vec3 camera;
uniform float t,travel,flash,angle;
uniform int style;
uniform vec2 res;
uniform vec4 splash; // surface contact, time elapsed, world-space impulse
uniform vec3 power;
float hash(vec2 a){
 vec3 v=fract(a.xyx*vec3(.1031,.103,.0973));
 v+=dot(v,v.yzx+33.33);
 return fract((v.x+v.y)*v.z);
}
float noise(vec2 p){
 vec2 i=floor(p),u=fract(p);
 u=u*u*(3.-2.*u);
 return mix(mix(hash(i),hash(i+vec2(1,0)),u.x),mix(hash(i+vec2(0,1)),hash(i+1.),u.x),u.y);
}
float sq(float x){return x*x;}
vec3 hue=style==2?vec3(1.,.075,.098):vec3(.036,.67,1.);
float depth(vec2 p){return texture(zbuf,p).r;}
vec3 city(vec2 p){
    vec2 q=p*vec2(1.778,1.);
    vec2 v=.5+(q-.5*vec2(1.778,1.))*vec2(.366,.659)+vec2(.000021*travel+.057*(angle-1.),.000053*(camera.y-1010.));
    vec3 c=textureLod(sky,clamp(v,.003,.997),2.1+.67*smoothstep(.35,.73,camera.z)).bgr;
    c=c*vec3(.55,.72,.83)+vec3(.023,.046,.084);
    float closeup=smoothstep(.37,.96,camera.z);
    vec2 d=(p-.5)*vec2(1672.,940.5)/camera.z;
    vec2 rail=d*1.68+camera.xy+vec2(travel,0.);
    float x=abs(mod(rail.x+840.,1680.)-840.);
    float pillar=abs(mod(rail.x+3450.,6900.)-3450.);
    float h=rail.y-1260.;
    float metal=min(max(max(-h,h-1670.),x-39.),min(abs(h)-38.,abs(h-922.)-20.));
    metal=min(metal,pillar-119.);
    float focus=7.+closeup*146.;
    float rim=exp(-abs(metal)/focus);
    vec3 steel=vec3(.039,.062,.105)+vec3(.09,.13,.16)*rim;
    c=mix(c,steel,(1.-smoothstep(-focus,focus,metal))*.81);
    float lamp=length(vec2(pillar,h+428.));
    c+=vec3(.45,.81,1.)*(exp(-lamp*.002)+.82*exp(-lamp*.009)+.27*exp(-abs(h+428.)*.033-pillar*.001));
    float red=length(vec2(x*.55,h-153.));
    c+=vec3(1.,.125,.055)*(.53*exp(-red*.009)+.62*exp(-red*.029));
    return c;
}
void main(){
    vec2 scale=1./res;
    vec4 a=texture(pic,uv);
    vec3 c=city(uv);
    float z=depth(uv);
    float horizon=.5+(2770.-camera.y)*camera.z/940.5;
    if(uv.y>.5+(horizon-.5)/1.68 && z>.998){
        float k=(horizon-.5)/(uv.y-.5);
        vec2 floorP=vec2((uv.x-.5)*1672./camera.z*k+camera.x,(1.-k)*4800.);
        vec2 world=floorP+vec2(travel,0.);
        float grain=noise(world*vec2(.014,.065)+.66*t);
        float wet=noise(world*vec2(.0019,.004))*.77+.23*grain;
        float ripple=length(floorP-splash.xy);
        float ring=ripple-splash.z*1220.;
        float wake=exp(-abs(ring)*.011)*splash.w;
        float wave=sin(ring*.072)*wake;
        vec2 local=world*.0026;
        float age=fract(hash(floor(local))*4.+t*1.57);
        float rim=length(fract(local)-.5)-.42*sqrt(age);
        float drop=exp(-abs(rim)*49.)*(1.-age);
        wave+=drop*.91;
        vec2 r=vec2(uv.x,2.*horizon-uv.y);
        r+=vec2(.003,.038)*(grain-.5+.71*wave);
        vec3 shine=city(vec2(r.x,clamp(.83-(uv.y-.5)*.64+.071*grain,0.,1.)));
        vec3 dark=vec3(.025,.055,.098);
        float seam=abs(mod(world.x+world.y*.046,1640.)-820.);
        float bar=abs(mod(world.y+93.,2850.)-1425.);
        c=mix(dark,shine,.51+.41*wet);
        c+=.024*grain-.052*exp(-min(seam,bar)*.12);
        c+=vec3(.33,.48,.59)*exp(-bar*.018)*(.3+.7*grain);
        c*=1.-.64*exp(-sq(floorP.x/995.)-sq(floorP.y/615.));
        if(r.y>0.&&r.y<1.){
            vec4 ref=texture(pic,r);
            c=mix(c,ref.rgb*.73,ref.a*.78);
        }
        c+=vec3(.35,.7,.91)*(wake*(.49+.54*wave)*grain+.21*drop);
        float shock=exp(-abs(ring+57.*grain)*.019)*splash.w;
        c+=vec3(.39,.76,.98)*shock*(.3+.74*grain);
        c+=hue*flash*.53*wet*exp(-sq((floorP.x-332.)/1628.));
    }
    if(z<.998){
        float outlier=0.,occlude=0.;
        for(int i=0;i<8;i++){
            float r=.785398*float(i);
            vec2 axis=vec2(cos(r),sin(r));
            float zz=depth(uv+axis*scale*max(1.,res.y/604.));
            outlier=max(outlier,zz-z);
            float f=depth(uv+axis*scale*res.y*.009);
            occlude+=smoothstep(.006,.029,z-f)*.125;
        }
        float line=smoothstep(.003,.018,outlier);
        vec3 bg=c;
        c=mix(a.rgb,a.rgb*.24+vec3(.057,.026,.053),line*.81);
        c*=1.-occlude*vec3(.193,.214,.216);
        c=mix(bg,c,a.a);
    }
    vec2 d=(uv-power.xy)*vec2(1.777,1.);
    float h=length(d);
    c+=power.z*(z<.998?.29:1.)*(hue*(exp(-h*6.)+.68*exp(-abs(d.y)*195.-abs(d.x)*3.))+vec3(1.,.84,.71)*exp(-h*79.));
    c+=vec3(.1,.19,.28)*exp(-length(uv-vec2(.08,.03))*3.);
    c+=vec3(.157,.053,.075)*exp(-length(uv-vec2(.96,.51))*3.);
    c*=1.05-.46*dot(uv-.5,uv-.5);
    frag=vec4(c,1.);
}
