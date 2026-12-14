#version 330
in vec2 uv;
out vec4 col;
uniform float intensity,tm;
uniform vec3 accent;
uniform vec3 faceCenter;
void main(){
 float u=uv.x,v=uv.y;
 float grain=sin(u*53.+tm*7.)*.009+sin(165.*u+tm*9.)*.004;
 float h=abs(v+grain);
 float split=sin(13.*u-9.*tm)*.18+grain*1.98;
 float flare=pow(max(0.,sin(43.*u-tm*18.)*.5+.5),7.);
 float sparks=exp(-abs(v+split)*134.)*(.51+.61*flare);
 float braid=exp(-abs(v-.35*sin(u*6.9-tm*2.2))*89.);
 float light=exp(-h*5.)+exp(-abs(v-.33+.118*sin(u*6.+tm))*69.);
 float core=exp(-h*33.);
 float taper=(.9+.1*smoothstep(.0,.18,u))*(1.-smoothstep(.56,1.,u));
 float threads=sin(v*79.+4.*sin(u*11.+tm)+.96*sin(u*61.));
 vec3 c=accent*(light*1.19+sparks+.41*braid)+vec3(1.,.89,.79)*core*1.49;
 c+=accent*max(0.,threads-.75)*exp(-h*3.);
 float keep=1.;
 if(faceCenter.z>0.)keep=1.-.92*exp(-pow(length(gl_FragCoord.xy-faceCenter.xy)/faceCenter.z,4.));
 col=vec4(c,keep*taper*intensity*(1.-smoothstep(.74,.98,h)));
}

