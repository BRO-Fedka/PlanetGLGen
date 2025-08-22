#version 440 core
in float h;
in vec3 norm;
in vec3 pos;
in vec3 side_vec;
in vec3 side_h_vec;
out vec4 frag_cl;
uniform float time;
uniform float max_h;
uniform float min_h;
uniform float wtr_h_cof;
uniform vec3 light_vec;

void main() {
    float n_h = h;
    vec3 new_norm = (norm+pos*100)/101 + 0.001*side_h_vec;
    if (n_h>wtr_h_cof){
        float cl = (n_h-wtr_h_cof)/(1.0-wtr_h_cof);
        frag_cl = vec4(min(1,cl*2),min(1,(1-cl)*2),0,1);
    }else{
        float cof = max(dot(light_vec,new_norm),0);
        frag_cl = vec4(pow(cof,10),pow(cof,5),1, 1.0);
    }
}