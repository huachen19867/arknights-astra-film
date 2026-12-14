#version 330
in vec3 bary,shine;
flat in float age;
out vec4 col;
void main(){
    if(age<-.16)discard;
    float d=min(min(bary.x,bary.y),bary.z);
    float rim=1.-smoothstep(.004,.012+fwidth(d)*.84,d);
    float appear=smoothstep(-.16,.035,age);
    vec3 c=vec3(.32,.71,.96)*shine.x*shine.y+vec3(1.,.81,.49)*pow(shine.y,9.);
    c+=vec3(.55,.79,.97)*(rim+.92*exp(-abs(age)*12.));
    float fade=1.-smoothstep(.34,1.78+shine.z,age);
    col=vec4(c,appear*fade*(.14+.48*shine.x+.43*rim));
}
