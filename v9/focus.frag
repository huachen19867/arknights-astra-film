#version 330
uniform sampler2D src;
uniform float frame;
in vec2 uv;
out vec4 frag;
void main(){
    vec3 c=textureLod(src,uv,0.).rgb;
    vec3 light=textureLod(src,uv,4.7).rgb;
    c+=max(vec3(0.),light-.58)*.21;
    float v=dot(uv-.5,uv-.5);
    c*=1.03-.24*v;
    c*=smoothstep(0.,54.,frame);
    frag=vec4(c,1.);
}

