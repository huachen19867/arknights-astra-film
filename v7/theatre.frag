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
    if(style>=6){
        vec2 f=uv*vec2(4.,3.)+vec2(-t*.33,t*.17);
        ray=.16+.57*noise(f)+.13*noise(4.3*f)+.09*sin(11.*theta+2.3*t);
    }
    c+=accent*power.z*(.63+.42*ray)*exp(-dist*2.33);
    if(style==4||style==5){
        // Break the corona into windborne, backlit veils, with a narrow moving caustic.
        vec2 curl=vec2(3.4*d.x-.89*t,5.3*d.y+1.34*t);
        float veil=noise(curl)+.46*noise(2.44*curl+1.6*noise(curl*1.57));
        float lace=abs(dist-.23-.21*pulse+.091*(veil-.5)+.021*sin(5.*theta+.54*t));
        c+=accent*power.z*(.32*exp(-lace*39.)+.31*exp(-lace*369.))*(.31+.79*veil*ray);
        c+=vec3(.82,.47,.27)*power.z*veil*veil*exp(-dist*3.11);
        c+=vec3(1.,.82,.59)*power.z*exp(-dist*11.);
        c+=accent*power.z*exp(-abs(d.x)*29.-abs(d.y)*.8);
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
        float age=t*60.-271.;
        if(age>0.&&age<91.&&road>-.01){
            float spray=noise(uv*vec2(86.,116.)+vec2(age*.025,age*.18));
            float edge=length((uv-vec2(.55,h))*vec2(1.11,4.7))-.016*age;
            c+=vec3(.32,.64,.91)*exp(-abs(edge+.036*spray)*69.)*(1.-age/91.)*spray;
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
        vec3 a=texture(pic,uv).rgb;
        c=mix(a,a*.37+vec3(.061,.041,.045),line*.84);
        c*=1.-occlude*vec3(.213,.246,.264);
    }
    if(scene>=900){
        float rise=smoothstep(948.,985.,float(scene));
        c+=rise*(vec3(.32,.72,1.)*exp(-abs(uv.x-.5)*11.)+vec3(1.)*exp(-abs(uv.x-.5)*116.));
    }
    if(style==7&&scene==0){
        c=tide(uv,c,true);
        c+=vec3(.08,.31,.35)*smoothstep(.55,.88,uv.y)*.29;
    }
    c+=accent*power.z*(.27*exp(-dist*2.14)+.31*exp(-abs(d.y)*217.-abs(d.x)*2.7));
    vec2 u=uv-.5;
    c+=vec3(.037,.09,.154)*exp(-length(uv-vec2(.094,.0))*3.);
    c*=1.042-.41*dot(u,u);
    c+=hash(uv*res)*.012-.006;
    if(impact<0.)c=mix(c,vec3(step(.43,dot(c,vec3(.22,.61,.17)))),abs(impact));
    else c=mix(c,vec3(.962,.973,.991),impact);
    frag=vec4(c,1.);
}
