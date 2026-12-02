
// Achievements (成就). Earned only in learning runs, kept on this device. Some are read straight from
// progress (right answers, floors, codex); others count events the game reports with ACH.add(key, n).
const ACH = (() => {
  const KEY = 'cinderwatch.ach.v1';
  const D = { got: {}, n: {} };
  try { const j = JSON.parse(localStorage.getItem(KEY) || 'null'); if (j) { if (j.got) D.got = j.got; if (j.n) D.n = j.n; } } catch (e) {}
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(D)); } catch (e) {} };
  const st = () => QZ.stats(), cnt = k => D.n[k] || 0;
  // [id, icon, zh name, en name, zh how, en how, test, progress [now, goal] or null]
  const LIST = [
    ['first', 'star', '初試啼聲', 'First answer', '答對第一題。', 'Get your first question right.', () => st().right >= 1, () => [st().right, 1]],
    ['right50', 'star', '學有所成', 'Getting there', '累計答對 50 題。', 'Get 50 questions right in all.', () => st().right >= 50, () => [st().right, 50]],
    ['right200', 'star', '博學之士', 'Scholar', '累計答對 200 題。', 'Get 200 questions right in all.', () => st().right >= 200, () => [st().right, 200]],
    ['streak10', 'flame', '十連勝', 'Ten in a row', '連續答對 10 題。', 'Get 10 right in a row.', () => st().bestStreak >= 10, () => [st().bestStreak, 10]],
    ['streak25', 'flame', '勢如破竹', 'Unstoppable', '連續答對 25 題。', 'Get 25 right in a row.', () => st().bestStreak >= 25, () => [st().bestStreak, 25]],
    ['clean20', 'star', '零失誤', 'Flawless', '一局之內答對 20 題，一題都沒有答錯。', 'Get 20 right in one run without a single miss.', () => QZ.run && QZ.run.right >= 20 && QZ.run.asked === QZ.run.right, null],
    ['topics', 'star', '全科通才', 'All-rounder', '每個課題都答對至少 5 題。', 'Get at least 5 right in every topic.', () => QZ.topicRight().every(([, n]) => n >= 5), () => { const t = QZ.topicRight(); return [t.filter(([, n]) => n >= 5).length, t.length]; }],
    ['floor2', 'banner', '初入地城', 'Into the dark', '到達第 2 層。', 'Reach floor 2.', () => st().bestFloor >= 2, () => [st().bestFloor, 2]],
    ['floor5', 'banner', '深入險境', 'Deep delver', '到達第 5 層。', 'Reach floor 5.', () => st().bestFloor >= 5, () => [st().bestFloor, 5]],
    ['floor8', 'banner', '地城之底', 'The bottom', '到達第 8 層。', 'Reach floor 8.', () => st().bestFloor >= 8, () => [st().bestFloor, 8]],
    ['boss', 'skull', '首領剋星', 'Boss breaker', '打倒一個首領。', 'Defeat a boss.', () => cnt('boss') >= 1, () => [cnt('boss'), 1]],
    ['boss5', 'skull', '屠魔者', 'Monster slayer', '打倒 5 個首領。', 'Defeat 5 bosses.', () => cnt('boss') >= 5, () => [cnt('boss'), 5]],
    ['imp', 'skull', '驅魔師', 'Pest control', '打下一隻正在干擾塔的搗蛋小鬼。', 'Shoot down an imp while it is jamming a tower.', () => cnt('imp') >= 1, null],
    ['maxlvl', 'upgrade', '登峰造極', 'Peak', '把一座塔升到第 6 級。', 'Upgrade a tower to level 6.', () => cnt('max') >= 1, null],
    ['repair', 'upgrade', '妙手回春', 'Mender', '修理一座受損的塔。', 'Repair a damaged tower.', () => cnt('repair') >= 1, null],
    ['builder', 'guard', '建築大師', 'Master builder', '每一種塔都建造過一次。', 'Build every kind of tower once.', () => ALL_KINDS.every(k => CODEX.builds(k) > 0), () => [ALL_KINDS.filter(k => CODEX.builds(k) > 0).length, ALL_KINDS.length]],
    ['codex', 'helm', '圖鑑收藏家', 'Collector', '圖鑑解鎖一半。', 'Unlock half of the codex.', () => { const [a, b] = CODEX.count(); return a * 2 >= b; }, () => { const [a, b] = CODEX.count(); return [a, Math.ceil(b / 2)]; }],
    ['meteor', 'meteor', '天降神罰', 'Skyfall', '一顆隕石擊倒 5 隻怪物。', 'Defeat 5 monsters with one meteor.', () => cnt('meteor') >= 5, () => [cnt('meteor'), 5]],
    ['alchemy', 'alchemy', '點石成金', "Philosopher's gold", '煉金工坊累計煉出 500 金幣。', 'Brew 500 gold with alchemy works.', () => cnt('alchemy') >= 500, () => [cnt('alchemy'), 500]],
    ['chem', 'flame', '元素大師', 'Elementalist', '觸發 50 次元素反應。', 'Set off 50 elemental reactions.', () => cnt('react') >= 50, () => [cnt('react'), 50]],
    ['ult', 'star', '絕技', 'Ultimate', '發動第 6 級塔的絕技。', 'Fire a level-6 ultimate.', () => cnt('ult') >= 1, null],
    ['weak', 'skull', '一針見血', 'Weak spot', '暴露首領的弱點。', "Expose a boss's weak point.", () => cnt('weak') >= 1, null],
    ['thief', 'coin', '捉賊', 'Thief catcher', '抓住一隻金鼠。', 'Catch a gold thief.', () => cnt('thief') >= 1, null],
    ['engineer', 'upgrade', '機關師', 'Engineer', '開動地圖機關 10 次（烽燈、抽水機、閘門）。', 'Work map machines 10 times (lamps, pumps, gates).', () => cnt('lamp') + cnt('pump') + cnt('gate') >= 10, () => [cnt('lamp') + cnt('pump') + cnt('gate'), 10]],
    ['rich', 'coin', '富甲一方', 'Treasury', '手上同時有 1500 金幣。', 'Hold 1500 gold at once.', () => QZ.on && G.gold >= 1500, null],
  ];
  const fresh = [];
  let tickT = 0;
  function check() {
    if (!QZ.on) return;
    let any = false;
    for (const a of LIST) { if (D.got[a[0]]) continue; let ok = false; try { ok = a[6](); } catch (e) {} if (ok) { D.got[a[0]] = Date.now(); fresh.push(a); any = true; giveCharm(1); WARDEN.add(XP.ach); } }
    if (any) save();
  }
  // Event counters. `max` keeps the best single value instead of a running total.
  function add(k, n = 1, max) { if (!QZ.on) return; D.n[k] = max ? Math.max(cnt(k), n) : cnt(k) + n; save(); check(); }
  function tick(dt) { tickT -= dt; if (tickT > 0) return; tickT = .5; check(); }
  return {
    LIST, add, tick, check,
    has: id => !!D.got[id], when: id => D.got[id] || 0, progress: a => { try { return a[7] ? a[7]() : null; } catch (e) { return null; } },
    count: () => [LIST.filter(a => D.got[a[0]]).length, LIST.length],
    takeFresh: () => fresh.splice(0),
    reset() { D.got = {}; D.n = {}; save(); },
  };
})();
