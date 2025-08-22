#version 440 core

in vec3 vertex_position;
in float in_h;
in vec3 normal;
in float side_id;
in vec3 side_h_vec_in;
out float h;
out vec3 norm;
out vec3 pos;
out vec3 side_vec;
out vec3 side_h_vec;
uniform float time;
uniform vec3 cam_z;
uniform vec3 cam_x;
uniform vec3 cam_y;
uniform float zoom;
uniform vec3 light_vec;
uniform float wtr_h_cof;

void main(){
    float y_cof = 1;
    if (cam_z.z < 0.0) {
        y_cof = -1;
    }
    vec3 new_vertex_position = vertex_position*(1+in_h*0.1);
    if (in_h<=wtr_h_cof){
        new_vertex_position = vertex_position*(1+wtr_h_cof*0.1);
    }
    gl_Position = vec4(dot(new_vertex_position, cam_x)*zoom, y_cof*dot(new_vertex_position, cam_y)*zoom, (dot(new_vertex_position, cam_z))*0.8, 1);
    h = in_h;
    norm = normal;
    pos = vertex_position;
    vec3 n_vec0 = vec3(0,0,0);
    n_vec0[int(side_id)] = 1;
    side_vec = n_vec0;
    side_h_vec = side_h_vec_in;
}