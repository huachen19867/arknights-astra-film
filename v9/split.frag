#version 330
in vec2 uv;
out vec4 outColor;
uniform float f;
uniform sampler2D red,blue;
void main(){
 float advance=smoothstep(635.,651.,f);
 float center=.5+.19*(.5-uv.y);
 float border=mix(-.17,center,advance);
 vec2 a=uv+vec2(.268,0.);
 vec2 b=uv-vec2(.263*advance,0.);
 vec3 c=mix(texture(red,a).rgb,texture(blue,b).rgb,smoothstep(-.002,.002,uv.x-border));
 float w=uv.x-border;
 c*=.19+.81*smoothstep(.002,.006,abs(w));
 float hit=exp(-abs(f-677.)*.104);
 vec3 L=mix(vec3(1.,.093,.042),vec3(.042,.65,1.),smoothstep(-.03,.03,w));
 c+=L*(.12+.68*hit)*exp(-abs(w)*29.);
 c+=vec3(1.,.88,.79)*hit*(exp(-abs(w)*8.)+exp(-abs(uv.y-.481-w*.27)*163.));
 float end=smoothstep(751.,800.,f);
 float v=abs(w)+.13*sin(uv.y*11.+3.*uv.x)*end;
 c+=L*exp(-abs(v-.88*end)*34.)*end*2.;
 c=mix(c,vec3(.87,.914,.987),1.-smoothstep(.81*end-.19,.81*end+.016,v+.03));
 outColor=vec4(c,1.);
}

