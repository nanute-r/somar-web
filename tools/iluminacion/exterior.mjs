// Exportación opcional del modelo en posición de reposo. El primer lote
// recibe iluminación. Plantas y muebles solo proyectan sombra en el atlas.
import * as T from '../../assets/vendor/three.module.min.js'
import {house} from '../../assets/villas/house.js'
import {spawnSync} from 'node:child_process'
import {writeFileSync} from 'node:fs'
import assert from 'node:assert/strict'

for(const id of process.argv.length>2?process.argv.slice(2):['4','5','8']){
 const {default:plans}=await import('../../assets/villas/'+id+'.js')
 const {group,solar,size,solid}=house(plans,id)
 group.updateMatrixWorld()
 const positions=[],normals=[],coords=[],indices=[]
 group.traverse(mesh=>{
  if(!mesh.isMesh||mesh.material.transparent||!mesh.material.colorWrite)return
  const {attributes:{position,normal,uv},index}=mesh.geometry
  const vector=new T.Vector3()
  for(let i=0;i<(mesh.isInstancedMesh?mesh.count:1);i++){
   const transform=new T.Matrix4(),base=positions.length/3
   if(mesh.isInstancedMesh)mesh.getMatrixAt(i,transform)
   transform.premultiply(mesh.matrixWorld)
   for(let j=0;j<position.count;j++){
    positions.push(...vector.fromBufferAttribute(position,j).applyMatrix4(transform).toArray())
    normals.push(normal.getX(j),normal.getY(j),normal.getZ(j))
    if(mesh===solid)coords.push(uv.getX(j)*size,uv.getY(j)*size)
    else coords.push(-1,-1)
   }
   for(let j=0;j<(index?.count??position.count);j++)indices.push(base+(index?index.getX(j):j))
  }
 })
 const input=Buffer.concat([
  new Uint32Array([size,size,positions.length/3,indices.length]),
  new Float32Array(solar.toArray()),
  ...[positions,normals,coords].map(a=>{assert(a.every(Number.isFinite));return new Float32Array(a)}),
  new Uint32Array(indices)
 ].map(a=>Buffer.from(a.buffer)))
 const light=spawnSync(process.env.BAKE||'./exterior',[],{input,maxBuffer:16000000})
 if(light.error)throw light.error
 assert.equal(light.status,0,light.stderr.toString())
 writeFileSync('assets/villas/light/'+id+'-house.webp',light.stdout)
 console.log(id,indices.length/3,'triángulos',light.stdout.length,'bytes')
}
