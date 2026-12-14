// Gerstner-like displaced ridges and foam sampled in the travelling water plane.
float sea(vec2 p){
    float h=0.,amp=.52;
    vec2 u=p;
    for(int i=0;i<5;i++){
        float f=float(i);
        float s=.68*sin(u.x*1.3+u.y+t*(1.9+.41*f))+.43*cos(u.x-u.y*1.67-1.43*t);
        h+=amp*abs(s);
        u=mat2(1.61,-1.12,1.12,1.61)*u+vec2(2.,3.)+s*.41;
        amp*=.49;
    }
    return h;
}
vec3 tide(vec2 p,vec3 back,bool near){
    float front=near?.823+.12*(1.-pulse):.475;
    float height=front+.052*sin(p.x*7.+t*2.)+.03*sin(p.x*16.-t*2.3);
    float y=p.y-height;
    float edge=.026*sin(37.*p.x+2.*t)+.035*noise(p*vec2(64.,22.));
    if(y<-.148+edge)return back;
    vec2 st=vec2(p.x*6.,p.y*13.+sin(p.x*5.+t*.8)) + y*vec2(2.,2.);
    st.x+=noise(p*vec2(9.,24.)+vec2(t*.38,.0))*.34;
    st+=vec2(-t*1.29,t*1.72);
    float h=sea(st);
    float a=y+(.17*h-.141)-edge;
    float normal=(sea(st+vec2(.02,.091))-h)*5.;
    vec3 c=mix(vec3(.016,.051,.109),vec3(.057,.327,.398),clamp(.56*h+.35*normal,0.,1.));
    float foam=smoothstep(.61,.95,h+.29*normal);
    c+=vec3(.41,.79,.78)*foam;
    c+=vec3(.38,.84,.95)*exp(-abs(a)*48.)*(.42+.63*h);
    c+=vec3(.53,.035,.096)*exp(-abs(p.x-.61+normal*.16)*5.)*h;
    float ridge=abs(a+.027*noise(st*5.));
    float bubbles=noise(st*15.+vec2(1.,-1.7)*t);
    c+=vec3(.43,.83,.89)*exp(-ridge*97.)*(.29+.97*bubbles);
    c+=vec3(.25,.63,.76)*smoothstep(.64,.81,bubbles)*exp(-abs(a)*14.);
    c+=vec3(.21,.32,.47)*exp(-abs(a+.04)*13.)*foam;
    return mix(back,c,smoothstep(-.029,.012,a));
}

