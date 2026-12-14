// Utilidad de autor para los nueve mapas de luz. Independiente de build.py.
import {buildFloor} from '../../assets/villas/model.js'
import {spawnSync} from 'node:child_process'
import {writeFileSync} from 'node:fs'
import assert from 'node:assert/strict'

for(const villa of ['5','4','8']){
 const {default:plans}=await import('../../assets/villas/'+villa+'.js')
 for(const level of [1,2,0]){
  const name=villa+'-'+level
  if(process.argv.length>2&&!process.argv.slice(2).includes(name))continue
  const {mesh}=buildFloor(plans[level],level,villa)
  const {attributes:{position,normal},index}=mesh.geometry
  const frame=mesh.material.uniforms.frame.value.toArray()
  const solar=villa==='8'?[.84,.92,.6]:villa==='5'?[.74,.82,-1]:[.92,.91,-.52]
  for(const attr of [position,normal])assert(attr.array.every(Number.isFinite))
  const input=Buffer.concat([
   new Uint32Array([position.count,index.count]),
   new Float32Array([...frame,...solar,level]),
   position.array,normal.array,new Uint32Array(index.array)
  ].map(a=>Buffer.from(a.buffer)))
  const light=spawnSync(process.env.BAKE||'./bake',[],{input,maxBuffer:5000000})
  if(light.error)throw light.error
  assert.equal(light.status,0,light.stderr.toString())
  writeFileSync('assets/villas/light/'+name+'.webp',light.stdout)
  console.log(name,position.count,'vértices',index.count/3,'triángulos',light.stdout.length,'bytes')
 }
}
