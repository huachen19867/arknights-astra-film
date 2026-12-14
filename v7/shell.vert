#version 330
in vec2 pos,center;
in vec3 seed,edge;
out vec3 bary,shine;
flat out float age;
uniform float t;
void main(){
    vec2 origin=vec2(.0,-.125);
    vec2 radial=center-origin;
    float distance=length(radial);
    age=t-distance*(1.18+seed.y*.27);
    float a=max(0.,age);
    float decay=smoothstep(1.12,3.1,a);
    vec3 axis=normalize(seed-.5);
    float theta=(3.+seed.y*9.)*a;
    vec3 q=vec3(pos-center,0.);
    vec3 spin=q*cos(theta)+cross(axis,q)*sin(theta)+(1.-cos(theta))*axis*dot(axis,q);
    vec2 p=origin+radial*(1.+a*(.14+.53*seed.x));
    p+=vec2((seed.y-.5)*.051*a,-seed.z*.08*a+.133*a*a);
    float z=1.-a*seed.x*.34+spin.z;
    p+=spin.xy*(1.-decay);
    gl_Position=vec4(p/vec2(.888888,.5),0.,max(.01,z));
    bary=edge;
    shine=vec3(.16+.73*seed.y,.2+.61*abs(cos(theta+.81)),seed.z);
}
