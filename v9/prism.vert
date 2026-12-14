#version 330
in vec3 pos,normal,edge;
in vec4 seed;
out vec3 world,norm,coord,axes;
flat out float special;
uniform float frame;
mat2 rot(float v){return mat2(cos(v),sin(v),-sin(v),cos(v));}
void main(){
    float time=frame/60.;
    bool early=frame<320.;
    float u=early?frame/200.:(frame-606.)/119.;
    float gust=smoothstep(.2,1.,u);
    float theta=.17+seed.z*3.2;
    vec3 a=pos,b=normal;
    float speed=(.2+seed.x)*u;
    vec3 center;
    float size;
    special=float(gl_InstanceID==0);
    if(special>.5){
        float d=early?4.9:7.8;
        size=.41+.47*smoothstep(.39,.957,u);
        center=vec3((early?-1.46:2.12)*(1.-gust),(.62-.42*sin(u*3.4))*(1.-gust),d*(1.-u)+.777);
        theta=1.53+4.83*smoothstep(-.37,1.15,u);
        a.yz=rot(.36-.29*u)*a.yz;b.yz=rot(.36-.29*u)*b.yz;
        a.xz=rot(theta)*a.xz;b.xz=rot(theta)*b.xz;
        theta=.29*sin(3.7*u)+.29;
    }else{
        float z=fract(seed.w-(early?.92:1.12)*u)*10.;
        float side=sign(seed.x-.5);
        center=vec3((seed.x-.5)*14.,(seed.y-.5)*8.,z);
        if(early){
            center.y=abs(center.y)+.33+.22*sin(u*3.+seed.x*21.);
            center.x+=.46-.96*u;
        }else{
            center.y+=3.2-4.2*u;
        }
        size=(.047+.47*pow(seed.z,2.8))*smoothstep(0.,.19,u)*smoothstep(0.,.57,z)*(1.-smoothstep(8.2,10.,z));
        size*=1.-smoothstep(.72,.88,u);
        a.x*=.49+.21*seed.y;
        a.y*=.83+.6*seed.z;
        if(!early)size*=smoothstep(.07,.47,u);
        size*=smoothstep(.7,1.9,length(center.xy));
        a.xz=rot(seed.y*9.+2.6*speed)*a.xz;b.xz=rot(seed.y*9.+2.6*speed)*b.xz;
        theta=(seed.w-.5)*1.47+sin(speed)*.6;
    }
    a.xy=rot(theta)*a.xy;b.xy=rot(theta)*b.xy;
    world=a*size+center;
    norm=b;coord=pos;axes=edge;
    gl_Position=vec4(world.x*1.125,world.y*2.,world.z-.16,world.z);
}

