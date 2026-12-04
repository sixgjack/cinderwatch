// Two-land boards: two complete lands, each a full one-land board (36 x 36, its own rock sides, road,
// stream, pads and props), side by side along x with open air between them, joined by one long bridge.
// Land 1 (x -42..-6) has the cave on its far edge and its road leaves by the edge facing land 2; land 2
// (x 6..42) is laid out exactly like a one-land board whose road comes in from the bridge instead of a cave.

// Land 1's road: from the cave edge (x = -18, local) to the edge facing land 2 (x = +18) at height ze.
function tryRoadOut(rng, ze, plan = roadPlan(0)) {
  const zc = rng.range(-6.5, 9);
  const way = [[-17.6, zc], [-12.0, zc]], endA = [12.0, ze], endB = [17.6, ze];
  let cur = way[1], dir = 0;
  const nMid = rng.int(plan.nMid[0], plan.nMid[1]);
  const clearOf = (p, upto) => { for (let i = 0; i < upto; i++) if (segDist(p[0], p[1], way[i][0], way[i][1], way[i + 1][0], way[i + 1][1]) < 6.2) return false; return true; };
  for (let k = 0; k < nMid; k++) {
    let ok = false;
    for (let t = 0; t < 30 && !ok; t++) {
      const a = dir + rng.range(-2.3, 2.3), len = rng.range(5.5, 11.5);
      const p = [cur[0] + Math.cos(a) * len, cur[1] + Math.sin(a) * len];
      if (p[0] < -10.5 || p[0] > 10.5 || p[1] < -6.5 || p[1] > 14.2) continue;
      if (p[0] + p[1] > 24) continue;
      if (p[0] > 5 && Math.abs(p[1] - ze) < 5.5) continue;
      if (!clearOf(p, way.length - 2)) continue;
      let bad = false;
      for (let i = 0; i < way.length - 2 && !bad; i++) {
        if (segInter(cur, p, way[i], way[i + 1]) >= 0) bad = true;
        for (let u = 0.25; u <= 1 && !bad; u += 0.25) if (segDist(cur[0] + (p[0] - cur[0]) * u, cur[1] + (p[1] - cur[1]) * u, way[i][0], way[i][1], way[i + 1][0], way[i + 1][1]) < 5.6) bad = true;
      }
      if (bad) continue;
      way.push(p); dir = Math.atan2(p[1] - cur[1], p[0] - cur[0]); cur = p; ok = true;
    }
    if (!ok) return null;
  }
  way.push(endA, endB);
  let poly = relax(catmull(way, PATH_STEP), 10);
  poly = resample(poly, PATH_STEP);
  poly[poly.length - 1] = [17.6, ze];
  const n = poly.length, L = (n - 1) * PATH_STEP;
  if (L < plan.Lmin || L > plan.Lmax) return null;
  const gap = Math.round(10 / PATH_STEP);
  for (let i = 0; i < n; i++) {
    const [x, z] = poly[i], s = i * PATH_STEP;
    if (z > 15.3 || z < -11.6 || x + z > 26) return null;
    if (s > 7 && x < -12.2) return null;
    if (s < L - 7 && x > 12.2) return null;
    if (s > 7 && z < -9.2) return null;
    for (let j = i + gap; j < n; j += 2) if (Math.hypot(poly[j][0] - x, poly[j][1] - z) < 6.0) return null;
    if (i >= 4 && i < n - 4) {
      const a = Math.atan2(poly[i][1] - poly[i - 4][1], poly[i][0] - poly[i - 4][0]), b = Math.atan2(poly[i + 4][1] - poly[i][1], poly[i + 4][0] - poly[i][0]);
      if (Math.abs(angDiff(a, b)) > 0.62) return null;
    }
  }
  return { poly, L, zc, kx: 99, way };
}

function genLayoutOut(seed, ze, floor = 0) {
  const rng = makeRng(seed * 7919 + 17), plan = Object.assign(roadPlan(floor, true), { Lmin: Math.min(roadPlan(floor).Lmin, 66) });
  let best = null, roads = 0;
  for (let attempt = 0; attempt < 4000; attempt++) {
    const road = tryRoadOut(rng, ze, plan); if (!road) continue;
    const stream = tryStream(rng, road, plan.cross); if (!stream) continue;
    if (stream.pts.some(p => p[0] > 12 && Math.abs(p[1] - ze) < 6)) continue;
    const pads = choosePads(rng, road, stream, plan.pads, (x, z) => x < 13.6 || Math.abs(z - ze) > 4.6); if (!pads) continue;
    roads++;
    let turn = 0; const pp = road.poly;
    for (let i = 6; i < pp.length - 6; i += 3) turn += Math.abs(angDiff(Math.atan2(pp[i][1] - pp[i - 3][1], pp[i][0] - pp[i - 3][0]), Math.atan2(pp[i + 3][1] - pp[i][1], pp[i + 3][0] - pp[i][0])));
    const score = Math.min(road.L, plan.cap) * 0.55 + turn * 3.2 + pads.length * 2 + rng() * 5;
    if (!best || score > best.score) best = { road, stream, pads, score };
    if ((attempt > 500 || roads >= 12) && best) break;
  }
  if (!best) return null;
  return { pts: best.road.poly, L: best.road.L, cave: { x: -14.6, z: best.road.zc }, stream: best.stream.pts, cross: best.stream.cross, crosses: best.stream.crosses, streamFront: best.stream.front, pads: best.pads };
}

// Which land a point belongs to (0: x < 0), and its position on that land as on a one-land board.
const duoOff = x => x < 0 ? [-DUO_O, DUO_Z] : [DUO_O, -DUO_Z];
function duoLand(x, z) { const o = duoOff(x); return Math.abs(z - o[1]) <= 18 && Math.abs(x - o[0]) <= 18; }
function duoD(x, z) { const o = duoOff(x), dx = Math.abs(x - o[0]) - 18, dz = Math.abs(z - o[1]) - 18; return Math.hypot(Math.max(dx, 0), Math.max(dz, 0)) + Math.min(Math.max(dx, dz), 0); }

function genDuo(seed, floor = 0) {
  // Land 2 is a one-land layout whose road comes in at its left edge (z = zc); land 1's road leaves its
  // right edge at ze, and the lands are set 2 * OZ apart in z so the bridge between the two is straight.
  const O = DUO_O; let L2 = null;
  L2 = genLayout(seed * 3 + 1, floor, true);
  if (!L2) return null;
  const OZ = L2.cave.z >= 3.5 ? 6 : 0, ze = L2.cave.z - 2 * OZ; setBoardSize(true, OZ);
  const L1 = genLayoutOut(seed * 3 + 2, ze, floor); if (!L1) return null;
  const sh = (P, dx, dz) => P.map(p => [p[0] + dx, p[1] + dz]);
  const pts = resample(sh(L1.pts, -O, OZ).concat(sh(L2.pts, O, -OZ)), PATH_STEP);
  pts[pts.length - 1] = [L2.kx + O, -11.4 - OZ];
  const n = pts.length, L = (n - 1) * PATH_STEP, s2 = L1.L + 2 * (O - 17.6);
  let i0 = -1, i1 = -1; for (let i = 0; i < n; i++) if (!duoLand(pts[i][0], pts[i][1])) { if (i0 < 0) i0 = i; i1 = i; }
  const mvCross = (c, dx, dz, ds) => Object.assign({}, c, { x: c.x + dx, z: c.z + dz, s: c.s + ds, j: Math.round((c.s + ds) / PATH_STEP) });
  const streams = [{ pts: sh(L1.stream, -O, OZ), cross: mvCross(L1.cross, -O, OZ, 0), crosses: L1.crosses.map(c => mvCross(c, -O, OZ, 0)), front: L1.streamFront, off: [-O, OZ] }, { pts: sh(L2.stream, O, -OZ), crosses: L2.crosses.map(c => mvCross(c, O, -OZ, s2)), cross: mvCross(L2.cross, O, -OZ, s2), front: L2.streamFront, off: [O, -OZ] }];
  const pads = L1.pads.map(p => Object.assign({}, p, { x: p.x - O, z: p.z + OZ, land: 0 })).concat(L2.pads.map(p => Object.assign({}, p, { x: p.x + O, z: p.z - OZ, s: p.s + s2, land: 1 })));
  return {
    seed, pts, L, cave: { x: L1.cave.x - O, z: L1.cave.z + OZ }, gate: { x: L2.kx + O, z: -11.4 - OZ }, kx: L2.kx + O,
    stream: streams[0].pts, cross: streams[0].cross, streamFront: streams[0].front, streams, pads, mirrored: false,
    duo: { O, OZ, i0, i1, zb: ze + OZ, L1: L1.L, s2, kxL: [99, L2.kx], zcL: [L1.cave.z, L2.cave.z] },
  };
}
