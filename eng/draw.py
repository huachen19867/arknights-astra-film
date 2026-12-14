import cv2
import numpy as np
from . import W, H
from .palette import color
from .camera import rng


def poly(image, points, fill, edge=None, weight=2):
    vertices = np.rint(points).astype(np.int32)
    cv2.fillPoly(image, [vertices], color(fill), cv2.LINE_AA)
    if edge:
        cv2.polylines(image, [vertices], True, color(edge), weight, cv2.LINE_AA)


def line(image, points, ink, width=1):
    cv2.polylines(image, [np.int32(points)], False, color(ink), max(1, int(width)), cv2.LINE_AA)


def oval(image, center, axes, fill, width=-1, angle=0):
    cv2.ellipse(image, tuple(map(int, center)), tuple(np.maximum(1, np.int32(axes)).tolist()),
                angle, 0, 360, color(fill), width, cv2.LINE_AA)


def curve(points, steps=12):
    knots = np.asarray(points, float)
    padded = np.pad(knots, ((1, 1), (0, 0)), mode='edge')
    prev, first, last, after = [padded[index:index+len(knots)-1, None] for index in range(4)]
    phase = np.arange(steps)[None, :, None]/steps
    samples = first + phase*.5*(last-prev + phase*(2*prev-5*first+4*last-after + phase*(3*(first-last)+after-prev)))
    return np.vstack((samples.reshape(-1, 2), knots[-1]))


def cel(image, points, fill, dark, rim, edge='100e21', weight=2):
    vertices = np.int32(points)
    left, top, width, height = cv2.boundingRect(vertices)
    poly(image, vertices, fill)
    start, stop = max(left, 0), min(left+width, W)
    upper, lower = max(0, top), min(top+height, H)
    if start >= stop or upper >= lower:
        return
    mask = np.zeros((lower-upper, stop-start), np.uint8)
    local = vertices - (start, upper)
    cv2.fillPoly(mask, [np.int32(local)], 255)
    shift = max(2, width//5)
    cv2.fillPoly(mask, [np.int32(local+(shift, -height//9))], 0)
    cv2.copyTo(np.full((*mask.shape, 3), color(dark), np.uint8), mask, image[upper:lower, start:stop])
    cv2.polylines(image, [vertices], True, color(edge), weight, cv2.LINE_AA)
    if rim:
        line(image, vertices[:max(2, len(vertices)//3)], rim, weight)


def ribbon(image, spine, widths, ink):
    tangent = np.gradient(spine, axis=0)
    normal = tangent[:, ::-1]*[-1, 1]/np.maximum(.001, np.linalg.norm(tangent, axis=1)[:, None])
    offset = normal*np.asarray(widths)[:, None]*.5
    poly(image, np.vstack((spine+offset, (spine-offset)[::-1])), ink)


def draw_tapered_stroke(image, points, width, ink):
    spine = curve(points)
    ribbon(image, spine, width*np.sin(np.linspace(0, np.pi, len(spine)))**.72, ink)


def draw_ink_slash(image, points, width, ink, light, seed=1):
    random = rng(seed)
    spine = curve(points, 40)
    envelope = np.sin(np.linspace(0, np.pi, len(spine)))**.68
    ribbon(image, spine, width*envelope*random.uniform(.75, 1.15, len(spine)), ink)
    for index in range(65):
        begin = random.integers(len(spine)//2)
        end = random.integers(len(spine)//2+2, len(spine)+1)
        strand = spine + envelope[:, None]*random.normal(size=2)*width*.5
        line(image, strand[begin:end], light if index%5 == 0 else ink, random.integers(1, 4))
    ribbon(image, spine, width*.18*envelope, light)


class MangaLayout:
    def __init__(self, cuts=(640, 1280), tilt=-300):
        self.cuts, self.tilt = cuts, tilt

    def compose(self, frames):
        if len(frames) != len(self.cuts)+1:
            raise ValueError('One frame per panel required')
        canvas = frames[0].copy()
        for cut, frame in zip(self.cuts, frames[1:]):
            mask = np.zeros((H, W), np.uint8)
            border = [(cut-self.tilt//2, 0), (cut+self.tilt//2, H)]
            cv2.fillPoly(mask, [np.int32(border+[(W, H), (W, 0)])], 255)
            cv2.copyTo(frame, mask, canvas)
            line(canvas, border, '090b16', 17)
            line(canvas, border, 'ffffec', 4)
        return canvas


def particles(image, kind, frame, count, ink, seed=5, part=0):
    horizontal, vertical, scale = rng(seed).random((3, count))
    speed = {'rain': 31, 'embers': -5, 'stars': 0}.get(kind, 2)
    vertical = (vertical*H+frame*speed*(.3+scale))%H
    horizontal = (horizontal*W-frame*speed*.34*(.3+scale))%W
    if kind == 'rain':
        drift = part*(horizontal-W/2)*.18
        horizontal += drift*2
        segments = np.stack([np.c_[horizontal, vertical], np.c_[horizontal-19*scale+drift, vertical+55*scale]], 1)
        cv2.polylines(image, list(np.int32(segments)), False, color(ink), 1, cv2.LINE_AA)
        return
    for left, top, size in zip(horizontal, vertical, scale):
        if kind == 'crystals':
            cel(image, [(left,top-80*size),(left+21,top),(left,top+40),(left-13,top)], ink,'12152b','bcffff')
        elif kind == 'ripples':
            radius = (frame+size*180)%180
            oval(image, (left,top), (radius,radius*.14), ink, 1)
        elif kind in ('petals', 'embers'):
            oval(image, (left,top), (2+size**4*10, 1+size**4*3), ink, angle=-45+30*np.sin(frame*.06+left))
        else:
            cv2.circle(image, (int(left),int(top)), int(size**9*2.5), color(ink), -1, cv2.LINE_AA)
