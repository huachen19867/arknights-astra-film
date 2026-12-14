#version 330
out vec2 uv;
uniform vec3 cam;
uniform vec3 points[40];
uniform float intensity;
void main(){
 int j=gl_VertexID/2;
 float u=float(j)/39.;
 float l=float(gl_VertexID%2)*2.-1.;
 vec3 a=points[max(0,j-1)],b=points[min(39,j+1)];
 vec3 z=points[j];
 vec2 normal=normalize(vec2(a.y-b.y,b.x-a.x)+vec2(.0001));
 vec2 p=(z.xy-cam.xy)*cam.z/(1.-z.z/4800.);
 p+=normal*l*(18.+122.*intensity)*(.34+sin(u*3.14159));
 gl_Position=vec4(p/vec2(836.,470.25),0.,1.);
 uv=vec2(u,l);
}

