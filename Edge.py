from typing import List
from Vertex import Vertex
from pygame import Vector3
import random
from constants import NOISE_BEGIN_STEP


def aver_vec3(v0, v1):
    vert = Vertex((v0.x + v1.x) / 2, (v0.y + v1.y) / 2, (v0.z + v1.z) / 2, v0=v0, v1=v1)
    # print('!')
    # vert.set_h((v0.h+v1.h)/2)
    return vert


class Edge:

    def __init__(self, v0: Vertex, v1: Vertex, v2: Vertex, h=10, p=0, parent=None):
        self.verts: List[Vertex] = [v0, v1, v2]
        self.s = 0
        self.v_set = set(self.verts)
        self.edges = []
        self.vec_from_center = (v0 + v1 + v2) / 3
        self.color = None
        self.is_divided = False
        self.plate = None
        self.parent = parent
        self.gen_neighbours = []
        self.normal = Vector3(((v0 - v1).cross(v1 - v2))).normalize()

        self.v_subedges = {
            self.verts[0]: None,
            self.verts[1]: None,
            self.verts[2]: None,
        }
        self.midpoints = {
            self.verts[0]: {self.verts[1]: None, self.verts[2]: None},
            self.verts[1]: {self.verts[2]: None, self.verts[0]: None},
            self.verts[2]: {self.verts[1]: None, self.verts[0]: None},
        }
        self.v_subedges_neighbours = {
            self.verts[0]: [],
            self.verts[1]: [],
            self.verts[2]: [],
        }
        self.vv_nedge = {
            self.verts[0]: {self.verts[1]: None, self.verts[2]: None},
            self.verts[1]: {self.verts[2]: None, self.verts[0]: None},
            self.verts[2]: {self.verts[1]: None, self.verts[0]: None},
        }
        self.p = p
        self.h = 1
        # cof = from_list(p)
        # self.h = h + (2 * random.random() - 1) * cof  # * (cof + random.random() * (1 / cof - cof))
        self.h_per_s = {
            0: self.h
        }

    def divide(self, edges, verts):
        self.p += 1
        self.is_divided = True
        for i in range(0, 3):
            for e in self.edges:
                if self.verts[i] in e.verts and self.verts[(i + 1) % 3] in e.verts:
                    self.vv_nedge[self.verts[i]][self.verts[(i + 1) % 3]] = e
                    self.vv_nedge[self.verts[(i + 1) % 3]][self.verts[i]] = e
                    if e.midpoints[self.verts[i]][self.verts[(i + 1) % 3]]:
                        m = e.midpoints[self.verts[i]][self.verts[(i + 1) % 3]]
                        self.midpoints[self.verts[i]][self.verts[(i + 1) % 3]] = m
                        self.midpoints[self.verts[(i + 1) % 3]][self.verts[i]] = m
                        break
            else:
                m = aver_vec3(self.verts[i], self.verts[(i + 1) % 3]).normalize()
                m.step = max(self.verts[i].step, self.verts[(i + 1) % 3].step) + 1
                if NOISE_BEGIN_STEP <= m.step:
                    m.h = m.h + random.random() * (0.5 ** (m.step - NOISE_BEGIN_STEP)) * 2 - (
                                0.5 ** (m.step - NOISE_BEGIN_STEP))
                verts.append(m)
                self.midpoints[self.verts[i]][self.verts[(i + 1) % 3]] = m
                self.midpoints[self.verts[(i + 1) % 3]][self.verts[i]] = m

        v_seq = [self.verts[2], self.midpoints[self.verts[2]][self.verts[0]], self.verts[0],
                 self.midpoints[self.verts[0]][self.verts[1]],
                 self.verts[1], self.midpoints[self.verts[1]][self.verts[2]],
                 self.verts[2], self.midpoints[self.verts[2]][self.verts[0]], self.verts[0]]
        cntr_e = Edge(v_seq[1], v_seq[3], v_seq[5], h=self.h, p=self.p, parent=self)
        cntr_e.plate = self.plate
        for i in range(0, 3):
            e = Edge(v_seq[i * 2 + 1], v_seq[i * 2 + 2], v_seq[i * 2 + 3], h=self.h, p=self.p, parent=self)
            cntr_e.gen_neighbours.append(e)

            self.v_subedges[v_seq[i * 2 + 2]] = e
            edges.append(e)
            for se in self.v_subedges_neighbours[v_seq[i * 2 + 2]]:
                e.edges.append(se)
            e.edges.append(cntr_e)
            e.gen_neighbours.append(cntr_e)
            for j in range(0, 2):
                ne = self.vv_nedge[v_seq[(i + j) * 2]][v_seq[(i + j) * 2 + 2]]
                e.gen_neighbours.append(ne)
                if ne.v_subedges[v_seq[i * 2 + 2]]:
                    ne.v_subedges[v_seq[i * 2 + 2]].edges.append(e)
                else:
                    ne.v_subedges_neighbours[v_seq[i * 2 + 2]].append(e)
        edges.append(cntr_e)
        for _ in self.v_subedges.keys():
            cntr_e.edges.append(self.v_subedges[_])

    def get_as_vert(self):
        return *self.verts[0].get_as_vert(), *self.normal.xyz, 0, self.verts[0].h, self.verts[1].h, self.verts[2].h, * \
        self.verts[1].get_as_vert(), *self.normal.xyz, 1, self.verts[0].h, self.verts[1].h, self.verts[2].h, * \
                   self.verts[2].get_as_vert(), *self.normal.xyz, 2, self.verts[0].h, self.verts[1].h, self.verts[2].h
