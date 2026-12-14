#version 330
in vec4 seed;
out vec3 tone;
out vec2 st;
out float depth;
uniform vec3 cam;
uniform vec3 touch;
uniform float time;
uniform int layer;
void main(){
    int i=gl_VertexID/2;
    float side=float(gl_VertexID%2)*2.-1.;
    float u=float(i)/19.;
    vec3 origin=vec3((seed.x-.5)*12400.,2770.,mix(-4510.,1132.,seed.y));
    vec2 tip=origin.xz+vec2(-324.,-43.);
    float d=length(tip-touch.xz);
    float f=sin(origin.x*.0019+time*3.+.00094*origin.z);
    // A travelling gust and the hand combing through the ears of grain.
    float gust=sin(time*2.61+origin.x*.0021+.00045*origin.z);
    float stroke=exp(-d*.0032)*smoothstep(890.,1460.,touch.y);
    float bend=(136.+.6*seed.w*221.)*(1.1+.7*f)+169.*stroke;
    float height=1129.+309.*seed.z+156.*seed.w+93.*f-173.*stroke;
    bend+=317.*(seed.z-.58)*sin(seed.w*97.);
    depth=.5-origin.z/3600./(1.-origin.z/4800.);
    float top=max(0.,(u-.72)*3.571);
    float x=-(bend+77.*gust+63.*stroke*sin(time*4.))*u*u-(53.+91.*seed.w)*top;
    float y=24.*u*gust-height*(u-top*.26)+93.*top*top-(54.+63.*seed.z)*sin(top*3.1416);
    float width=2.3+top*(1.-top)*17.+float(i%2)*6.7*step(.711,u);
    float front=smoothstep(610.,1100.,origin.z);
    width*=1.+.52*front;
    y-=front*(101.+151.*seed.w);
    x+=187.*stroke*sign(tip.x-touch.x)*u*u;
    if(layer>=2){
        float rank=float(gl_InstanceID%2)*2.-1.;
        x+=rank*u*336.;
        y+=372.*u+123.*u*u;
        width=12.*sin(3.1416*u);
    }
    vec3 p=origin+vec3(x,y,.13*x);
    vec2 xy=(p.xy-cam.xy)*cam.z/(1.-p.z/4800.);
    xy+=side*width*cam.z*mix(vec2(1,0),vec2(.14,1),smoothstep(.65,.86,u));
    gl_Position=vec4(xy/vec2(836.,470.25),0.,1.);
    if((origin.z<360.)!=(layer%2==0))gl_Position.x=6.;
    tone=mix(vec3(.146,.214,.135),vec3(.66,.57,.197),u)*(.63+.65*seed.w);
    if(layer<2&&u>.72)tone=mix(vec3(.62,.354,.12),vec3(1.,.871,.465),seed.z*.77+.23*float(i%2));
    tone*=.54+.44*seed.w;
    tone+=vec3(.21,.139,.046)*(.43+.33*f+.24*gust);
    tone+=vec3(.18,.126,.021)*stroke;
    tone*=1.-.23*front;
    st=vec2(side,u);
}

