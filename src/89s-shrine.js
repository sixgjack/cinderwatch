
// The mountain god's shrine for the lucky draw (山神祈願), built in the game's own 3D style. The god is
// the mountain itself: a mossy stone giant with a carved face, a jaw that drops open when it roars, and
// two great hands cupped in front of it where the prize appears. Waterfalls run off its shoulders, a
// shrine gate and stone lanterns stand before it. While the draw page is open the camera looks at it.
//  - SHRINE.head / SHRINE.jaw / SHRINE.eyes are separate so the ceremony can move them (89t-stage.js).
//  - eyeMat, mouthMat and the waterfalls' colour take the colour of the best prize as a hint.
const SHRINE = { g: null, X: 150, Z: 150, eyeMat: null, mouthMat: null, fallU: null, head: null, jaw: null, eyes: [], lamps: [], falls: [],
  HEAD: [0, 5.1, -.9], MOUTH: [0, 6.2, 2.1], HAND: [0, 1.5, 4.2], FACE: [0, 7.6, 1.7] };
function buildShrine() {
  if (SHRINE.g) return SHRINE.g;
  const S = new Soup(), rng = makeRng(2031);
  const rockD = C(0x3f3d4c), rock = C(0x62607a), rockL = C(0x85839a), face = C(0xa29fae), snow = C(0xeef2fa), moss = C(0x4c7a34), mossD = C(0x345a26);
  const grass = C(0x3f6a2c), grassD = C(0x2c4a20), earth = C(0x4a3a2a), red = C(0xd23a24), redD = C(0x8a2018), wood = C(0x4a3020), stone = C(0x8a8478), stoneD = C(0x5a564e);
  const ivory = C(0xf0e6c8), straw = C(0xd8b66a), paper = [.96, .94, .86], dark = [.02, .015, .02], water = [.3, .55, .85], gold = C(0xd8a840);
  // ---- The island: grass top, earth rim, rock teeth hanging underneath ----
  S.cyl(11, .5, 0, -.25, 0, grass, { n: 18, l: L_DIRT }); S.cyl(11.3, 1.8, 0, -1.35, 0, earth, { n: 18, l: L_DIRT });
  for (let k = 0; k < 24; k++) { const a = k / 24 * TAU + rng() * .2, r = rng.range(2, 10), h = rng.range(2.5, 7); S.cone(rng.range(1.2, 2.4), h, Math.cos(a) * r, -2.1 - h / 2, Math.sin(a) * r, k % 3 ? rockD : rock, { n: 5, l: L_ROCK, r: [PI, rng() * 3, 0] }); }
  for (let k = 0; k < 36; k++) { const a = rng() * TAU, r = rng.range(8.6, 10.8); S.rock(rng.range(.25, .6), Math.cos(a) * r, .1, Math.sin(a) * r, mixC(rockD, rockL, rng())); }
  for (let k = 0; k < 70; k++) { const a = rng() * TAU, r = rng.range(3, 10.4), x = Math.cos(a) * r, z = Math.sin(a) * r; if (z > 3 && Math.abs(x) < 2.6) continue; S.box(.08, rng.range(.15, .4), .08, x, .14, z, mixC(grassD, moss, rng()), { l: L_PLAIN, sway: .5 }); }
  // ---- The mountain behind: a main peak with crags stacked up it, two lower peaks, snow on top ----
  const MZ = -4.8;
  S.cone(7.4, 13.5, 0, 6.2, MZ, rockD, { n: 9, l: L_ROCK });
  for (let i = 0; i < 12; i++) { const y = i * 1.05 + .2, R0 = 7 * (1 - i / 12.5), n = Math.max(3, 13 - i); for (let j = 0; j < n; j++) { const a = j / n * TAU + rng() * .4; if (Math.sin(a) > .3 && y < 10.4) continue; S.rock(rng.range(.9, 1.8) * (1 - i / 17), Math.cos(a) * R0 * rng.range(.75, 1), y, MZ + Math.sin(a) * R0 * rng.range(.75, 1), mixC(rockD, rockL, rng() * .7)); } }
  S.cone(2.5, 3, 0, 11.6, MZ, snow, { n: 9, l: L_PLAIN }); for (let k = 0; k < 8; k++) { const a = k / 8 * TAU; S.rock(.55, Math.cos(a) * 1.8, 10.5, MZ + Math.sin(a) * 1.8, snow); }
  for (const sx of [-1, 1]) {
    S.cone(3.7, 9.4, sx * 6.9, 4.4, -3.0, rockD, { n: 7, l: L_ROCK });
    for (let k = 0; k < 9; k++) { const a = rng() * TAU, y = rng.range(.3, 5.5), r = 3.5 * (1 - y / 9.4); if (Math.sin(a) > .5 && Math.abs(Math.cos(a)) < .5) continue; S.rock(rng.range(.7, 1.3), sx * 6.9 + Math.cos(a) * r, y, -3 + Math.sin(a) * r, mixC(rockD, rockL, rng() * .7)); }
    S.cone(.95, 1.5, sx * 6.9, 8.45, -3.0, snow, { n: 7, l: L_PLAIN }); for (let k = 0; k < 5; k++) { const a = k / 5 * TAU + rng(); S.rock(.42, sx * 6.9 + Math.cos(a) * .9, 7.5 - rng() * .5, -3 + Math.sin(a) * .9, snow, { sq: .6 }); }
  }
  // ---- The body: chest, shoulders with snow and pines, and the two arms reaching forward ----
  S.rock(3.7, 0, 2.9, -2.5, rock, { sq: 1.0, r: [0, .4, 0] });
  for (const sx of [-1, 1]) {
    S.rock(2.5, sx * 4.2, 5.0, -2.5, rock, { sq: .85 }); for (let k = 0; k < 4; k++) S.rock(rng.range(.55, .85), sx * (3.9 + k * .45), 6.75 - k * .12, -3.1 + (k % 2) * .5, snow, { sq: .55 }); S.rock(1.0, sx * 3.5, 6.1, -1.5, moss, { sq: .5 });
    for (let k = 0; k < 2; k++) { const T = new Soup(); PROP.pine(T, rng, rng.range(1.5, 2.1)); S.merge(T, { p: [sx * (4.2 + k * .9), 6.7 - k * .3, -2.9 - k * .4], ry: rng() * TAU }); }
    S.seg([sx * 4.9, 4.7, -1.9], [sx * 5.7, 1.4, 1.3], 1.3, 1.1, rock, { l: L_ROCK, n: 7 });
    S.rock(1.3, sx * 5.75, 1.2, 1.45, rockD, { sq: .9 }); S.rock(.8, sx * 5.4, 2.4, .9, moss, { sq: .5 });
    S.seg([sx * 5.7, 1.15, 1.5], [sx * 2.1, 1.0, 3.9], 1.05, .85, rock, { l: L_ROCK, n: 7 });
    S.rock(.6, sx * 3.9, 1.85, 2.9, moss, { sq: .45 });
    // The hand: a tilted palm, low curled fingers along the front, a thumb on the outside.
    S.box(2.3, .55, 2.3, sx * 1.15, 1.0, 4.2, rockL, { l: L_ROCK, r: [0, 0, sx * .2] });
    for (let i = 0; i < 4; i++) S.box(.5, .7, .62, sx * (.34 + i * .55), 1.22 + i * .09, 5.42 - i * .1, i % 2 ? face : rockL, { l: L_ROCK, r: [-.32, 0, sx * .12] });
    S.box(.58, 1.15, .7, sx * 2.5, 1.7, 3.9, face, { l: L_ROCK, r: [0, 0, sx * .42] });
  }
  // The offering bowl in the cupped hands.
  S.cyl(1.0, .22, 0, 1.3, 4.2, gold, { n: 12, l: L_METAL, emis: .12 }); S.cyl(.78, .06, 0, 1.43, 4.2, [1.0, .68, .24], { n: 12, l: L_PLAIN, emis: .3, jit: 0 });
  // ---- The way up: stone path, shrine gate, lanterns, cairns ----
  for (let k = 0; k < 5; k++) S.box(2.6 - (k % 2) * .2, .14, .82, rng.range(-.1, .1), .07, 6.3 + k * .92, k % 2 ? stone : stoneD, { l: L_MASON });
  const TZ = 9.3;
  for (const sx of [-1, 1]) { S.cyl(.27, 6.2, sx * 4.0, 3.1, TZ, red, { n: 8, l: L_WOOD }); S.cyl(.38, .45, sx * 4.0, .22, TZ, stoneD, { n: 8, l: L_MASON }); }
  S.box(10.2, .34, .8, 0, 6.6, TZ, wood, { l: L_WOOD }); S.box(9.5, .38, .56, 0, 6.24, TZ, red, { l: L_WOOD }); S.box(8.4, .26, .34, 0, 5.3, TZ, redD, { l: L_WOOD }); S.box(.8, .68, .16, 0, 5.77, TZ + .1, wood, { l: L_WOOD }); S.box(.56, .44, .04, 0, 5.77, TZ + .21, gold, { l: L_METAL, emis: .2 });
  // A straw rope with paper streamers hangs under the gate's beam.
  { const P = []; for (let k = 0; k <= 8; k++) { const u = k / 8; P.push([lerp(-3.8, 3.8, u), 6.0 - Math.sin(u * PI) * .3, TZ + .34]); }
    for (let k = 0; k < 8; k++) S.seg(P[k], P[k + 1], .16, .16, k % 2 ? straw : mulC(straw, .8), { l: L_CLOTH, n: 5 });
    for (const k of [1, 2, 3, 5, 6, 7]) { const p = P[k]; S.box(.24, .3, .04, p[0], p[1] - .32, p[2] + .06, paper, { l: L_CLOTH, jit: 0, sway: .5 }); S.box(.24, .3, .04, p[0] + .11, p[1] - .6, p[2] + .08, paper, { l: L_CLOTH, jit: 0, sway: .8 }); } }
  SHRINE.lamps = [];
  for (const sx of [-1, 1]) { const x = sx * 6.0, z = 7.6; S.box(.9, .25, .9, x, .12, z, stoneD, { l: L_MASON }); S.cyl(.2, 1.1, x, .8, z, stone, { n: 6, l: L_MASON }); S.box(.8, .16, .8, x, 1.42, z, stoneD, { l: L_MASON }); for (const [ax, az] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) S.box(.1, .5, .1, x + ax * .3, 1.75, z + az * .3, stone, { l: L_MASON }); S.cone(.85, .6, x, 2.3, z, stoneD, { n: 4, l: L_MASON, r: [0, PI / 4, 0] }); SHRINE.lamps.push([x, 1.62, z]); }
  for (const [x, z] of [[-8.2, 5.2], [7.9, 4.6], [-2.6, 10.0], [8.6, 2.6]]) { const T = new Soup(); PROP.cairn(T, rng); S.merge(T, { p: [x, 0, z] }); }
  // Pools under the two waterfalls.
  for (const sx of [-1, 1]) { S.cyl(1.5, .1, sx * 6.9, .06, 1.6, water, { n: 12, l: L_PLAIN, emis: .3, jit: 0 }); for (let k = 0; k < 9; k++) { const a = k / 9 * TAU; S.rock(.34, sx * 6.9 + Math.cos(a) * 1.6, .12, 1.6 + Math.sin(a) * 1.6, mixC(stoneD, rockL, rng())); } }
  // Pines round the back and sides, leaving the front open.
  for (let k = 0; k < 22; k++) { const a = rng() * TAU, r = rng.range(7.6, 10.4), x = Math.cos(a) * r, z = Math.sin(a) * r; if (z > 1.5 && Math.abs(x) < 6.2) continue; if (dist2(x, z, Math.sign(x) * 6.9, 1.6) < 4) continue; const T = new Soup(); PROP.pine(T, rng, rng.range(2.4, 4.2)); S.merge(T, { p: [x, 0, z], ry: rng() * TAU }); }
  const g = new THREE.Group(), body = new THREE.Mesh(S.build(), MAT.world); body.castShadow = true; body.receiveShadow = true; g.add(body);

  // ---- The head (its own group, so it can lift, shake and roar) ----
  const H = new Soup();
  H.ico(2.75, 0, 2.7, 0, rock, { d: 1, sc: [1.08, 1.05, .98], l: L_ROCK });
  H.box(4.1, 1.9, .8, 0, 3.55, 2.15, face, { l: L_ROCK }); H.box(3.5, 1.75, .8, 0, 1.85, 2.15, face, { l: L_ROCK });
  for (const sx of [-1, 1]) {
    H.box(2.3, .62, 1.1, sx * 1.2, 4.12, 2.55, rockD, { l: L_ROCK, r: [0, 0, sx * .22] });
    H.box(1.4, .66, .3, sx * 1.15, 3.36, 2.45, dark, { l: L_PLAIN, jit: 0, r: [0, 0, sx * .12] });
    H.rock(.72, sx * 1.8, 2.45, 2.3, rockL, { sq: .9 });
    H.rock(1.05, sx * 2.55, 3.3, .9, moss, { sq: .9 }); H.rock(.85, sx * 2.7, 2.1, 1.1, mossD, { sq: 1 }); H.rock(.7, sx * 2.5, 1.2, 1.2, moss, { sq: 1.1 });
    { const T = new Soup(); PROP.pine(T, rng, 1.7); H.merge(T, { p: [sx * 1.55, 5.1, -.7], ry: rng() * TAU }); }
  }
  H.box(.8, .8, 1.1, 0, 3.8, 2.6, rockD, { l: L_ROCK });
  H.box(.8, 1.35, .9, 0, 2.75, 2.75, rockL, { l: L_ROCK, r: [-.18, 0, 0] }); H.box(1.35, .45, .6, 0, 2.18, 2.72, rockL, { l: L_ROCK });
  H.box(3.4, .5, 1.0, 0, 1.72, 2.5, rock, { l: L_ROCK });
  for (let k = 0; k < 6; k++) H.box(.3, .36, .2, -1.05 + k * .42, 1.36, 2.82, ivory, { l: L_PLAIN, jit: 0 });
  H.box(3.0, 1.5, 1.7, 0, .85, 1.7, dark, { l: L_PLAIN, jit: 0 });
  // A crown of crags with snow, and a tiny wayside shrine on top.
  for (let k = 0; k < 7; k++) { const a = (k / 6 - .5) * 2.1, x = Math.sin(a) * 2.35, y = 2.7 + Math.cos(a) * 2.5; H.cone(rng.range(.5, .72), rng.range(1.5, 2.2), x, y + .6, .1, k % 2 ? rockD : rock, { n: 5, l: L_ROCK, r: [0, 0, -a * .8] }); }
  H.rock(1.7, 0, 5.15, -.4, snow, { sq: .32 });
  H.box(.8, .5, .7, 0, 5.75, .25, wood, { l: L_WOOD }); H.box(1.15, .14, 1.0, 0, 6.07, .25, red, { l: L_WOOD }); H.box(1.25, .1, .2, 0, 6.18, .25, redD, { l: L_WOOD }); H.box(.3, .3, .05, 0, 5.72, .62, gold, { l: L_METAL, emis: .3 });
  const head = SHRINE.head = new THREE.Group(), hm = new THREE.Mesh(H.build(), MAT.world); hm.castShadow = true; hm.receiveShadow = true; head.add(hm);
  head.position.set(SHRINE.HEAD[0], SHRINE.HEAD[1], SHRINE.HEAD[2]); g.add(head);
  // Eyes: glowing slits that open wide for the ceremony.
  const eye = SHRINE.eyeMat = new THREE.MeshBasicMaterial({ color: new THREE.Color(2.4, 1.4, .4) });
  for (const sx of [-1, 1]) { const e = new THREE.Mesh(new THREE.BoxGeometry(1.12, .46, .14), eye); e.position.set(sx * 1.15, 3.36, 2.62); e.rotation.z = sx * .12; head.add(e); SHRINE.eyes.push(e); }
  // The light inside the mouth.
  const mm = SHRINE.mouthMat = new THREE.MeshBasicMaterial({ color: new THREE.Color(2.4, 1.3, .4), transparent: true, opacity: .0, blending: THREE.AdditiveBlending, depthWrite: false });
  { const p = new THREE.Mesh(new THREE.PlaneGeometry(3.0, 1.5), mm); p.position.set(0, .85, 2.56); head.add(p); }
  // The lower jaw, hinged at the back of the mouth: slab, chin, teeth, two tusks, a beard of moss.
  const J = new Soup();
  J.box(3.4, .75, 2.6, 0, -.45, 1.2, rock, { l: L_ROCK }); J.rock(.95, 0, -1.0, 1.9, rockL, { sq: .8 });
  for (let k = 0; k < 5; k++) J.box(.3, .34, .2, -.84 + k * .42, .06, 2.4, ivory, { l: L_PLAIN, jit: 0 });
  for (const sx of [-1, 1]) J.cone(.28, 1.25, sx * 1.48, .5, 2.55, ivory, { n: 5, l: L_PLAIN, jit: 0, r: [0, 0, sx * -.1] });
  for (let k = 0; k < 9; k++) { const x = -1.4 + k * .35, h = 1.1 + Math.sin(k * 1.9) * .35 + (k === 4 ? .6 : 0); J.box(.24, h, .16, x, -1.1 - h / 2, 2.1 + (k % 2) * .12, k % 2 ? moss : mossD, { l: L_CLOTH, sway: .35 }); }
  const jaw = SHRINE.jaw = new THREE.Group(), jm = new THREE.Mesh(J.build(), MAT.world); jm.castShadow = true; jm.receiveShadow = true; jaw.add(jm); jaw.position.set(0, 1.25, .6); head.add(jaw);

  // ---- Waterfalls off the two lower peaks (their own shader, so the colour can change) ----
  const fu = SHRINE.fallU = { uTime: SH.uTime, uCol: { value: new THREE.Vector3(.55, .8, 1.25) }, uA: { value: .85 } };
  const fmat = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, uniforms: fu,
    vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
    fragmentShader: `precision highp float; varying vec2 vUv; uniform float uTime; uniform vec3 uCol; uniform float uA;
float h(float p){ return fract(sin(p * 127.1) * 43758.5453); }
void main(){
  float s = floor(vUv.x * 9.0), k = h(s + 1.0), y = floor(vUv.y * 40.0) / 40.0;
  float flow = fract(y * (1.4 + k) + uTime * (.7 + k * .7) + k * 7.0), a = smoothstep(0.0, .3, flow) * smoothstep(1.0, .45, flow);
  float edge = smoothstep(0.0, .16, vUv.x) * smoothstep(1.0, .84, vUv.x), foam = step(.82, k) * a;
  gl_FragColor = vec4(uCol * (.5 + .6 * a + .9 * foam), uA * edge * (.5 + .5 * a));
}` });
  for (const sx of [-1, 1]) { const f = new THREE.Mesh(new THREE.PlaneGeometry(1.5, 6.4), fmat); f.position.set(sx * 6.9, 3.0, .12); f.rotation.x = -.36; f.renderOrder = 2; g.add(f); SHRINE.falls.push([sx * 6.9, .2, 1.3]); }
  g.position.set(SHRINE.X, -2.4, SHRINE.Z); g.rotation.y = CAM.yaw; g.visible = false; R.scene.add(g);
  SHRINE.g = g; return g;
}
