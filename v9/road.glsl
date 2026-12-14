#version 330
in vec3 w;
out vec4 frag;
uniform vec3 eye;
uniform sampler2D reflectTex;
uniform float beat;uniform float impact;
float hash(vec2 p){
 vec3 r=fract(vec3(p.xyx)*vec3(.1031,.103,.0973));
 r+=dot(r,r.yzx+33.33);
 return fract((r.x+r.y)*r.z);
}
float noise(vec2 p){
 vec2 i=floor(p),u=fract(p);u=u*u*(3.-2.*u);
 return mix(mix(hash(i),hash(i+vec2(1,0)),u.x),mix(hash(i+vec2(0,1)),hash(i+1.),u.x),u.y);
}
void main(){
 vec2 uv=gl_FragCoord.xy/vec2(textureSize(reflectTex,0));
 vec2 x=w.xz;
 float far=distance(eye,w);
 float ripple=noise(x*vec2(5.,39.)+.88*beat)+noise(x*vec2(45.,124.))*.51-.75;
 float pooling=smoothstep(.25,.75,noise(x*1.3)*.56+.44*noise(x*3.3));
 float rough=.05+.78*pooling;
 float d=.6+rough*2.8;
 vec2 v=uv+vec2((noise(x*24.)-.5)*.008,ripple*.026)*d*min(1.,15./far);
 // Each second layer is offset so circular rain fronts can cross cell boundaries.
 float crest=0.;
 if(far<23.){
  for(int k=0;k<2;k++){
   vec2 q=x*(k==0?1.71:2.74)+float(k)*.439;
   vec2 id=floor(q);
   float seed=hash(id);
   vec2 delta=fract(q)-.5-.22*(vec2(seed,hash(id+7.5))-.5);
   float l=length(delta);
   float age=fract(beat*(.51+.46*seed)+seed*91.);
   float ring=(l-.385*sqrt(age));
   float weight=exp(-abs(ring)*32.)*(1.-age)*(1.-smoothstep(9.,23.,far));
   v+=delta/(l+.001)*vec2(.004,.033)*weight*sin(112.*ring);
   crest+=weight*max(0.,.25+delta.y*2.)*smoothstep(.17,.47,pooling);
  }
 }
 vec3 r=vec3(0.);
 for(int j=-3;j<=3;j++){
  r+=texture(reflectTex,v+vec2(.00075,.0063)*d*float(j)).rgb/7.;
 }
 float light=exp(-.113*length(vec2(abs(x.x)-4.72,mod(x.y+1.5,9.)-4.5))*5.);
 float grit=noise(x*117.)*.05+noise(x*9.)*.028;
 vec3 c=vec3(.027,.046,.077)+grit*.76+vec3(.15,.14,.12)*light;
 c+=vec3(.168,.235,.277)*crest;
 float lane=abs(x.x);
 vec2 tile=vec2(lane*1.72,x.y*1.33);
 tile.y+=.5*mod(floor(tile.x),2.);
 vec2 joint=abs(fract(tile)-.5);
 c*=1.-.59*smoothstep(.48,.5,max(joint.x,joint.y))*smoothstep(3.82,4.51,lane);
 float mark=max(step(abs(lane-4.67),.055),step(abs(lane-.101),.036)*step(2.6,mod(-x.y,6.)));
 mark=max(mark,step(abs(lane-2.52),1.25)*step(.31,mod(x.x,.72))*step(mod(-x.y+5.,35.),2.65));
 c*=.65+.35*noise(x*68.);c+=(1.-smoothstep(68.,82.,-x.y))*mark*(.32-.19*pooling)*vec3(1.,.93,.75);
 float wave=beat-16.+(x.y+52.)/31.;
 float sun=smoothstep(-.04,.21,wave);
 c+=vec3(1.,.64,.21)*sun*(.24*exp(-lane*.8)+.034+grit)*(1.-.76*pooling);
 c+=(r*(.58+.23*(1.-pooling))+r*r*.36)*(1.-.56*sun);
 if(impact>=0.){
  float radius=length(x-vec2(.0,-97.));
  float front=radius-10.3*impact+.021*ripple;
  c*=1.-.75*exp(-radius*radius*2.9);
  c+=vec3(1.,.61,.19)*exp(-impact*1.04)*(
    2.8*exp(-abs(front)*12.)+.76*exp(-abs(front)*1.54)+.93*exp(-abs(front+.69)*13.)+
    1.47*exp(-radius*.83)*(.85+.44*sin(27.*front+3.*ripple)));
  c+=vec3(.99,.63,.22)*exp(-abs(radius-1.4)*29.)*.53*smoothstep(.3,.65,impact);
 }
 frag=vec4(mix(c,mix(vec3(.18,.29,.445),vec3(.39,.37,.33),sun),1.-exp(-far*.010)),1.);
}

