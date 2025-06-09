import math
from pygame import Vector3


def find_perpendicular_vectors(v):
    l = math.sqrt(v[0] ** 2 + v[1] ** 2)

    if l == 0:
        u1 = [1, 0, 0]
        u2 = [0, 1, 0]
    else:
        u1 = [v[1], -v[0], 0]
        if v[2] != 0:
            u2 = [v[0], v[1], -(1 / (v[2] / l)) * l]
        else:
            u2 = [0, 0, -1]
    return Vector3(u1).normalize(), Vector3(u2).normalize()