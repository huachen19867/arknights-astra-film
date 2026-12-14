#version 330
in vec3 n,w;
flat in vec2 id;
out vec4 col;
void main(){
    float light=max(dot(n,normalize(vec3(.81,.34,-.55))),0.);
    float k=id.x==2.?.34:id.x==3.?.41:id.x==0.?.1:.18;
    float grain=fract(sin(dot(floor(w*3.),vec3(87.,41.,13.)))*7141.);
    vec3 c=vec3(.12,.126,.156)*(.31+k+id.y*.31);
    c+=vec3(1.,.61,.31)*k*light;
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
    c+=vec3(.17,.12,.116)*(.33+.62*exp(-w.y*.083));
    col=vec4(c,1.);
}
