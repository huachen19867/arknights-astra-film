#version 330
uniform float frame;
uniform vec2 res;
uniform sampler2D src,target;
in vec3 world,norm,coord,axes;
flat in float special;
out vec4 frag;
void main(){
    vec2 p=gl_FragCoord.xy/res;
    float u=frame<320.?frame/200.:(frame-606.)/119.;
    float k=smoothstep(.58,1.,u);
    vec3 n=normalize(norm);
    if(n.z>0.)n=-n;
    vec3 v=normalize(world);
    vec3 r=reflect(v,n);
    vec3 glass=texture(src,vec2(.5)+.49*r.xy).rgb;
    float side=pow(1.-max(0.,dot(-v,n)),3.);
    float f=dot(n,normalize(vec3(.61,-.63,-.43)));
    vec3 ink=vec3(.019,.025,.046)+vec3(.04,.061,.14)*f*f;
    float d=min(axes.x,min(axes.y,axes.z));
    float edge=1.-smoothstep(.0,1.35*fwidth(d),d);
    float shine=smoothstep(.83,1.,f);
    vec3 col=ink+glass*(.24+.43*side)+vec3(.23,.31,.44)*shine;
    float thin=abs(sin(dot(coord,vec3(11.,.99,22.))+sin(coord.y*13.)*.088));
    col+=vec3(.03,.05,.066)*(.39+.61*sin(u*5.+world.y*3.))*smoothstep(.81,.99,thin)*max(f,.16);
    col+=vec3(.092,.127,.177)*smoothstep(.51,1.7,abs(coord.y));
    col+=vec3(.18,.21,.28)*side*exp(-abs(coord.x+coord.z*.65+coord.y*.396-.53)*14.);
    col+=vec3(.29,.397,.69)*edge*(.16+side+shine);
    if(special>.5){
        float phase=smoothstep(.07,.812,u);
        vec2 refracted=(p-.5)*(.52+.48*k)+.5+.175*(1.-k)*r.xy;
        vec3 c=textureLod(target,refracted,0.).bgr;
        col=mix(col,c,clamp(.59*phase+(.49+.057*n.y)*k,0.,1.));
        col+=vec3(.67,.5,.31)*(1.-k)*edge*(.1+.8*shine);
    }else if(u>.89)discard;
    frag=vec4(col,1.);
}

