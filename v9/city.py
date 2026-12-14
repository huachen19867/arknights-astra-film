"""Instanced city architecture and reflected street, metres, right-handed Y up."""
from v3.stage import *
D=Path('v9')
class City:
 def __init__(self,ctx,size):
  self.ctx=ctx
  self.prog=ctx.program(vertex_shader="""#version 330
  in vec3 vert;in vec3 normal;in vec3 org;in vec3 span;in vec2 flag;
  uniform mat4 vp;uniform float mirror;
  out vec3 n;out vec3 w;out vec3 loc;flat out vec2 id;flat out vec3 scale;
  void main(){
   n=normal;loc=vert*span;scale=span;w=loc+org;id=flag;
   gl_Position=vp*vec4(w.x,w.y*mirror,w.z,1.);
  }
  """,fragment_shader="""#version 330
  in vec3 n;in vec3 w;in vec3 loc;flat in vec2 id;flat in vec3 scale;
  out vec4 color;
  uniform vec3 eye;uniform float beat;uniform float mirror;
  float h(vec2 v){return fract(sin(dot(v,vec2(12.986,77.671)))*4395.71);}
  vec3 fog=vec3(.194,.278,.354);
  vec3 amber=vec3(1.0,.63,.26);
  void main(){
   vec2 point=abs(n.x)>.5?w.zy:w.xy;
   vec2 window=point/vec2(1.55,2.98);
   float dist=distance(w,eye);float seed=id.y;
   vec2 p=fract(window);float lit=h(floor(window)+seed);
   float face=.65+n.z*.2+n.y*.14;
   vec3 c=vec3(.098,.139,.187)*face;
   float wave=beat-16.+(w.z+52.)/31.;float gold=smoothstep(-.04,.22,wave);
   vec3 core=vec3(0,15,-68);float a=length(w.xz-core.xz);
   float pulse=gold*(.108+.94*exp(-abs(wave)*2.3));
   if(id.x<.5){
    float mask=step(.1,p.x)*step(.2,p.y)*step(p.y,.91);
    vec3 light=mix(vec3(.35,.57,.84),amber,step(.58,h(floor(window.yx/vec2(1.,5.))+seed)));
    c+=mask*(.037+lit*.057);
    c+=light*(.58+lit*.54)*mask*step(.66,lit)*(.24+.76*p.y)*(.85+.15*sin(p.x*24.));
    c*=.73+.27*smoothstep(0.,.05,p.y);
    if(p.y<.017)c+=.079;
    if(fract(window.x/5.)<.03)c*=.42;
    if(w.y<4.5){
      c+=vec3(.64,.48,.30)*step(.4,p.x)*step(.24,p.y)*.42;
      if(abs(w.y-4.)<.08)c+=vec3(.7,.69,.58);
    }
   }else if(id.x<1.5){
    c*=.82; c+=.043*step(.8,fract(point.x*.61));
    if(n.y>.5)c+=.127;
   }else if(id.x<2.5){
    c=seed<.38?vec3(.82,.16,.06):seed<.64?vec3(.49,.83,.99):vec3(1.,.78,.488);
    c*=1.5;
   }else if(id.x<3.5){
    vec2 st=vec2(n.x!=0.?loc.z/scale.z:loc.x/scale.x,loc.y/scale.y);
    float d=length(st*vec2(.9,1.55));
    vec3 k=seed>.56?amber:vec3(.27,.59,.79);
    c=k*(.25+step(d,.31)*.58+.45*step(.84,fract(st.y*19.))+.65*step(abs(st.x*.6+st.y),.018));
    c*=.75+.25*sin(w.y*39.);
    if(abs(st.x)>.485||abs(st.y)>.48)c=vec3(.04);
   }else if(id.x>4.5){
    // Recessed arcade, voussoirs, tarnished brass reveals and glass.
    vec2 v=vec2(loc.z/scale.z*2.,loc.y+scale.y*.5);
    float u=abs(v.x);
    float d=length(vec2(u,max(0.,v.y-2.32)*.79));
    float pane=step(d,.81);
    float frame=min(abs(u-.41),min(abs(v.y-2.32),abs(v.y-1.74)));
    frame=min(frame,min(u,abs(d-.76)));
    float theta=atan(v.y-2.32,v.x*1.24);
    float fan=abs(sin(7.*theta));
    float grout=v.y>2.32?fan:abs(sin(v.y*8.25));
    float light=smoothstep(.09,.21,seed);
    vec3 shop=mix(vec3(.156,.34,.43),vec3(1.,.643,.316),light);
    c=vec3(.142,.164,.19)*(.63+.36*smoothstep(.0,.06,grout));
    c*=.83+.17*h(floor(point*30.));
    c+=vec3(.31,.21,.126)*exp(-122.*abs(d-.86));
    if(pane>.5){
      float l=exp(-abs(v.y-2.17)*.85);
      c=shop*(.22+.64*l)*(.78+.22*sin(v.x*6.+seed*71.));
      if(v.y<1.7)c*=.63+.29*h(floor(v*vec2(6,4))+seed);
      if(v.y>2.32)frame=min(frame,fan*.11);
      c=mix(vec3(.071,.064,.061),c,smoothstep(.011,.027,frame));
      c+=vec3(.67,.49,.26)*exp(-abs(frame-.021)*307.);
      c*=smoothstep(.23,.47,v.y);
    }
    if(v.y>3.51)c=vec3(.082,.088,.099);
   }else{
    c=vec3(.22,.265,.31)*(.85+.1*h(floor(point*.72)));
   }
      if(id.x<1.){
    float stripe=smoothstep(.015,.028,abs(fract(point.x*1.27)-.5));
    c*=.74+.26*stripe;
    c+=vec3(.073,.09,.13)*smoothstep(.78,.81,fract(point.y*.334));
    c*=.74+.22*h(floor(point*4.7))+.09*h(floor(point*31.));
    c+=vec3(.25,.224,.171)*step(.964,fract(point.x*.31))*p.y;
   }
   c*=1.-gold*.46; c+=vec3(.95,.62,.22)*pulse*(.16+.55*max(0.,dot(n,normalize(core-w))));
   float density=1.-exp(-dist*(.016-.005*gold));
   c=mix(c,fog+vec3(.024,.006,-.018)*gold,density);
      float rim=smoothstep(.44,.50,abs(loc.x)/scale.x)*step(.0,-loc.x*w.x)*step(.14,abs(n.z));
   float rim2=smoothstep(.475,.50,loc.y/scale.y);
   c+=vec3(1.,.62,.22)*gold*(.23*rim+.22*rim2)*(.48+seed*.4);
   if(mirror<0.)c=c*.83;
   color=vec4(c,1.);
  }""")
  v=[]
  for i in range(3):
   for sign in [-1,1]:
    n=np.eye(3)[i]*sign
    for s,t in [(0,0),(1,0),(1,1),(1,1),(0,1),(0,0)]:
     p=n*.5;p[(i+1)%3]=s-.5;p[(i+2)%3]=t-.5
     v.append([*p,*n])
  pieces=[];r=np.random.default_rng(124)
  def box(x,y,z,dx,dy,dz,mode=1,seed=None):
   pieces.append([x,y,z,dx,dy,dz,mode,r.random() if seed is None else seed])
  for side in [-1,1]:
   for tier in range(4):
    z=14
    while z>-260:
     width=r.uniform(10,19);h=r.uniform(17,64)+tier*17
     setback=r.uniform(0,3)+tier*20
     edge=side*(8+setback+max(0.,-z-68)*.48)
     x=edge+side*7
     box(x,h/2,z,14,h,width,0)
     box(x,h+1.4,z,10,2.8,width*.75,1)
     for j in range(4):
      box(x+r.uniform(-5,5),h+4,z+r.uniform(-4,4),.16,r.uniform(4,21),.16)
     if tier==0 and z>-69:
      for y in [4.6,5,9.8,h-1,h]:
       box(x,y,z,15.1,.27,width+.36)
      for u in np.linspace(-.48,.48,6):
       box(edge,6,z+u*width,.68,12,.64)
       box(edge,11.5,z+u*width,.81,.75,.96)
       box(edge-side*.41,7.5,z+u*width,.09,3.1,.062,2,.78)
      for u in [-.46,.46]:box(edge,h*.55,z+u*width,.61,h*.9,.31)
      bays=round(width/2.68)
      for slot in range(bays):
       z0=z+width*((slot+.5)/bays-.5)
       box(edge-side*.43,2.34,z0,.18,4.21,width/bays,5)
       for y,d,l in [(.42,.33,.75),(.61,.14,.64),(2.43,3.6,.33),(3.87,.23,.56),(4.17,.18,.73)]:
        box(edge-side*.61,y,z0-width/bays*.5,.42,d,l)
       box(edge-side*.72,4.38,z0,.91,.19,width/bays)
       box(edge-side*.86,4.22,z0,.066,.03,width/bays-.12,2,.92)
      if r.random()<.5:box(edge-side*.21,16,z,.55,10,width*.69,3)
      box(edge-side*.94,6.2,z+.39*width,.93,4.41,.38,3)
     z-=width+r.uniform(.2,3.5)
   box(side*7.61,.11,-120,4.45,.22,272,4)
   for j in range(25):
    z=-j*9+3
    box(side*5.62,.22,z,.16,.28,8.83)
    if z<-79:continue
    box(side*5.77,2.85,z,.102,5.5,.102)
    box(side*5.77,.67,z,.23,1.14,.23)
    box(side*5.24,5.59,z,1.22,.09,.1)
    box(side*4.74,5.49,z,.54,.16,.32,2,.94)
    for y,w in [(.31,.36),(1.24,.28),(1.41,.22),(3.16,.18),(4.95,.19),(5.61,.25)]:
     box(side*5.77,y,z,w,.091,w)
    for a in [-1.,1.]:
     box(side*5.77,3.23,z+.49*a,.06,1.92,.72,3,.79 if side>0 else .3)
     box(side*5.77,4.24,z+.49*a,.094,.065,1.04)
    for dz in [1.,2.8,4.6,6.4]:
     box(side*5.97,.55,z+dz,.18,1,.18)
     box(side*5.97,1.06,z+dz,.20,.10,.20,2,.42)
    
    
   for j in range(3):
    z=-12-22*j
    for u in [-1,1]:
     box(side*5.3,4.6,z+u*.84,.72,9.2,.73)
     box(side*5.3,.74,z+u*.84,1.04,1.46,1.05)
     box(side*4.92,4.5,z+u*.84,.062,6,.12,2,.75)
    box(0,8.65,z,23,1.2,2.98)
    box(0,7.97,z+1.49,11,.115,.12,2,.52)
    for u in np.arange(-6,6,.7):box(u,9.9,z+1.21,.05,1.3,.05)
    box(0,10.52,z+1.21,12,.083,.065)
   # Twin terraces of the arena and stepped towers near the vanishing point.
   for j in range(37):
    x=side*(11+j*.89);z=-164+np.sqrt(j/36)*65
    h=9+4*cos(j*.36)+max(0,j-27)*1.37
    box(x,h*.5,z,1.4,h,6,0)
    for k in (0,1,2):box(x,h+k*.32,z,1.5,.13,6.2,2,.85)
    if j%4==0:
     box(x,h*.78,z+2,.41,h*1.56,.63)
     box(x,h*1.53,z+2,.46,.69,.78,2,.08)
   for j in range(26):
    x=side*r.uniform(10,91);z=-r.uniform(180,250);h=r.uniform(12,45)+.33*abs(x)
    box(x,h/2,z,6,h,9,0)
    box(x,h,z,4,7,6)
    box(x,h+4,z,.31,12,.31)
   for j in range(54):
    z=r.uniform(-247,-184);h=r.uniform(5,18)
    box(side*r.uniform(.2,37),h*.5,z,5,h,7,0)
   # Stadium viaduct, articulated colonnade and edge lights.
   for j in range(24):
    z=-74-j*3.7
    x=side*7.8
    box(x,1.03,z,.085,.094,3.72,1)
    box(x,.57,z,.12,.82,.12)
    box(x,.59,z,.061,.036,3.72,2,.94)
    if j%3==0:
     box(x,3.1,z,.136,6.2,.136)
     box(x,5.2,z,.18,2.5,.18,2,.81)
     box(x+side*.99,4.6,z,1.73,3.8,.09,3)
    box(side*29.,.62,z,31.,1.21,3.74,1)
   for j in range(24):
    z=-95.-j*3.6
    x=side*(24.+r.uniform(-7,12))
    h=r.uniform(8.,25.)
    box(x,h*.5,z,r.uniform(1.,5.),h,6.,0)
    box(x,h,z,2.,r.uniform(2,6),2.,1)
    box(x,h+4,z,.13,8,.13,1)
  for side in [-1,1]:
   for j in range(112):
    z=r.uniform(-238,-129)
    x=side*r.uniform(16,89)
    h=r.uniform(22,84)
    width=r.uniform(.92,6.)
    box(x,h*.5,z,width,h,width*.98,0)
    for a in range(5):
     box(x,h+.84*a,z,width*(1.-.146*a),.85,width*(1.-.146*a),1)
    box(x,h+6,z,.11,r.uniform(8,29),.12,1)
    box(x+side*width*.52,h*.62,z,.09,h*.76,.07,2,.87)
   for j in range(34):
    z=-72-j*2.64
    box(side*5.52,.48,z,.12,.81,.12)
    box(side*5.52,.66,z,.13,.052,2.64)
    box(side*5.52,.85,z,.13,.07,2.64)
    if j%4==0:
     box(side*5.52,.84,z,.12,.031,1.86,2,.83)
  self.count=len(pieces)
  self.va=ctx.vertex_array(self.prog,[(ctx.buffer(np.array(v,'f')),'3f 3f','vert','normal'),(ctx.buffer(np.array(pieces,'f')),'3f 3f 2f /i','org','span','flag')])

  self.ref=ctx.framebuffer(ctx.texture(size,3),ctx.depth_renderbuffer(size))
  self.road=ctx.program(vertex_shader="""#version 330
  uniform mat4 vp;out vec3 w;
  void main(){w=vec3((gl_VertexID%2==0?-1.:1.)*72.,0.,(gl_VertexID<2?18.:-266.));gl_Position=vp*vec4(w,1.);}
  """,fragment_shader=(D/'road.glsl').read_text('utf-8-sig'))
  self.sky=ctx.program(vertex_shader="""#version 330
  out vec2 uv;
  void main(){uv=vec2(gl_VertexID%2,gl_VertexID/2);gl_Position=vec4(uv*2.-1.,.999999,1.);}
  """,fragment_shader=(D/'sky.glsl').read_text('utf-8-sig'))
  self.rva=ctx.vertex_array(self.road,[])
  self.sva=ctx.vertex_array(self.sky,[])
 def draw(self,fbo,vp,eye,b,reflect=None,impact=-1.):
  self.ctx.enable(gl.DEPTH_TEST);self.ctx.disable(gl.BLEND)
  self.road['impact'].value=impact
  for g in [self.prog,self.sky,self.road]:
   if g==self.sky:g['inv'].write(np.array(np.linalg.inv(vp).T,'f').tobytes())
   else:g['vp'].write(np.array(vp.T,'f').tobytes())
   g['eye'].value=tuple(eye);g['beat'].value=b
  for mirror in [-1.,1.]:
   if mirror<0:self.ref.use();self.ref.clear()
   else:fbo.use()
   self.sky['mirror'].value=mirror
   self.sva.render(gl.TRIANGLE_STRIP,vertices=4)
   if mirror>0:
    self.ref.color_attachments[0].use(0)
    self.rva.render(gl.TRIANGLE_STRIP,vertices=4)
   self.prog['mirror'].value=mirror
   self.va.render(instances=self.count)
   if mirror<0 and reflect is not None:
    self.ctx.enable(gl.BLEND)
    reflect()
    self.ctx.disable(gl.BLEND)
  self.ctx.disable(gl.DEPTH_TEST);self.ctx.enable(gl.BLEND)

