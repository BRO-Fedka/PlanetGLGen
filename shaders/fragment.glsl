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
    if (side_vec[0]<0.33){
        if (side_vec[1] > side_vec[2]){
            n_h = side_h_vec[1];
        }else{
            n_h = side_h_vec[2];
        }
    }else if(side_vec[1]<0.33){
        if (side_vec[0] > side_vec[2]){
            n_h = side_h_vec[0];
        }else{
            n_h = side_h_vec[2];
        }
    }else{
        if (side_vec[0] > side_vec[1]){
            n_h = side_h_vec[0];
        }else{
            n_h = side_h_vec[1];
        }
    }
    vec3 new_norm = (norm+pos*100)/101;
    if (n_h>wtr_h_cof){
        float cl = (n_h-wtr_h_cof)/(1.0-wtr_h_cof);
        frag_cl = vec4(min(1,cl*2),min(1,(1-cl)*2),0,1);
    }else{
        float cof = max(dot(light_vec,new_norm),0);
        frag_cl = vec4(pow(cof,10),pow(cof,5),1, 1.0);
    }



}