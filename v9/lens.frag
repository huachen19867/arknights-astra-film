#version 330
in vec2 uv;
out vec4 outPixel;
uniform sampler2D plate;
uniform vec2 pixel;
uniform int actor;
uniform float time;
uniform bool detail;
float luma(vec3 c){return dot(c,vec3(.233,.642,.125));}
vec3 tap(vec2 p){return textureLod(plate,p,0.).rgb;}
float luminance(vec2 p){return luma(tap(p));}
vec3 resolve(vec2 p){
    vec3 c=tap(p);
    vec3 l=tap(p-vec2(pixel.x,0.)),r=tap(p+vec2(pixel.x,0.));
    vec3 u=tap(p-vec2(0.,pixel.y)),d=tap(p+vec2(0.,pixel.y));
    float L=luma(l),R=luma(r),U=luma(u),D=luma(d),C=luma(c);
    float hi=max(C,max(max(U,D),max(L,R)));
    float lo=min(C,min(min(U,D),min(L,R)));
    float contrast=hi-lo;
    vec3 crossBlur=(l+r+u+d)*.25;
    if(contrast<max(.027,hi*.075))return c+(c-crossBlur)*.21;
    // Adapt the reconstruction to oblique edges while preserving fine lines.
    float ul=luminance(p-pixel),dr=luminance(p+pixel);
    float ur=luminance(p+pixel*vec2(1,-1)),dl=luminance(p+pixel*vec2(-1,1));
    vec2 normal=vec2(2.*(R-L)+ur+dr-ul-dl,2.*(D-U)+dr+dl-ul-ur);
    vec2 tangent=vec2(-normal.y,normal.x)/max(length(normal),.001);
    vec3 a=tap(p+.73*pixel*tangent),b=tap(p-.73*pixel*tangent);
    vec3 edge=(a+b)*.5;
    vec3 wide=(tap(p+1.52*pixel*tangent)+tap(p-1.52*pixel*tangent))*.5;
    float consistent=1.-smoothstep(contrast*.06,contrast*.66,abs(luma(wide)-C));
    vec3 tuned=mix(edge,wide,.27*consistent);
    float alias=clamp(abs(luma(crossBlur)-C)/max(.005,contrast),.04,.74);
    return mix(mix(c,tuned,.49),crossBlur,.32*alias);
}
vec3 bloom(vec2 p,float lod){
    vec3 s=textureLod(plate,p,lod).rgb;
    float a=max(s.r,max(s.g,s.b));
    return s*s*s*s*smoothstep(.48,.88,a);
}
float grain(vec2 p){
    vec3 q=fract(p.xyx*vec3(.121,.1497,.1099));
    q+=dot(q,q.yxz+33.33);
    return fract((q.x+q.y)*q.z)-.5;
}
void main(){
    vec3 c=resolve(uv);
    float lod=log2(max(1.,1./(pixel.y*900.)));
    vec3 f=bloom(uv,lod+1.57)*.27+bloom(uv,lod+3.21)*.48+bloom(uv,lod+5.68)*.39;
    float k=actor==4?.137:actor==0?.144:actor==5?.22:actor==9?.17:.167;
    vec3 broad=textureLod(plate,uv,lod+5.44).rgb;
    vec3 base=textureLod(plate,uv,lod+2.21).rgb;
    vec3 spill=max(broad-base,vec3(0.));
    c+=k*(f+.11*spill)*max(vec3(0.),1.-.73*c);
    c=mix(c,base,.031);
    if(actor==0||actor==9){
        c=mix(c,vec3(luma(c)),.034);
        c*=vec3(1.,.996,.973);
        vec2 axis=vec2(uv.x+.28*uv.y-.097*time,uv.y);
        float w=exp(-8.*abs(axis.x-.27))+.37*exp(-21.*abs(axis.x-.18));
        c+=w*.061*vec3(1.,.875,.657)*(1.-.7*uv.y);
        c+=vec3(.024,.021,.011)*(1.-c);
    }else{
        vec3 toe=vec3(.03,.048,.079)*(1.-smoothstep(.07,.58,luma(c)));
        c+=toe*.36;
    }
    if(!detail && actor==4){
        c=mix(c,c*vec3(.99,.994,1.026),.56);
        c+=vec3(.026,.026,.021)*f;
    }
    c+=.016*grain(gl_FragCoord.xy+mod(floor(time*15.),23.));
    outPixel=vec4(c,1.);
}
