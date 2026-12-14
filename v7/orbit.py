"""Act VI. A triangulated shell parts along a travelling fracture front on beat 220."""
from .play import *
from .trace import quad
from scipy.spatial import Delaunay
def shell():
    rng=np.random.default_rng(818)
    vertices=rng.random((2300,2))*[2.06,1.16]-[1.03,.58]
    s=rng.random((1300,1))**1.8*.47
    phi=rng.random((1300,1))*pi*2
    vertices=np.vstack([vertices,s*np.hstack([np.cos(phi),np.sin(phi)])-[0,.125]])
    tri=vertices[Delaunay(vertices).simplices]
    center=tri.mean(1)
    seed=rng.uniform(0,1,(len(tri),3))
    return np.concatenate([tri,np.repeat(center[:,None],3,axis=1),np.repeat(seed[:,None],3,axis=1),
        np.tile(np.eye(3)[None],(len(tri),1,1))],axis=2).astype('f')
class Sky:
    def __init__(self,w,h):
        self.stage=Stage(w,h)
        g=self.stage.g
        self.sky=tex(g,cv.imread('v2/sky.png'))
        self.base=g.program(vertex_shader=quad,fragment_shader=source('beyond.frag'))
        self.base['galaxy'].value=0
        self.world=g.vertex_array(self.base,[])
        self.glass=g.program(vertex_shader=source('shell.vert'),fragment_shader=source('shell.frag'))
        self.model=g.vertex_array(self.glass,[(g.buffer(shell()),'2f 2f 3f 3f','pos','center','seed','edge')])
        self.fx=Effects(g)
    def frame(self,frame):
        j=frame-4800
        if j<400:return self.stage.render((j if j<125 else j-125)/60,j<125)
        g=self.stage.g
        f=self.stage.final
        f.use()
        g.enable_only(gl.NOTHING)
        self.sky.use(0)
        tm=(j-700)/60
        self.base['t'].value=tm
        self.world.render(gl.TRIANGLE_STRIP,vertices=4)
        if j>645:
            self.glass['t'].value=tm
            g.enable(gl.BLEND)
            g.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
            self.model.render()
            g.disable(gl.BLEND)
        self.fx.air(j/60,1,.54*window(j,656,693,769,884),(.63,.81,1.),6447,1.+ease(j,699,858)*2.)
        return f.read(components=3)
if __name__=='__main__':proof(Sky,4800,sys.argv[1:],'orbit')
