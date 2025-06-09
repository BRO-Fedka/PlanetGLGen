from pygame import Vector3
import random
from constants import NOISE_BEGIN_STEP


class Vertex(Vector3):
    maxh = 0
    minh = float('inf')

    @classmethod
    def drop_limits(cls):
        cls.minh = 0
        cls.maxh = float('inf')

    def __init__(self, *args, v0=None, v1=None):
        super().__init__(*args)
        if v0 is None:
            if NOISE_BEGIN_STEP == 0:
                self.h = random.random() - 0.5
            else:
                self.h = 0  # random.random() - 0.5
        else:
            self.h = (v0.h + v1.h) / 2
        self.step = 0
        self.x_0 = self.x
        self.y_0 = self.y
        self.z_0 = self.z
        self.color = (0, 0, 0)
        self.edges = []

    # def set_h(self, h):
    #     self.h = h
    # self.__class__.minh = min(self.__class__.minh, h)
    # self.__class__.maxh = max(self.__class__.maxh, h)

    # def set_r(self):
    #     r = 1
    #     self.x = r * self.x_0
    #     self.y = r * self.y_0
    #     self.z = r * self.z_0

    def normalize(self):
        vert = Vertex(super().normalize())
        vert.h = self.h
        return vert

    def __hash__(self):
        return hash((self.x, self.y, self.z))

    def get_as_vert(self):
        # print(self.h+0.5)
        # print(self.x, self.y, self.z, 0.5)
        return self.x, self.y, self.z, self.h  # , *self.get_color()
