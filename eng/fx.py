from functools import cache
import cv2
import numpy as np
from . import W, H
from .camera import rng
from .palette import color
from .draw import line, poly


def sky(top, bottom):
    return cv2.resize(np.uint8([[color(top)], [color(bottom)]]), (W, H))


def glow(image, center, axes, ink):
    left, top = center
    radius, height = axes
    rows, cols = np.ogrid[:135, :240]
    intensity = np.exp(-((cols*8-left)/radius)**2-((rows*8-top)/height)**2)
    cv2.add(image, cv2.resize(np.uint8(intensity[..., None]*color(ink)), (W, H)), dst=image)


def bloom(image):
    small = cv2.resize(image, (480, 270), interpolation=cv2.INTER_AREA)
    hot = cv2.subtract(small, (183, 183, 183, 0))
    hot = cv2.multiply(hot, cv2.merge([cv2.cvtColor(small,cv2.COLOR_BGR2GRAY)]*3),scale=1/285)
    wide = cv2.GaussianBlur(cv2.resize(hot, (120, 68)), (0, 0), 4)
    halo = cv2.addWeighted(cv2.GaussianBlur(hot, (0, 0), 3), .75, cv2.resize(wide, (480, 270)), 1.25, 0)
    halo[:, :, 2] = cv2.addWeighted(halo[:, :, 2], 1, cv2.resize(wide[:, :, 2], (480, 270)), .14, 0)
    return cv2.add(image, cv2.resize(halo, (W, H)))


def god_rays(image, source, ink, frame):
    veil = np.zeros((270, 480, 3), np.uint8)
    for endpoint in rng(4).uniform(-180, 720, 15):
        base = endpoint+18*np.sin(frame*.012+endpoint)
        poly(veil, [np.array(source)/4, (base, 320), (base+abs(endpoint%55), 320)], ink)
    cv2.add(image, cv2.resize(cv2.GaussianBlur(veil, (0, 0), 5), (W, H)), dst=image)


def speedlines(image, center, frame, ink):
    random = rng(frame//2)
    for angle, radius in random.uniform((0, 590), (6.284, 1100), (135, 2)):
        line(image, center + np.array([[radius], [radius+390]])*[np.cos(angle), np.sin(angle)*.63], ink)


def impact_frame(image, frame):
    if not 0 <= frame < 4:
        return image
    grey = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    _, mask = cv2.threshold(grey, (65, 140, 90, 175)[frame], 255, cv2.THRESH_BINARY)
    return cv2.cvtColor(255-mask if frame in (0, 2) else mask, cv2.COLOR_GRAY2BGR)


@cache
def optics():
    rows, cols = np.ogrid[-1:1:270j, -1:1:480j]
    shade = cv2.resize(np.uint8(255-24*(rows**2+cols**2)**1.6), (W,H))
    grain = rng(230).normal(4, 1.7, (H+60,W)).clip(0,8).astype(np.uint8)
    values = np.arange(256)/255
    linear = np.maximum(0, (values+.055)/1.055)**2.4
    mapped = np.where(linear < .0031308, linear*12.92, 1.055*linear**(.99/2.4)-.055)
    return cv2.merge([shade]*3), grain, np.uint8(mapped.clip(0,1)*255)


def finish(image, frame):
    shade, grain, lut = optics()
    result = bloom(image)
    result[:, 1:, 2] = result[:, :-1, 2].copy()
    cv2.multiply(result, shade, dst=result, scale=1/255)
    offset = frame*17%60
    noise = cv2.cvtColor(grain[offset:offset+H], cv2.COLOR_GRAY2BGR)
    return cv2.addWeighted(cv2.LUT(result, lut), 1, noise, 1, -4)
