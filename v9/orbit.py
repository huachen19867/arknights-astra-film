"""Act VI. A triangulated shell parts along a travelling fracture front on beat 220."""
from .play import *
from .trace import quad
from scipy.spatial import Voronoi
def shell():
    # Convex plates share edges until the pressure front arrives. The two
    # face planes and narrow side walls rotate about each plate's centroid.
    rng=np.random.default_rng(818)
    sites=rng.random((462,2))*[2.18,1.42]-[1.09,.71]
    rays=[]
    for i in range(43):
        phi=(i+rng.uniform(-.24,.24))*2*pi/43
        angle=phi+.21
        for r in (.32*rng.random(10)**1.5):
            theta=angle+rng.normal()*.026
            rays.append((r*cos(theta),r*sin(theta)-.125))
    plane=Voronoi(np.vstack([sites,rays]))
    mesh=[]
    for region in plane.point_region:
        ids=plane.regions[region]
        if -1 in ids or len(ids)<3:continue
        poly=plane.vertices[ids]
        core=poly.mean(0)
        if max(abs(core[0]),abs(core[1])*1.43)>1.09:continue
        seed=rng.random(3)
        thick=min(.004,np.linalg.norm(poly[1]-poly[0])*.088)
        def pt(v,z,e):
            return (*v,z,*core,*seed,e)
        for i,x in enumerate(poly):
            y=poly[i-1]
            mesh.extend([pt(core,0,1.),pt(x,0,0.),pt(y,0,0.)])
            mesh.extend([pt(core,thick,1.),pt(y,thick,0.),pt(x,thick,0.)])
            for p,z in [(x,0),(y,0),(y,thick),(x,0),(y,thick),(x,thick)]:
                mesh.append(pt(p,z,0.))
    return np.array(mesh,'f')
class Sky:
    def __init__(self,w,h):
        self.stage=Stage(w,h)
        g=self.stage.g
        from .company import Botanist
        self.botanist=Stage(w,h,Botanist(),g)
        self.sky=tex(g,cv.imread('v2/sky.png'))
        self.base=g.program(vertex_shader=quad,fragment_shader=source('beyond.frag'))
        self.base['galaxy'].value=0
        self.world=g.vertex_array(self.base,[])
        from .weather_volume import data
        self.fog=g.texture3d((128,128,128),2,data())
        self.fog.filter=(gl.LINEAR,gl.LINEAR)
        self.fogPass=g.program(vertex_shader=quad,fragment_shader=source('climb.frag'))
        self.fogPass['bank'].value=3
        self.march=g.vertex_array(self.fogPass,[])
        self.cloud=g.texture((min(1760,w),min(990,h)),3)
        self.cloud.repeat_x=self.cloud.repeat_y=False
        self.volume=g.framebuffer([self.cloud])
        self.base['climb'].value=2
        self.glass=g.program(vertex_shader=source('shell.vert'),fragment_shader=source('shell.frag'))
        self.model=g.vertex_array(self.glass,[(g.buffer(shell()),'3f 2f 3f 1f','pos','center','seed','edge')])
        self.glass['env'].value=0
        self.glass['resolution'].value=(w,h)
        self.fx=Effects(g)
    def frame(self,frame):
        j=frame-4800
        if j<125:return self.stage.render(j/60,True)
        if j<400:return self.botanist.render((j-125)/60)
        g=self.stage.g
        f=self.stage.final
        f.use()
        g.enable_only(gl.NOTHING)
        self.sky.use(0)
        tm=(j-700)/60
        if j<585:
            self.volume.use()
            self.fog.use(3)
            self.fogPass['t'].value=tm
            self.march.render(gl.TRIANGLE_STRIP,vertices=4)
        f.use()
        self.cloud.use(2)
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
