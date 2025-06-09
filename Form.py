from OpenGL.GL import *
import numpy as np
from OpenGL.GL.shaders import compileShader, compileProgram
import pygame as pg
from Planet import Planet
from pygame import Vector3
import math
from functions import find_perpendicular_vectors
import asyncio


with open('shaders/vertex.glsl') as f:
    vertex_src = f.read()

with open('shaders/fragment.glsl') as f:
    frag_src = f.read()


class Form:
    W = 1000
    H = 1000
    FPS = 60

    def __init__(self, planet: Planet):
        self.planet = planet
        self.screen = None
        self.gl_buffer = None
        self.shader_prog = None
        self.setup_gl_screen()
        self.setup_shader()
        self.setup_buffer()
        pg.display.set_caption('Planet Generation + OpenGL')
        self.cam_vec = Vector3(0, 0, 1)

    def setup_shader(self):
        vert_shader = compileShader(vertex_src, GL_VERTEX_SHADER)
        frag_shader = compileShader(frag_src, GL_FRAGMENT_SHADER)
        self.shader_prog = compileProgram(vert_shader, frag_shader)
        glUseProgram(self.shader_prog)

    def setup_gl_screen(self):
        pg.init()

        pg.display.gl_set_attribute(pg.GL_MULTISAMPLEBUFFERS, 1)
        pg.display.gl_set_attribute(pg.GL_MULTISAMPLESAMPLES, 16)
        self.screen = pg.display.set_mode((self.W, self.H), pg.OPENGL | pg.DOUBLEBUF)
        glEnable(GL_DEPTH_TEST)
        glEnable(GL_CULL_FACE)
        glCullFace(GL_FRONT)
        glClearColor(0, 0, 0, 1)

    def setup_buffer(self):
        self.gl_buffer = np.array(tuple(self.planet.gl_vertices), dtype=np.float32)
        print(self.gl_buffer[:10])
        self.vao = glGenVertexArrays(1)
        glBindVertexArray(self.vao)
        vbo = glGenBuffers(1)
        glBindBuffer(GL_ARRAY_BUFFER, vbo)
        glBufferData(GL_ARRAY_BUFFER, self.gl_buffer.nbytes, self.gl_buffer, GL_STATIC_DRAW)
        pos = glGetAttribLocation(self.shader_prog, 'vertex_position')
        glEnableVertexAttribArray(pos)
        glVertexAttribPointer(0, 3, GL_FLOAT, GL_FALSE, self.gl_buffer.itemsize * 11, ctypes.c_void_p(0))
        cl = glGetAttribLocation(self.shader_prog, 'in_h')
        glEnableVertexAttribArray(cl)
        glVertexAttribPointer(1, 1, GL_FLOAT, GL_FALSE, self.gl_buffer.itemsize * 11,
                              ctypes.c_void_p(self.gl_buffer.itemsize * 3))
        norm = glGetAttribLocation(self.shader_prog, 'normal')
        glEnableVertexAttribArray(norm)
        glVertexAttribPointer(2, 3, GL_FLOAT, GL_FALSE, self.gl_buffer.itemsize * 11,
                              ctypes.c_void_p(self.gl_buffer.itemsize * 4))
        side_id = glGetAttribLocation(self.shader_prog, 'side_id')
        glEnableVertexAttribArray(side_id)
        glVertexAttribPointer(3, 1, GL_FLOAT, GL_FALSE, self.gl_buffer.itemsize * 11,
                              ctypes.c_void_p(self.gl_buffer.itemsize * 7))
        side_h_vec_in = glGetAttribLocation(self.shader_prog, 'side_h_vec_in')
        glEnableVertexAttribArray(side_h_vec_in)
        glVertexAttribPointer(4, 3, GL_FLOAT, GL_FALSE, self.gl_buffer.itemsize * 11,
                              ctypes.c_void_p(self.gl_buffer.itemsize * 8))

        self.time_loc = glGetUniformLocation(self.shader_prog, 'time')
        self.cam_x_loc = glGetUniformLocation(self.shader_prog, 'cam_x')
        self.cam_y_loc = glGetUniformLocation(self.shader_prog, 'cam_y')
        self.cam_z_loc = glGetUniformLocation(self.shader_prog, 'cam_z')
        self.zoom_loc = glGetUniformLocation(self.shader_prog, 'zoom')
        self.min_h_loc = glGetUniformLocation(self.shader_prog, 'min_h')
        self.max_h_loc = glGetUniformLocation(self.shader_prog, 'max_h')
        self.wtr_h_cof_loc = glGetUniformLocation(self.shader_prog, 'wtr_h_cof')
        self.light_vec_loc = glGetUniformLocation(self.shader_prog, 'light_vec')

    async def loop(self):
        ZOOM = 1
        zoom_cof = 1.1
        water_step = 0.01
        step = 0.02
        ang = 0
        DEG_VERT = 0
        DEG_HOR = 0
        WATER_COF = 0.5
        self.cam_vec = Vector3(0, 0, 1)
        light_deg = 0
        CAM_VEC_X, CAM_VEC_Y = find_perpendicular_vectors([self.cam_vec.x, self.cam_vec.y, self.cam_vec.z])
        clock = pg.time.Clock()
        while True:
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    quit()
                if event.type == pg.KEYDOWN:
                    if event.key == pg.K_ESCAPE:
                        quit()
            keys = pg.key.get_pressed()

            if keys[pg.K_w]:
                ZOOM = min(ZOOM * zoom_cof, zoom_cof ** (20))
            if keys[pg.K_s]:
                ZOOM = max(ZOOM / zoom_cof, zoom_cof ** (-10))
            if keys[pg.K_a]:
                WATER_COF = max(-1, WATER_COF - water_step)
            if keys[pg.K_d]:
                WATER_COF = min(1, WATER_COF + water_step)
            if keys[pg.K_LEFT]:
                DEG_HOR -= step
            if keys[pg.K_RIGHT]:
                DEG_HOR += step
            if keys[pg.K_UP]:
                DEG_VERT += step
                if DEG_VERT > math.pi / 2:
                    DEG_VERT = math.pi / 2
            if keys[pg.K_DOWN]:
                DEG_VERT -= step
                if DEG_VERT < -math.pi / 2:
                    DEG_VERT = -math.pi / 2

            # print(ZOOM)
            CAM_VEC = Vector3(math.cos(DEG_VERT) * math.cos(DEG_HOR), math.cos(DEG_VERT) * math.sin(DEG_HOR),
                              math.sin(DEG_VERT))
            CAM_VEC_X, CAM_VEC_Y = find_perpendicular_vectors([CAM_VEC.x, CAM_VEC.y, CAM_VEC.z])
            light_deg += 0.01
            # glBufferData(GL_ARRAY_BUFFER, self.gl_buffer.nbytes, self.gl_buffer, GL_STATIC_DRAW)
            # glBufferData(GL_ARRAY_BUFFER, self.gl_buffer[30:40].nbytes, self.gl_buffer[30:40], GL_STATIC_DRAW)
            glUniform1f(self.time_loc, ang)
            glUniform3f(self.cam_z_loc, *CAM_VEC)
            glUniform3f(self.cam_x_loc, *CAM_VEC_X)
            glUniform3f(self.cam_y_loc, *CAM_VEC_Y)
            glUniform3f(self.light_vec_loc, math.cos(light_deg), math.sin(light_deg), 0)
            glUniform1f(self.zoom_loc, ZOOM)
            glUniform1f(self.min_h_loc, -1.0)  # Vertex.minh)
            glUniform1f(self.max_h_loc, 1.0)  # Vertex.maxh)
            glUniform1f(self.wtr_h_cof_loc,WATER_COF) #WATER_COF)
            glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
            glBindVertexArray(self.vao)
            # print(self.gl_buffer[:10])
            glDrawArrays(GL_TRIANGLES, 0, len(self.gl_buffer) // 3)
            self.planet.focus_vec = self.cam_vec
            self.planet.zoom = ZOOM
            pg.display.flip()
            await asyncio.sleep(0)
            clock.tick(60)
