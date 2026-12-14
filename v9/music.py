"""Act V: cello, harvest. Bow hair and string positions shared by hand IK and the instrument."""
from .play import *
from . import performance
gold=(1.,.742,.336)
def instrument(m):
    b=25
    row=[(-653,26,39),(-594,195,88),(-466,304,115),(-322,303,119),(-256,263,121),
        (-229,269,118),(-207,219,116),(-89,183,109),(-23,221,112),(8,288,117),
        (42,268,126),(152,336,137),(366,379,142),(531,329,122),(640,182,91),(683,2,32)]
    m.loft([(y,w,h,0) for y,w,h in row],13,'8b4828',b,count=144)
    for s in [-1,1]:
        for k,col in [(1.,'c48851'),(.93,'412322')]:
            m.lock([(w*k*s,y,h*(1.-k)**.5+8,6,7) for y,w,h in row],6,col,b,steps=126)
        m.lock([(139*s,-93,101,4,4),(147*s,-72,108,13,9),(112*s,51,118,8,8),(131*s,123,132,12,7),(151*s,127,129,3,2)],6,'241a21',b)
        for x,y,z in [(139,-82,102),(143,129,124)]:m.oval((x*s,y,z),(17,15,9),6,'161422',b,res=15)
        for k in range(2):
            y=-1423+85*k+41*s
            m.lock([(0,y,77,9,9),(s*79,y,63,7,7),(s*114,y,67,24,21),(s*133,y,63,.1,.1)],6,'231c20',b)
    m.loft([(-1510,19,19,0),(-1448,54,64,0),(-1312,44,48,0),(-668,58,68,0),(-578,106,81,0)],13,'6d3829',b)
    m.oval((0,-1499,3),(68,66,79),13,'673624',b)
    m.loft([(-1292,44,18,79),(-549,73,29,116),(-171,81,31,128)],6,'211e25',b)
    m.loft([(276,76,21,163),(392,49,21,159),(584,25,23,136)],6,'211c26',b)
    # Carved maple bridge with two feet and an arched gallery.
    for s in [-1,1]:
        m.oval((s*68,112,140),(26,10,8),6,'613221',b,res=20)
        m.lock([(s*86,106,142,9,6),(s*62,102,153,16,10),(s*54,87,174,11,7),
                (s*76,83,184,7,4)],6,'d69a58',b)
        m.lock([(s*78,79,184,8,5),(s*45,77,187,9,4),(0,77,191,10,5)],6,'f1c78b',b)
        m.lock([(s*54,95,158,6,4),(s*23,94,170,5,4),(0,91,172,8,7)],6,'e4b578',b)
        m.lock([(s*23,94,170,5,4),(s*19,80,188,6,4)],6,'d29e63',b)
        for y in (339,369):
            m.oval((s*23,y,185),(5,6,4),4,'bea478',b,res=10)
    for k in range(4):
        x=(k-1.5)*28.
        m.lock([(x*.61,-1292,109,2,2),(x,-489,161,2,2),(x*1.31,76,188,2.3,2.3),(x,361,187,2,2)],4,'e6c996',b,steps=64,sides=8)
    m.lock([(0,644,0,12,11),(0,1106,0,8,8)],4,'645b57',b)
    # Bow at local elevation zero, frog on the player's right.
    m.lock([(-93,-36,42,9,9),(356,-36,42,7,7),(691,-31,42,6,6),(1086,-43,42,6,6),(1104,1,0,6,6)],13,'7b4325',26,axis=(0,1,0))
    m.lock([(-36,0,0,9,4),(1104,1,0,9,4)],6,'ede2c8',26,axis=(0,1,0))
    m.oval((7,-16,26),(75,31,24),6,'1c1720',26)
    for x in (-84,-78,69,75,88,106,112):
        m.oval((x,-36,42),(2.7,10.,10.),4,'c9b398',26,res=10)
    for k in range(8):
        m.lock([(71+4*k,-36,43,2.1,10),(73+4*k,-36,43,2.1,10)],6,'302526',26,axis=(0,1,0),steps=4)
    for k in (-1,1):
        m.lock([(-29,k*3,4,1.5,1.4),(415,k*2,5,1.,1.),(1103,1,0,1.,1.)],6,'faecd1',26,axis=(0,1,0))

def grain_costume(m):
    for s in [-1,1]:
        for j in range(5):
            x=166+j*9
            m.lock([(x*s,-139,119,18,18),((x+11)*s,-61,159,15,17),((x+2)*s,125,177,11,9),
                ((x-13)*s,333+22*j,246,8,8),((x-3)*s,621+28*j,315,.1,.1)],4,'bc8c43',4)
        m.lock([(s*132,-228,119,11,12),(s*202,-297,98,16,15),(s*273,-372,103,.2,.1)],4,'e6b950',1)
        m.band([(s*35,314,184),(s*49,521,276),(s*56,734,267),(s*71,1006,271)],
               [(s*124,312,144),(s*161,512,267),(s*133,727,237),(s*158,1015,242)],6,'36314a',bulge=15)
        for j in range(6):
            m.oval((s*67,393+j*97,299),(29,26,12),4,'d5b35f',res=10)
            m.oval((s*74,393+j*97,307),(15,13,7),6,'668073',res=10)
        for k in range(6):
            def row(u):return [(s*(11+u*61),942,258-26*u),(s*(32+u*68),1318,302-21*u),(s*(41+u*91),1748,337-26*u),(s*(57+u*103),2189+u*17,406-32*u)]
            m.band(row(k),row(k+1),6,'ece6e2' if k<5 else '244085',32,bulge=9)
        b=16 if s<0 else 22
        m.loft([(13,114,125,0),(136,168,172,-27),(294,187,196,-45),(418,155,161,-44)],6,'e8e4dc',b)
        m.loft([(376,177,178,-43),(412,171,173,-43)],4,'b29254',b,count=8)
        for j in range(3):
            m.oval((s*177,137+j*79,9),(9,17,15),6,'ba5141',b,res=10)

class Soloist(Actor):
    def build(self):
        from .cast import head,tailoring,dress
        m=Forms()
        head(m,self.i)
        tailoring(m,self.i)
        if self.i==8:
            dress(m,self.i);instrument(m)
        else:grain_costume(m)
        return m.buffers()

# Group bow changes into two long notes, four quick strokes, then a decelerating release.
bow_curve=PchipInterpolator([0,8,45,52,95,102,124,149,174,199,246,254,301,348,389,402],
                            [-.91,-.81,.86,.9,-.71,-.8,.41,-.49,.68,-.87,.92,.91,-.79,.72,-.55,-.57])
def concert(j):
    t=j/60
    v=sin((j-16)*pi/52)
    pull=float(bow_curve(j))
    bowLag=float(bow_curve(max(0,j-9)))
    vibrato=6.7*sin(j*.54)*window(j,8,23,288,333)
    sway=.42*bowLag+.49*sin(t*1.6)
    accent=window(j,107,158,173,236)
    up=ease(j,224,344)
    a=Body(j,(-209+47*sway,1578+26*pull,0),.09+.13*sway,.254+.043*pull-.034*up,.22*sin(3.77*t),
        (-.23+.081*v-.18*accent+.45*up,.19+.33*sway-.44*up,.12+.172*bowLag-.23*up),
        (0,0,1),.19+.14*sin(3.*t)+.74*up,(.68-.96*up,.48-.91*up,blink(j,33,269)*(.71-.71*ease(j,74,146)+.84*up),.18+.39*up),
        (.05+.11*accent,.14),8)
    limbs(a,width=431,slope=211)
    M=R(-.091,.054*sin(1.6*t),.284+.043*sway)
    mid=np.array([-79.+49*sway,1497+17*sway,462.])
    a.bones[13]=affine(M,mid)
    note=-875+92*v+31*sin(j*.126)+vibrato
    finger=mid+M@[18,note,139+.064*(note+875)]
    turn=M@R(-.11+.04*pull,-.15+.03*sin(j*.31),1.58+.047*bowLag)
    handto(a,1,finger-turn@[6,192,-59],[1.,.69,-.23])
    a.bones[11,:,:3]=turn
    bow=M@R(-.02,0.,.085*pull-.093)
    point=mid+M@[11,-112.+43*pull,189.]
    grip=point-bow@[419+245*pull,0,0]
    a.bones[14]=affine(bow,grip)
    held=bow@R(.52+.11*pull,-.18,-.43+.21*bowLag)
    handto(a,-1,grip+bow@[5,-22,26]-held@[0,119,-24],[-1.,.32+.31*bowLag,-.65])
    a.bones[5,:,:3]=held
    if j<96:cam=(-316+361*ease(j,0,98),1386+47*pull,.936-.356*ease(j,9,97))
    elif j<152:
        cam=(finger[0]-103+93*ease(j,96,151),finger[1]+41,.837+.203*ease(j,96,151))
    elif j<204:cam=(88-112*accent,586-123*accent,.351+.168*accent)
    elif j<305:cam=(a.center[0]*.46+122-341*up,a.center[1]+87-38*up,.703+.229*up)
    else:cam=(-176,598,.343-.082*ease(j,315,400))
    a.uniforms['camera']=cam
    return costume(a,gold,.09+.18*accent,0.,(.87-.39*up,.26,.19),up,(-.05+.12*up,.009*pull))

def field(j):
    t=j/60
    rise=ease(j,27,149)
    bend=window(j,127,198,222,276)
    wave=ease(j,229,329)
    back=ease(j,311,398)
    a=Body(j+400,(-396+546*rise,1341-91*rise+235*bend,0),.93-.27*rise-.92*wave,.17+.44*bend-.178*wave,
        -.147+.49*rise-.38*wave,(-.39+.38*rise-.31*bend+.34*wave+.16*back,.81-.49*rise-.86*wave+.16*back,.14-.31*rise+.22*wave),
        (0,0,1),.42+.19*sin(t*3.)+.62*wave,(.86-1.48*ease(j,206,244)+.41*back,.61-.52*rise+.31*bend-.88*wave,blink(j,87,195,334)*.91,.08+.67*wave-.32*back),(.02+.195*bend,.41),9)
    limbs(a)
    for s in [-1,1]:
        if s<0:
            v=blend([26,771,386],[647,613,212],rise)
            v=blend(v,[611,627,132],bend)
            v=blend(v,[-743,-371,271],wave)
            v=blend(v,[-566,281,376],back)
        else:v=[217+444*wave,776-647*wave,126+176*bend]
        lift(a,s,v,[s,1.,-.84])
        idx=5 if s<0 else 11
        a.bones[idx,:,:3]=a.bones[idx,:,:3]@R(.25+.47*bend,s*(.93+.37*wave),s*.33)
    if j<100:cam=(a.hands[-1][0]+114,a.hands[-1][1]+146,.841-.181*rise)
    elif j<245:cam=(a.center[0]+204,a.center[1]+378,.463-.124*bend)
    elif j<339:cam=(a.center[0]*.49+119-422*wave,a.center[1]+137-114*wave,.652+.331*wave)
    else:cam=(-43,858,.26-.064*back)
    a.uniforms['camera']=cam
    return costume(a,gold,.09+.15*wave,0.,(.74-.45*wave,.26,.13+.17*wave),wave,(-.11+.08*wave,-.054))

class Duet:
    def __init__(self,w,h):
        self.a=Stage(w,h,performance.Cellist(8,'inserts0'))
        g=self.a.g
        self.b=Stage(w,h,performance.Character(9,'harvest2'),g)
        self.touch=Stage(w,h,Soloist(9,'harvest2'),g)
        self.fx=Effects(g)
        self.p=g.program(vertex_shader=source('field.vert'),fragment_shader="""#version 330
            in vec3 tone;in vec2 st;in float depth;out vec4 col;
            uniform sampler2D body;
            uniform vec2 size;
            void main(){
                if(texture(body,gl_FragCoord.xy/size).r<depth)discard;
                col=vec4(tone*(.86+.17*st.x)+.12*smoothstep(.81,1.,st.x),1.);
            }""")
        seeds=np.random.default_rng(73).random((5270,4)).astype('f')
        seeds=seeds[seeds[:,1].argsort()]
        self.va=g.vertex_array(self.p,[(g.buffer(seeds),'4f /i','seed')])
    def frame(self,frame):
        j=frame-4000
        app=self.a if j<400 else self.b
        st=concert(j) if j<400 else field(j-400)
        if j<400:st=performance.play(st,j)
        elif j<500:
            app=self.touch
            x,y,z=st['camera']
            st['camera']=(x-72,y+228,z*1.33)
        else:st=performance.rice(st,j-400)
        app.render(j/60,read=False,state=st)
        if j<400:
            if j>270:
                face=project(st['cranial']+st['skull']@[0,13,179],st['camera'])*app.size
                self.fx.light['faceCenter'].value=(*face,.186*app.size[0]*st['camera'][2])
                a=np.linspace(-.5,.5,40)
                for k in range(5):
                    path=np.stack([a*8014,1005-2555*ease(j,278,405)+85*k+541*np.sin(7.*a-j*.031),253.*np.cos(a*6.+k*.3)],1)
                    self.fx.ribbon(path,st['camera'],gold,.093*ease(j,275,349),j/60)
            self.fx.air(j/60,1,.65,gold,1290)
        else:
            self.p['cam'].value=st['camera']
            app.z.use(5)
            self.p['body'].value=5
            self.p['size'].value=app.size
            self.p['touch'].value=st['joints'][5]@[0.,231.,-42.,1.]
            self.p['time'].value=j/60
            for i in (2,0,3,1):
                self.p['layer'].value=i
                self.va.render(gl.TRIANGLE_STRIP,vertices=40,instances=5270)
            self.fx.air(j/60,2,.57,gold,341)
        return app.final.read(components=3)
if __name__=='__main__':proof(Duet,4000,sys.argv[1:],'duet')
