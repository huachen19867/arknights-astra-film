#version 330
in vec4 seed;
out vec2 q;
out vec4 tone;
flat out float mode;
uniform float time,travel,flash;
uniform vec3 camera,accent;
uniform vec4 splash;
void main(){
    q=vec2(gl_VertexID%2,gl_VertexID/2)*2.-1.;
    float z=.19+fract(seed.z-.096*time)*3.3;
    float phase=time*(.87+.25*seed.w);
    float dy=fract(seed.y+phase)-.5;
    vec2 p=vec2(fract(seed.x-.16*phase-travel*.000063)-.5,dy)*vec2(5.36,3.16)/z;
    float alpha=(.066+.21*seed.w)*smoothstep(.2,.39,z)*(1.-smoothstep(2.94,3.5,z));
    vec2 size=vec2(.35+.64*seed.z,16.+17.*seed.x)/z;
    vec3 color=mix(vec3(.68,.84,1.),accent,.66*flash);
    float angle=.24+.15*seed.w;
    mode=0.;
    if(gl_InstanceID<526){
        float a=seed.x*6.28319;
        float age=max(0.,splash.z-.058*seed.z);
        vec2 speed=vec2(cos(a),sin(a))*(433.+1598.*seed.y);
        float rise=653.+2668.*seed.w;
        vec2 xz=splash.xy+speed*(age+.041);
        float y=2770.-age*rise+age*age*6230.;
        p=(vec2(xz.x,y)-camera.xy)*camera.z/(1.-xz.y/4800.)/vec2(1672.,940.5);
        angle=atan(speed.x,rise-12460.*age);
        size=vec2(2.8+6.5*seed.w,8.+18.*seed.y+18.*abs(.18-age))*camera.z;
        alpha=splash.w*float(y<2769.)*(.23+.41*seed.y);
        color+=.034;
    }
    vec2 d=mat2(cos(angle),sin(angle),-sin(angle),cos(angle))*(size*q)/vec2(1672.,940.5);
    gl_Position=vec4((p+d)*2.,0.,1.);
    tone=vec4(color,alpha);
}

