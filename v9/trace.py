"""First act. Travelling through the crystal, the chamber and the storm."""
import numpy as np
import moderngl as gl
from math import pi
from .stage import Stage,source,tex,step,D,cv
from . import amiya
from v2.cinema import asset

def cut_stone():
    # Irregular prismatic lattice. Each triangle carries its own normal and edge distances.
    v=[]
    for y,w,h,theta,off in [(-1.91,.014,.02,.36,-.1),(-1.14,.81,.72,.137,.04),(.96,1.,.77,0.,0.),(1.84,.03,.02,-.37,.2)]:
        a=np.arange(6)*pi/3+.52+theta
        v.append(np.stack((w*np.cos(a)+off,y+.16*np.sin(a*2.13),h*np.sin(a)),axis=1))
    tris=[]
    for ring in range(3):
        for i in range(6):
            j=(i+1)%6
            for p in (np.array([v[ring][i],v[ring][j],v[ring+1][i]]),
                      np.array([v[ring+1][i],v[ring][j],v[ring+1][j]])):
                n=np.cross(p[2]-p[0],p[1]-p[0])
                n/=np.linalg.norm(n)
                tris.append(np.c_[p,np.tile(n,(3,1)),np.eye(3)])
    return np.array(tris,'f').reshape(-1,9)
quad="""#version 330
out vec2 uv;
void main(){uv=vec2(gl_VertexID%2,gl_VertexID/2);gl_Position=vec4(uv*2.-1.,0.,1.);}"""

class Winter(Stage):
    def __init__(self,w=1920,h=1080):
        from .direction import Hands,SnowGirl
        super().__init__(w,h,SnowGirl())
        g=self.g
        self.scene=g.texture((w,h),3)
        self.scene.repeat_x=self.scene.repeat_y=False
        self.screen=g.framebuffer([self.scene])
        self.final=self.screen
        self.insertRig=Stage(w,h,Hands(),g)
        self.insertRig.final=self.screen
        self.film=g.simple_framebuffer((w,h))
        self.output=g.texture((w,h),3)
        self.output.repeat_x=self.output.repeat_y=False
        self.output.build_mipmaps()
        self.air=g.framebuffer([self.output],g.depth_renderbuffer((w,h)))
        self.hall=tex(g,asset('inserts0'))
        self.street=tex(g,asset('inserts1'))
        self.env=g.program(vertex_shader=quad,fragment_shader=source('environment.frag'))
        self.wide=g.vertex_array(self.env,[])
        self.env['city'].value=0
        self.env['hall'].value=1
        self.env['street'].value=2
        self.grade=g.program(vertex_shader=quad,fragment_shader=source('focus.frag'))
        self.finish=g.vertex_array(self.grade,[])
        self.stone=g.program(vertex_shader=source('prism.vert'),fragment_shader=source('prism.frag'))
        seed=g.buffer(np.random.default_rng(605).uniform(0.,1.,(7000,4)).astype('f'))
        self.geom=g.vertex_array(self.stone,[(g.buffer(cut_stone()),'3f 3f 3f','pos','normal','edge'),(seed,'4f /i','seed')])
        self.stone['src'].value=0
        self.stone['target'].value=1
        self.stone['res'].value=(w,h)
        self.fx=g.program(vertex_shader=source('weather.vert'),fragment_shader=source('weather.frag'))
        self.flakes=g.vertex_array(self.fx,[(seed,'4f /i','seed')])
    def frame(self,j):
        g=self.g
        if 325<=j<725:
            if j<437:self.insertRig.render((j-325)/60,read=False)
            else:super().render((j-325)/60,read=False)
        else:
            g.enable_only(gl.NOTHING)
            self.screen.use()
            self.bg.use(0);self.hall.use(1);self.street.use(2)
            self.env['frame'].value=j
            self.wide.render(gl.TRIANGLE_STRIP,vertices=4)
        self.air.clear(depth=1.)
        g.copy_framebuffer(self.air,self.screen)
        self.air.use()
        g.depth_func='<'
        g.enable_only(gl.DEPTH_TEST)
        self.scene.use(0)
        (self.hall if j<325 else self.street).use(1)
        if j<200 or 610<=j<725:
            self.stone['frame'].value=j
            self.geom.render(instances=194)
        g.enable_only(gl.BLEND)
        g.blend_func=gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA
        self.fx['frame'].value=j
        self.flakes.render(gl.TRIANGLE_STRIP,vertices=4,instances=6000)
        g.disable(gl.BLEND)
        self.output.build_mipmaps(0,5)
        self.output.use(0)
        self.film.use()
        self.grade['frame'].value=j
        self.finish.render(gl.TRIANGLE_STRIP,vertices=4)
        return self.film.read(components=3)
if __name__=='__main__':
    import sys
    app=Winter(1280,720)
    for j in sys.argv[1:]:
        a=np.frombuffer(app.frame(int(j)),np.uint8).reshape(720,1280,3)
        cv.imwrite(str(D/'review'/'drafts'/f'act{j}.jpg'),a[:,:,::-1],[1,96])
