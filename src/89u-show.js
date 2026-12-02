
// Round 21: the new features, visible on the battlefield.
//  - Equipped artifacts orbit the castle as glowing relics in their rarity colour.
//  - The castle's flame takes the colour of its element, with a matching ring at its foot.
//  - Towers carry their workshop progress: a pad ring (bronze, silver, gold) and gold glints for stars.
//  - Picked-up materials fly to the HUD counter.
const SHOW = { gems: [], key: '', fly: [] };
const RAR_RGB = { R: [.6, 1.3, 2.6], SR: [1.8, .8, 2.6], SSR: [2.8, 2.2, .6] };
const ELEM_TINT = { fire: [1, 1, 1], ice: [.32, .62, 1.35], thunder: [.45, .45, 1.4], light: [1.1, 1.05, .8] };
let _relicGeo = null;
function relicGeo() { if (_relicGeo) return _relicGeo; const S = new Soup(); S.add(gOct(), { s: [.26, .4, .26], c: [1, 1, 1], jit: 0 }); S.cyl(.34, .04, 0, 0, 0, [.7, .7, .7], { n: 10, l: L_PLAIN, jit: 0 }); return (_relicGeo = S.build()); }
function relicsSync() {
  const key = META.D.equip.join(',') + '@' + (G.B ? G.B.seed + ':' + G.boardIndex : '');
  if (key === SHOW.key) return; SHOW.key = key;
  for (const g of SHOW.gems) R.scene.remove(g.m); SHOW.gems.length = 0;
  for (const id of META.D.equip) { const col = RAR_RGB[ARTS[id][0]], m = new THREE.Mesh(relicGeo(), new THREE.MeshBasicMaterial({ color: new THREE.Color(col[0], col[1], col[2]) })); R.scene.add(m); SHOW.gems.push({ id, m, col, flash: 0 }); }
}
// Flash a relic when its artifact does something (e.g. the wall shield).
function relicFlash(id) { const g = SHOW.gems.find(x => x.id === id); if (g) g.flash = 1; }
const towerPerks = k => perkLv(k, 0) + perkLv(k, 1) + perkLv(k, 2);
const PERK_TIER = [null, [1.6, 1, .5], [1.6, 1.7, 1.9], [2.8, 2.2, .7]];
function showTick(dt) {
  const B = G.B; if (!B) return; relicsSync();
  const b = B.beacon, n = SHOW.gems.length, on = LT.beaconOn;
  SHOW.gems.forEach((g, i) => {
    g.flash = Math.max(0, g.flash - dt * 1.5);
    const a = G.t * .8 + i / Math.max(1, n) * TAU, x = b.x + Math.cos(a) * 2.4, z = b.z + Math.sin(a) * 2.4, y = b.y + 3.7 + Math.sin(G.t * 2 + i * 2) * .25, s = 1 + g.flash * .8;
    g.m.position.set(x, y, z); g.m.rotation.y += dt * 2.2; g.m.scale.setScalar(s); g.m.visible = on > .3;
    FX.add.push(x, y, z, 1.5 * s, 1.5 * s, 0, 0, g.col[0] * .6, g.col[1] * .6, g.col[2] * .6, (.55 + g.flash) * on, 2, 0, 0, 0);
    if (rnd() < dt * 4) fxPart(x + rr(-.1, .1), y, z + rr(-.1, .1), 0, rr(-.3, .2), 0, rr(.5, .9), .04, g.col[0], g.col[1], g.col[2], { drag: .8 });
  });
  const tint = ELEM_TINT[META.D.elem] || ELEM_TINT.fire, f = B.beaconFlame;
  if (f) { f.r = tint[0]; f.g = tint[1]; f.b = tint[2]; }
  if (META.D.elem !== 'fire' && on > .3) { const c = BELEM[META.D.elem][5]; FX.add.push(b.x, b.y - 1.35, b.z, 6.4, 6.4, 0, 0, c[0] * .5, c[1] * .5, c[2] * .5, (.22 + .08 * Math.sin(G.t * 3)) * on, 4, 0, .52, 1); }
  for (const t of G.towers) {
    if (!t.alive || t.state !== 'active') continue;
    const pk = towerPerks(t.kind), tier = pk >= 13 ? 3 : pk >= 8 ? 2 : pk >= 3 ? 1 : 0, st = META.D.stars[t.kind] || 0;
    if (tier) { const c = PERK_TIER[tier]; FX.add.push(t.x, t.y + .08, t.z, 2.9, 2.9, 0, 0, c[0], c[1], c[2], .22 + .06 * Math.sin(G.t * 2 + t.idx), 4, 0, .52, 1); }
    for (let i = 0; i < st; i++) { const a = G.t * 1.1 + i / st * TAU + t.idx, top = Math.min(3.6, towerTop(t)); FX.add.push(t.x + Math.cos(a) * 1.25, t.y + top * .5 + Math.sin(G.t * 2.4 + i) * .15, t.z + Math.sin(a) * 1.25, .2, .2, 0, 0, 2.8, 2.3, .6, .9, 0, 0, 0, 0); }
  }
}
