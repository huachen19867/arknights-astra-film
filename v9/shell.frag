#version 330
in float rim;
in vec3 world;
flat in float age;
flat in vec3 id;
uniform vec2 resolution;
uniform sampler2D env;
out vec4 col;
void main(){
    vec3 n=normalize(cross(dFdx(world),dFdy(world)));
    float d=rim/(fwidth(rim)+.00001);
    if(age<-.136)discard;
    vec2 screen=gl_FragCoord.xy/resolution;
    float appear=smoothstep(-.136,.091,age);
    float fade=1.-smoothstep(.79,1.9+id.y,age);
    float fresnel=pow(1.-abs(dot(n,normalize(world))),3.);
    vec3 refl=reflect(normalize(world),n);
    vec2 uv=clamp(screen+.095*n.xy*sign(n.z)+.04*refl.xy,.005,.995);
    vec3 glass=textureLod(env,uv,1.01).bgr;
    vec3 highlight=textureLod(env,clamp(refl.xy*.44+.5,.002,.998),1.22).bgr;
    float light=dot(refl,normalize(vec3(.71,.21,-.67)));
    float glint=pow(max(0.,light),91.);
    float bevel=(1.-smoothstep(.1,1.14,d));
    vec3 c=glass*vec3(.64,.93,1.24)+vec3(.023,.089,.15);
    c=mix(c,highlight*vec3(.84,1.03,1.24),.24+.63*fresnel);
    c+=vec3(.213,.56,.82)*(.44*fresnel+.091*bevel+.61*exp(-abs(age)*14.));
    c+=vec3(1.,.864,.613)*(2.8*glint+bevel*(.056+.71*pow(abs(light),6.)));
    float alpha=appear*fade*(.121+.22*id.z+.61*fresnel+.28*bevel+glint);
    col=vec4(c,clamp(alpha,0.,.96));
}

