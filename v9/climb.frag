#version 330
uniform sampler3D bank;
uniform float t;
in vec2 uv;
out vec4 col;
float hash(vec2 v){
    vec3 s=fract(v.xyx*vec3(.1031,.103,.0973));
    s+=dot(s,s.yzx+33.33);
    return fract((s.x+s.y)*s.z);
}
float sq(float a){return a*a;}
void main(){
    float phase=(t+5.)/3.;
    float speed=pow(max(.001,phase),1.39);
    float roll=-.34+.65*phase-.12*sin(phase*5.);
    vec2 p=(uv-.5)*vec2(1.778,1.);
    vec2 center=vec2(.299*(1.-phase)-.20*sin(phase*4.),-.091+.031*cos(phase*7.));
    float finish=smoothstep(.59,.953,phase);
    center=mix(center,vec2(.0,.183),finish);
    vec2 a=p-center;
    vec2 d=mat2(cos(roll),sin(roll),-sin(roll),cos(roll))*a;
    vec3 ray=normalize(vec3(d,1.12));
    vec3 sun=normalize(vec3(-.61,.27,1.));
    float forward=max(0.,dot(ray,sun));
    vec3 cam=vec3(.14*sin(phase*5.),.057*phase,speed*3.05);
    vec3 pale=vec3(1.,.81,.574);
    vec3 cold=vec3(.127,.35,.58);
    float night=smoothstep(.36,.99,phase);
    vec3 high=mix(cold,vec3(.004,.029,.102),night);
    vec3 zenith=high+.12*pow(forward,4.)*pale*(1.-night);
    float beam=length(a);
    float prop=exp(-beam*18.)*.23+exp(-beam*90.);
    zenith+=vec3(.50,.789,1.)*prop;
    vec3 sum=vec3(0.);
    float throughput=1.;
    float jitter=.37+.26*hash(gl_FragCoord.xy);
    float stepSize=.017;
    float z=.042+stepSize*jitter;
    float cover=1.-smoothstep(.57,1.,phase);
    for(int i=0;i<91;i++){
        vec3 w=cam+ray*z;
        float axis=length(w.xy-cam.xy);
        float gap=.176+.045*sin(w.z*21.)+.086*cos(w.z*9.)+.04*phase;
        float extent=smoothstep(gap,gap+.076,axis)*(1.-smoothstep(2.34,2.86,w.z));
        if(extent>.001){
            vec3 st=w*vec3(.78,.84,.87)+vec3(.13,-.01*t,.37);
            vec2 low=textureLod(bank,st,0.).rg;
            vec2 med=textureLod(bank,st.zxy*4.08,0.).rg;
            vec2 detail=textureLod(bank,st*13.1,0.).rg;
            float n=low.r+.396*(med.r-.51)+.143*(detail.r-.52);
            float vapor=smoothstep(.486,.611,n)*extent;
            float local=.86*low.g+.14*med.g;
            local*=local;
            float scatter=pow(forward,12.);
            float rim=exp(-sq((n-.445)*10.));
            vec3 fill=mix(vec3(.068,.114,.169),vec3(.027,.068,.134),night);
            vec3 scatterColor=mix(vec3(1.,.728,.452),vec3(.513,.793,1.),night);
            vec3 light=fill+scatterColor*(.071+.55*local+.39*scatter*local+.29*rim*local);
            light+=vec3(.62,.832,1.)*exp(-axis*6.8)*.87;
            float alpha=1.-exp(-vapor*stepSize*19.5);
            sum+=light*throughput*alpha;
            throughput*=1.-alpha;
        }
        z+=stepSize;
        stepSize*=1.014;
        if(throughput<.011||w.z>2.9)break;
    }
    vec3 c=sum+throughput*zenith;
    // A condensation cone at the vanishing point, followed by a trail of incandescent gas.
    float x=abs(a.x-(.205-.205*finish)*a.y-.00084*sin(388.*a.y-131.*t));
    float radius=.0012+.011*max(0.,a.y);
    float vapor=textureLod(bank,vec3(21.*a.x,3.6*a.y-2.4*t,1.4*t),0.).r;
    float wake=smoothstep(-.012,.024,a.y)*exp(-x/(radius*(1.+vapor*2.9)));
    float ring=abs(beam-.18*fract(phase*3.8)+.009*(vapor-.5));
    float streak=exp(-abs(a.y)*227.-abs(a.x)*4.);
    c+=vec3(.68,.824,1.)*(.069*exp(-ring*241.)*throughput*(1.-smoothstep(.5,.96,fract(phase*3.8)))+1.08*wake*(.38+vapor)+.36*streak);
    c+=pale*(exp(-beam*38.)+.26*exp(-beam*6.3)+exp(-x*417.)*smoothstep(-.004,.011,a.y));
    c+=vec3(.99,.946,.87)*exp(-beam*163.)*1.72;
    float lightLeak=.13*exp(-sq((length(d+vec2(.46,-.16))-.41)*18.));
    c+=vec3(.79,.51,.25)*lightLeak*(1.-night)*throughput;
    c*=1.06-.46*dot(p,p);
    col=vec4(c,1.);
}

