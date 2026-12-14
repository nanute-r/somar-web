// Atlas de la casa montada. Las coordenadas de textura llegan en píxeles,
// con origen arriba a la izquierda. Embree 4 y libwebp solo se usan aquí.
#include <embree4/rtcore.h>
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <vector>
extern "C" size_t WebPEncodeLosslessRGB(const uint8_t*,int,int,int,uint8_t**);
extern "C" void WebPFree(void*);
using namespace std;

struct V {
 float x,y,z;
 V operator+(V b)const{return {x+b.x,y+b.y,z+b.z};}
 V operator*(float k)const{return {x*k,y*k,z*k};}
 V cross(V b)const{return {y*b.z-z*b.y,z*b.x-x*b.z,x*b.y-y*b.x};}
 V unit()const{return *this*(1/sqrtf(max(x*x+y*y+z*z,1.e-12f)));}
 V tangent()const{return cross(abs(y)<.95f?V{0,1,0}:V{1,0,0}).unit();}
};
struct UV {
 float x,y;
 UV operator-(UV b)const{return {x-b.x,y-b.y};}
 float cross(UV b)const{return x*b.y-y*b.x;}
 bool caster()const{return x<0&&y<0;}
};
struct Surface {V p,n;};
struct RGB {uint8_t r,g,b;};
constexpr int ambient=64, direct=24;
V hemisphere[ambient],sun[direct];

void directions(V key){
 // Espiral áurea con densidad coseno en el hemisferio. El disco de luz
 // se orienta perpendicular al sol, también para ángulos muy rasantes.
 const V u=key.tangent(),v=key.cross(u);
 for(int i=0;i<ambient;i++){
  float a=i*2.39996323f,x=cosf(a),y=sinf(a),s=(i+.5f)/ambient;
  hemisphere[i]={sqrtf(s)*x,sqrtf(s)*y,sqrtf(1-s)};
  if(i<direct){
   float r=.033f*sqrtf((i+.5f)/direct);
   sun[i]=(key+(u*x+v*y)*r).unit();
  }
 }
}

RGB shade(RTCScene scene,Surface surface){
 const V n=surface.n,u=n.tangent(),v=n.cross(u),p=surface.p+n*.002f;
 auto ray=[&](V d,float far){
  return RTCRay{p.x,p.y,p.z,.001f,d.x,d.y,d.z,0,far,~0u,0,0};
 };
 float ao=0;
 for(V d:hemisphere){
  RTCRayHit hit{};
  hit.ray=ray(u*d.x+v*d.y+n*d.z,3.f);
  hit.hit.geomID=RTC_INVALID_GEOMETRY_ID;
  rtcIntersect1(scene,&hit);
  // La oclusión se concentra en el contacto y se desvanece a tres metros.
  const float t=1-hit.ray.tfar/3.f;
  ao+=1-t*t;
 }
 int lit=0;
 for(V d:sun){
  auto r=ray(d,100.f);
  rtcOccluded1(scene,&r);
  if(r.tfar>0)lit++;
 }
 // Datos lineales. El shader aplica por separado el coseno de incidencia.
 return {uint8_t(roundf(255*ao/ambient)),uint8_t(roundf(255.f*lit/direct)),0};
}

template<class T>void read(T *data,size_t count){
 if(fread(data,sizeof(T),count,stdin)!=count)exit(1);
}

int main(){
 uint32_t header[4];
 V key;
 read(header,4);read(&key,1);
 const int w=header[0],h=header[1];
 const uint32_t vertices=header[2],indices=header[3];
 if(w<=0||h<=0||w>16383||h>16383||!vertices||!indices||indices%3)return 1;
 directions(key.unit());
 RTCDevice device=rtcNewDevice("threads=4");
 RTCScene scene=rtcNewScene(device);
 RTCGeometry g=rtcNewGeometry(device,RTC_GEOMETRY_TYPE_TRIANGLE);
 auto pos=(V*)rtcSetNewGeometryBuffer(g,RTC_BUFFER_TYPE_VERTEX,0,RTC_FORMAT_FLOAT3,sizeof(V),vertices);
 auto ix=(uint32_t*)rtcSetNewGeometryBuffer(g,RTC_BUFFER_TYPE_INDEX,0,RTC_FORMAT_UINT3,12,indices/3);
 vector<V> norm(vertices);
 vector<UV> uv(vertices);
 read(pos,vertices);read(norm.data(),vertices);read(uv.data(),vertices);read(ix,indices);
 if(*max_element(ix,ix+indices)>=vertices)return 1;
 rtcCommitGeometry(g);rtcAttachGeometry(scene,g);rtcCommitScene(scene);

 // Cada texel se ilumina una sola vez, incluso en las diagonales compartidas.
 vector<Surface> surface(w*h);
 vector<uint8_t> covered(w*h);
 for(uint32_t i=0;i<indices;i+=3){
  const auto a=ix[i],b=ix[i+1],c=ix[i+2];
  const UV A=uv[a],B=uv[b],C=uv[c];
  if(A.caster()||B.caster()||C.caster())continue;
  const UV e=B-A,f=C-A;
  const float area=e.cross(f);
  if(abs(area)<1.e-9f)continue;
  int x0=max(0,int(floorf(min({A.x,B.x,C.x})))),x1=min(w,int(ceilf(max({A.x,B.x,C.x}))));
  int y0=max(0,int(floorf(min({A.y,B.y,C.y})))),y1=min(h,int(ceilf(max({A.y,B.y,C.y}))));
  for(int y=y0;y<y1;y++)for(int x=x0;x<x1;x++){
   const UV p={x+.5f-A.x,y+.5f-A.y};
   float v=p.cross(f)/area,t=e.cross(p)/area,u=1-v-t;
   if(min({u,v,t})<-.00001f)continue;
   surface[y*w+x]={pos[a]*u+pos[b]*v+pos[c]*t,(norm[a]*u+norm[b]*v+norm[c]*t).unit()};
   covered[y*w+x]=1;
  }
 }
 vector<RGB> pixels(w*h);
 #pragma omp parallel for num_threads(4) schedule(dynamic,256)
 for(int i=0;i<w*h;i++)if(covered[i])pixels[i]=shade(scene,surface[i]);
 rtcReleaseGeometry(g);rtcReleaseScene(scene);rtcReleaseDevice(device);

 // Dos píxeles de sangrado, siempre del texel cubierto más cercano.
 // No se promedian islas contiguas ni se confunde la sombra con un hueco.
 for(int y=0;y<h;y++)for(int x=0;x<w;x++)if(!covered[y*w+x]){
  int best=9;
  for(int j=max(0,y-2);j<=min(h-1,y+2);j++)for(int k=max(0,x-2);k<=min(w-1,x+2);k++){
   const int dist=(k-x)*(k-x)+(j-y)*(j-y);
   if(covered[j*w+k]&&dist<best){
    best=dist;
    pixels[y*w+x]=pixels[j*w+k];
   }
  }
 }
 uint8_t *out=nullptr;
 size_t bytes=WebPEncodeLosslessRGB(reinterpret_cast<uint8_t*>(pixels.data()),w,h,w*3,&out);
 if(!bytes)return 1;
 bool ok=fwrite(out,1,bytes,stdout)==bytes;
 WebPFree(out);
 return ok?0:1;
}
