#version 440 core
in float h;
in float light_cof;
out vec4 frag_cl;
uniform float time;
uniform float max_h;
uniform float min_h;
uniform float wtr_h_cof;

void main() {
    float rh = (h-min_h)/(max_h-min_h);
    float wh = wtr_h_cof;
    if (rh>wh){
        float cl = (rh-wh)/(1.0-wh);
        frag_cl = vec4(min(1,cl*2)*light_cof,min(1,(1-cl)*2)*light_cof,0,1);
    }else{
        float cl = rh/wh;
        float cof = 2*(-pow(light_cof,2)*(light_cof-1.5));
        frag_cl = vec4(pow(cl,8)*0.8*cof,pow(cl,3)*0.8*cof,1*cof, 1);
    }


}