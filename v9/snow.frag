#version 330
in vec2 uv;
out vec4 frag;
uniform sampler2D sky,pic,zbuf;
uniform float t;
uniform vec2 res;
float depth(vec2 p){return texture(zbuf,p).r;}
vec3 backdrop(vec2 p){
 vec2 pan=vec2(.034*sin(.94*t-.92),.027*cos(t*.81));
 vec3 s=textureLod(sky,p*.84+vec2(.11,.04)+pan,2.96+.74*smoothstep(1.6,3.8,t)).bgr;
 return s*vec3(.62,.7,.82)+vec3(.113,.132,.16);
}
void main(){    vec2 scale=1./res;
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
        c=mix(bg,mix(c,vec3(.52,.474,.451),.026),a.a);
    }
    c+=vec3(.087,.132,.18)*exp(-length(uv-vec2(.32,.15))*3.);
    c+=vec3(.132,.058,.023)*exp(-length(uv-vec2(.77,.58))*5.);
    if(z<.998)c-=.37*max(c-.76,vec3(0.));
    // Feeble rings resolve into a single bright thread, reflected on the coat.
    float glow=smoothstep(.7,1.7,t)*(1.-smoothstep(2.15,2.98,t));
    vec2 v=(uv-vec2(.525,.714+.082*(t-1.64)))*vec2(1.78,1.);
    if(t<1.867){
        float jewel=1.-smoothstep(.12,.25,a.r);
        jewel*=smoothstep(.29,.48,a.g)*smoothstep(.32,.56,a.b)*smoothstep(.275,.426,uv.y);
        c+=vec3(.34,.78,1.)*glow*jewel;
        float caustic=abs(v.y+.28*v.x+.045*sin(9.*v.x+4.*t)+.09);
        c+=vec3(.071,.31,.49)*exp(-caustic*62.-abs(v.x)*5.)*glow;
        c*=.94-.31*dot(uv-.5,uv-.5);
    }
    c+=vec3(.037,.193,.254)*exp(-length(v)*7.)*glow;
    c+=vec3(.048,.121,.166)*exp(-abs(v.y+.16*v.x)*173.-abs(v.x)*12.)*glow;
    if(z<.998)c*=vec3(.936,.915,.903);
    frag=vec4(c,1.);
}
