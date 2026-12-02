
// The Cave of Wonders for the lucky draw: a colossal stone beast half-buried in the dunes, its maw
// glowing with treasure-light, reached by steps and watched by braziers. Built in the game's own 3D
// style; while the draw page is open the camera looks at it, and the draw ceremony plays at the mouth.
const SHRINE = { g: null, X: 150, Z: 150, eyeMat: null, fallMat: null };
function buildShrine() {
  if (SHRINE.g) return SHRINE.g;
  const S = new Soup(), rng = makeRng(2027);
  const rockD = C(0x4a3a34), rock = C(0x6a5444), rockL = C(0x8c7260), sand = C(0xc09a66), sandD = C(0x8f6a44), gold = C(0xd8a840), tooth = C(0xf2e6cc), dark = C(0x1a100c);
  const HZ = -3.2, FZ = -0.2;
  // The island of sand, with rock teeth hanging underneath.
  S.cyl(10.5, .5, 0, -.25, 0, sand, { n: 16, l: L_DIRT }); S.cyl(10.8, 1.6, 0, -1.25, 0, sandD, { n: 16, l: L_DIRT });
  for (let k = 0; k < 22; k++) { const a = k / 22 * TAU + rng() * .2, r = rng.range(2, 9.5), h = rng.range(2, 5); S.cone(rng.range(1.2, 2.4), h, Math.cos(a) * r, -2 - h / 2, Math.sin(a) * r, k % 3 ? rockD : rock, { n: 5, l: L_ROCK, r: [PI, rng() * 3, 0] }); }
  for (let k = 0; k < 9; k++) { const a = rng() * TAU, r = rng.range(5.5, 9.6); S.rock(rng.range(.9, 2.1), Math.cos(a) * r, -.05, Math.sin(a) * r, mixC(sand, sandD, rng())); }
  // Dune ridges around the back, leaving the front open.
  for (let k = 0; k < 6; k++) { const a = rng() * TAU, r = rng.range(6, 9.4), x = Math.cos(a) * r, z = Math.sin(a) * r; if (z > 1 && Math.abs(x) < 6) continue; S.rock(rng.range(1.2, 2.6), x, .05, z, mixC(sand, sandD, rng() * .7)); }
  // The head, half-buried, facing +Z: skull, face slab, mane of rock spikes.
  S.box(7.4, 5.4, 4.4, 0, 6.6, HZ, rock, { l: L_ROCK });
  S.box(5.2, 4.0, 1.0, 0, 6.4, HZ + 2.2, rock, { l: L_ROCK });
  for (let k = 0; k < 18; k++) { const a = -PI * .55 + k / 17 * PI * 1.1, x = Math.cos(a) * 4.9, y = 6.4 + Math.sin(a) * 4.3; S.cone(rng.range(.6, 1.1), rng.range(1.5, 2.6), x, y, HZ - 1.4, k % 2 ? rockD : rock, { n: 5, l: L_ROCK, r: [PI * .5, 0, a - PI * .5] }); }
  // Brow ridges, eyes' sockets, cheeks, snout and nostrils.
  for (const sx of [-1, 1]) { S.box(3.0, .85, 1.3, sx * 1.9, 7.75, FZ - .5, rockL, { l: L_ROCK, r: [0, 0, sx * .14] }); S.box(.6, .5, .6, sx * 3.2, 7.3, FZ - .9, rockD, { l: L_ROCK }); S.box(1.1, 2.2, 1.6, sx * 3.1, 5.6, FZ - .7, rock, { l: L_ROCK, r: [0, 0, sx * .1] }); }
  S.box(4.4, 1.7, 2.0, 0, 5.6, FZ + .3, rock, { l: L_ROCK });
  for (const sx of [-1, 1]) S.box(.6, .45, .4, sx * .95, 5.45, FZ + .4, dark, { l: L_PLAIN, jit: 0 });
  // The open maw: lips, dark throat, teeth top and bottom, gold piled inside.
  S.box(4.2, .65, .7, 0, 4.92, FZ + .1, rock, { l: L_ROCK });
  S.box(4.8, 1.05, 1.7, 0, 2.32, FZ - .1, rock, { l: L_ROCK });
  S.box(3.9, 2.3, 2.2, 0, 3.55, FZ - 1.35, dark, { l: L_PLAIN, jit: 0 });
  for (let k = 0; k < 5; k++) { const x = -1.6 + k * .8; S.cone(.18, .55, x, 4.5, FZ + .25, tooth, { n: 4, l: L_PLAIN, jit: 0 }); S.cone(.16, .45, x, 2.78, FZ + .2, tooth, { n: 4, l: L_PLAIN, jit: 0, r: [PI, 0, 0] }); }
  for (let k = 0; k < 16; k++) S.box(.16, .09, .16, rr(-1.5, 1.5), 2.72 + rr(0, .22), FZ - 1.5 + rr(-.4, .4), gold, { l: L_METAL, emis: .25, jit: 0, r: [0, rng() * 3, 0] });
  // Ears.
  for (const sx of [-1, 1]) { S.cone(.9, 1.5, sx * 3.3, 9.5, HZ + .3, rock, { n: 5, l: L_ROCK, r: [0, 0, sx * -.3] }); S.cone(.45, .8, sx * 3.3, 9.7, HZ + 1.0, rockD, { n: 4, l: L_ROCK, r: [0, 0, sx * -.3] }); }
  // Steps up to the mouth, and the offering altar.
  for (let k = 0; k < 4; k++) S.box(2.8, .18, .9, 0, .09, 5.4 - k * .85, sandD, { l: L_MASON });
  S.box(1.5, .6, .9, 0, .3, 3.3, rockD, { l: L_MASON }); S.box(1.2, .12, .7, 0, .66, 3.3, gold, { l: L_METAL, emis: .15 });
  // Pines all round, leaving the front open.
  for (let k = 0; k < 14; k++) { const a = rng() * TAU, r = rng.range(6.5, 9.8), x = Math.cos(a) * r, z = Math.sin(a) * r; if (z > 2.5 && Math.abs(x) < 5.5) continue; const T = new Soup(); PROP.pine(T, rng, rng.range(2.2, 3.6)); S.merge(T, { p: [x, 0, z], ry: rng() * TAU }); }
  // Braziers before the mouth.
  SHRINE.lamps = [];
  for (const sx of [-1, 1]) { const x = sx * 3.4, z = 4.6; S.box(.7, .2, .7, x, .1, z, rockD, { l: L_MASON }); S.cyl(.16, 1.1, x, .65, z, rockL, { n: 6, l: L_MASON }); S.box(.6, .5, .6, x, 1.45, z, rockL, { l: L_MASON }); S.box(.34, .26, .34, x, 1.45, z, [2.4, 1.3, .4], { l: L_PLAIN, emis: .9, jit: 0 }); S.cone(.6, .5, x, 1.95, z, rockD, { n: 4, l: L_MASON }); SHRINE.lamps.push([x, 1.45, z]); }
  const g = new THREE.Group(), m = new THREE.Mesh(S.build(), MAT.world); m.castShadow = true; m.receiveShadow = true; g.add(m);
  // Eyes and the treasure-light in the maw are separate meshes so they can pulse.
  const eye = SHRINE.eyeMat = new THREE.MeshBasicMaterial({ color: new THREE.Color(3.0, 1.8, .5) });
  for (const sx of [-1, 1]) { const e = new THREE.Mesh(new THREE.BoxGeometry(1.15, .32, .16), eye); e.position.set(sx * 1.7, 7.2, FZ - .34); e.rotation.z = sx * .1; g.add(e); }
  const fall = SHRINE.fallMat = new THREE.MeshBasicMaterial({ color: new THREE.Color(2.6, 1.5, .5), transparent: true, opacity: .6, blending: THREE.AdditiveBlending, depthWrite: false });
  { const glow = new THREE.Mesh(new THREE.PlaneGeometry(3.9, 2.35), fall); glow.position.set(0, 3.6, FZ + .04); g.add(glow); }
  g.position.set(SHRINE.X, -2.4, SHRINE.Z); g.rotation.y = CAM.yaw; g.visible = false; R.scene.add(g);
  SHRINE.g = g; SHRINE.FZ = FZ; return g;
}
