/* Maqueta de estudio de la Villa 5.
   plan5-14/15, girados con el golf hacia +Z. El porche queda a la derecha.
   r5-000/002/004/014 guían los vuelos, el aplacado y la carpintería.
   Son proporciones para ilustrar la luz, no cotas de ejecución. */
import {mesh,seed,STONE,GLASS,WOOD,GRASS,PATH,WATER,RAIL} from './mesh.js';
import {garden} from './garden.js';

const lime=0xf4f1eb, edge=0xdad5cb, steel=0x514c44, brass=0xb48d60;
const paving=0xece9e3, wall=0xe0d6c5, frame=0x514f48;
export function villa(){
 const m=mesh();
 const {box,face}=m;
 // El volumen bajo se prolonga hacia el jardín. La planta superior gira sobre el porche.
 box(-.08,-.16,-.15,7.56,.12,14.1,edge);
 box(0,.12,0,7.4,3.47,14,wall,STONE);
 box(7.35,.1,.05,11.86,3.39,.42,wall,STONE);
 box(11.51,.11,8.4,11.83,3.38,8.78,wall,STONE);
 box(10.8,.1,0,11.84,3.4,3.8,wall,STONE);
 box(7.43,3.12,0,11.85,3.47,8.8,wall,STONE);
 for(let z=.3;z<8.49;z+=.24)box(7.42,3.04,z,11.52,3.13,z+.139,brass,WOOD);
 box(.03,3.48,.12,11.83,6.64,7.69,lime);
 box(11.83,3.4,.15,11.885,3.456,8.77,edge);
 box(-.08,6.58,-.02,11.96,6.84,8.07,lime);
 box(-.09,6.84,-.03,11.97,6.89,8.08,edge);
 box(.1,6.89,.1,11.76,6.92,7.86,0xd2cfc8,PATH);
 for(const z of [-.025,7.87])box(-.09,6.86,z,11.97,7.055,z+.19,lime);
 for(const x of [-.09,11.78])box(x,6.86,.165,x+.19,7.055,7.87,lime);
 box(11.83,6.53,.77,11.88,6.565,7.67,edge);
 box(.03,6.15,7.6,11.83,6.62,8.07,lime);

 // Correderas a toda altura. El vidrio se retranquea entre jambas y dintel.
 function front(x,X,z,y,Y,n){
  box(x,y,z,X,Y,z+.034,0x8c9aa0,GLASS);
  for(let i=0;i<=n;i++){
   const a=x+i*(X-x)/n;
   box(a-.034,y,z+.033,a+.034,Y,z+.115,frame);
  }
  for(const b of [y,Y-.068])box(x,b,z+.03,X,b+.068,z+.126,steel);
 }
 function side(z,Z,x,y,Y,n){
  box(x,y,z,x+.025,Y,Z,0x9ca5a4,GLASS);
  for(let i=0;i<=n;i++){
   const a=z+i*(Z-z)/n;
   box(x+.024,y,a-.039,x+.105,Y,a+.039,frame);
  }
  for(const b of [y,Y-.062])box(x+.03,b,z,x+.117,b+.062,Z,steel);
 }
 front(3.04,7.41,14,.13,2.85,3);
 front(.99,1.87,14,.13,2.85,1);
 side(9.12,14,7.4,.13,2.85,3);
 side(.51,7.38,7.4,.13,2.85,4);
 front(10.92,11.63,3.8,.13,2.86,1);
 front(.35,7.15,7.69,3.53,6.19,4);
 front(7.48,11.45,7.69,3.53,6.19,3);
 side(.62,1.42,11.83,4.33,6.16,1);
 side(6.45,7.69,11.83,3.52,6.17,1);
 for(const x of [.03,7.17,11.48])box(x,3.48,7.67,x+.31,6.2,8.07,lime);
 box(7.15,3.33,7.68,11.84,3.54,8.78,lime);
 box(7.2,3.05,8.51,11.85,3.4,8.81,wall,STONE);
 // Dos pérgolas de lamas, con direcciones distintas para marcar la hora.
 function pergola(x,X,z,Z,y){
  for(let a=x+.07;a<X-.09;a+=.256)box(a,y,z,a+.09,y+.17,Z,brass,WOOD);
  box(x,y-.066,Z-.12,X,y+.28,Z+.072,steel);
  for(const a of [x,X-.127])box(a,y-.049,z,a+.127,y+.265,Z,steel);
 }
 pergola(-.25,7.34,8.02,9.93,6.44);
 pergola(3.05,9.19,14.01,16.78,3.1);
 box(7.43,3.13,8.71,9.16,3.45,14.05,steel);
 box(.025,3.43,8.04,7.4,3.51,14.01,paving,PATH);
 box(7.4,3.41,8.79,8.92,3.5,14,paving,PATH);
 // Vidrio del antepecho, pasamanos y zócalo.
 face([.03,3.51,14],[8.94,3.51,14],[8.94,4.48,14],[.03,4.48,14],0xb4bcb9,RAIL);
 face([8.94,3.51,14],[8.94,3.51,8.8],[8.94,4.48,8.8],[8.94,4.48,14],0xacb8b1,RAIL);
 box(.03,4.48,13.98,8.96,4.513,14.02,steel);
 box(8.92,4.48,8.78,8.96,4.513,14,steel);
 box(-.02,3.44,7.81,.17,4.46,14,lime);
 for(const x of [1.49,2.98,4.47,5.96,7.45,8.94])box(x,3.52,13.99,x+.014,4.482,14.01,0x989b93);
 // Plataforma, escalones y vaso frente al porche.
 box(-.53,-.24,-.62,12.6,.108,11.37,paving,PATH);
 box(-.53,-.24,11.35,8.98,.107,17.05,paving,PATH);
 box(8.48,-.24,11.33,9.17,.119,19.58,lime);
 box(11.67,-.24,11.33,12.36,.119,19.58,lime);
 box(9.17,-.24,18.83,11.67,.119,19.58,lime);
 box(9.17,-.1,11.09,11.67,.119,11.33,lime);
 box(9.17,-.23,11.33,11.67,-.077,18.83,0x91aba8);
 for(let i=0;i<3;i++)box(9.18,-.079,11.34+i*.34,11.66,.016-i*.033,11.68+i*.34,0xcad4d1);
 face([9.17,.056,11.33],[9.17,.056,18.83],[11.67,.056,18.83],[11.67,.056,11.33],0xb3c5c3,WATER);
 box(-1,-.17,16.95,8.57,-.019,17.4,edge);
 box(-1.32,-.18,17.39,8.56,-.102,17.74,edge);
 box(-120,-.74,-120,120,-.173,80,0xe1e1da,GRASS);
 furniture(m);
 garden(m,seed(1965));
 return m;
}

function furniture({box,face}){
 function chaise(x,y,z){
  const top=y+.32;
  for(const a of [x,x+.74]){
   box(a,y+.18,z,a+.039,y+.23,z+1.87,brass);
   for(const b of [z+.14,z+1.66])box(a,y,b,a+.039,top,b+.043,steel);
  }
  box(x,top-.091,z+.69,x+.78,top,z+1.86,lime);
  face([x,top+.475,z+.1],[x,top,z+.695],[x+.78,top,z+.695],[x+.78,top+.475,z+.1],lime);
  box(x+.1,top+.36,z+.111,x+.68,top+.51,z+.29,edge);
 }
 for(const x of [4.1,5.23])chaise(x,.112,14.86);
 for(const x of [1.1,2.24])chaise(x,3.52,11.5);
 box(8.98,.825,4.09,10.15,.935,7.44,brass,WOOD);
 for(let i=0;i<4;i++){
  for(const x of [8.28,10.28]){
   const z=4.28+i*.806;
   box(x,.47,z,x+.55,.56,z+.52,edge);
   for(const i of [x+.021,x+.485])for(const j of [z+.02,z+.47])box(i,.109,j,i+.034,.47,j+.032,frame);
   const a=x<9?x:x+.51;
   box(a,.545,z,a+.065,.96,z+.52,brass);
  }
 }
 for(const a of [8.99,10.06])for(const b of [4.16,7.24])box(a,.11,b,a+.09,.84,b+.09,frame);
 box(4.6,3.58,9.72,7.39,3.89,10.79,edge);
 for(let i=0;i<3;i++){
  const x=4.61+.93*i;
  box(x,3.88,9.8,x+.91,4.023,10.78,lime);
  box(x,3.96,9.72,x+.91,4.27,10.02,lime);
 }
 for(const x of [4.51,7.39])box(x,3.58,9.72,x+.09,4.156,10.79,brass);
 box(4.92,3.6,11.48,6.08,3.93,12.13,brass,WOOD);
}
