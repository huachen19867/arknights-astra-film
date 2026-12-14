#version 330
in vec4 seed;
out vec2 q;
out vec4 tone;
flat out float mode;
uniform float frame;
void main(){
    q=vec2(gl_VertexID%2,gl_VertexID/2)*2.-1.;
    float t=frame/60.;
    float gold=smoothstep(188.,210.,frame)*(1.-smoothstep(310.,343.,frame));
    float rain=smoothstep(672.,748.,frame);
    float z=.16+fract(seed.z-t*.073)*3.47;
    float gust=smoothstep(460.,589.,frame);
    float phase=t*(.7+seed.w*2.)+seed.x*51.;
    vec2 xy=vec2(fract(seed.x-.094*t-.24*gust+sin(phase)*.025),fract(seed.y+.12*t+.028*cos(phase)+max(0.,frame-672.)*.008))-.5;
    vec2 p=xy*vec2(5.36,3.16)/z;
    float w=(.35+2.8*seed.w)/z;
    float fog=abs(1./z-.65)*1.78;
    vec2 size=vec2(w+fog,w*1.65+fog);
    float angle=phase;
    float alpha=(.26+.85*seed.w)*w/(w+fog)*smoothstep(.16,.39,z)*(1.-smoothstep(2.94,3.63,z));
    vec3 color=mix(vec3(.92,.95,1.),vec3(1.,.77,.46),gold);
    mode=0.;
    if(gold>.03 && gl_InstanceID<96){
        mode=1.;
        size=vec2(11.+5.*sin(phase*2.),23.)/z;
        alpha*=gold*2.3;
        angle=phase*2.;
        color=vec3(1.,.902,.741);
    }
    if(rain>.0){
        size=mix(size,vec2(.39,24.+18.*seed.w)/z,rain);
        angle=mix(angle,.21,rain);
        alpha*=1.-.6*rain;
    }
    if(gl_InstanceID>=int(1940.+rain*4059.-gold*1270.))alpha=0.;
    if(gl_InstanceID==0&&frame>=210.&&frame<353.){
        float h=smoothstep(202.,325.,frame);
        p=mix(vec2(.21,.21),vec2(-.04,.04),h)+vec2(.05*sin(h*8.),-.24*sin(3.14159*h));
        size=vec2(20.,39.)/(1.-.989*h);
        angle=phase+5.*h;
        alpha=smoothstep(229.,241.,frame)*(1.-smoothstep(326.,348.,frame));
        mode=1.+smoothstep(286.,323.,frame);
    }
    vec2 d=mat2(cos(angle),sin(angle),-sin(angle),cos(angle))*(size*q)/vec2(1672.,940.5);
    gl_Position=vec4((p+d)*2.,0.,1.);
    tone=vec4(color,alpha);
}

