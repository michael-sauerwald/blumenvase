---
layout: default
title: 3D-Modelle
---

# 3D-Modelle

Wähle ein Teil aus der Liste. Mit der Maus oder einem Finger drehst du es, mit dem Mausrad oder zwei Fingern zoomst du. Der Download-Link lädt die STL-Datei für Bambu Studio.

<div class="viewer">
<ul id="list">
<li data-f="models/toepfe/testzylinder_D60_H50.stl" data-wood="0">Testzylinder Ø60</li>
<li data-f="models/testplatte/testplatte_2W_3W.stl" data-wood="0">Testplatte 2 + 3 Wände</li>
<li data-f="models/testplatte/probe_vasenmodus_D75_H90.stl" data-wood="0">Probe Vasenmodus</li>
<li data-f="models/toepfe/topf_D140_H130.stl" data-wood="0">Topf Ø140 × 130</li>
<li data-f="models/toepfe/topf_D180_H220.stl" data-wood="0">Topf Ø180 × 220</li>
<li data-f="models/set/01_knollenbox_D150_H100_vase.stl" data-wood="0">Knollenbox Ø150</li>
<li data-f="models/set/02_deckel_knollenbox.stl" data-wood="0">Deckel Knollenbox</li>
<li data-f="models/set/03_einzelbecher_D75_H90_vase.stl" data-wood="0">Einzelbecher Ø75</li>
<li data-f="models/set/04_deckel_einzelbecher.stl" data-wood="0">Deckel Einzelbecher</li>
<li data-f="models/set/05_stopfen_lueftung.stl" data-wood="0">Lüftungsstopfen</li>
<li data-f="models/set/06_zwischentopf_D110_H120_vase.stl" data-wood="0">Zwischentopf Ø110</li>
<li data-f="models/set/07_moosstabfuss_D140_stab40.stl" data-wood="0">Moosstab-Fuß</li>
<li data-f="models/set/08_steckeetikett.stl" data-wood="0">Steck-Etikett</li>
<li data-f="models/set/09_blattstuetze_ast_PLAwood.stl" data-wood="1">Blattstütze (PLA Wood)</li>
<li data-f="models/set/10_knollengitter_D148.stl" data-wood="0">Knollengitter</li>
<li data-f="models/set/11_gitterfuss_25mm_6x.stl" data-wood="0">Gitterfuß</li>
<li data-f="models/set/12_giessrohr_D17_H95.stl" data-wood="0">Gießrohr</li>
<li data-f="models/set/13_topf_D240_H240_vase.stl" data-wood="0">Topf Ø240 × 240</li>
<li data-f="models/set/14_sockel_D240_PLAwood.stl" data-wood="1">Sockel Ø240 (PLA Wood)</li>
<li data-f="models/set/15_randring_D240.stl" data-wood="1">Randring Ø240</li>
<li data-f="models/moosstab/16_moosstab_kopfstueck_kurz_PLAwood.stl" data-wood="1">Moosstab Kopfstück kurz (PLA Wood)</li>
<li data-f="models/moosstab/17_moosstab_kopfstueck_lang_PLAwood.stl" data-wood="1">Moosstab Kopfstück lang (PLA Wood)</li>
<li data-f="models/moosstab/18_moosstab_verlaengerung_PLAwood.stl" data-wood="1">Moosstab Verlängerung (PLA Wood)</li>
<li data-f="models/moosstab/19_moosstabfuss_D110_stab40.stl" data-wood="0">Moosstab-Fuß klein Ø110</li>
<li data-f="models/moosstab/20_moosstab_adapter_plus50.stl" data-wood="0">Moosstab-Adapter +5 cm</li>
<li data-f="models/moosstab/20_moosstab_adapter_plus70.stl" data-wood="0">Moosstab-Adapter +7 cm</li>
<li data-f="models/moosstab/20_moosstab_adapter_plus90.stl" data-wood="0">Moosstab-Adapter +9 cm</li>
</ul>
<div id="stage3d"><div id="info"></div></div>
</div>

<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@0.160.0/examples/jsm/"}}</script>
<script type="module">
import * as THREE from 'three';
import {OrbitControls} from 'three/addons/controls/OrbitControls.js';
import {STLLoader} from 'three/addons/loaders/STLLoader.js';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
const RAW='https://raw.githubusercontent.com/michael-sauerwald/blumenvase/main/';
const el=document.getElementById('stage3d'), info=document.getElementById('info');
const r=new THREE.WebGLRenderer({antialias:true,alpha:true}); r.setPixelRatio(devicePixelRatio);
// Größe hängt nur am Container, nie an der Canvas (sonst wächst die Fläche auf dem Handy endlos), auch mit älterem CSS aus dem Cache
Object.assign(r.domElement.style,{display:'block',width:'100%',height:'100%'}); el.style.overflow='hidden';
el.parentElement.querySelectorAll(':scope>*').forEach(c=>c.style.minWidth='0');
el.appendChild(r.domElement);
r.toneMapping=THREE.ACESFilmicToneMapping;
const scene=new THREE.Scene(); scene.environment=new THREE.PMREMGenerator(r).fromScene(new RoomEnvironment(),0.04).texture;
const cam=new THREE.PerspectiveCamera(35,1,1,5000); const ctl=new OrbitControls(cam,r.domElement); ctl.enableDamping=true; ctl.autoRotate=true; ctl.autoRotateSpeed=1.2;
scene.add(new THREE.HemisphereLight(0xfff8e8,0x8a6a3f,0.8)); const d=new THREE.DirectionalLight(0xffffff,1.2); d.position.set(200,300,400); scene.add(d);
const glass=new THREE.MeshPhysicalMaterial({color:0xe8f4f8,metalness:0,roughness:0.08,transmission:0.92,thickness:1.5,ior:1.55,transparent:true,side:THREE.DoubleSide});
const wood=new THREE.MeshStandardMaterial({color:0x8a5a32,roughness:0.7});
let mesh; const loader=new STLLoader();
let fit=null;
function frame(){ // Kamera so weit zurück, dass das ganze Teil in Breite und Höhe ins Bild passt
  if(!fit) return; const v=THREE.MathUtils.degToRad(cam.fov)/2, h=Math.atan(Math.tan(v)*cam.aspect);
  const dist=fit.radius/Math.sin(Math.min(v,h))*1.15;
  ctl.target.copy(fit.center); cam.position.copy(fit.center).addScaledVector(new THREE.Vector3(1.6,1.1,1.9).normalize(),dist);
  cam.near=dist/100; cam.far=dist*10; cam.updateProjectionMatrix(); ctl.update();
}
function size(){const w=el.clientWidth,h=el.clientHeight; if(!w||!h) return; r.setSize(w,h,false); cam.aspect=w/h; cam.updateProjectionMatrix(); frame();}
new ResizeObserver(size).observe(el); size();
function load(li){
  document.querySelectorAll('#list li').forEach(x=>x.classList.toggle('on',x===li));
  info.textContent='lädt …';
  loader.load(RAW+li.dataset.f,g=>{
    if(mesh){scene.remove(mesh);mesh.geometry.dispose();}
    g.computeVertexNormals(); g.rotateX(-Math.PI/2); g.computeBoundingBox(); const b=g.boundingBox, c=new THREE.Vector3(); b.getCenter(c); g.translate(-c.x,-b.min.y,-c.z);
    mesh=new THREE.Mesh(g,li.dataset.wood==='1'?wood:glass); scene.add(mesh);
    const s=new THREE.Vector3(); b.getSize(s);
    fit={center:new THREE.Vector3(0,s.y/2,0),radius:s.length()/2}; frame();
    info.innerHTML=`${li.textContent} · ${s.x.toFixed(0)} × ${s.z.toFixed(0)} × ${s.y.toFixed(0)} mm · <a href="${RAW}${li.dataset.f}" download>STL herunterladen</a>`;
  },undefined,()=>info.textContent='Konnte das Modell nicht laden.');
}
document.querySelectorAll('#list li').forEach(li=>li.onclick=()=>load(li));
load(document.querySelector('#list li:nth-child(3)'));
(function loop(){requestAnimationFrame(loop); ctl.update(); r.render(scene,cam);})();
</script>
