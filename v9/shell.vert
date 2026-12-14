#version 330
in vec3 pos,seed;
in vec2 center;
in float edge;
out float rim;
out vec3 world;
flat out float age;
flat out vec3 id;
uniform float t;
void main(){
    vec2 origin=vec2(0.,-.125);
    vec2 radial=center-origin;
    float r=length(radial);
    age=t-r*(1.29+.16*seed.y)-.047*seed.x;
    float a=max(age,0.);
    vec3 axis=normalize(seed-.5);
    float speed=1.36+3.36*seed.y;
    float theta=speed*(a+.21*(1.-exp(-a*4.1)));
    vec3 q=pos-vec3(center,0.);
    vec3 spin=q*cos(theta)+cross(axis,q)*sin(theta)+(1.-cos(theta))*axis*dot(axis,q);
    float dz=1.-a*(.07+.34*seed.x);
    vec2 p=origin+radial*(1.+a*(.14+.39*seed.y));
    p+=vec2((seed.y-.5)*.178*a,-seed.z*.17*a+.127*a*a);
    p+=normalize(radial+vec2(.0001))*a*(.24*seed.z+.038);
    p+=vec2(-radial.y,radial.x)*sin(theta*.24)*.21;
    world=vec3(p,dz)+spin;
    gl_Position=vec4(world.xy/vec2(.888888,.5),world.z-.081,world.z);
    rim=edge;
    id=seed;
}

