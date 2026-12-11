"""Three.js based visual layer for the rule-based physiological-state estimate.

The active class is supplied by recommendations.py (BPM and, when valid, RMSSD).
This is intentionally not an emotion-recognition model.
"""
from __future__ import annotations

import json
import streamlit.components.v1 as components

STATES = [
    {"key": "high_arousal", "label": "YÜKSEK UYARILMA"},
    {"key": "stress", "label": "GERGİNLİK"},
    {"key": "calm", "label": "SAKİN"},
    {"key": "balanced", "label": "DENGELİ"},
    {"key": "excited", "label": "HEYECANLI"},
    {"key": "low_energy", "label": "DÜŞÜK ENERJİ"},
]


def render_state_orbs(recommendation) -> None:
    """Render six 3D state-orbs; only the current backend result is highlighted."""
    active = recommendation.key if recommendation else ""
    payload = json.dumps({"states": STATES, "active": active}, ensure_ascii=False).replace("</", "<\\/")
    html = r'''<!doctype html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<style>
*{box-sizing:border-box}html,body{margin:0;width:100%;height:100%;background:transparent;color:#e7ebf0;font-family:Manrope,Arial,sans-serif}
.viz{width:100%;height:304px;position:relative;overflow:hidden;border:1px solid #515964;border-radius:11px;
 background:radial-gradient(ellipse at 50% 42%,rgba(89,98,111,.2),transparent 55%),linear-gradient(150deg,#15191e,#090b0e 72%,#11151a);
 box-shadow:inset 0 1px 0 #ffffff13,0 10px 28px #0007}
.viz:before{content:"";position:absolute;inset:0;pointer-events:none;opacity:.2;background:repeating-linear-gradient(0deg,transparent 0 3px,#a9b3c0 4px,transparent 5px 8px);mask-image:linear-gradient(180deg,#000,transparent 75%)}
.head{position:absolute;z-index:3;left:15px;right:15px;top:11px;display:flex;justify-content:space-between;align-items:center;color:#9da7b4;font-size:9px;letter-spacing:.2em;text-transform:uppercase}
.head b{color:#d9dee5;font-weight:500}.head .legend{display:flex;align-items:center;gap:6px}.gold-dot{width:6px;height:6px;border-radius:50%;background:#c8a76a;box-shadow:0 0 9px #c8a76a}
#orbScene{position:absolute;inset:30px 0 55px;width:100%;height:220px;display:block;z-index:1}
.labels{position:absolute;z-index:2;bottom:10px;left:10px;right:10px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:7px}
.state-label{min-height:26px;display:flex;align-items:center;justify-content:center;text-align:center;padding:4px 3px;border:1px solid #39414b;border-radius:5px;background:linear-gradient(145deg,#1c2127,#111419);color:#818b98;font-size:8px;letter-spacing:.09em;line-height:1.2;transition:.25s ease}
.state-label.active{color:#f3e2bf;border-color:#bfa16b;background:linear-gradient(145deg,#3b3020,#19150f);box-shadow:0 0 16px #a9823c25,inset 0 1px 0 #fff2}
.fallback{display:none;position:absolute;inset:36px 0 58px;grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(2,1fr);place-items:center;z-index:1}
.fallback span{width:48px;height:48px;border-radius:50%;background:radial-gradient(circle at 32% 27%,#e1d2ad,#8d7954 22%,#31343a 65%,#090b0e 100%);box-shadow:inset -5px -7px 14px #000a,0 0 16px #b99a5b30}
body.no-webgl .fallback{display:grid}body.no-webgl #orbScene{display:none}
@media(max-width:520px){.viz{height:290px}.head{font-size:8px;letter-spacing:.12em}#orbScene{height:206px}.labels{gap:4px;left:6px;right:6px}.state-label{font-size:7px;letter-spacing:.04em}}
@media(prefers-reduced-motion:reduce){.state-label{transition:none}}
</style></head><body>
<div class="viz">
 <div class="head"><span>BIOMETRIC RESPONSE / <b>STATE FIELD</b></span><span class="legend"><i class="gold-dot"></i> AKTİF EĞİLİM</span></div>
 <canvas id="orbScene" aria-label="Fizyolojik durum sınıflarını gösteren altı adet üç boyutlu küre"></canvas>
 <div class="fallback" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span><span></span></div>
 <div class="labels" id="labels"></div>
</div>
<script>
const DATA=__STATE_PAYLOAD__;
const labels=document.getElementById('labels');
DATA.states.forEach(item=>{const e=document.createElement('div');e.className='state-label'+(item.key===DATA.active?' active':'');e.textContent=item.label;labels.appendChild(e)});
(async()=>{
 try{
  const THREE=await import('https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js');
  const canvas=document.getElementById('orbScene');
  const renderer=new THREE.WebGLRenderer({canvas,alpha:true,antialias:true,powerPreference:'low-power'});
  renderer.setPixelRatio(Math.min(window.devicePixelRatio||1,1.5));
  renderer.outputColorSpace=THREE.SRGBColorSpace;renderer.toneMapping=THREE.ACESFilmicToneMapping;
  const scene=new THREE.Scene();
  const camera=new THREE.OrthographicCamera(-5,5,2.25,-2.25,.1,50);camera.position.set(0,0,14);camera.lookAt(0,0,0);
  scene.add(new THREE.HemisphereLight(0xe8eef8,0x11151d,1.4));
  const keyLight=new THREE.DirectionalLight(0xe6edf8,2.0);keyLight.position.set(-4,6,8);scene.add(keyLight);
  const warmLight=new THREE.PointLight(0xc5a56d,15,14);warmLight.position.set(4,1,5);scene.add(warmLight);
  const groups=[];
  const geometry=new THREE.SphereGeometry(.62,40,32);
  const ringGeometry=new THREE.TorusGeometry(.78,.012,8,96);
  const innerRingGeometry=new THREE.TorusGeometry(.9,.006,6,96);
  const states=DATA.states;
  const ambientParticles=[];
  states.forEach((item,index)=>{
   const active=item.key===DATA.active;
   const group=new THREE.Group();scene.add(group);
   const material=new THREE.MeshPhysicalMaterial({
    color:active?0xc7a66d:0x7d8794,metalness:active ? 0.88 : 0.76,roughness:active ? 0.22 : 0.38,
    clearcoat:.92,clearcoatRoughness:.18,emissive:active ? 0x493318 : 0x10151d,emissiveIntensity:active ? 0.48 : 0.13
   });
   const sphere=new THREE.Mesh(geometry,material);group.add(sphere);
   const ringMat=new THREE.MeshStandardMaterial({color:active?0xe3c58d:0x8b95a2,metalness:.9,roughness:.25,emissive:active?0x8a642e:0x1e2732,emissiveIntensity:active?.7:.16});
   const ring=new THREE.Mesh(ringGeometry,ringMat);ring.rotation.x=.95;ring.rotation.y=.28;group.add(ring);
   const inner=new THREE.Mesh(innerRingGeometry,ringMat.clone());inner.rotation.x=1.25;inner.rotation.y=-.55;group.add(inner);
   const count=active?34:22,positions=new Float32Array(count*3);
   for(let i=0;i<count;i++){
    const u=Math.random()*Math.PI*2,v=Math.acos(2*Math.random()-1),r=.43+Math.random()*.18;
    positions[i*3]=r*Math.sin(v)*Math.cos(u);positions[i*3+1]=r*Math.cos(v);positions[i*3+2]=r*Math.sin(v)*Math.sin(u);
   }
   const pgeo=new THREE.BufferGeometry();pgeo.setAttribute('position',new THREE.BufferAttribute(positions,3));
   const points=new THREE.Points(pgeo,new THREE.PointsMaterial({color:active?0xf1d7a4:0xb7c1ce,size:active ? 0.035 : 0.022,transparent:true,opacity:active ? 0.9 : 0.5,depthWrite:false}));group.add(points);
   const col=index%3,row=Math.floor(index/3);group.position.set((col-1)*3.0,row===0?.98:-.98,0);
   const target=active?1.04:.82;group.scale.setScalar(target);groups.push({group,ring,inner,points,active,phase:index*.8});
  });
  const starsGeo=new THREE.BufferGeometry(),starPos=[];
  for(let i=0;i<70;i++){starPos.push((Math.random()-.5)*13,(Math.random()-.5)*4.2,-1-Math.random()*3)}
  starsGeo.setAttribute('position',new THREE.Float32BufferAttribute(starPos,3));
  const stars=new THREE.Points(starsGeo,new THREE.PointsMaterial({color:0x93a3b8,size:.012,transparent:true,opacity:.4}));scene.add(stars);
  function resize(){const w=Math.max(260,canvas.clientWidth),h=Math.max(160,canvas.clientHeight),aspect=w/h,frustumH=4.5;camera.left=-frustumH*aspect/2;camera.right=frustumH*aspect/2;camera.top=frustumH/2;camera.bottom=-frustumH/2;camera.updateProjectionMatrix();renderer.setSize(w,h,false)}
  resize();const ro=new ResizeObserver(resize);ro.observe(canvas.parentElement);
  const clock=new THREE.Clock();let frame=0;
  function animate(){frame=requestAnimationFrame(animate);const t=clock.getElapsedTime();groups.forEach((o)=>{o.group.rotation.y+=o.active ? 0.006 : 0.0028;o.group.rotation.x=Math.sin(t*.32+o.phase)*.035;o.ring.rotation.z+=o.active ? 0.004 : 0.0018;o.inner.rotation.z-=.002;o.points.rotation.y-=.003;if(o.active)o.group.scale.setScalar(1.04+Math.sin(t*1.5)*.012)});stars.rotation.z=Math.sin(t*.035)*.018;renderer.render(scene,camera)}
  document.documentElement.classList.add('webgl-ready');animate();
  window.addEventListener('pagehide',()=>{cancelAnimationFrame(frame);ro.disconnect();renderer.dispose();geometry.dispose();ringGeometry.dispose();innerRingGeometry.dispose()},{once:true});
 }catch(err){document.body.classList.add('no-webgl')}
})();
</script></body></html>'''.replace("__STATE_PAYLOAD__", payload)
    components.html(html, height=306, scrolling=False)
