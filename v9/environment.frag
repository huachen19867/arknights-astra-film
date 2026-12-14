#version 330
in vec2 uv;
uniform sampler2D city,hall,street;
uniform float frame;
out vec4 frag;
float sq(float v){return v*v;}
void main(){
    float t=frame/60.;
    vec3 c;
    if(frame<200.){
        vec2 p=mix(uv,(uv-.61)*.862+.61,smoothstep(0.,3.3,t));
        c=texture(city,p).bgr;
        c+=vec3(.65,.071,.036)*exp(-length((p-vec2(.883,.161))*vec2(1.777,1.))*33.)*pow(max(0.,cos(t*5.1)),6.);
        float pulse=.38+.36*sin(t*3.)+.13*sin(t*20.);
        c+=pulse*vec3(.72,.203,.025)*exp(-length((p-vec2(.7,.64))*vec2(1.77,1.))*9.);
        c*=vec3(.88,.94,1.);
    }else if(frame<325.){
        float h=smoothstep(199.,342.,frame);
        vec2 p=(uv-vec2(.72,.71))*(1.-h*.157)+vec2(.72,.71);
        c=textureLod(hall,p,0.).bgr;
        float light=p.x+.41*p.y+.043*sin(t*2.1);
        float rays=exp(-sq((light-.81)*16.))+.32*exp(-sq((light-.916)*48.))+.48*exp(-sq((light-.761)*99.));
        float fade=smoothstep(200.,226.,frame);
        c+=vec3(.32,.227,.112)*(rays*.63+.51)*pow(1.-p.y,1.41)*fade;
        c+=vec3(.48,.289,.23)*exp(-length((p-vec2(.681,.346))*vec2(1.777,1.))*6.)*fade;
    }else{
        float h=smoothstep(725.,833.,frame);
        c=texture(street,uv*(1.-h*.115)+vec2(.032,.093)*h).bgr;
    }
    frag=vec4(c,1.);
}

