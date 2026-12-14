// Generador opcional de los mapas de luz de las maquetas. Embree 4 y libwebp.
// La web solo consume los WebP ya generados.
#include <embree4/rtcore.h>
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <vector>
#include <cstdint>
extern "C" size_t WebPEncodeRGB(const uint8_t*,int,int,int,float,uint8_t**);
using namespace std;

struct V {
 float x,y,z;
 V operator+(V b)const{return {x+b.x,y+b.y,z+b.z};}
 V operator*(float k)const{return {x*k,y*k,z*k};}
 float dot(V b)const{return x*b.x+y*b.y+z*b.z;}
 V unit()const{return *this*(1/sqrtf(max(dot(*this),1.e-9f)));}
};

constexpr int W=1024;
RTCScene scene;
V sky[128],sun[24],key;
bool basement;

bool visible(V p,V d,float radius){
 RTCRay r={p.x,p.y,p.z,.002f,d.x,d.y,d.z,0,radius,~0u,0,0};
 rtcOccluded1(scene,&r);
 return r.tfar>0;
}

float light(V p,V normal,bool floor){
 const V n=normal.unit();
 if(!floor)p=p+n*.003f;
 float open=0,total=0,day=0;
 // Hemisferio de luz difusa con oclusión local y rebote del suelo.
 for(int i=0;i<128;i++){
  V dir=sky[i];
  float f=n.dot(dir);
  if(f<=0)continue;
  f*=.72f+.28f*dir.y;
  total+=f;
  if(visible(p,dir,i%3==0?.42f:3.8f))open+=f;
 }
 float ao=open/max(.01f,total);
 float facing=max(0.f,n.dot(key));
 if(facing>0&&!basement){
  for(auto d:sun)if(visible(p,d,12))day+=1.f/24;
 }
 float diffuse=(.53f+.16f*n.y)*(.13f+.87f*ao);
 float direct=basement?.29f*ao:.78f*day*facing;
 return clamp(diffuse+direct,0.06f,1.66f);
}

template<class T>void read(T *a,size_t count){
 if(fread(a,sizeof(T),count,stdin)!=count)exit(1);
}

int main(){
 unsigned count,indices;
 float frame[4],level;
 read(&count,1);read(&indices,1);read(frame,4);read(&key,1);read(&level,1);
 basement=level==0;
 key=key.unit();
 for(int i=0;i<128;i++){
  float a=2.399963f*i,y=(i+.5f)/64-1,r=sqrtf(1-y*y);
  sky[i]={r*cosf(a),y,r*sinf(a)};
  if(i<24){
   float s=.067f*sqrtf((i+.5f)/24);
   sun[i]=(key+V{s*cosf(a),0,s*sinf(a)}).unit();
  }
 }
 RTCDevice device=rtcNewDevice(nullptr);
 scene=rtcNewScene(device);
 RTCGeometry g=rtcNewGeometry(device,RTC_GEOMETRY_TYPE_TRIANGLE);
 auto pos=(V*)rtcSetNewGeometryBuffer(g,RTC_BUFFER_TYPE_VERTEX,0,RTC_FORMAT_FLOAT3,12,count);
 auto ix=(unsigned*)rtcSetNewGeometryBuffer(g,RTC_BUFFER_TYPE_INDEX,0,RTC_FORMAT_UINT3,12,indices/3);
 vector<V> norm(count);
 read(pos,count);read(norm.data(),count);read(ix,indices);
 rtcCommitGeometry(g);
 rtcAttachGeometry(scene,g);
 rtcCommitScene(scene);
 const int h=W+(count+W-1)/W;
 vector<uint8_t> pixels(W*h*3);
 #pragma omp parallel for schedule(dynamic,1024)
 for(int i=0;i<W*W+int(count);i++){
  float brightness;
  if(i<W*W){
   V p={frame[0]+(i%W+.5f)*frame[2]/W,.022f,frame[1]+(i/W+.5f)*frame[3]/W};
   brightness=visible(p,{0,-1,0},.2f)?.82f:light(p,{0,1,0},true);
  }else{
   int j=i-W*W;
   brightness=light(pos[j],norm[j],false);
  }
  uint8_t x=roundf(255*sqrtf(brightness/1.68f));
  pixels[i*3]=pixels[i*3+1]=pixels[i*3+2]=x;
 }
 rtcReleaseGeometry(g);rtcReleaseScene(scene);rtcReleaseDevice(device);
 uint8_t *out=nullptr;
 size_t length=WebPEncodeRGB(pixels.data(),W,h,W*3,93,&out);
 if(!length)return 1;
 fwrite(out,1,length,stdout);
}
