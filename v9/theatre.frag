#version 330
in vec2 uv;
out vec4 frag;
uniform sampler2D sky,pic,zbuf;
uniform vec3 camera,accent,power;
uniform float t,flash,travel,pulse,impact;
uniform int style,scene;
uniform vec2 res,offset;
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
float depth(vec2 p){return texture(zbuf,p).r;}
vec3 backdrop(vec2 p){
    float closeup=smoothstep(.29,1.05,camera.z);
    if(scene>600 && scene<=900){
        float idx=float(scene-601);
        float age=mod(idx,25.)/25.;
        vec2 v=(p-.5)*(.79-.038*age)+.5+vec2(.046*sin(idx*.053),.022*cos(idx*.047));
        vec3 b=textureLod(sky,v,1.17+1.59*closeup).bgr;
        float edge=1.-smoothstep(.0,.38,age);
        float spark=exp(-abs(v.x+.43*v.y-.06-1.5*age)*13.);
        b+=accent*(.138*edge+.24*spark);
        if(style==7)b*=vec3(.42,.67,.91);
        return b*.91;
    }
    if(scene>900){
        vec2 v=(p-.5)*.86+.5;
        vec3 cold=textureLod(sky,v,2.94).bgr*vec3(.62,.76,.99);
        return cold+vec3(.031,.098,.151);
    }
    if(scene>0){
        float f=float(scene);
        vec2 v=p*.78+.11+vec2(.084*sin(.007*f),.057*cos(.015*f));
        float n=noise(vec2(v.x*9.+t*1.34,v.y*6.));
        vec3 b=textureLod(sky,v,1.36+2.26*closeup).bgr;
        b*=.71+.25*n;
        b+=vec3(.44,.06,.051)*pow(n,3.)*(1.-p.y);
        return b;
    }
    if(style==4||style==5){
        vec2 q=vec2(p.x,1.-p.y);
        vec3 c=textureLod(sky,q,.52+3.45*closeup).rgb;
        if(style==4){
            float fog=smoothstep(.21,.96,1.-abs(q.y-.56)*1.7)*closeup;
            c*=vec3(.65,.74,.88);
            c+=vec3(.078,.107,.135)*fog;
            float headlamp=exp(-sq((t*60.-475.+uv.x*41.-22.)/42.));
            c+=vec3(.33,.23,.13)*headlamp*exp(-length((uv-vec2(.18,.49))*vec2(1.7,3.)));
        }
        c=mix(c,c.bgr,.06);
        float l=dot(c,vec3(.22,.65,.13));
        c=mix(c,c*c+.11,.17);
        c+=accent*(.14+.11*flash)*smoothstep(.32,.73,l);
        return c;
    }
    vec2 q=(p-.5)*.77+.5+offset;
    if(style==9)q=p*.55+vec2(.072,.149)+offset*.25;
    if(style==8)q=p*.71+vec2(.092,.014)+offset*.45;
    return textureLod(sky,q,1.11+2.17*closeup).bgr;
}
#include tide
void main(){
    vec2 px=1./res;
    vec3 c=backdrop(uv);
    vec2 d=(uv-power.xy)*vec2(1.778,1.);
    float dist=length(d);
    float theta=atan(d.y,d.x);
    float z=depth(uv);
    float ray=(.42+.34*sin(31.*theta+t)+.24*cos(89.*theta-t*.7));
    if(style==4||style==5){
        // Irregular angular shafts, stable through the turn across -pi.
        vec2 axis=d/max(dist,.0001);
        vec2 flow=axis*6.+vec2(t*.22,.25*t);
        ray=.19+.41*noise(flow)+.14*noise(flow*5.7);
    }
    if(style>=6||scene>=600){
        vec2 f=uv*vec2(4.,3.)+vec2(-t*.33,t*.17);
        ray=.16+.57*noise(f)+.13*noise(4.3*f)+.09*sin(11.*theta+2.3*t);
    }
    c+=accent*power.z*(.63+.42*ray)*exp(-dist*2.33);
    if(scene==0&&(style==4||style==5)){
        // Break the corona into windborne, backlit veils, with a narrow moving caustic.
        vec2 curl=vec2(3.4*d.x-.89*t,5.3*d.y+1.34*t);
        float veil=noise(curl)+.46*noise(2.44*curl+1.6*noise(curl*1.57));
        float lace=abs(dist-.23-.21*pulse+.091*(veil-.5)+.021*sin(5.*theta+.54*t));
        c+=accent*power.z*(.32*exp(-lace*39.)+.31*exp(-lace*369.))*(.31+.79*veil*ray);
        c+=vec3(.82,.47,.27)*power.z*veil*veil*exp(-dist*3.11);
        c+=vec3(1.,.82,.59)*power.z*exp(-dist*11.);
        c+=accent*power.z*exp(-abs(d.x)*29.-abs(d.y)*.8);
        c=c/(1.+.37*max(c-.64,vec3(0.)));
        float h=.5+(2770.-camera.y)*camera.z/940.5;
        if(uv.y>h){
            float warp=noise(vec2(uv.x*15.,uv.y*238.+t*1.98));
            vec2 ref=vec2(uv.x+.015*(warp-.5),2.*h-uv.y+.03*warp);
            vec4 a=texture(pic,ref);
            c=mix(c,a.rgb*.79,a.a*.55);
            c*=1.-.49*exp(-abs(uv.y-h)*31.-sq((uv.x-.5)*4.));
        }
    }
    if(style==6&&scene==0){
        float shaft=fract(uv.x*13.+uv.y*4.6);
        float h=.5+(2770.-camera.y)*camera.z/940.5;
        float road=uv.y-h+.07;
        if(road>-.04){
            float w=noise(uv*vec2(14.,235.)+t*.75);
            vec2 ref=vec2(uv.x+.015*(w-.5),2.*h-uv.y+.019*w);
            vec4 a=texture(pic,ref);
            vec3 wet=backdrop(vec2(uv.x,.83+.11*w))*.69+vec3(.035,.055,.084)*w;
            wet*=1.-.73*exp(-abs(road-.07)*31.-sq((uv.x-.5)*4.));
            if(uv.y>h)wet=mix(wet,a.rgb*.67,a.a*.5);
            c=mix(c,wet,smoothstep(-.04,.016,road));
        }
        c+=accent*.1*exp(-abs(shaft-.5)*6.)*flash;
        if(road>-.06 && uv.y>.51){
            float k=(h-.5)/(uv.y-.5);
            vec2 pos=vec2(camera.x+(uv.x-.5)*k*1672./camera.z,(1.-k)*4800.);
            for(int s=-1;s<=1;s+=2){
                float age=t*60.-271.-3.*float(s);
                if(age<0.||age>79.)continue;
                vec2 off=pos-vec2(374.+366.*float(s),237.*float(s));
                float spray=noise(off*vec2(.019,.007)-age*.027);
                float radius=length(off*vec2(1.,.71));
                float front=radius-29.*age-92.+93.*spray;
                float falloff=exp(-age*.042);
                c*=1.-.52*exp(-radius*.0035);
                c+=vec3(.38,.72,.99)*falloff*(exp(-abs(front)*.026)+.38*exp(-abs(front+122.)*.048))*(.49+spray);
            }
        }
    }
    if(style==7&&scene==0){
        vec2 r=uv+vec2(.18*t,.0);
        float glow=noise(vec2((uv.x-.49)/(.41+uv.y)*6.+.13*t,t*.52));
        float beam=pow(glow,2.)+pow(noise(r*vec2(34.,.9)),3.)*.22;
        c=c*vec3(.52,.81,1.)+vec3(.21,.67,.88)*beam*exp(-uv.y*1.61);
        c=tide(uv,c,false);
    }
    if(scene==0&&(style==8||style==9)){
        vec2 wh=vec2(uv.x+.37*uv.y+.044*t,uv.y*.08);
        float shaft=noise(wh*7.)+.27*noise(wh*27.)+.14*noise(wh*74.);
        c+=vec3(.264,.178,.097)*shaft*shaft*exp(-1.59*uv.y);
    }
    if(scene>0){
        float f=float(scene);
        if(f>=245.&&f<433.){
            // Cold draught through the embers, behind the calligrapher.
            vec2 skyflow=uv*vec2(6.,2.)+vec2(-.28*t,.22*t);
            float smoke=noise(skyflow);
            float curl=noise(skyflow*2.4+smoke*2.6);
            float intensity=smoothstep(245.,288.,f)*(1.-smoothstep(396.,433.,f));
            c=mix(c,c.bgr*vec3(.47,.61,1.12),.77*intensity);
            c+=vec3(.061,.253,.395)*intensity*(.17+curl*curl)*exp(-abs(uv.y-.57)*2.31);
            float plume=abs(uv.y-.24*sin(uv.x*4.+t)+.16*smoke-.49);
            c+=vec3(.056,.169,.298)*exp(-plume*17.)*intensity;
        }
        if(f>88.&&f<245.){
            vec2 rel=uv-power.xy;
            float a=atan(rel.y,rel.x);
            float flow=noise(rel*vec2(14.,7.)+vec2(.81*t,1.51*t));
            float reveal=smoothstep(141.,209.,f);
            float flare=exp(-abs(length(rel*vec2(1.778,1.))-.14-.12*flow-.16*pulse)*49.);
            c=mix(c,c*vec3(.53,.74,.78),.61*reveal);
            c+=vec3(.11,.68,.49)*reveal*(flare*flow+.32*exp(-abs(rel.y+.13*sin(a+3.*t))*8.));
        }
        if(f>=433.&&f<600.){
            vec2 g=uv-vec2(.41,.31);
            float flame=noise(vec2(g.x*13.+g.y*6.+t*.71,g.y*3.1+t*2.));
            float q=abs(g.y-.44*g.x+.18*flame+.26-.83*pulse);
            c+=vec3(.87,.129,.038)*flame*exp(-q*9.);
        }
    }
    if(z<.998){
        float outlier=0.,occlude=0.;
        for(int i=0;i<8;i++){
            float r=.785398*float(i);
            vec2 axis=vec2(cos(r),sin(r));
            float zz=depth(uv+axis*px*max(1.,res.y/620.));
            outlier=max(outlier,zz-z);
            float f=depth(uv+axis*px*res.y*.009);
            occlude+=smoothstep(.004,.029,z-f)*.125;
        }
        float line=smoothstep(.0026,.018,outlier);
        vec4 raw=texture(pic,uv);
        vec3 a=raw.rgb;
        vec3 ink=mix(a,a*.37+vec3(.061,.041,.045),line*(style==4?.39:.84));
        ink*=1.-occlude*vec3(.213,.246,.264);
        c=mix(c,ink,raw.a);
    }
    if(style==6 && scene==0 && t>5.7){
        float crest=smoothstep(5.85,6.77,t);
        float curl=noise(uv*vec2(5.,2.)+vec2(t,-t*1.51));
        float choppy=noise(uv*vec2(26.,17.)+curl*1.61+vec2(t,-t*2.2));
        float y=uv.y-1.36+crest*1.67+.46*(curl-.52)+.19*uv.x+.09*(choppy-.5);
        vec2 st=uv*vec2(175.,112.)+vec2(t*2.27,t*8.)+curl*8.+choppy*5.;
        float bubbles=.49*noise(st)+.31*noise(st*2.7)+.2*noise(st*5.67);
        vec3 wave=mix(vec3(.047,.14,.226),vec3(.118,.45,.52),curl);
        wave+=vec3(.42,.84,.95)*exp(-abs(y)*7.)*(.23+.91*bubbles)+.07*choppy;
        c=mix(c,wave,smoothstep(-.086,.073,y+.128*(bubbles-.5)));
    }
    if(scene>=900){
        float rise=smoothstep(948.,985.,float(scene));
        float ground=.5+(2770.-camera.y)*camera.z/940.5;
        float contact=exp(-sq((uv.y-ground)*47.)-sq((uv.x-.5)*8.8));
        c*=1.-.83*contact;
        float visible=(z<.998?.092:1.)*(1.-smoothstep(ground-.042,ground+.014,uv.y));
        float core=abs(uv.x-.5);
        float twist=abs(core-.078*(1.-uv.y)*(.73+.24*cos(9.*t-17.*uv.y)));
        c+=rise*visible*(vec3(.22,.53,.8)*exp(-core*11.)+vec3(1.)*exp(-core*116.)+
                      vec3(.18,.39,.59)*exp(-twist*94.));
    }
    if(style==7&&scene==0){
        c=tide(uv,c,true);
        c+=vec3(.08,.31,.35)*smoothstep(.55,.88,uv.y)*.29;
    }
    if(scene>600&&z<.998)c*=vec3(.949,.931,.936);
    c+=accent*power.z*(.27*exp(-dist*2.14)+.18*exp(-abs(d.y)*217.-abs(d.x)*2.7));
    vec2 u=uv-.5;
    c+=vec3(.037,.09,.154)*exp(-length(uv-vec2(.094,.0))*3.);
    c*=1.042-.41*dot(u,u);
    c+=hash(uv*res)*.012-.006;
    if(impact<0.)c=mix(c,vec3(step(.43,dot(c,vec3(.22,.61,.17)))),abs(impact));
    else c=mix(c,vec3(.962,.973,.991),impact);
    frag=vec4(c,1.);
}
