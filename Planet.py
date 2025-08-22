import math
from Vertex import Vertex
from typing import List
from Edge import Edge
from pygame import Vector3
import asyncio
import random
from constants import GENERATION_STEPS_AMOUNTS


class Planet:
    def __init__(self):
        self.vertices = []
        self.edges = []
        self.create_base_shape()
        self.gl_vertices = []
        self.focus_vec = Vector3(0, 0, 1)
        self.zoom = 1
        steps = GENERATION_STEPS_AMOUNTS
        for step in range(0, steps):
            nedges = []
            for e in self.edges:
                e.divide(nedges, self.vertices)
            self.edges = nedges
            print('finished step',step)
        for e in self.edges:
            for _ in e.get_as_vert():
                self.gl_vertices.append(_)

    def create_base_shape(self, radius=1.0):
        phi = (1.0 + math.sqrt(5.0)) / 2.0
        self.vertices = [
            Vertex(-1, phi, 0).normalize(),
            Vertex(1, phi, 0).normalize(),
            Vertex(-1, -phi, 0).normalize(),
            Vertex(1, -phi, 0).normalize(),

            Vertex(0, -1, phi).normalize(),
            Vertex(0, 1, phi).normalize(),
            Vertex(0, -1, -phi).normalize(),
            Vertex(0, 1, -phi).normalize(),

            Vertex(phi, 0, -1).normalize(),
            Vertex(phi, 0, 1).normalize(),
            Vertex(-phi, 0, -1).normalize(),
            Vertex(-phi, 0, 1).normalize(),
        ]
        self.edges: List[Edge] = [
            Edge(*[self.vertices[0], self.vertices[11], self.vertices[5]]),
            Edge(*[self.vertices[0], self.vertices[5], self.vertices[1]]),
            Edge(*[self.vertices[0], self.vertices[1], self.vertices[7]]),
            Edge(*[self.vertices[0], self.vertices[7], self.vertices[10]]),
            Edge(*[self.vertices[0], self.vertices[10], self.vertices[11]]),

            Edge(*[self.vertices[1], self.vertices[5], self.vertices[9]]),
            Edge(*[self.vertices[5], self.vertices[11], self.vertices[4]]),
            Edge(*[self.vertices[11], self.vertices[10], self.vertices[2]]),
            Edge(*[self.vertices[10], self.vertices[7], self.vertices[6]]),
            Edge(*[self.vertices[7], self.vertices[1], self.vertices[8]]),

            Edge(*[self.vertices[3], self.vertices[9], self.vertices[4]]),
            Edge(*[self.vertices[3], self.vertices[4], self.vertices[2]]),
            Edge(*[self.vertices[3], self.vertices[2], self.vertices[6]]),
            Edge(*[self.vertices[3], self.vertices[6], self.vertices[8]]),
            Edge(*[self.vertices[3], self.vertices[8], self.vertices[9]]),

            Edge(*[self.vertices[4], self.vertices[9], self.vertices[5]]),
            Edge(*[self.vertices[2], self.vertices[4], self.vertices[11]]),
            Edge(*[self.vertices[6], self.vertices[2], self.vertices[10]]),
            Edge(*[self.vertices[8], self.vertices[6], self.vertices[7]]),
            Edge(*[self.vertices[9], self.vertices[8], self.vertices[1]]),
        ]
        # for vert in self.vertices:
        #     vert.set_h(random.random()-0.5)
        for edge in self.edges:
            for edg in self.edges:
                if edge != edg:
                    if len(edge.v_set.intersection(edg.v_set)) == 2:
                        edge.edges.append(edg)
                        edge.gen_neighbours.append(edg)

    async def generation_cycle(self):
        while True:
            await asyncio.sleep(20)
