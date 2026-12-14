#version 330
in vec3 point,normal,tone,meta;
in vec2 tex;
out vec3 P,N,C,W;
out vec2 uv;
flat out int type;
flat out float seed;
uniform mat3 skull,spine;
uniform vec3 cranial,body;
uniform float t,wind;
uniform vec2 acting;
uniform vec3 follow;
uniform vec3 camera;
uniform bool shadows;
uniform mat4x3 joints[15];
uniform int style;
out vec3 stone;

void main(){
    int bone=int(meta.y+.5);
    type=int(meta.x+.5);seed=meta.z;
    P=point;uv=tex;C=tone;
    vec3 p=point;
    float h=p.y;
    float f=seed*41.39;
    float a=wind;
    float k=1.;
    if(bone==1&&type==1){
        float jaw=smoothstep(82.,243.,p.y)*smoothstep(-96.,147.,p.z);
        p.y+=jaw*acting.x*13.;
        p.z-=jaw*acting.x*5.;
    }
    if(bone==42||bone==43){
        float u=uv.y*uv.y;
        float wave=sin(6.4*t-u*5.+seed*.45);
        float stretch=bone==43?1.:.52;
        p.x+=u*stretch*(wave*8.-wind*39.+follow.x);
        p.y+=u*stretch*(5.*sin(t*4.9-u*8.+seed*.2)+follow.y);
        p.z+=u*(8.+5.*cos(t*4.1+seed*.35)+abs(follow.z));
    }
    if(bone==2){
        float u=pow(uv.y,2.3);
        p.x-=u*(a*12.+3.1*sin(6.*t+f));
        p.z+=u*(3.+sin(5.*t+f)*2.);
    }
    if(bone==3||bone==4){
        float u=smoothstep(-55.,860.,h);
        float stretch=bone==4?.27:1.;
        float lag=.64*u;
        float wave=sin((t-lag)*4.+seed*1.96);
        float v=u*(1.+.23*sin(f));
        p.x-=stretch*v*(175.+147.*a+48.*wave+53.*sin((t-lag)*3.));
        p.y-=v*stretch*(91.+26.*wave+47.*a);
        p.z+=u*stretch*55.*sin(t*3.7+seed*2.+u);
        k=1.-smoothstep(10.,490.,h)*.98;
        if(bone==4){
            p.x+=27.*sin((t-u)*3.2+f)*u;
            p.z+=u*53.+24.*a*u;
        }
    }
    if(bone==5){
        float u=uv.y;
        float wave=sin(4.3*t-u*8.+f*.005);
        p.y-=u*(116.+103.*a+70.*wave+27.*sin(t*5.9-u*13.+f*.004));
        p.z+=100.*u*cos(t*4.35-u*8.+f);
        k=1.-.88*smoothstep(0.,.7,u);
    }
    if(bone==6)k=1.-smoothstep(112.,308.,p.y);
    if(bone==7){
       p.x+=max(0.,h-305.)*(.32*sin(t*4.-.3)-.16*a);
       p.z+=max(0.,h-305.)*.21;
    }
    if(bone==8){
        float u=smoothstep(245.,856.,-h);
        float flop=(1.-smoothstep(1.43,2.81,t-.36*u));
        p.x+=sign(p.x)*u*(131.*flop+31.*sin(3.68*t-u*2.9));
        p.y+=u*(69.*flop+6.*sin(3.95*t-u));
        p.z-=u*(113.*flop+27.*cos(t*4.-u*1.4));
    }
    if(bone==9){
        float u=uv.y;
        p.x-=u*(92.+308.*wind+128.*sin(t*4.-u*6.+.031*f));
        p.y-=u*(132.*wind+64.*cos(u*7.2-3.9*t+seed*.44));
        p.z+=u*(91.*sin(t*5.-u*6.+.12*seed));
        k=1.-.82*smoothstep(0.,.76,u);
    }
    if(bone==0||bone==7)k=0.;
    vec3 base=spine*(p-vec3(0,593,0))+vec3(0,593,0)+body;
    W=mix(base,skull*p+cranial,k);
    N=normalize(mix(spine*normal,skull*normal,k));
    if(bone==10){W=point;N=normal;}
    if(bone>=12&&bone<=26){
        mat4x3 joint=joints[bone-12];
        W=joint*vec4(p,1.);
        if(type==12){
            float amount=abs(2.*uv.x-1.);
            W+=mat3(joint)*vec3(0.,0.,amount*(23.*sin(uv.y*4.+6.*t)+14.*cos(amount*9.+t*9.)));
        }
        N=normalize(mat3(joint)*normal);
    }
    if(bone==27){
        float u=uv.y;
        W=skull*p+cranial;
        float lag=u*6.-5.2*t+.012*f;
        W.y+=u*(sin(lag)*135.-196.*wind+sin(8.5*t-u*5.)*75.);
        W.x-=u*(360.*wind+61.*sin(lag*1.28));
        W.z+=u*95.*cos(lag+seed*.38);
    }
    if(bone==28){
        float u=uv.y;
        W=base;
        W.x-=u*u*(218.*wind+41.*sin(9.*t-u*6.));
        W.y-=u*u*(118.*wind+67.*cos(t*9.-u*6.+.09*seed));
        W.z+=u*58.*sin(8.*t-u*6.);
    }
    if(bone==29){
        W=base;
        W.x-=uv.y*uv.y*(200.*wind+42.*sin(t*6.-uv.y*7.));
        W.z+=uv.y*128.*wind;
    }
    if(bone==31||bone==32){
        float u=uv.y;
        float slack=sin(t*3.49-6.74*u+seed*.146);
        float scale=bone==31?1.:1.34;
        W=bone==31?mix(skull*p+cranial,base,smoothstep(.23,.9,u)*.84):base;
        W.x-=u*u*scale*(493.*wind+107.*slack+37.*sin(t*4.-u*7.+f));
        W.y-=u*u*scale*(147.*abs(wind)+55.*cos(t*4.3-u*9.+seed*.36));
        W.z+=u*u*111.*sin(t*3.4-u*8.+seed*.141);
        if(bone==32)N=spine*normal;
    }
    if(bone>=33&&bone<=41){
        bool left=bone>=38;
        int id=left?11:5;
        float finger=float(bone-(left?38:33));
        float signX=left?1.:-1.;
        float curl=.26+.24*sin(t*3.2+finger*.55+signX)+.082*finger;
        if(style==11&&!left)curl=1.32+.19*finger;
        if(style==10)curl=.79-.59*smoothstep(2.38,3.16,t-.073*finger)+.092*finger;
        if(style==12)curl=.13+.29*finger+.32*sin(t*4.7+signX);
        if(style==7)curl+=.56*(1.-smoothstep(8.6,10.1,t));
        float angle=signX*(finger-1.5)*(.083+.046*sin(2.65*t+signX));
        float u=max(0.,p.y-124.);
        float b=-(curl*(.41+.83*smoothstep(0.,136.,u)));
        p.yz=vec2(124.,0.)+mat2(cos(b),sin(b),-sin(b),cos(b))*vec2(p.y-124.,p.z);
        p.x+=u*sin(angle);
        W=joints[id]*vec4(p,1.);
        N=mat3(joints[id])*normal;
    }
    float w=1.-W.z/4800.;
    vec2 xy=(W.xy-camera.xy)*camera.z;
    gl_Position=vec4(xy/vec2(836.,470.25),-W.z/1800.,w);
    stone=vec3((W.xy+vec2(.61,.91)*W.z-vec2(0.,256.))/1040.,-W.z/1200.);
    if(style>=2)stone=vec3((W.xy+vec2(.54,.94)*W.z-vec2(0.,810.))/2350.,-W.z/2400.);
    if(shadows)gl_Position=vec4(stone,1.);
}
