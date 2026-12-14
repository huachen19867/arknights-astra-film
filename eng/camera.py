import numpy as np
from . import W, H


def rng(seed):
    return np.random.default_rng(seed)


def ease(value):
    value = np.clip(value, 0, 1)
    return value * value * (3 - 2 * value)


def unit(vector):
    return vector / max(np.linalg.norm(vector), 1e-9)


class Camera3D:
    def __init__(self, position=(0, 0, 0), target=(0, 0, 1), fov=60, roll=0, shake=0, frame=0):
        self.position = np.array(position, float)
        forward = unit(target - self.position)
        right = unit(np.cross((0, 1, 0), forward))
        down = np.cross(forward, right)
        cosine, sine = np.cos(roll), np.sin(roll)
        self.axes = np.array([right*cosine-down*sine, down*cosine+right*sine, forward])
        self.center = np.array([W/2, H/2]) + rng(frame).normal(size=2)*shake
        self.focal = H/2 / np.tan(np.radians(fov)/2)

    def project(self, points):
        local = (np.asarray(points)-self.position) @ self.axes.T
        depth = local[..., 2]
        return self.center + local[..., :2]*self.focal/np.maximum(depth[..., None], .01), depth

    def sorted(self, points):
        screen, depth = self.project(points)
        order = np.argsort(-depth)
        return screen, order[depth[order] > .01]
