// Showroom 3D Ruglech : une maison modèle (inspirée du logo) qui se construit au défilement.
import * as THREE from 'three';
import { RoomEnvironment } from './RoomEnvironment.js';

const $ = s => document.querySelector(s);
const stage = $('#stage'), canvas = $('#c'), section = $('#showroom');
const hero = $('#hero'), hint = $('#hint'), bar = $('#bar'), barI = bar.firstElementChild;
const steps = [...document.querySelectorAll('.step')];
const hots = [...document.querySelectorAll('.hot')];
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const smooth = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); };
const easeOut = t => 1 - Math.pow(1 - t, 3);
const mobile = matchMedia('(max-width:700px)').matches;

// Révélations des sections (GSAP)
if (window.gsap && window.ScrollTrigger && !matchMedia('(prefers-reduced-motion:reduce)').matches) {
  gsap.registerPlugin(ScrollTrigger);
  ScrollTrigger.batch('.rv', { start: 'top 88%', once: true,
    onEnter: els => gsap.from(els, { y: 40, opacity: 0, duration: .8, stagger: .12, ease: 'power3.out' }) });
}

let renderer;
try {
  renderer = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' });
} catch (e) {
  stage.style.background = 'url(img/villa-1.webp) center/cover';
  throw e;
}
renderer.setPixelRatio(Math.min(devicePixelRatio, mobile ? 1.5 : 1.75));
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.05;

const scene = new THREE.Scene();
const DAY = new THREE.Color('#eef2f7'), NIGHT = new THREE.Color('#0a1430');
scene.background = DAY.clone();
scene.fog = new THREE.Fog(DAY.clone(), 45, 95);
const pmrem = new THREE.PMREMGenerator(renderer);
scene.environment = pmrem.fromScene(new RoomEnvironment(), .04).texture;
scene.environmentIntensity = .7;

const camera = new THREE.PerspectiveCamera(35, 1, .1, 200);

// Lumières
const hemi = new THREE.HemisphereLight('#ffffff', '#b8c4d2', 1.1);
scene.add(hemi);
const sun = new THREE.DirectionalLight('#fff4e2', 2.4);
sun.position.set(14, 22, 12);
sun.castShadow = true;
sun.shadow.mapSize.set(mobile ? 1024 : 2048, mobile ? 1024 : 2048);
Object.assign(sun.shadow.camera, { left: -18, right: 18, top: 18, bottom: -18, near: 1, far: 60 });
sun.shadow.bias = -.0004; sun.shadow.normalBias = .03;
scene.add(sun);
const inside = new THREE.PointLight('#ffb763', 0, 14, 2);
inside.position.set(2, 2.4, 0);
const inside2 = new THREE.PointLight('#ffb763', 0, 12, 2);
inside2.position.set(2, 5.8, 0);

// Textures procédurales
function tex(w, h, draw, rep = [1, 1]) {
  const c = document.createElement('canvas'); c.width = w; c.height = h;
  draw(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...rep);
  t.anisotropy = 4; return t;
}
const woodTex = tex(512, 64, (g, w, h) => {
  for (let x = 0; x < w; x += 8) {
    const l = 38 + Math.random() * 12;
    g.fillStyle = `hsl(${22 + Math.random() * 6},62%,${l}%)`; g.fillRect(x, 0, 6, h);
    g.fillStyle = '#3a1d0a'; g.fillRect(x + 6, 0, 2, h);
  }
});
const greenTex = tex(256, 256, (g, w, h) => {
  g.fillStyle = '#2f7d2c'; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 2600; i++) {
    g.fillStyle = `hsl(${95 + Math.random() * 35},${45 + Math.random() * 25}%,${22 + Math.random() * 28}%)`;
    g.beginPath(); g.arc(Math.random() * w, Math.random() * h, 2 + Math.random() * 4, 0, 7); g.fill();
  }
}, [2, 2]);

// Matériaux
const M = {
  concrete: new THREE.MeshStandardMaterial({ color: '#d2d1cb', roughness: .92 }),
  paving: new THREE.MeshStandardMaterial({ color: '#e4e2dc', roughness: .85 }),
  plaster: new THREE.MeshStandardMaterial({ color: '#ecebe7', roughness: .9, emissive: '#ffb763', emissiveIntensity: 0 }),
  slate: new THREE.MeshStandardMaterial({ color: '#2e3540', roughness: .45, metalness: .25 }),
  frame: new THREE.MeshStandardMaterial({ color: '#1d2229', roughness: .5, metalness: .4 }),
  glass: new THREE.MeshStandardMaterial({ color: '#9cc0e6', roughness: .04, metalness: .6, transparent: true, opacity: .5, emissive: '#ffbf72', emissiveIntensity: 0 }),
  wood: new THREE.MeshStandardMaterial({ map: woodTex, roughness: .7 }),
  green: new THREE.MeshStandardMaterial({ map: greenTex, roughness: 1 }),
  leaf: new THREE.MeshStandardMaterial({ color: '#4c9a3c', roughness: .9, flatShading: true }),
  leaf2: new THREE.MeshStandardMaterial({ color: '#3a8233', roughness: .9, flatShading: true }),
  trunk: new THREE.MeshStandardMaterial({ color: '#6b4a2f', roughness: 1 }),
  lawn: new THREE.MeshStandardMaterial({ color: '#86bd5f', roughness: 1 }),
  lamp: new THREE.MeshStandardMaterial({ color: '#fff3d6', emissive: '#ffe1a8', emissiveIntensity: .3 }),
};

const house = new THREE.Group();
scene.add(house);

// Sol + quadrillage de plan
const ground = new THREE.Mesh(new THREE.CircleGeometry(60, 64), new THREE.MeshStandardMaterial({ color: '#e6eaef', roughness: 1 }));
ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; scene.add(ground);
const grid = new THREE.GridHelper(44, 44, '#0b4fae', '#0b4fae');
grid.material.transparent = true; grid.material.opacity = .22; grid.position.y = .01; scene.add(grid);

// Pièces de la maison : chaque pièce a une étape, un mode d'apparition et son tracé bleu.
const parts = [];
const counts = [0, 0, 0, 0, 0];
function add(geo, mat, x, y, z, stage, mode = 'grow', opt = {}) {
  const m = new THREE.Mesh(geo, mat);
  m.position.set(x, y, z);
  if (opt.ry) m.rotation.y = opt.ry;
  m.castShadow = opt.cast !== false && mat !== M.glass;
  m.receiveShadow = true;
  house.add(m);
  let wire = null;
  if (opt.wire !== false) {
    wire = new THREE.LineSegments(new THREE.EdgesGeometry(geo, 25),
      new THREE.LineBasicMaterial({ color: '#0b4fae', transparent: true, opacity: .85, depthWrite: false }));
    wire.position.copy(m.position); wire.rotation.copy(m.rotation); house.add(wire);
  }
  parts.push({ m, wire, stage, mode, k: counts[stage]++, y: y, s: m.scale.clone() });
  return m;
}
const box = (w, h, d) => new THREE.BoxGeometry(w, h, d).translate(0, h / 2, 0);

// Étape 0 : fondations
add(box(13, .4, 9), M.concrete, .5, 0, 0, 0);
add(box(7.5, .22, 3.2), M.paving, 2.8, 0, 5.9, 0);
for (let i = 0; i < 4; i++) add(box(1.3, .12, .8), M.paving, -3.6, 0, 5.2 + i * 1.25, 0);

// Étape 1 : structure
for (const [x, z] of [[-1.7, 3.2], [1.6, 3.2], [4.8, 3.2], [-5.6, 3.2], [-5.6, -3.6], [.5, -3.6], [6.6, -3.6], [6.6, 3.2]])
  add(box(.32, 3.3, .32), M.slate, x, .4, z, 1);
add(box(12.4, .45, 8.6), M.slate, .8, 3.7, .2, 1, 'drop');

// Étape 2 : murs
add(box(12, 3.3, .3), M.plaster, .5, .4, -3.7, 2);
add(box(.3, 3.3, 7), M.plaster, -5.75, .4, -.2, 2);
add(box(3.8, 3.3, .35), M.green, -3.8, .4, 3.4, 2);
add(box(11, 2.9, .3), M.plaster, 1.3, 4.15, -3.4, 2);
add(box(.3, 2.9, 6.6), M.slate, -4.1, 4.15, -.2, 2);
add(box(.3, 2.9, 6.6), M.slate, 6.7, 4.15, -.2, 2);
add(box(3.5, 2.9, .3), M.slate, -2.4, 4.15, 3.0, 2);

// Étape 3 : vitrages + toiture
add(box(8.4, 3.3, .08), M.glass, 2.4, .4, 3.25, 3, 'grow', { wire: false });
add(box(.08, 3.3, 6.6), M.glass, 6.6, .4, -.2, 3, 'grow', { wire: false });
add(box(6, 2.9, .08), M.glass, 3.6, 4.15, 3.0, 3, 'grow', { wire: false });
for (const x of [-.1, 2.4, 4.3]) add(box(.07, 3.3, .1), M.frame, x, .4, 3.27, 3, 'grow', { wire: false });
for (const x of [1.6, 3.6, 5.6]) add(box(.07, 2.9, .1), M.frame, x, 4.15, 3.02, 3, 'grow', { wire: false });
add(box(14.6, .55, 10.2), M.slate, 1.3, 7.05, .35, 3, 'drop');

// Étape 4 : finitions et extérieurs
add(box(9.2, 1.0, .26), M.wood, 3.4, 3.55, 4.62, 4);
const lamps = [];
const disc = new THREE.CircleGeometry(.16, 20).rotateX(Math.PI / 2);
for (const x of [-.6, 1.6, 3.8, 6.0]) lamps.push(add(disc, M.lamp, x, 3.68, 3.95, 4, 'pop', { wire: false, cast: false }));
for (const x of [-3.5, -.5, 2.5, 5.5]) lamps.push(add(disc, M.lamp, x, 7.03, 4.6, 4, 'pop', { wire: false, cast: false }));
const lawn = add(new THREE.BoxGeometry(34, .06, 24).translate(0, .03, 0), M.lawn, 0, 0, 1, 4, 'grow', { wire: false, cast: false });
lawn.renderOrder = -1;
function tree(x, z, s) {
  add(new THREE.CylinderGeometry(.14 * s, .2 * s, 2.6 * s, 8).translate(0, 1.3 * s, 0), M.trunk, x, 0, z, 4, 'grow', { wire: false });
  const ico = new THREE.IcosahedronGeometry(1, 1);
  [[0, 3.1, 0, 1.4], [.8, 2.6, .3, 1], [-.7, 2.7, -.2, 1.05], [.1, 3.8, .2, 1]].forEach(([dx, dy, dz, r], i) =>
    add(ico.clone().scale(r * s, r * s * .9, r * s).translate(0, 0, 0), i % 2 ? M.leaf2 : M.leaf, x + dx * s, dy * s, z + dz * s, 4, 'pop', { wire: false }));
}
tree(-10.5, -.5, 1.15); tree(10.5, -2.5, 1.3); tree(-8, -5, .9);
const bush = new THREE.SphereGeometry(.5, 10, 8).scale(1, .7, 1);
for (let i = 0; i < 7; i++) add(bush, i % 2 ? M.leaf : M.leaf2, -8 + i * .85, .3, 4.9 + (i % 2) * .2, 4, 'pop', { wire: false });
for (let i = 0; i < 6; i++) add(bush, i % 2 ? M.leaf2 : M.leaf, 8.2 + (i % 2) * .3, .3, 3.5 - i * .9, 4, 'pop', { wire: false });

house.position.x = -.8;

// Chronologie du défilement
const S = [[.08, .22], [.22, .36], [.36, .50], [.50, .64], [.64, .78]];
function build(p) {
  for (const o of parts) {
    const [a, b] = S[o.stage];
    const st = clamp((p - a) / (b - a));
    const n = counts[o.stage];
    const start = n > 1 ? (o.k / (n - 1)) * .45 : 0;
    const t = clamp((st - start) / .55), e = easeOut(t);
    o.m.visible = t > 0;
    if (o.mode === 'grow') o.m.scale.y = Math.max(e, .001);
    else if (o.mode === 'drop') o.m.position.y = o.y + (1 - e) * 6;
    else if (o.mode === 'pop') o.m.scale.setScalar(Math.max(easeOutBack(t), .001));
    if (o.wire) o.wire.material.opacity = .85 * (1 - e) * (o.stage === 0 && p < .02 ? 1 : 1);
  }
  grid.material.opacity = .22 * (1 - smooth(.6, .8, p));
}
function easeOutBack(t) { const c = 1.6; return 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2); }

const tmp = new THREE.Color();
function night(n) {
  scene.background.copy(DAY).lerp(NIGHT, n);
  scene.fog.color.copy(scene.background);
  hemi.intensity = 1.1 - .9 * n;
  sun.intensity = 2.4 - 2.15 * n;
  sun.color.copy(tmp.set('#fff4e2').lerp(new THREE.Color('#8fa6d8'), n));
  scene.environmentIntensity = .7 - .55 * n;
  M.glass.emissiveIntensity = 1.1 * n;
  M.glass.opacity = .5 + .3 * n;
  M.plaster.emissiveIntensity = .22 * n;
  M.lamp.emissiveIntensity = .3 + 4 * n;
  inside.intensity = 40 * n; inside2.intensity = 30 * n;
  stage.classList.toggle('night', n > .5);
}
house.add(inside, inside2);

// Caméra : images clés le long du défilement
const K = [
  [0, [17, 15, 25], [1, 2.8, 0]],
  [.3, [21, 9, 17], [1, 2.6, 0]],
  [.6, [6, 8.5, 30], [1, 3.4, 0]],
  [.86, [-19, 6.5, 25], [1, 3.4, 0]],
  [1, [-16, 4.6, 22], [1, 3.6, 0]],
].map(([p, a, b]) => [p, new THREE.Vector3(...a), new THREE.Vector3(...b)]);
const cp = new THREE.Vector3(), ct = new THREE.Vector3();
function cam(p) {
  let i = 0; while (i < K.length - 2 && p > K[i + 1][0]) i++;
  const [p0, a0, b0] = K[i], [p1, a1, b1] = K[i + 1];
  const t = smooth(p0, p1, p);
  cp.lerpVectors(a0, a1, t); ct.lerpVectors(b0, b1, t);
  const asp = camera.aspect;
  const k = asp < 1 ? 1 + (1 - asp) * 2.1 : asp < 1.3 ? 1.15 : 1;
  cp.sub(ct).multiplyScalar(k).add(ct);
  camera.position.copy(cp); camera.lookAt(ct);
}

// Dimensions + décalage de cadrage (maison à droite sur ordinateur, plus bas sur mobile)
let W = 1, H = 1;
function resize() {
  W = stage.clientWidth; H = stage.clientHeight;
  renderer.setSize(W, H, false);
  camera.aspect = W / H;
  camera.updateProjectionMatrix();
}
function frame(p) {
  const heroK = 1 - smooth(.0, .1, p);
  if (W / H >= 1) camera.setViewOffset(W, H, -W * (.12 + .06 * heroK), 0, W, H);
  else camera.setViewOffset(W, H, 0, H * (.13 - .25 * heroK), W, H);
}
addEventListener('resize', resize);
resize();

// Glisser pour tourner
let yaw = 0, yawT = 0, drag = null;
canvas.addEventListener('pointerdown', e => { drag = { x: e.clientX, y0: yawT }; });
addEventListener('pointermove', e => { if (drag) yawT = clamp(drag.y0 + (e.clientX - drag.x) * .006, -1.1, 1.1); });
addEventListener('pointerup', () => { drag = null; });
canvas.addEventListener('pointercancel', () => { drag = null; });

// Points d'intérêt
const HP = { roof: [7.6, 7.3, 5.2], wood: [6.2, 4.05, 4.8], glass: [2.4, 2.2, 3.35], green: [-3.8, 2.4, 3.6] };
const v = new THREE.Vector3();
for (const h of hots) h.querySelector('button').addEventListener('click', () => {
  const was = h.classList.contains('open'); hots.forEach(x => x.classList.remove('open')); if (!was) h.classList.add('open');
});
function placeHots(p) {
  const on = p > .86;
  for (const h of hots) {
    v.set(...HP[h.dataset.p]); house.localToWorld(v); v.project(camera);
    const vis = on && v.z < 1 && Math.abs(v.x) < .95 && Math.abs(v.y) < .9;
    h.classList.toggle('on', vis);
    if (!vis) h.classList.remove('open');
    h.style.left = ((v.x + 1) / 2 * W) + 'px'; h.style.top = ((1 - v.y) / 2 * H) + 'px';
  }
}

// Interface : texte d'accueil, cartes d'étapes, barre
let shown = -2;
function ui(p) {
  const hk = 1 - smooth(.02, .08, p);
  hero.style.opacity = hk; hero.style.transform = `translateY(${(1 - hk) * -30}px)`;
  hero.style.visibility = hk < .01 ? 'hidden' : 'visible';
  hint.style.opacity = 1 - smooth(0, .03, p);
  bar.style.opacity = p > .07 && p < .995 ? 1 : 0;
  barI.style.width = (clamp((p - .08) / .84) * 100) + '%';
  const idx = p < .09 ? -1 : p >= .8 ? 5 : Math.min(4, Math.floor((p - .08) / .14));
  if (idx !== shown) { steps.forEach((s, i) => s.classList.toggle('on', i === idx)); shown = idx; }
}

// Lien « Voir les étapes » : saute au début de la construction
document.querySelector('a[href="#etapes"]').addEventListener('click', e => {
  e.preventDefault();
  const top = section.offsetTop + (section.offsetHeight - innerHeight) * .12;
  scrollTo({ top, behavior: 'smooth' });
});

function progress() {
  const r = section.getBoundingClientRect();
  return clamp(-r.top / (r.height - innerHeight));
}

let p = progress(), active = true, last = performance.now();
new IntersectionObserver(([e]) => { active = e.isIntersecting; if (active) { last = performance.now(); requestAnimationFrame(loop); } }).observe(section);
function loop(now) {
  if (!active) return;
  const dt = Math.min(.05, (now - last) / 1000); last = now;
  const target = progress();
  p += (target - p) * Math.min(1, dt * 7);
  if (Math.abs(target - p) < 1e-4) p = target;
  yaw += (yawT - yaw) * Math.min(1, dt * 6);
  if (!drag) yawT *= 1 - Math.min(1, dt * .25);
  house.rotation.y = yaw + Math.sin(now / 1000 * .25) * .06 + (p < .08 ? (now / 1000) * 0 : 0);
  build(p);
  night(smooth(.8, .92, p));
  cam(p); frame(p);
  ui(p); placeHots(p);
  renderer.render(scene, camera);
  requestAnimationFrame(loop);
}
requestAnimationFrame(loop);
