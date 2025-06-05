from OpenGL.GL import *
import numpy as np
from OpenGL.GL.shaders import compileShader, compileProgram
import pygame as pg
from Planet import Planet

with open('shaders/vertex.glsl') as f:
    vertex_src = f.read()

with open('shaders/fragment.glsl') as f:
    frag_src = f.read()


class Form:
    W = 1000
    H = 1000
    FPS = 60

    def __init__(self, planet:Planet):
        self.planet = planet
        self.screen = None
        self.shader_prog = None
        self.setup_gl_screen()
        self.setup_shader()
        self.setup_buffer()
        pg.display.set_caption('Planet Generation + OpenGL')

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
        triangle = np.array(self.planet.gl_vertices, dtype=np.float32)
        vao = glGenVertexArrays(1)
        glBindVertexArray(vao)
        vbo = glGenBuffers(1)
        glBindBuffer(GL_ARRAY_BUFFER, vbo)
        glBufferData(GL_ARRAY_BUFFER, triangle.nbytes, triangle, GL_STATIC_DRAW)
        pos = glGetAttribLocation(self.shader_prog, 'vertex_position')
        glEnableVertexAttribArray(pos)
        glVertexAttribPointer(0, 3, GL_FLOAT, GL_FALSE, triangle.itemsize * 7, ctypes.c_void_p(0))
        cl = glGetAttribLocation(self.shader_prog, 'in_h')
        glEnableVertexAttribArray(cl)
        glVertexAttribPointer(1, 1, GL_FLOAT, GL_FALSE, triangle.itemsize * 7, ctypes.c_void_p(triangle.itemsize * 3))
        norm = glGetAttribLocation(self.shader_prog, 'normal')
        glEnableVertexAttribArray(norm)
        glVertexAttribPointer(2, 3, GL_FLOAT, GL_FALSE, triangle.itemsize * 7, ctypes.c_void_p(triangle.itemsize * 4))
        time_loc = glGetUniformLocation(self.shader_prog, 'time')
        cam_x_loc = glGetUniformLocation(self.shader_prog, 'cam_x')
        cam_y_loc = glGetUniformLocation(self.shader_prog, 'cam_y')
        cam_z_loc = glGetUniformLocation(self.shader_prog, 'cam_z')
        zoom_loc = glGetUniformLocation(self.shader_prog, 'zoom')
        min_h_loc = glGetUniformLocation(self.shader_prog, 'min_h')
        max_h_loc = glGetUniformLocation(self.shader_prog, 'max_h')
        wtr_h_cof_loc = glGetUniformLocation(self.shader_prog, 'wtr_h_cof')
        light_vec_loc = glGetUniformLocation(self.shader_prog, 'light_vec')

