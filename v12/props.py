from math import sin, cos, pi
import numpy as np
import sys
sys.dont_write_bytecode = True
if 'jj' not in sys.modules:
    sys.path.insert(0, r'd:\AI\Codex\Zaqizaba\.references\noroi-iwai')
from jj import ink, kit

INK, WHITE, GOLD = '#1a1520', '#fff8ed', '#edbc69'


def ellipse(center, wide, tall):
    angles = np.linspace(0,2*pi,41)
    return center + np.stack((wide*np.cos(angles),tall*np.sin(angles)),1)


class Pen:
    def __init__(self,cel,origin,size,angle=0):
        self.cel, self.origin, self.size = cel,np.array(origin),size
        self.matrix = size*np.array([[cos(angle),sin(angle)],[-sin(angle),cos(angle)]])

    def at(self,points):
        return self.origin+np.asarray(points)@self.matrix

    def fill(self,points,color,width=.012,alpha=1):
        path = self.at(points)
        self.cel.fill(path,color,alpha)
        if width:
            kit.outline(self.cel,path,width*self.size,INK,tremor=.04)

    def line(self,points,color,width=.015,alpha=1):
        self.cel.line(self.at(points),self.size*width,color,tremor=.035,alpha=alpha)


def mon3tr(pen,frame):
    pen.fill([(1.4,-.83),(2.9,-1.63),(3.74,-.68),(3.1,-.88),(2.7,.51),(1.92,.39),(2.23,-.59)],'#172131')
    for index in range(14):
        angle = index*.19-2.95
        center = np.array([2.35+1.52*cos(angle),.45+1.86*sin(angle)])
        turn = frame*.054+index*.56
        mesh = np.array([[0,-1.4,0],[-.36,.1,0],[0,.62,0],[.36,.1,0],[0,0,.46]])
        depth = mesh[:,2]*cos(turn)-mesh[:,0]*sin(turn)
        mesh[:,0] = mesh[:,0]*cos(turn)+mesh[:,2]*sin(turn)
        axis = angle+pi/2
        projected = center+mesh[:,:2]@np.array([[cos(axis),sin(axis)],[-sin(axis),cos(axis)]])/(1+depth[:,None]*.16)
        facets = [[edge,(edge+1)%4,4] for edge in range(4)]
        for face in sorted(facets,key=lambda ids:depth[ids].mean()):
            pen.fill(projected[face],['#172131','#384946','#0b1119','#99d339'][face[0]])
    pen.fill([(1.8,.28),(2.86,-.42),(2.6,.66),(2.12,1.48)],'#101821')
    pen.fill([(2,.42),(2.57,.04),(2.21,.68)],'#dfff77',0)


def runes(pen,frame):
    for index,color in enumerate(('#85faff',GOLD)):
        def point(angle,radius):
            depth = sin(angle)*cos(frame*.034+index)
            return np.array([cos(angle),sin(angle)*sin(frame*.034+index)])*radius/(1+.16*depth)
        pen.line([point(angle,1.23) for angle in np.linspace(0,2*pi,100)],color,.035)
        for angle in np.arange(24)*pi/12+frame*.047:
            pen.line([point(angle,1.05),point(angle+.05,1.17),point(angle+.09,1.06)],color,.028)


def cello(pen):
    contour = [(.12,-1.45),(.61,-1.32),(.69,-.92),(.42,-.53),(.47,-.07),(.87,.33),(.82,1.15),(.4,1.44)]
    pen.fill(ink.spl(contour+[(-xx,yy) for xx,yy in contour[::-1]],closed=True),'#7c3935')
    pen.fill([(-.12,-3),(.12,-3),(.19,.02),(-.19,.02)],INK)
    pen.fill(ellipse((0,-3),.18,.24),'#bd744d')
    for side in (-1,1):
        pen.line(ink.spl([(side*.24,-.4),(side*.37,-.38),(side*.28,.32),(side*.43,.29)]),INK,.07)
        pen.line([(side*.65,.35),(side*.68,1),(side*.31,1.29)],GOLD,.045)
    pen.fill([(-.17,.65),(.17,.65),(.04,1.45),(-.04,1.45)],INK)
    for offset in (-.09,-.03,.03,.09):
        pen.line([(offset,-2.95),(offset,.98)],WHITE,.009)


def prop(name,pen,frame,accent,second=False,guard=False):
    fill,line = pen.fill,pen.line
    if name=='amiya' and not guard:
        for index in range(5):
            line(ellipse((.24+index*.16,-.12-index*.024),.085,.32+.055*sin(frame*.15+index)),accent,.047)
    elif name in ('chen','mlynar','nearl2','texas2','amiya'):
        wide = .22 if name in ('mlynar','nearl2') else .095
        line([(-.61,0),(.49,0)],INK,.16)
        fill([(.27,-.54),(.48,-.16),(.42,.52),(.23,.28)],GOLD)
        fill([(.4,-wide),(3.95,-wide*1.15),(4.55,-.21), (3.94,wide),(.4,wide)],accent)
        fill([(.42,wide*.52),(4.53,-.21),(3.93,wide),(.42,wide)],'#ffab96' if name=='chen' else WHITE,0)
        if name=='nearl2':
            line([(-2,0),(.28,0)],GOLD,.12)
            for side in (-1,1):
                fill([(.2,0),(1.32,side*.52),(.85,side*.12),(2.3,0)],GOLD)
    elif name=='virtuosa':
        if second:
            cello(pen)
        else:
            line([(-.35,0),(3.84,0),(3.84,.12)],GOLD,.065)
            line([(0,.12),(3.84,.12)],WHITE)
    elif name=='shu':
        line([(-2.4,0),(2.82,0)],'#459886',.115)
        for idx in range(9):
            for side in (-1,1):
                fill(kit.spike((1.47+idx*.14,0),(1.81+idx*.14,side*(.45-.032*idx)),(1.6+idx*.14,0)),GOLD)
    elif name=='logos':
        line([(-.98,0),(1.55,0)],WHITE,.11)
        fill(kit.spike((1.43,-.13),(2.19,-.12),(1.43,.13)),GOLD)
    elif name=='wisadel':
        fill([(-.84,-.41),(.44,-.58),(.79,-.39),(2.91,-.45),(3.09,.34),(.73,.48),(-.68,.37)],'#292230')
        for idx in range(5):
            offset = idx*.54
            fill([(offset,-.57),(offset+.38,-.52),(offset+.57,.32),(offset+.23,.49)],'#583041')
            line([(offset,-.45),(offset+.26,.33)],accent,.075)
        fill(ellipse((2.96,0),.19,.47),accent)
        fill(ellipse((2.98,0),.09,.31),WHITE,0)
    elif name=='muelsyse':
        for idx in range(8):
            center = (sin(idx*5)*.68,idx*.31+.26*sin(frame*.09+idx))
            radius = .08+.12*(idx%3)
            fill(ellipse(center,radius,radius*1.14),accent,0,.38)
            line(ellipse(center,radius,radius*1.14)[:16],WHITE,.03)
    elif name=='skadi2':
        for side in (-1,1):
            curve = [(step*.18,side*.46*sin(step*.54+frame*.08)) for step in range(20)]
            line(curve,accent,.085)
            for xx,yy in curve[2::3]:
                line([(xx,yy),(xx+.22,yy+side*.43),(xx+.45,yy+side*.49)],accent,.044)
