"""Character stage. Render in native 16:9 from the project root."""
import sys, subprocess as sp
from pathlib import Path
from math import sin,cos
import numpy as np, cv2 as cv, moderngl as gl
from v3.stage import tex,step
from v3.cut import FF
from .forms import R
from . import elf, hand
D=Path('v9')
(D/'review'/'drafts').mkdir(parents=True,exist_ok=True)
def source(path):return (D/path).read_text(encoding='utf-8-sig')

def pose(t):
    look=step(t,.13,.79)
    up=step(t,.67,1.71)
    smile=step(t,1.03,1.92)
    blink=1-step(t,.43,.508)+step(t,.53,.675)
    iris=step(t,.04,.214)
    more=step(t,2.13,3.14)
    flare=step(t,3.20,4.52)
    blink*=1.-.85*step(t,2.08,2.153)+.85*step(t,2.16,2.3)
    y=-.41+.71*look-.105*step(t,1.,1.69)
    x=-.24+.21*look+.181*up
    z=.073-.22*step(t,.61,1.65)
    a=R(x+.125*more+.064*flare,y+.399*more-.179*flare,z+.091*more+.052*flare)
    turn=step(t,.36,1.27)
    spine=R(.0,-.105+.35*turn+.29*step(t,2.27,3.49),-.032*turn)
    body=np.array([-41.+46.*turn+11.*sin(t*2.17),11*sin(t*2.47)+17.*more-28.*flare,0])
    # Head pivots around the upper cervical joint. Neck base follows the thorax.
    pivot=np.array([0.,139.,-21.])
    center=spine@(pivot-[0,593,0])+[0,593,0]+body-a@pivot
    return dict(t=t,skull=a,spine=spine,cranial=center,body=body,
        wind=.28+.62*step(t,.63,1.18)-.54*step(t,1.47,2.38)+.73*step(t,2.47,3.51),
        camera=(189.+98*turn-63*flare,92.-71*up-39*more,.868+.146*turn+.049*more-.229*flare),expression=(-.54+1.36*iris-.73*smile+.8*step(t,1.97,2.22),.39-.54*up-.47*step(t,2.07,2.29),blink*(.92+.08*more),smile-.51*more+.31*flare),
        acting=(.29*step(t,.17,.42)*(1-step(t,.72,1.27))+.41*more-.41*flare,.3*up+.12*more))
class Stage:
    def __init__(self,w=1920,h=1080,actor=elf,ctx=None):
        self.actor=actor
        self.size=(w,h)
        self.g=g=ctx or gl.create_standalone_context()
        self.color=g.texture((w,h),4)
        self.z=g.depth_texture((w,h));self.z.compare_func=''
        self.z.filter=(gl.NEAREST,gl.NEAREST)
        self.color.repeat_x=self.color.repeat_y=self.z.repeat_x=self.z.repeat_y=False
        self.face=g.framebuffer([self.color],self.z)
        self.final=g.simple_framebuffer((w,h))
        self.main=p=g.program(vertex_shader=source('actor.vert'),fragment_shader=source('actor.frag').replace('#include folio',source('folio.glsl')).replace('#include paint',source('paint.glsl')).replace('#include face',source('face.glsl').replace('#include features',source('features.glsl'))))
        self.plates=[]
        if hasattr(actor,'textures'):
            self.plates=actor.textures(g)
        elif getattr(actor,'folio',False):
            from .folio import maps
            self.plates=maps(g)
        for i,name in enumerate(('illustration','silhouette','expressions')):
            p[name].value=6+i
        data,index=actor.build()
        def mesh(vbo,index):
            return g.vertex_array(p,[(vbo,'3f 3f 2f 3f 3f','point','normal','tex','tone','meta')],g.buffer(index))
        self.model=mesh(g.buffer(data),index)
        self.fingers=None
        if actor==elf or hasattr(actor,'moving'):
            data,index=hand.build(0.) if actor==elf else actor.moving(0.)
            self.handbuf=g.buffer(data,dynamic=True)
            self.fingers=mesh(self.handbuf,index)
        self.shadow=g.depth_texture((3072,3072))
        self.shadow.compare_func=''
        self.shadow.repeat_x=self.shadow.repeat_y=False
        self.shadowmap=g.framebuffer(depth_attachment=self.shadow)
        self.main['shade'].value=3
        self.main['printPage'].value=4
        if getattr(actor,'i',None)==4:
            from .printshop import news
            self.page=tex(g,news())
        self.bg=tex(g,cv.imread(str(Path('v6/assets/trimount.png'))) if actor==elf else actor.background())
        self.combine=k=g.program(vertex_shader="""#version 330
        out vec2 uv;
        void main(){uv=vec2(gl_VertexID%2,gl_VertexID/2);gl_Position=vec4(uv*2.-1.,0.,1.);}""",fragment_shader=source('compose.frag' if actor==elf else actor.composite).replace('#include tide',source('tide.glsl')))
        k['pic'].value=0;k['zbuf'].value=1;k['sky'].value=2;k['res'].value=self.size
        self.quad=g.vertex_array(k,[])
        self.plate=g.texture(self.size,3)
        self.plate.repeat_x=self.plate.repeat_y=False
        self.lensInput=g.framebuffer([self.plate])
        self.glass=g.program(vertex_shader="""#version 330
        out vec2 uv;
        void main(){uv=vec2(gl_VertexID%2,gl_VertexID/2);gl_Position=vec4(uv*2.-1.,0.,1.);}""",fragment_shader=source('lens.frag'))
        self.glass['plate'].value=0
        self.glass['pixel'].value=(1./w,1./h)
        self.resolve=g.vertex_array(self.glass,[])
    def render(self,t,insert=False,read=True,state=None):
        g=self.g
        if state is None:state=pose(t) if self.actor==elf else self.actor.pose(t)
        model=self.model
        if self.actor!=elf and self.fingers is not None:
            self.handbuf.write(self.actor.moving(t)[0])
        elif insert:
            self.handbuf.write(hand.build(t)[0])
            model=self.fingers
            state.update(camera=(0.,0.,1.),spine=np.eye(3),body=np.zeros(3))
        g.enable_only(gl.DEPTH_TEST)
        for key,value in state.items():
            if key not in self.main:continue
            if key=='joints':self.main[key].write(np.ascontiguousarray(value.transpose(0,2,1),'f').tobytes())
            elif np.ndim(value)==2:self.main[key].write(value.T.astype('f').tobytes())
            elif np.ndim(value)==1:self.main[key].value=tuple(value)
            else:self.main[key].value=value
        if hasattr(self,'page'):self.page.use(4)
        for i,image in enumerate(self.plates):image.use(6+i)
        self.shadowmap.use()
        self.shadowmap.clear(depth=1.)
        self.bg.use(3)
        self.main['shadows'].value=True
        model.render()
        if self.actor!=elf and self.fingers is not None:self.fingers.render()
        self.face.use();self.face.clear(0,0,0,0,depth=1.)
        self.main['shadows'].value=False
        self.shadow.use(3)
        model.render()
        if self.actor!=elf and self.fingers is not None:self.fingers.render()
        g.disable(gl.DEPTH_TEST)
        self.lensInput.use()
        self.color.use(0);self.z.use(1);self.bg.use(2)
        if 't' in self.combine:self.combine['t'].value=t
        if 'insert' in self.combine:self.combine['insert'].value=insert
        for key in ('camera','style','travel','flash','ground','eye','splash','angle','power','streak','impact','scene','pulse','accent','env','offset'):
            if key in self.combine and key in state:self.combine[key].value=state[key]
        if 'bead' in self.combine:
            age=max(0.,t-1.17)
            p=hand.tip(min(t,1.17))+[-15+134*age,-24-145*age-320*age*age,0.]
            self.combine['bead'].value=tuple(p)
        self.quad.render(gl.TRIANGLE_STRIP,vertices=4)
        self.plate.build_mipmaps(0,7)
        self.final.use()
        self.plate.use(0)
        self.glass['actor'].value=int(state.get('style',0))
        self.glass['time'].value=t
        self.glass['detail'].value=insert
        self.resolve.render(gl.TRIANGLE_STRIP,vertices=4)
        if read:return self.final.read(components=3)
    def still(self,j):
        a=np.frombuffer(self.render(abs(j)/60,j<0),np.uint8).reshape(self.size[1],self.size[0],3)
        cv.imwrite(str(D/'review'/'drafts'/f'elf{j}.jpg'),a[:,:,::-1],[1,98])
if __name__=='__main__':
    app=Stage(1672,941)
    for j in sys.argv[1:]:app.still(int(j))
