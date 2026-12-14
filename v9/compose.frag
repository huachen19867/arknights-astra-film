#version 330
in vec2 uv;
out vec4 frag;
uniform sampler2D sky,pic,zbuf;
uniform float t;
uniform vec2 res;
uniform vec3 bead;
uniform bool insert;
float depth(vec2 p){return texture(zbuf,p).r;}
float sq(float x){return x*x;}
float rand(float x){return fract(sin(x*357.1)*13987.2);}
vec3 backdrop(vec2 p){
    vec2 v=insert?p*.77+vec2(.165,.012):p;
    vec3 s=textureLod(sky,v,insert?1.91:.37).bgr;
    if(!insert){
        float h=t-2.178;
        float y=.68-.125*max(0.,h)-.069*sq(max(0.,h));
        float progress=smoothstep(-.07,.26,h);
        float spread=.0017+.005*clamp(p.y-y,0.,1.)+.00047*sin(340.*p.y+2.*h);
        float d=abs(p.x-.838-.002*sin(17.*p.y)*max(0.,p.y-y));
        float trail=exp(-sq(d/spread))*smoothstep(.0,.016,p.y-y)*(1.-smoothstep(.59,.79,p.y));
        float spot=length((p-vec2(.838,y))*vec2(1.77,1.));
        float spark=exp(-55.*spot)*.48+exp(-478.*spot)*2.;
        s+=vec3(1.,.825,.613)*progress*(trail*.59+spark);
        s+=vec3(1.,.68,.35)*progress*.21*exp(-6.*spot);
    }
    return s;
}
vec3 sampleAt(vec2 p){
    vec4 f=texture(pic,p);
    return mix(backdrop(p),f.rgb,f.a);
}
vec3 drop(vec3 c,vec2 loc,float size,float a,float energy){
    vec2 q=(uv-loc)*vec2(1672.,940.5)/size;
    if(dot(q,q)>3.2)return c;
    q=mat2(cos(a),-sin(a),sin(a),cos(a))*q;
    q*=vec2(.93,1.13);
    float r=length(q);
    float feather=max(.017,.77/size);
    vec3 normal=vec3(q,sqrt(max(0.,1.-r*r)));
    vec3 through=refract(vec3(0.,0.,-1.),normal,.752);
    vec2 where=loc+through.xy*vec2(.29,.51);
    vec3 water=sampleAt(where)*vec3(.61,.67,.71);
    vec3 opposite=sampleAt(vec2(.6,.52)-q*vec2(.28,.36));
    water=mix(water,opposite,.52*normal.z);
    water+=vec3(.1,.052,.027)*exp(-sq((q.y+.44*q.x-.61)*9.));
    water+=vec3(.144,.132,.115)*normal.z;
    float rim=smoothstep(.62,.99,r);
    float shine=exp(-sq((r-.94)*24.));
    float arc1=exp(-sq((q.y+.68)*6.)-sq((q.x+.39)*3.8));
    float arc2=exp(-sq((q.y-.78)*8.)-sq((q.x-.1)*2.7));
    float front=exp(-sq(length(q-vec2(-.61,-.57))*12.));
    float back=exp(-sq(length(q-vec2(.51,.72))*8.));
    water+=vec3(1.,.883,.697)*(.24*rim+.36*shine+arc1*.79+arc2*1.06);
    water+=vec3(.84,.93,1.)*.09*exp(-sq((q.y-.3*q.x)*4.));
    vec3 l=mix(c,water,(1.-smoothstep(1.-feather,1.+feather,r))*energy);
    l+=vec3(1.,.79,.44)*(front+back)*energy*1.2;
    return l;
}
void main(){
    vec2 scale=1./res;
    vec4 a=texture(pic,uv);
    vec3 c=backdrop(uv);
    float z=depth(uv);
    if(z<.998){
        float outlier=0.;
        float occlude=0.;
        for (int i=0;i<12;i++){
            float r=.5235988*float(i);
            vec2 axis=vec2(cos(r),sin(r));
            float zz=depth(uv+axis*scale*max(1.15,res.y/631.));
            outlier=max(outlier,zz-z);
            float f=depth(uv+axis*scale*res.y*.0107);
            occlude+=smoothstep(.004,.028,z-f)/12.;
        }
        float line=smoothstep(.0021,.014,outlier);
        vec3 bg=c;
        c=mix(a.rgb,a.rgb*.31+vec3(.082,.048,.029),line*.89);
        c*=1.-occlude*vec3(.221,.281,.311);
        c=mix(bg,mix(c,vec3(.52,.474,.451),.042),a.a);
    }
    if(insert){
        vec2 center=.5+bead.xy/(1.-bead.z/4800.)/vec2(1672.,940.5);
        float u=max(t-1.15,0.);
        c=drop(c,center,21.+1.8*sin(21.*u)*exp(-1.8*u),.41+u,1.);
        for(int i=0;i<6;i++){
            float f=float(i);
            vec2 follow=center+vec2(-u*(.019+rand(91.+f)*.05),u*(.04+rand(72.+f)*.25));
            c=drop(c,follow,1.4+4.*rand(32.+f),t+f,smoothstep(.13,.46,u)*.87);
        }
    }else{
        float u=t;
        for(int i=0;i<16;i++){
            float f=float(i);
            float v=u-f*.122;
            if(v<0.)continue;
            float p=rand(f+13.);
            vec2 start=vec2(.532+.113*p, .95-.122*p);
            vec2 point=start+vec2(.086*v+.033*sin(v*3.5+f),-.27*v-.041*v*v);
            float r=i==0?32.:i==3?27.:3.2+pow(rand(f+7.),3.)*14.;
            c=drop(c,point,r*sin(.35*v+.66),.45+.39*sin(2.*u+f),smoothstep(0.,.29,v));
        }
        c+=vec3(.151,.107,.053)*smoothstep(2.33,3.48,t)*exp(-length((uv-vec2(.85,.14))*vec2(1.4,1.1))*2.2);
    }
    frag=vec4(c,1.);
}
