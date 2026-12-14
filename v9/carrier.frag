#version 330
in vec3 n,w;
flat in vec2 id;
out vec4 col;
uniform sampler2D shelter;
uniform mat4 solar;
uniform bool depthOnly;
void main(){
    if(depthOnly){col=vec4(1.);return;}
    vec3 q=(solar*vec4(w,1.)).xyz*.5+.5;
    float shadow=0.;
    for(int i=0;i<9;i++){
        vec2 off=vec2(i%3-1,i/3-1)*.00043;
        shadow+=smoothstep(.00081,.003,q.z-texture(shelter,q.xy+off).r)/9.;
    }
    float light=max(dot(n,normalize(vec3(.81,.34,-.55))),0.);
    float k=id.x==2.?.34:id.x==3.?.41:id.x==0.?.1:.18;
    float grain=fract(sin(dot(floor(w*3.),vec3(87.,41.,13.)))*7141.);
    vec3 c=vec3(.162,.184,.242)*(.27+k+id.y*.31);
    c+=vec3(1.,.61,.31)*k*light*(1.-.81*shadow);
    c+=.041*grain+.062*k*n.y;
    if(id.x==4.)c=vec3(1.,.62,.29)*(.38+.69*id.y);
    if(id.x==5.)c*=.52;
    if(id.x<4.){
        float axis=abs(n.x)>.5?w.z:w.x;
        float strip=step(.948,fract(axis*.56));
        float shade=step(.954,fract(w.y*.68));
        c*=.97-.21*strip-.22*shade;
        c+=.049*step(.971,fract(w.y*.68+.028));
        if(w.y>35.&&abs(n.y)<.5)c+=vec3(.31,.192,.073)*step(.81,fract(axis*.41))*step(.79,fract(w.y*.35));
    }
    if(id.x!=4.){
        c*=1.-shadow*.24;
        float panel=fract((w.x+.26*w.y)*.061);
        float warning=step(.74,fract(w.x*.46-w.y*.3))*step(.74,panel);
        if(w.y>15.&&w.y<18.)c+=vec3(.49,.255,.067)*warning;
        if(w.y>50.&&w.y<54.&&w.x>30.)c+=vec3(1.,.67,.36)*step(.45,fract(w.x*.41))*step(51.6,w.y);
        c+=vec3(.19,.138,.087)*max(n.y,0.)*(1.-shadow);
    }
    c+=vec3(.14,.106,.108)*(.17+.71*exp(-w.y*.083));
    col=vec4(c,1.);
}

