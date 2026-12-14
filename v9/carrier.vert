#version 330
in vec3 pos,normal,center,size,item;
uniform mat4 vp;
uniform float travel;
out vec3 n,w;
flat out vec2 id;
void main(){
    vec3 o=center;
    float a=item.y;
    if(item.x==5.){
        float f=fract(item.y+travel/104.)*104.;
        float r=5.73;
        if(f<34.){o.x+=f-17.;o.y+=r;a=0.;}
        else if(f<52.){a=-(f-34.)/r;o.xy+=vec2(17.-r*sin(a),r*cos(a));}
        else if(f<86.){o.x+=69.-f;o.y-=r;a=0.;}
        else{a=-(f-86.)/r;o.xy+=vec2(-17.+r*sin(a),-r*cos(a));}
    }
    mat2 rot=mat2(cos(a),sin(a),-sin(a),cos(a));
    vec3 p=pos*size;
    p.xy=rot*p.xy;
    n=vec3(rot*normal.xy,normal.z);
    w=p+o;
    id=item.xz;
    gl_Position=vp*vec4(w+vec3(travel,0.,0.),1.);
}

