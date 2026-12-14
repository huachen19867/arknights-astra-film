#version 330
in vec2 q;
in vec4 tone;
flat in float mode;
out vec4 col;
void main(){
    float a=1.-smoothstep(.02,1.,dot(q,q));
    vec3 color=tone.rgb;
    if(mode>.5){
        float u=q.x+.26*q.y*q.y;
        a=1.-smoothstep(.88-.79*(mode-1.),1.,u*u*(1.+.61*q.y)+q.y*q.y);
        color*=.86+.12*smoothstep(-.1,.25,u)+.07*sin(q.y*5.);
    }
    col=vec4(color,a*tone.w);
}

