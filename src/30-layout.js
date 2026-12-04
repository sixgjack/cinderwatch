
const CHUNK = 6, CELL = 0.5, ROAD_HALF = 1.25, PATH_STEP = 0.3;
// Board half-size and chunk grid. One-land boards are 36 x 36 (BH 18). Two-land boards are two full-size
// 36 x 36 lands side by side on screen: land 1 (the cave's) centred at (-27, DUO_Z), land 2 (the castle's)
// at (27, -DUO_Z) (DUO_Z 6, or 0 when the bridge cannot line up otherwise), with 18 of open air between
// them, on a 90 x 90 grid (BH 45) whose chunks line up with both lands' edges. ESX / ESZ are how far the cave
// edge (x = -18 on a one-land board) and the castle edge (z = -18) moved, so cave and castle keep their places.
let BH = 18, NCH = 6, ESX = 0, ESZ = 0;
const DUO_O = 27; let DUO_Z = 6;
function setBoardSize(duo, oz) { BH = duo ? 45 : 18; NCH = 2 * BH / CHUNK; ESX = duo ? DUO_O : 0; if (oz !== undefined) DUO_Z = oz; ESZ = duo ? DUO_Z : 0; }

function segDist(px, pz, ax, az, bx, bz) {
  const dx = bx - ax, dz = bz - az, l2 = dx * dx + dz * dz;
  let t = l2 > 0 ? ((px - ax) * dx + (pz - az) * dz) / l2 : 0; t = sat(t);
  const cx = ax + dx * t, cz = az + dz * t;
  return Math.hypot(px - cx, pz - cz);
}
function segInter(a, b, c, d) {
  const r0 = b[0] - a[0], r1 = b[1] - a[1], s0 = d[0] - c[0], s1 = d[1] - c[1], den = r0 * s1 - r1 * s0;
  if (Math.abs(den) < 1e-9) return -1;
  const t = ((c[0] - a[0]) * s1 - (c[1] - a[1]) * s0) / den, u = ((c[0] - a[0]) * r1 - (c[1] - a[1]) * r0) / den;
  return (t >= 0 && t <= 1 && u >= 0 && u <= 1) ? t : -1;
}
function catmull(pts, step) {
  const raw = [];
  for (let i = 0; i < pts.length - 1; i++) {
    const p0 = pts[Math.max(0, i - 1)], p1 = pts[i], p2 = pts[i + 1], p3 = pts[Math.min(pts.length - 1, i + 2)];
    for (let k = 0; k < 24; k++) {
      const t = k / 24, t2 = t * t, t3 = t2 * t;
      const f = (a, b, c, d) => 0.5 * ((2 * b) + (-a + c) * t + (2 * a - 5 * b + 4 * c - d) * t2 + (-a + 3 * b - 3 * c + d) * t3);
      raw.push([f(p0[0], p1[0], p2[0], p3[0]), f(p0[1], p1[1], p2[1], p3[1])]);
    }
  }
  raw.push(pts[pts.length - 1].slice());
  return resample(raw, step);
}
function resample(raw, step) {
  const out = [raw[0].slice()]; let acc = 0;
  for (let i = 1; i < raw.length; i++) {
    let ax = raw[i - 1][0], az = raw[i - 1][1]; const bx = raw[i][0], bz = raw[i][1];
    let seg = Math.hypot(bx - ax, bz - az);
    while (acc + seg >= step) {
      const t = (step - acc) / seg; ax = ax + (bx - ax) * t; az = az + (bz - az) * t; out.push([ax, az]);
      seg = Math.hypot(bx - ax, bz - az); acc = 0;
    }
    acc += seg;
  }
  const l = raw[raw.length - 1], o = out[out.length - 1];
  if (Math.hypot(l[0] - o[0], l[1] - o[1]) > step * 0.4) out.push(l.slice());
  return out;
}
function relax(poly, iters) {
  for (let k = 0; k < iters; k++) for (let i = 1; i < poly.length - 1; i++) {
    poly[i][0] = poly[i][0] * 0.5 + (poly[i - 1][0] + poly[i + 1][0]) * 0.25;
    poly[i][1] = poly[i][1] * 0.5 + (poly[i - 1][1] + poly[i + 1][1]) * 0.25;
  }
  return poly;
}
function polyMinDist(poly, x, z, i0 = 0, i1 = poly.length - 1) {
  let best = 1e9, bi = 0;
  for (let i = i0; i < i1; i++) { const d = segDist(x, z, poly[i][0], poly[i][1], poly[i + 1][0], poly[i + 1][1]); if (d < best) { best = d; bi = i; } }
  return [best, bi];
}

// How long and winding a road is on a given floor (0-based): floor 1 as before; from floor 6 the road may
// switch back in parallel lanes and the stream may cross it twice; the length target grows to about 1.5x
// by floor 13, inside the same 36 x 36 land, and there are more pads.
function roadPlan(floor = 0, duo = false) {
  const e = clamp(floor || 0, 0, 12);
  return { nMid: [4, 7 + (e >= 4 ? 1 : 0)], Lmin: 58 + 1.6 * e, Lmax: 92 + 3.4 * e, cap: 80 + 2.2 * e, pads: duo ? 9 + Math.floor(e / 3) : 10 + Math.floor(e / 2), serp: e < 4 ? 0 : e < 8 ? .3 : 1, wide: e < 8 ? 0 : e < 11 ? .45 : .9, cross: e < 6 ? 1 : e < 10 ? 2 : 3 };
}
function tryRoad(rng, plan = roadPlan(0)) {
  const zc = rng.range(plan.zcMin || -6.5, 9), kx = rng.range(0.5, 10.5);
  const way = [[-17.6, zc], [-12.0, zc]];
  const endA = [kx, -6.2], endB = [kx, -11.4];
  let cur = way[1], dir = 0;
  const nMid = rng.int(plan.nMid[0], plan.nMid[1]);
  const clearOf = (p, upto) => { for (let i = 0; i < upto; i++) if (segDist(p[0], p[1], way[i][0], way[i][1], way[i + 1][0], way[i + 1][1]) < 6.2) return false; return true; };
  for (let k = 0; k < nMid; k++) {
    let ok = false;
    for (let t = 0; t < 30 && !ok; t++) {
      const a = dir + rng.range(-2.3, 2.3), len = rng.range(5.5, 11.5);
      const p = [cur[0] + Math.cos(a) * len, cur[1] + Math.sin(a) * len];
      if (p[0] < -10.5 || p[0] > 14.2 || p[1] < -6.5 || p[1] > 14.2) continue;
      if (p[0] + p[1] > 24) continue;
      if (Math.abs(p[0] - kx) < 6.5 && p[1] < -4) continue;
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
  return checkRoad(way, plan, zc, kx);
}
// Smooth the waypoints into the road and check it: inside the land, clear of the cave and castle edges,
// never closer than 6 to another stretch of itself, and no sharp kinks.
function checkRoad(way, plan, zc, kx) {
  let poly = relax(catmull(way, PATH_STEP), 10);
  poly = resample(poly, PATH_STEP);
  poly[poly.length - 1] = [kx, -11.4];
  const n = poly.length, L = (n - 1) * PATH_STEP;
  if (L < plan.Lmin || L > plan.Lmax) return null;
  const gap = Math.round(10 / PATH_STEP);
  for (let i = 0; i < n; i++) {
    const [x, z] = poly[i], s = i * PATH_STEP;
    if (x > 15.3 || z > 15.3 || z < -11.6 || x + z > 26) return null;
    if (s > 7 && x < -12.2) return null;
    if (s < L - 5.5 && Math.abs(x - kx) < 5.6 && z < -8.6) return null;
    if (s > 7 && s < L - 6 && (z < -9.2)) return null;
    for (let j = i + gap; j < n; j += 2) if (Math.hypot(poly[j][0] - x, poly[j][1] - z) < 6.0) return null;
    if (i >= 4 && i < n - 4) {
      const a = Math.atan2(poly[i][1] - poly[i - 4][1], poly[i][0] - poly[i - 4][0]), b = Math.atan2(poly[i + 4][1] - poly[i][1], poly[i + 4][0] - poly[i][0]);
      if (Math.abs(angDiff(a, b)) > 0.62) return null;
    }
  }
  return { poly, L, zc, kx, way };
}

// Later floors: a switchback road. It leaves the cave, runs up and down in 2-4 parallel lanes (about 6.4
// apart, with a little wobble) and climbs the last lane to the castle.
function tryRoadSerp(rng, plan) {
  const wide = rng() < (plan.wide || 0), kx = wide ? rng.range(9.9, 12.4) : rng.range(7, 12.4), x0 = wide ? rng.range(-10.4, -9.6) : rng.range(-10.4, -9), nL = Math.max(2, Math.floor((kx - x0) / 6.35) + 1), sp = (kx - x0) / (nL - 1);
  const top = rng.range(-5.4, -4.2), bot = Math.min(rng.range(11.5, 13.6), 23.5 - x0 - (nL - 1) * sp), up = k => (nL - 1 - k) % 2 === 0;
  if (!up(0) && plan.zcMin > 2.5) return null;
  const zc = up(0) ? rng.range(5, 9) : rng.range(-5.5, 2.5);
  const way = [[-17.6, zc], [-12.0, zc]];
  for (let k = 0; k < nL; k++) {
    const x = x0 + k * sp, z0 = k ? (up(k) ? bot : top) : zc, z1 = up(k) ? (k === nL - 1 ? -6.2 : top) : bot;
    if (k === 0) way.push([x - .6, z0 + (z1 - z0) * .12]);
    const segs = Math.max(1, Math.round(Math.abs(z1 - z0) / 6));
    for (let q = 1; q < segs; q++) way.push([x + (k ? rng.range(-.7, .7) : rng.range(0, .7)), z0 + (z1 - z0) * q / segs]);
    if (k === nL - 1) { way.push([kx, -6.2], [kx, -11.4]); break; }
    way.push([x, z1]);
    const xm = x + sp / 2; way.push([xm, z1 + (up(k) ? -2.6 : 2.6)]);
    way[way.length - 1][1] = clamp(way[way.length - 1][1], -8.4, 15);
    way.push([x + sp, z1]);
  }
  return checkRoad(way, plan, zc, kx);
}

function tryStream(rng, road, maxCross = 1) {
  const { poly, L, kx } = road;
  for (let t = 0; t < 60; t++) {
    const sx = rng.range(-10, 12), sz = rng.range(-12.5, 2);
    if (Math.abs(sx - kx) < 7 && sz < -7) continue;
    if (polyMinDist(poly, sx, sz)[0] < 3.6) continue;
    const front = rng.chance(0.6);
    const ex = front ? rng.range(-13, 13) : 18.6, ez = front ? 18.6 : rng.range(-7, 13);
    const mx = (sx + ex) / 2 + rng.range(-5, 5), mz = (sz + ez) / 2 + rng.range(-5, 5);
    const raw = [];
    for (let k = 0; k <= 40; k++) { const u = k / 40, a = (1 - u) * (1 - u), b = 2 * u * (1 - u), c = u * u; raw.push([a * sx + b * mx + c * ex, a * sz + b * mz + c * ez]); }
    const sp = resample(raw, 0.5);
    if (sp.length < 20) continue;
    const crosses = []; let bad = false;
    for (let i = 0; i < sp.length - 1 && !bad; i++) {
      for (let j = 0; j < poly.length - 1; j++) {
        const tt = segInter(sp[i], sp[i + 1], poly[j], poly[j + 1]);
        if (tt >= 0) {
          if (crosses.length >= maxCross) { bad = true; break; }
          const sa = Math.atan2(sp[i + 1][1] - sp[i][1], sp[i + 1][0] - sp[i][0]), ra = Math.atan2(poly[j + 1][1] - poly[j][1], poly[j + 1][0] - poly[j][0]);
          let rel = Math.abs(angDiff(sa, ra)); if (rel > HPI) rel = PI - rel;
          crosses.push({ i, j, s: j * PATH_STEP, x: sp[i][0] + (sp[i + 1][0] - sp[i][0]) * tt, z: sp[i][1] + (sp[i + 1][1] - sp[i][1]) * tt, rel, ra });
        }
      }
    }
    if (bad || !crosses.length) continue;
    if (crosses.some(c => c.rel < 1.0 || c.s < 9 || c.s > L - 9)) continue;
    if (crosses.some((c, k) => k && Math.abs(c.s - crosses[k - 1].s) < 9)) continue;
    const cross = crosses[0];
    for (let i = 0; i < sp.length && !bad; i++) {
      const [x, z] = sp[i];
      if (crosses.every(c => Math.hypot(x - c.x, z - c.z) > 3.4) && polyMinDist(poly, x, z)[0] < 3.3) bad = true;
      if (Math.abs(x - kx) < 6.2 && z < -9) bad = true;
      if (x < -12.8) bad = true;
    }
    if (bad) continue;
    return { pts: sp, cross, crosses, src: [sx, sz], front };
  }
  return null;
}

// Tower pads. Candidates sit 3.1 from the road's middle (within reach of the shortest-range towers, the
// guard post at 3.4), on either side, off the cave, the castle, the stream and other stretches of road.
// They are then chosen greedily for coverage at archer range (6.2): each pick is the candidate that adds
// the most road not yet covered (then road covered only once), with bends and the castle approach
// weighted up, keeping pads at least 4.8 apart (so no splash reaches three). `keep(x, z)` can veto spots.
const PAD_OFF = ROAD_HALF + 1.85, PAD_SEP = 4.8, PAD_REACH = 6.2;
function choosePads(rng, road, stream, count = 11, keep = null) {
  const { poly, L, kx } = road, n = poly.length, cand = [];
  const SI = []; for (let i = 8; i < n; i += 2) SI.push(i);
  const w = SI.map(i => {
    let t = 0; if (i >= 6 && i < n - 6) { const a = Math.atan2(poly[i][1] - poly[i - 6][1], poly[i][0] - poly[i - 6][0]), b = Math.atan2(poly[i + 6][1] - poly[i][1], poly[i + 6][0] - poly[i][0]); t = Math.abs(angDiff(a, b)); }
    return 1 + (t > .5 ? 1.5 : 0) + (i * PATH_STEP > L - 9 ? 2 : 0);
  });
  for (let s = 6.5; s < L - 2; s += 0.6) {
    const i = Math.round(s / PATH_STEP), a = poly[Math.max(0, i - 2)], b = poly[Math.min(n - 1, i + 2)];
    const tx = b[0] - a[0], tz = b[1] - a[1], tl = Math.hypot(tx, tz) || 1, nx = -tz / tl, nz = tx / tl;
    for (const side of [-1, 1]) {
      const x = poly[i][0] + nx * PAD_OFF * side, z = poly[i][1] + nz * PAD_OFF * side;
      if (Math.abs(x) > 18 - 2.4 || Math.abs(z) > 18 - 2.4 || x < (road.bridgeIn ? -14.2 : -11.2)) continue;
      if (Math.abs(x - kx) < 6.4 && z < -9.6) continue;
      if (z < -12.6 || x + z < -21) continue;
      if (keep && !keep(x, z)) continue;
      if (polyMinDist(poly, x, z)[0] < PAD_OFF - 0.25) continue;
      if (stream && polyMinDist(stream.pts, x, z)[0] < 2.9) continue;
      // Clear of the small stream bridge (about 7.2 long and 4 wide along the road where it crosses).
      if (stream && (stream.crosses || [stream.cross]).some(c => { const q0 = poly[Math.max(0, c.j - 3)], q1 = poly[Math.min(n - 1, c.j + 3)], tl = Math.hypot(q1[0] - q0[0], q1[1] - q0[1]) || 1, ux = (q1[0] - q0[0]) / tl, uz = (q1[1] - q0[1]) / tl, dx = x - c.x, dz = z - c.z;
        return Math.hypot(Math.max(Math.abs(dx * ux + dz * uz) - 3.7, 0), Math.max(Math.abs(-dx * uz + dz * ux) - 2.05, 0)) < 1.8; })) continue;
      const cov = []; for (let k = 0; k < SI.length; k++) { const q = poly[SI[k]]; if (dist2(x, z, q[0], q[1]) < PAD_REACH * PAD_REACH) cov.push(k); }
      cand.push({ x, z, s, side, cov: cov.length * PATH_STEP * 2, ck: cov, jit: rng() * .3 });
    }
  }
  if (cand.length < 8) return null;
  const hit = new Uint8Array(SI.length), pads = [];
  const far = c => pads.every(p => dist2(p.x, p.z, c.x, c.z) > PAD_SEP * PAD_SEP);
  while (pads.length < count) {
    let best = null, bg = 0;
    for (const c of cand) {
      if (!far(c)) continue;
      let g = c.jit; for (const k of c.ck) g += w[k] * (hit[k] === 0 ? 1 : hit[k] === 1 ? .55 : .06);
      if (g > bg) { bg = g; best = c; }
    }
    if (!best) break;
    pads.push(best); for (const k of best.ck) hit[k]++;
  }
  if (pads.length < Math.max(8, count - 2)) return null;
  // No long stretch of road out of every pad's reach.
  let run = 0; for (let k = 0; k < SI.length; k++) { run = hit[k] ? 0 : run + 2 * PATH_STEP; if (run > 6.5) return null; }
  pads.sort((p, q) => p.s - q.s);
  return pads.map(p => ({ x: p.x, z: p.z, s: p.s, side: p.side, cov: p.cov }));
}

function genLayout(seed, floor = 0, duo = false) {
  const rng = makeRng(seed * 7919 + 13), plan = roadPlan(floor, duo);
  if (duo) plan.zcMin = 3.5;
  let best = null, roads = 0;
  for (let attempt = 0; attempt < 4000; attempt++) {
    const road = rng() < plan.serp ? tryRoadSerp(rng, plan) : tryRoad(rng, plan); if (!road) continue;
    if (duo) road.bridgeIn = true;
    const stream = tryStream(rng, road, plan.cross); if (!stream) continue;
    const pads = choosePads(rng, road, stream, plan.pads); if (!pads) continue;
    roads++;
    let minx = 99, maxx = -99, minz = 99, maxz = -99;
    for (const p of road.poly) { minx = Math.min(minx, p[0]); maxx = Math.max(maxx, p[0]); minz = Math.min(minz, p[1]); maxz = Math.max(maxz, p[1]); }
    let turn = 0; const pp = road.poly;
    for (let i = 6; i < pp.length - 6; i += 3) turn += Math.abs(angDiff(Math.atan2(pp[i][1] - pp[i - 3][1], pp[i][0] - pp[i - 3][0]), Math.atan2(pp[i + 3][1] - pp[i][1], pp[i + 3][0] - pp[i][0])));
    const score = Math.min(road.L, plan.cap) * 0.55 + turn * 3.2 + pads.length * 2 + (maxx - Math.max(minx, -12)) * 0.3 + (maxz - minz) * 0.3 + rng() * 5;
    if (!best || score > best.score) best = { road, stream, pads, score, turn };
    if ((attempt > 700 || roads >= (plan.serp >= 1 ? 10 : 24)) && best) break;
  }
  if (!best) return null;
  const { road, stream, pads } = best;
  return {
    seed, pts: road.poly, L: road.L, cave: { x: -14.6, z: road.zc }, gate: { x: road.kx, z: -11.4 }, kx: road.kx,
    stream: stream.pts, cross: stream.cross, crosses: stream.crosses, streamFront: stream.front, pads, mirrored: false,
  };
}
