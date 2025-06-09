#version 440 core
in float h;
in float light_cof;
out vec4 frag_cl;
uniform float time;
uniform float max_h;
uniform float min_h;
uniform float wtr_h_cof;

void main() {
//    float rh = (h-min_h)/(max_h-min_h);
//    float wh = wtr_h_cof;
//    float cof = (0.5+h/2.0)*light_cof;
//    frag_cl = vec4(cof,cof,cof, 1);
    if (h>wtr_h_cof){
        float cl = (h-wtr_h_cof)/(1.0-wtr_h_cof);
        frag_cl = vec4(min(1,cl*2)*light_cof,min(1,(1-cl)*2)*light_cof,0,1);
    }else{
        frag_cl = vec4(0.0,0.0,1.0, 1.0);
    }


}