#version 440 core

in vec3 vertex_position;
in float in_h;
in vec3 normal;
out float h;
out float light_cof;
uniform float time;
uniform vec3 cam_z;
uniform vec3 cam_x;
uniform vec3 cam_y;
uniform float zoom;
uniform vec3 light_vec;

void main(){
    float y_cof = 1;
    if (cam_z.z < 0.0) {
        y_cof = -1;
    }
    gl_Position = vec4(dot(vertex_position, cam_x)*zoom, y_cof*dot(vertex_position, cam_y)*zoom, (dot(vertex_position, cam_z))*0.8, 1);
    h = in_h;
    light_cof = 1+min(dot(light_vec,normal),0)*0.0; //max(dot(light_vec,normal),0.05);
}