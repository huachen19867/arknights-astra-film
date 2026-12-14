#version 330
out vec4 frag;
in vec2 uv;
uniform mat4 inv;
uniform vec3 eye;
uniform float beat;
uniform float mirror;
float h(vec2 p){
 p=fract(p*vec2(.1031,.11369));p+=dot(p,p.yx+23.4);return fract((p.x+p.y)*p.y);
}
float noise(vec2 p){
 vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
 return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);
}
void main(){
 vec4 r=inv*vec4(uv*2.-1.,.5,1.);
 vec3 v=normalize(r.xyz/r.w-eye);
 v.y*=mirror;
 vec2 p=(v.xy/max(-v.z,.2))*vec2(1,1.4);
 float sun=smoothstep(16.,17.,beat);
 vec2 s=p-vec2(.032,.27+.13*smoothstep(17.,24.,beat));
 s.y/=1.4;
 float d=length(s);
 float a=atan(s.y,s.x);
 float smoke=0.,amp=.5;
 vec2 q=p*vec2(2,4)-vec2(beat*.13,0.);
 for(int i=0;i<6;i++){
  smoke+=amp*noise(q);
  q=mat2(1.93,-.47,.47,1.93)*q+8.74;amp*=.51;
 }
 float rays=noise(vec2(a*24.,beat*.63))+.53*noise(vec2(a*80.,beat*.28));
 vec3 cloud=mix(vec3(.225,.302,.45),vec3(.026,.046,.119),smoke);
 vec3 c=mix(cloud,vec3(1.,.59,.22)*(.64+smoke*.36),sun*exp(-3.55*d));
 c+=sun*vec3(1.,.83,.52)*exp(-d*4.2)*(.35+rays*.85)*smoothstep(.26,.8,smoke);
 float radius=.062+.027*smoothstep(16.,24.,beat);
 float annulus=exp(-abs(d-radius)*126.)+exp(-abs(d-radius*.91)*470.)*.58;
 c+=sun*(vec3(1.,.86,.52)*(1.-smoothstep(radius-.05,radius+.006,d))*.86+vec3(1.,.76,.3)*annulus*.21);
 float haze=noise(p*7.21+vec2(beat*.17,0.))*.24+.71*smoke;
 c=mix(c,vec3(.061,.094,.151)+.34*haze,smoothstep(.48,.71,haze)*.89*sun);
 c+=sun*vec3(1.,.82,.51)*exp(-d*5.8)*(.51+.96*exp(-abs(haze-.52)*33.));
 c=mix(mix(vec3(.21,.28,.39),vec3(.65,.53,.41),sun),c,smoothstep(-.11,.22,v.y));frag=vec4(c,1);
}



