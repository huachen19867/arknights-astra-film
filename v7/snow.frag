#version 330
in vec2 uv;
out vec4 frag;
uniform sampler2D sky,pic,zbuf;
uniform float t;
uniform vec2 res;
float depth(vec2 p){return texture(zbuf,p).r;}
vec3 backdrop(vec2 p){
 vec3 s=textureLod(sky,p*.84+vec2(.11,.04),3.68).bgr;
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
        c=mix(a.rgb,a.rgb*.31+vec3(.082,.048,.029),line*.89);
        c*=1.-occlude*vec3(.221,.281,.311);
        c=mix(c,vec3(.52,.474,.451),.026);
    }
    c+=vec3(.087,.132,.18)*exp(-length(uv-vec2(.32,.15))*3.);
    c+=vec3(.132,.058,.023)*exp(-length(uv-vec2(.77,.58))*5.);
    frag=vec4(c,1.);
}
