
// The mountain shrine for the lucky draw, built in the game's own 3D style: a floating island far from
// the battlefield with a craggy peak whose face is a mountain god (brows, glowing eyes, a waterfall
// beard), a shrine gate, stone lanterns and pines. While the draw page is open the camera looks at it.
const SHRINE = { g: null, X: 150, Z: 150, eyeMat: null, fallMat: null };
function buildShrine() {
  if (SHRINE.g) return SHRINE.g;
  const S = new Soup(), rng = makeRng(2027);
  const rockD = C(0x3e3846), rock = C(0x5c5464), rockL = C(0x7c7488), snow = C(0xe8eef8), grass = C(0x3c5a2c), grassD = C(0x2c4422), earth = C(0x4a3a2a);
  const red = C(0xd03222), redD = C(0x7a1a14), wood = C(0x4a3020), stone = C(0x8a8478), stoneD = C(0x5a564e), water = [.35, .62, .9];
  // The island: grass top, earth rim and rock teeth hanging underneath.
  S.cyl(10.5, .5, 0, -.25, 0, grass, { n: 16, l: L_DIRT }); S.cyl(10.8, 1.6, 0, -1.25, 0, earth, { n: 16, l: L_DIRT });
  for (let k = 0; k < 22; k++) { const a = k / 22 * TAU + rng() * .2, r = rng.range(2, 9.5), h = rng.range(2.5, 7); S.cone(rng.range(1.2, 2.4), h, Math.cos(a) * r, -2 - h / 2, Math.sin(a) * r, k % 3 ? rockD : rock, { n: 5, l: L_ROCK, r: [PI, rng() * 3, 0] }); }
  for (let k = 0; k < 40; k++) { const a = rng() * TAU, r = rng.range(8, 10.4); S.rock(rng.range(.25, .6), Math.cos(a) * r, .1, Math.sin(a) * r, mixC(rockD, rock, rng())); }
  for (let k = 0; k < 60; k++) { const a = rng() * TAU, r = rng.range(3, 10); S.box(.08, rng.range(.15, .35), .08, Math.cos(a) * r, .12, Math.sin(a) * r, grassD, { l: L_PLAIN }); }
  // The peak: a rock core with crags stacked up its sides, and snow on top.
  const MZ = -3.2;
  S.cone(6.8, 12, 0, 5.6, MZ, rockD, { n: 9, l: L_ROCK });
  for (let i = 0; i < 11; i++) { const y = i * 1.05 + .2, R0 = 6.3 * (1 - i / 11.5), n = Math.max(3, 12 - i); for (let j = 0; j < n; j++) { const a = j / n * TAU + rng() * .4; if (Math.sin(a) > .55 && y > 3 && y < 8.5) continue; S.rock(rng.range(.9, 1.7) * (1 - i / 16), Math.cos(a) * R0 * rng.range(.75, 1), y, MZ + Math.sin(a) * R0 * rng.range(.75, 1), mixC(rockD, rockL, rng() * .8)); } }
  S.cone(2.3, 2.6, 0, 10.6, MZ, snow, { n: 9, l: L_PLAIN }); for (let k = 0; k < 8; k++) { const a = k / 8 * TAU; S.rock(.5, Math.cos(a) * 1.6, 9.6, MZ + Math.sin(a) * 1.6, snow); }
  // The face, on the side that looks at the camera.
  const FZ = MZ + 3.55;
  for (const sx of [-1, 1]) {
    S.box(1.9, .42, .7, sx * 1.15, 6.75, FZ - .05, rockD, { l: L_ROCK, r: [0, 0, sx * .38] });
    S.box(1.15, .6, .4, sx * 1.12, 6.12, FZ, [.03, .02, .03], { l: L_PLAIN });
    S.rock(.55, sx * 1.9, 5.2, FZ - .2, rock);
  }
  S.box(.62, 1.4, .7, 0, 5.35, FZ + .1, rock, { l: L_ROCK, r: [-.22, 0, 0] });
  S.box(2.1, .34, .4, 0, 4.25, FZ + .2, [.03, .02, .03], { l: L_PLAIN }); S.box(2.4, .2, .5, 0, 4.48, FZ + .15, rockD, { l: L_ROCK });
  S.cyl(1.9, .12, 0, .06, FZ + 1.3, water, { n: 14, l: L_PLAIN, emis: .25, jit: 0 }); for (let k = 0; k < 10; k++) { const a = k / 10 * TAU; S.rock(.32, Math.cos(a) * 2, .12, FZ + 1.3 + Math.sin(a) * 2, stoneD); }
  // Steps, altar and the shrine gate.
  for (let k = 0; k < 4; k++) S.box(2.2, .16, .7, 0, .08 + k * .0, 3.4 - k * .75 + FZ * 0 + 1.2, stone, { l: L_MASON });
  S.box(1.4, .6, .8, 0, .3, 2.7, stoneD, { l: L_MASON }); S.cyl(.32, .2, 0, .7, 2.7, [2.4, 1.6, .5], { n: 10, l: L_PLAIN, emis: 1, jit: 0 });
  const TZ = 6.2;
  for (const sx of [-1, 1]) S.cyl(.2, 3.4, sx * 1.8, 1.7, TZ, red, { n: 8, l: L_WOOD });
  S.box(5.4, .28, .55, 0, 3.75, TZ, wood, { l: L_WOOD }); S.box(4.9, .3, .42, 0, 3.45, TZ, red, { l: L_WOOD }); S.box(4.1, .2, .26, 0, 2.75, TZ, redD, { l: L_WOOD }); S.box(.6, .75, .12, 0, 3.05, TZ + .2, wood, { l: L_WOOD });
  for (let k = 0; k < 5; k++) S.box(.06, .4 + (k % 2) * .15, .06, -1.2 + k * .6, 2.45, TZ + .15, [.95, .92, .8], { l: L_CLOTH });
  // Stone lanterns.
  SHRINE.lamps = [];
  for (const sx of [-1, 1]) { const x = sx * 3.2, z = 4.4; S.box(.8, .25, .8, x, .12, z, stoneD, { l: L_MASON }); S.cyl(.18, 1, x, .75, z, stone, { n: 6, l: L_MASON }); S.box(.7, .55, .7, x, 1.5, z, stone, { l: L_MASON }); S.box(.42, .32, .42, x, 1.5, z, [2.6, 1.8, .6], { l: L_PLAIN, emis: 1, jit: 0 }); S.cone(.7, .55, x, 2.05, z, stoneD, { n: 4, l: L_MASON }); SHRINE.lamps.push([x, 1.5, z]); }
  // Pines all round, leaving the front open.
  for (let k = 0; k < 26; k++) { const a = rng() * TAU, r = rng.range(6.5, 9.8), x = Math.cos(a) * r, z = Math.sin(a) * r; if (z > 2.5 && Math.abs(x) < 5) continue; const T = new Soup(); PROP.pine(T, rng, rng.range(2.4, 4.4)); S.merge(T, { p: [x, 0, z], ry: rng() * TAU }); }
  const g = new THREE.Group(), m = new THREE.Mesh(S.build(), MAT.world); m.castShadow = true; m.receiveShadow = true; g.add(m);
  // Eyes and the waterfall beard are their own meshes so they can glow and shimmer.
  const eye = SHRINE.eyeMat = new THREE.MeshBasicMaterial({ color: new THREE.Color(2.2, 1.2, .4) });
  for (const sx of [-1, 1]) { const e = new THREE.Mesh(new THREE.BoxGeometry(.78, .24, .12), eye); e.position.set(sx * 1.12, 6.1, FZ + .22); g.add(e); }
  const fall = SHRINE.fallMat = new THREE.MeshBasicMaterial({ color: new THREE.Color(.7, .95, 1.4), transparent: true, opacity: .55, blending: THREE.AdditiveBlending, depthWrite: false });
  for (let k = 0; k < 5; k++) { const f = new THREE.Mesh(new THREE.BoxGeometry(.28, 4.1, .05), fall); f.position.set(-.6 + k * .3, 2.15, FZ + .38 + k % 2 * .04); g.add(f); }
  g.position.set(SHRINE.X, -2.4, SHRINE.Z); g.rotation.y = CAM.yaw; g.visible = false; R.scene.add(g);
  SHRINE.g = g; SHRINE.FZ = FZ; return g;
}
