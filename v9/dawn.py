"""Act VIII. Dawn reflected in a rain drop, then a moving landship."""
from .play import *
from .trace import quad
from v3.stage import view

def assembly():
    boxes=[]
    rng=np.random.default_rng(662)
    def box(p,span,kind=0,a=0):boxes.append([*p,*span,kind,a,rng.random()])
    def rod(start,end,w,kind=1):
        u,v=np.array(start),np.array(end)
        d=v-u
        box((u+v)/2,(np.linalg.norm(d),w,w),kind,atan2(d[1],d[0]))
    # Lower carrier, armoured side plating and hangar.
    box((0,14,0),(211,11,42),0)
    box((-1,23,0),(224,12,48),1)
    box((0,29,0),(228,2,52),3)
    box((-14,34,0),(193,8,45))
    box((12,39,0),(165,4,41),2)
    box((64,46,0),(44,10,37),2)
    box((71,53,0),(41,4,44),1)
    for s in [-1,1]:
        z=24.7*s
        for n in range(22):
            x=-104+9.8*n
            box((x,22,z),(9.3,9.,2),rng.choice([1,2,3]))
            box((x,22,z+s*1.1),(7.4,6.8,.6),0)
            for k in range(3):box((x-2+k*2,23,z+s*1.6),(.34,4,.41),2)
            box((x,27,z+s),(5,.34,.41),4)
            if n%3==1:
                rod((x,15,z),(x+6,31,z),1.2,3)
        for x in [-78,-27,26,79]:
            # Each bogie has a track following a closed path in the shader.
            box((x,7,17*s),(44,12,13),0)
            box((x,8,24*s),(35,6,1.1),2)
            for n in range(44):
                box((x,7,17.5*s),(2.33,1.65,14.6),5,n/44)
        for x,y,w in [(-11,37,181),(67,53,36)]:
            for n in np.arange(x-w/2,x+w/2,2.3):
                box((n,y,z*.92),(1.63,.72,.57),4)
        for k in range(3):
            box((0,30+k*.57,z),(222,.23,.24),2)
        for x in np.arange(-106,111,4.):
            box((x,30.7,z),(.19,1.62,.34),3)
    for k in range(370):
        x=rng.uniform(-104,93);z=rng.uniform(-19,19)
        y=41 if -68<x<83 else 36
        h=rng.uniform(1.4,6.)
        box((x,y+h*.26,z),(rng.uniform(1.2,8.5),h,rng.uniform(1.2,5.)),rng.choice([0,1,2]))
    # Distinctive bridge towers, boarding lift, gantries and communications masts.
    for x,h,w in [(-68,65,12),(-53,79,9),(-41,59,12),(-32,51,11)]:
        box((x,(41+h)*.5,0),(w,h-41,18),2)
        for n in np.arange(43,h,4.6):
            box((x,n,0),(w+1.6,.72,19.1),1)
            for s in [-1,1]:box((x,n+1.3,s*9),(w*.8,.41,.5),4)
        box((x,h,0),(w+1,2,18),1)
        box((x,h+4,0),(.48,8,1.7),2)
    for x,h in [(-81,67),(-49,96),(-29,78),(11,62),(76,71),(97,64)]:
        box((x,(h+40)*.5,3),(.45,h-40,.58),1)
        box((x,h,3),(.97,.98,1.1),4)
        for k in range(3):box((x,h-1.6*k-3,3),(3.+k,.4,.37),2)
    for x in (-27,17):
        box((x,46,-9),(4,12,6),2)
        rod((x,51,-9),(x-21,65,-9),1.61,2)
        rod((x,55,-9),(x-21,66,-9),.33)
        box((x-21,56,-9),(.27,17,.26),1)
        for k in range(6):rod((x-3*k,51+2*k,-9),(x-3*k-2,56+1.5*k,-9),.36)
    for z in [-18,-9,0,9,18]:
        box((112.5,23,z),(2.1,10.6,8.7),2)
        box((113.7,23,z),(1.2,8.7,8.2),0)
        for y in range(20,28,2):box((114.5,y,z),(.4,.46,7.7),3)
        box((115.2,27.6,z),(.7,.4,6.9),4)
        box((108,16,z),(14,2.4,9.2),2,.19)
        box((86.7,45,z*.88),(1.8,8.,7.6),1)
        box((87.7,45,z*.88),(.9,5.2,6.8),2)
        for y in [46,49,53]:
            box((92.,y,z),(1.1,.54,8.6),4 if y==53 else 1)
        box((62,55,z),(36,1.3,8.8),2)
    for s in [-1,1]:
        for x in [-78,-27,26,79]:
            for k in range(-2,3):
                for j in range(8):
                    box((x+k*7.7,6.34,25.03*s),(7.5,1.51,.65),1,j*pi/8)
                    box((x+k*7.7,6.34,25.48*s),(4.9,1.01,.37),2,j*pi/8)
                box((x+k*7.7,6.34,25.84*s),(2,2,.62),0)
            for k in range(-4,5):
                box((x+k*4.33,11.,25.3*s),(3.8,2.6,1.3),3)
        for k in range(41):
            x=rng.uniform(-91,86)
            y=rng.uniform(30,38)
            box((x,y,24.5*s),(rng.uniform(1.,5.),rng.uniform(.8,3.4),2.3),rng.integers(0,4))
        for k in range(6):
            z=22.*s
            box((48+k*7,51.8,z),(5.6,1.51,.7),0)
            box((48+k*7,52.1,z+s*.41),(4.9,.53,.24),4)
        for k in [-68,-53,-41,-32]:
            for x in (-3,3):box((k+x,49,9.5*s),(.73,20.,1.2),3)
        for x in (89,94,99,104,109):
            box((x,30.7,s*22),(.18,2.8,.27),1)
            box((x,31.84,s*22),(5.,.19,.27),2)
    # Cantilevered observation decks, external access ways and truss supports.
    for s in [-1,1]:
        for x in (-93,-58,-13,32,77):
            for y in (16,30):
                box((x,y,s*27),(21,.49,5),1)
                box((x,y+1.6,s*29), (21,.13,.12),2)
                for k in range(-10,11,2):box((x+k,y+.84,s*29),(.12,1.66,.12),2)
            rod((x-10,16,s*28),(x+8,30,s*28),.63,3)
            for k in range(9):
                box((x-9+2*k,17+1.53*k,s*28),(2.28,.29,2.2),2)
        for k in range(8):
            x=43+6*k
            rod((x,37,s*20),(x+6,53,s*22),1.21,2)
        for x in (-101,-72,-37,-8,25,61,95):
            rod((x,13,s*26),(x+5,26,s*27),1.27,2)
            box((x,16,s*27),(1.27,4,.73),3)
            box((x,17.7,s*27.5),(1.27,.25,.23),4)
        for k in range(11):
            x=-74+2*k
            box((x,64,12.5*s),(1.55,1.2,.81),4)
        for x in (-105,-2,102):
            rod((x,32,s*19),(x+3,46,s*19),.54,2)
            box((x+3,46,s*19),(.58,.58,.58),4)
    for k in range(3):
        x=-97+8*k
        box((x,47,0),(5,19-k*2,9),0,-.19)
        box((x-1.73,56-k,0),(5.8,2.8,9.8),3,-.19)
    verts=[]
    for i in range(3):
        for s in [-1,1]:
            n=np.eye(3)[i]*s
            for v,w in [(0,0),(1,0),(1,1),(1,1),(0,1),(0,0)]:
                p=n*.5;p[(i+1)%3]=v-.5;p[(i+2)%3]=w-.5
                verts.append([*p,*n])
    return np.array(verts,'f'),np.array(boxes,'f')

def profiles():
    # Closed, stepped sections around the transverse axis. Each ring is
    # (height, left, right, half beam, length of bevel, material to next ring).
    vertices=[]
    def loft(rings):
        prev=None
        for y,l,r,b,h,material in rings:
            loop=np.array([(l+h,y,b),(r-h,y,b),(r,y,b*.62),(r,y,-b*.62),
                    (r-h,y,-b),(l+h,y,-b),(l,y,-b*.56),(l,y,b*.56)])
            if prev is not None:
                for j in range(8):
                    a,b,c,d=prev[j-1],prev[j],loop[j],loop[j-1]
                    n=np.cross(b-a,d-a)
                    n/=np.linalg.norm(n)
                    for p in (a,b,c,a,c,d):
                        vertices.append([*p,*n,kind,.41+.3*sin(j*1.21+y)])
            prev=loop
            kind=material
    loft([(11,-93,102,19,14,1),(17,-109,117,24,15,2),(27,-116,127,26,21,1),
          (28,-117,129,27,21,4),(28.46,-117,129,27,21,3),(31,-117,129,27,21,2),
          (33,-109,115,24,17,1),(35,-98,109,19,12,0),(35.2,-85,96,.1,12,1)])
    loft([(39,-79,-27,16,11,2),(47,-74,-33,14,8,1),(58,-69,-44,11,5,2),
          (60,-78,-38,13,5,3),(62,-79,-37,13,6,0),(65,-81,-34,14,8,3),
          (66,-81,-34,14,8,1),(67,-74,-42,10,7,1),(67.1,-70,-48,.1,5,1)])
    loft([(39,34,79,19,9,3),(42,40,85,20,7,2),(49,44,94,22,7,1),
          (51,39,101,23,8,0),(54,38,102,23,8,3),(55,38,102,23,8,1),(56,42,99,21,7,2),
          (56.35,47,91,.1,6,0)])
    return np.array(vertices,'f')

class Morning:
    def __init__(self,w,h):
        self.g=g=gl.create_standalone_context()
        self.out=g.simple_framebuffer((w,h))
        self.sky=tex(g,cv.imread('v2/sky.png'))
        self.sun=tex(g,cv.imread('v2/frames/dawn.png'))
        self.ship=g.texture((w,h),4)
        self.yard=g.framebuffer([self.ship],g.depth_renderbuffer((w,h)))
        self.model=g.program(vertex_shader=source('carrier.vert'),fragment_shader=source('carrier.frag'))
        v,b=assembly();self.count=len(b)
        self.va=g.vertex_array(self.model,[(g.buffer(v),'3f 3f','pos','normal'),(g.buffer(b),'3f 3f 3f /i','center','size','item')])
        self.skin=g.program(vertex_shader="""#version 330
        in vec3 point,normal;in vec2 flag;
        uniform mat4 vp;uniform float travel;
        out vec3 w,n;flat out vec2 id;
        void main(){ w=point;n=normal;id=flag;
          gl_Position=vp*vec4(w+vec3(travel,0.,0.),1.);
        }""",fragment_shader=source('carrier.frag'))
        self.hull=g.vertex_array(self.skin,[(g.buffer(profiles()),'3f 3f 2f','point','normal','flag')])
        self.shade=g.depth_texture((3072,2048));self.shade.compare_func=''
        self.shadow=g.framebuffer(depth_attachment=self.shade)
        self.solar=np.array([[.004,0,.006,0],[-.002,.013,.001,-.48],[-.006,-.002,.004,.069],[0,0,0,1]])
        for prog in (self.model,self.skin):
            prog['solar'].write(self.solar.T.astype('f').tobytes())
            prog['shelter'].value=3
        self.base=g.program(vertex_shader=quad,fragment_shader=source('morning.frag'))
        self.base['galaxy'].value=0
        self.base['dawn'].value=1
        self.base['carrier'].value=2
        self.quad=g.vertex_array(self.base,[])
    def frame(self,frame):
        j=frame-6800
        g=self.g
        self.yard.use()
        self.yard.clear(0.,0.,0.,0.,depth=1.)
        u=ease(j,113,410)
        d=234+413*u
        focus=9.+62.*u
        a=.98-.74*u
        eye=np.array([d*sin(a)+focus,18+34*u,d*cos(a)])
        vp=view(eye,[focus,35+37*u,0],0,31)
        # v3.view clips at 200 m. Move the far plane past the final tracking camera.
        vp[2]=vp[3]*1.001
        vp[2,3]-=2.001
        f=max(0,j-118)/60
        x=-29.+f*11.
        target=vp@[x,0,0,1]
        p=target[:2]/target[3]*[.5,-.5]+.5
        if j>=112:
            g.enable_only(gl.DEPTH_TEST)
            for sunlight in [True,False]:
                if sunlight:
                    self.shadow.use();self.shadow.clear(depth=1.)
                    self.sky.use(3)
                else:
                    self.yard.use();self.shade.use(3)
                for prog in (self.model,self.skin):
                    prog['vp'].write((self.solar if sunlight else vp).T.astype('f').tobytes())
                    prog['travel'].value=0 if sunlight else x
                    prog['depthOnly'].value=sunlight
                self.hull.render()
                self.va.render(instances=self.count)
        self.out.use()
        g.enable_only(gl.NOTHING)
        self.sky.use(0);self.sun.use(1);self.ship.use(2)
        self.base['frame'].value=j
        self.base['unproject'].write(np.linalg.inv(vp).T.astype('f').tobytes())
        self.base['eye'].value=tuple(eye)
        self.base['travel'].value=x
        self.shade.use(3)
        self.base['shelter'].value=3
        self.base['solar'].write(self.solar.T.astype('f').tobytes())
        self.base['center'].value=tuple(p)
        self.base['scale'].value=1./d
        self.quad.render(gl.TRIANGLE_STRIP,vertices=4)
        return self.out.read(components=3)
if __name__=='__main__':proof(Morning,6800,sys.argv[1:],'dawn')

