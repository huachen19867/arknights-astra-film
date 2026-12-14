#version 330
in vec4 seed;
out vec2 q;
out vec4 tone;
flat out float mode;
uniform float time,amt,push;
uniform int kind;
uniform vec3 accent;
void main(){
    q=vec2(gl_VertexID%2,gl_VertexID/2)*2.-1.;
    float t=time;
    float z=.13+fract(seed.z-.053*t)*3.3;
    float phase=t*(.77+.49*seed.w)+seed.y*64.;
    float dy=fract(seed.y+(kind==0?.86:-.092)*t)-.5;
    vec2 p=vec2(fract(seed.x-(kind==0?.083:.08)*t)-.5,dy)*vec2(5.36,3.16)/z;
    float alpha=(.24+.61*seed.w)*smoothstep(.16,.4,z)*(1.-smoothstep(2.87,3.43,z));
    vec2 size=vec2(.57+.25*seed.z,13.+17.*seed.x)/z;
    float angle=.1+.075*seed.w;
    mode=0.;
    if(kind>0){
        size=vec2(1.6,3.)*(.52+1.99*seed.w)/z;
        angle=phase;
        p+=vec2(.084*sin(phase),.047*cos(phase*1.31));
        if(kind==2){mode=1.;size*=vec2(2.7,2.8);}
    }else{
        size=mix(size,vec2(2.4,3.8)/z,clamp(push,0.,1.));
    }
    p*=1.+max(0.,push-1.)*2.1;
    vec2 d=mat2(cos(angle),sin(angle),-sin(angle),cos(angle))*(size*q)/vec2(1672.,940.5);
    gl_Position=vec4((p+d)*2.,0.,1.);
    tone=vec4(accent,alpha*amt);
}

