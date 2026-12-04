
// Learning mode: every command (build, upgrade, sell, call a wave early) waits on one ICT question.
// The battle is frozen while a card is open. A right answer carries the command out and pays a
// streak bonus; a wrong one cancels it, shows the worked explanation and brings the question back later.
const QZ = (() => {
  // The bank the run asks from. It starts as the embedded pack (HKDSE ICT, QBANK) and 74p-packs.js swaps it
  // with setBank() when the player picks another question pack. Stats stay keyed by question id (ids are unique
  // across packs), so every pack's history lives side by side in S.stats.
  let BANK = (typeof QBANK !== 'undefined' && QBANK.questions) || [];
  let BY = new Map(BANK.map(q => [q.id, q]));
  let PACK_ID = (typeof QBANK !== 'undefined' && QBANK.pack) || 'hkdse-ict';
  let TOPICS = [
    ['A', '必修 A', '資訊處理', 'Compulsory A', 'Information processing'],
    ['B', '必修 B', '電腦系統基礎', 'Compulsory B', 'Computer system fundamentals'],
    ['C', '必修 C', '互聯網及其應用', 'Compulsory C', 'Internet and its applications'],
    ['D', '必修 D', '計算思維與程式編寫', 'Compulsory D', 'Computational thinking and programming'],
    ['E', '必修 E', '資訊及通訊科技的社會影響', 'Compulsory E', 'Social implications of ICT'],
    ['EA', '選修 A', '數據庫', 'Elective A', 'Databases'],
    ['EB', '選修 B', '網頁應用程式開發', 'Elective B', 'Web application development'],
    ['EC', '選修 C', '算法及程式編寫', 'Elective C', 'Algorithms and programming'],
  ].filter(t => BANK.some(q => q.t === t[0]));
  const ICT_BANK = BANK, ICT_TOPICS = TOPICS; // achievements stay on the embedded HKDSE ICT bank
  const TNAME = { lantern: ['明燈塔', 'lantern tower'], archer: ['弓箭塔', 'archer tower'], bombard: ['臼炮', 'bombard'], spire: ['風暴尖塔', 'storm spire'], guard: ['守衛哨', 'guard post'], frost: ['冰霜方尖碑', 'frost obelisk'], ballista: ['重弩', 'ballista'], altar: ['火焰祭壇', 'fire altar'], banner: ['戰旗', 'war banner'], marksman: ['鷹眼哨塔', "hawk's nest"], bell: ['雷鳴鐘樓', 'thunder bell'], cauldron: ['瘟疫大釜', 'plague cauldron'], prism: ['熾陽稜鏡', 'sun prism'], gale: ['疾風神龕', 'gale shrine'], repeater: ['連弩塔', 'repeater'], glaive: ['月刃祭壇', 'moon glaive'], sapper: ['地雷工兵營', "sapper's den"], meteor: ['隕星觀星台', 'star observatory'], alchemy: ['煉金工坊', 'alchemy works'] };
  const TDESC = {
    lantern: ['不會攻擊。照亮附近：黑暗中看不見的怪物傷害 -35%；被照到的怪物受傷害提高，幽靈也失去虛體。', 'Does not attack. Lights up the area: in dark lands unseen monsters take 35% less damage; lit monsters take more damage and wraiths lose their ghost form.'],
    archer: ['快速火箭，可射飛行怪物。', 'Fast flaming arrows. Hits flyers.'], bombard: ['慢速炮彈，爆炸範圍傷害；只打地面。', 'Slow shells that burst. Ground only.'],
    spire: ['連鎖閃電並令怪物減速，可打飛行怪物。', 'Chain lightning that slows. Hits flyers.'], guard: ['派步兵在路上阻擋及近戰。', 'Footmen block and duel on the road.'],
    frost: ['寒氣脈衝，令範圍內所有怪物減速，連飛行怪物。', 'Cold pulses slow everything in range, flyers too.'], ballista: ['超遠射程，弩箭貫穿一排怪物並無視護甲；只打地面。', 'Very long range. Bolts pierce a line and ignore armour. Ground only.'],
    altar: ['近距離噴火，令怪物持續燃燒；只打地面。', 'Short-range fire spray that keeps monsters burning. Ground only.'], banner: ['不會攻擊，但令附近的塔傷害及攻速提升。', 'Does not attack, but nearby towers hit harder and faster.'],
    marksman: ['神射手專挑範圍內最強的怪物，射程極遠；對生命低於 30% 的目標造成雙倍傷害。', 'A marksman who picks the toughest monster in range, from very far. Double damage on targets below 30% health.'],
    bell: ['鐘聲令附近路上的怪物暈眩，首領只會短暫停頓；只打地面。', 'Its toll stuns monsters on the road nearby; bosses only pause. Ground only.'],
    cauldron: ['拋出毒液，落地形成毒池；中毒可疊加三層，對高生命怪物特別有效。只打地面。', 'Lobs poison that leaves a pool. Poison stacks three times, good against tough monsters. Ground only.'],
    prism: ['持續照射同一隻怪物，照得越久傷害越高，最適合對付首領。可打飛行怪物。', 'A steady beam that hits harder the longer it stays on one monster. Best against bosses. Hits flyers.'],
    gale: ['一陣狂風把附近地面的怪物吹回頭，首領幾乎不動。', 'A gust blows nearby ground monsters back along the road. Bosses barely budge.'],
    repeater: ['連發弩箭，每發傷害不高但射得極快，可打飛行怪物。', 'Rapid crossbow bolts: light hits, very fast. Hits flyers.'],
    glaive: ['擲出旋轉月刃，直線飛出再飛回來，去程回程都會割傷沿途的怪物。可打飛行怪物。', 'Throws a spinning blade that flies out in a line and back, cutting every monster in its path both ways. Hits flyers.'],
    sapper: ['把符文地雷拋到附近的路上，怪物踩中就爆炸。同時最多埋幾顆。只打地面。', 'Lobs rune mines onto the road nearby; they blow up when a monster steps on them. Ground only.'],
    meteor: ['射程極遠，冷卻很長；看準怪物最密集的地方，召喚隕石轟下去。只打地面。', 'Huge range, long cooldown: calls a meteor down on the thickest crowd. Ground only.'],
    alchemy: ['不會攻擊。怪物在路上時，每隔幾秒煉出金幣。', 'Does not attack. While monsters are on the road it brews gold every few seconds.'],
  };
  // Two short lines for the in-game build menu, which has room for about a dozen characters a line.
  const TMENU = {
    lantern: ['照亮黑暗，', '照到的怪物更易受傷。'],
    archer: ['快速火箭，', '可射飛行怪物。'], bombard: ['慢速炮彈會爆炸，', '只打地面。'], spire: ['連鎖閃電兼減速，', '可射飛行怪物。'],
    guard: ['派步兵在路上', '阻擋及近戰。'], frost: ['寒氣脈衝令範圍內', '所有怪物減速。'], ballista: ['長弩箭貫穿一排，', '無視護甲。'],
    altar: ['噴火令怪物', '持續燃燒。'], banner: ['令附近的塔', '傷害及攻速提升。'], marksman: ['狙擊範圍內最強的，', '殘血目標受雙倍傷害。'],
    bell: ['鐘聲令附近路上的', '怪物暈眩。'], cauldron: ['拋出毒液，', '中毒最多疊三層。'], prism: ['光束照得越久，', '傷害越高。'], gale: ['狂風把怪物', '沿路吹回頭。'],
    repeater: ['連發弩箭，', '可射飛行怪物。'], glaive: ['旋轉月刃飛出', '再飛回來。'], sapper: ['把地雷拋到', '附近的路上。'], meteor: ['向最密集處', '召喚隕石。'], alchemy: ['怪物在路上時', '煉出金幣。'],
  };
  // New towers open up as students get answers right (all-time count on this device).
  const UNLOCK = { frost: 10, ballista: 25, altar: 45, banner: 70, cauldron: 95, bell: 120, gale: 150, marksman: 180, prism: 220, repeater: 260, sapper: 300, glaive: 340, alchemy: 380, meteor: 430 };
  // Testing: every tower is open. Set to false to bring back the milestone unlocks above.
  const OPEN_ALL = true;
  const DEFAULT_LOAD = ['archer', 'bombard', 'spire', 'guard', 'frost', 'ballista'];
  const SLOTS = 6;
  const DIFF = { 1: ['易', 'Easy'], 2: ['中', 'Medium'], 3: ['難', 'Hard'] };
  const LANDZH = { maple: '楓林庭園', blossom: '櫻花茶庭', oasis: '沙海綠洲', thaw: '冬春之境', gloom: '幽影森林', deep: '地底礦坑', rift: '冰火裂谷', ashen: '灰燼山口', frost: '霜落之地', fen: '迷霧沼澤', ember: '焦土裂谷', dunes: '暮色台地', crystal: '晶光深淵', storm: '雷鳴峭壁', verdant: '荊棘遺林' }; // Gardens: maple, blossom (78g-gardens.js)
  // Codex text: [Chinese name, Chinese note, English note]. English names come from MON / ELITE.
  const MZH = {
    skel: ['骷髏兵', '最常見的雜兵，數量多，有些會拿著火把。', 'The common foot soldier. Many come, and some carry torches.'],
    rat: ['巨鼠', '又快又脆弱，成群出現。', 'Fast and frail. Comes in packs.'],
    bat: ['蝙蝠', '在路上方飛過，只有能打飛行目標的塔才打得到。', 'Flies over the road. Only towers that hit flyers can reach it.'],
    ghoul: ['食屍鬼', '受傷越重，跑得越快。', 'Runs faster the more it is hurt.'],
    slime: ['史萊姆', '死後分裂成兩隻小史萊姆。', 'Splits in two when it dies.'],
    slimelet: ['小史萊姆', '史萊姆分裂出來的，細小但數量多。', 'What a slime splits into. Small, but there are many.'],
    spider: ['洞穴蜘蛛', '會從步兵身邊溜過去。', 'Slips past your footmen.'],
    scarab: ['聖甲蟲', '細小又快，通常由木乃伊身上爆出。', 'Tiny and quick. Usually bursts out of mummies.'],
    knight: ['骷髏騎士', '盔甲能擋開大部分箭矢。', 'Its armour turns most arrows.'],
    wolf: ['恐狼', '跑得快，咬得重。', 'Fast, and it bites hard.'],
    bomber: ['爆破兵', '背著火藥桶，爆炸時敵我不分。', 'Its powder keg blows up friend and foe.'],
    wraith: ['怨靈', '身影變淡時，箭和劍都打不中。', 'Arrows and swords miss while it fades.'],
    toad: ['沼澤蟾蜍', '一跳就是一大段路。', 'Covers ground in long hops.'],
    wisp: ['鬼火', '飛得很快，容易打死但很難追上。', 'A fast flyer. Easy to kill, hard to catch.'],
    drummer: ['戰鼓手', '鼓聲令附近的怪物加速。', 'Its drum speeds up everything near it.'],
    gargoyle: ['石像鬼', '會飛，而且不怕箭。', 'A flyer that shrugs off arrows.'],
    necro: ['死靈法師', '邊走邊喚起骷髏兵。', 'Raises skeletons as it walks.'],
    mummy: ['木乃伊', '倒下時爆出一群聖甲蟲。', 'Bursts into scarabs when it falls.'],
    thief: ['金鼠', '抓住牠有大筆金幣；讓牠逃走就會偷走你的金幣。', 'Catch it for a pile of gold; if it escapes it steals some of yours.'],
    bloater: ['腐爆屍', '死時爆出毒霧，傷害附近的塔和步兵。', 'Bursts when it dies, hurting towers and footmen nearby.'],
    shaman: ['骨巫', '每隔幾秒為附近的怪物回血並加上護盾。', 'Every few seconds it heals and shields the monsters around it.'],
    bearer: ['盾衛', '站在它附近的怪物受到的傷害減少三分之一。', 'Monsters standing close to it take a third less damage.'],
    burrower: ['掘地蟲', '不時鑽入地底，期間任何攻擊都打不中。', 'Dives underground now and then, where no attack can reach it.'],
    lich: ['骸骨巫王', '喚起骷髏兵，又會吸走一座塔的靈魂令它失效。', 'Raises skeletons and drains a tower, knocking it out.'],
    ram: ['破城巨漢', '會停下來猛砸路邊的塔，對塔傷害極高。', 'Stops to smash towers. Its club hits them very hard.'],
    imp: ['搗蛋小鬼', '會飛到塔頂纏住它，令那座塔無法攻擊，直到被打下來。', 'Latches onto a tower and jams it until shot down.'],
    brute: ['巨魔', '如果不持續攻擊，它會慢慢回血。', 'Heals unless you keep hitting it.'],
    golem: ['石魔像', '不怕箭，也很難減速。', 'Shrugs off arrows and is hard to slow.'],
    brood: ['巢母蜘蛛', '倒下時爆出一群蜘蛛。', 'Bursts into spiders when it falls.'],
    giant: ['骸骨巨人', '又慢又巨大，用盡全力攻擊它。', 'Slow and enormous. Hit it with everything.'],
    ogre: ['食人魔', '會把擋路的步兵撞開。', 'Smashes footmen aside.'],
    jotun: ['霜巨人', '踏地時令附近的塔結冰。', 'Its stomp freezes nearby towers.'],
    queen: ['蛛后', '不斷孵出蜘蛛，又會用蛛網減慢你的塔。', 'Keeps hatching spiders and webs your towers.'],
    colossus: ['熔岩巨像', '護甲極厚，瀕死時會加速。', 'Very heavily armoured. Speeds up when it is nearly dead.'],
    king: ['沉睡之王', '召喚木乃伊隨行，又會詛咒附近的塔。', 'Summons mummies and curses nearby towers.'],
    warden: ['稜晶守衛', '為自己和附近的怪物加上水晶護盾。', 'Wraps itself and nearby monsters in crystal shields.'],
    herald: ['風暴使者', '召喚閃電劈向你的塔。', 'Calls lightning down on your towers.'],
    thorn: ['荊棘之母', '藤蔓令塔減速，無人攻擊時會回血。', 'Her vines slow your towers, and she heals when left alone.'],
  };
  const EZH = { shield: ['護盾', '先由護盾吸收頭幾下傷害。'], swift: ['迅捷', '比同類快得多。'], regen: ['再生', '沒有被攻擊時迅速回血。'], warded: ['抗性', '不會被減速，也不會被點燃。'], vengeful: ['復仇', '死時令附近的塔暈眩。'] };
  Object.assign(MZH, MZH3); Object.assign(EZH, EZH3); // Round-14 monsters and elite traits (69-bestiary2.js, 63-mods.js)
  const KEY = 'cinderwatch.learn.v1';
  const RANKS = [[0, '見習哨兵', 'Recruit'], [10, '烽火守衛', 'Beacon guard'], [25, '城牆弓手', 'Wall archer'], [45, '守城隊長', 'Captain'], [70, '烽火統領', 'Commander'], [120, '燼守大師', 'Cinder master'], [200, '傳奇守護者', 'Legend']];
  const SWATCH = { maple: ['#3e6a26', '#f07a2c'], blossom: ['#4e8a30', '#f6a8c4'], oasis: ['#5c4026', '#7fae86'], thaw: ['#22381c', '#d8ecf8'], gloom: ['#0c1018', '#6a8acf'], deep: ['#1a1410', '#d8902a'], rift: ['#3a1a12', '#bfe4ff'], ashen: ['#5a3a2c', '#c9683a'], frost: ['#3b5670', '#cfe6f6'], fen: ['#2c4436', '#7fae86'], ember: ['#3a1a12', '#ff6a2a'], dunes: ['#5c4026', '#e8b46a'], crystal: ['#2e2450', '#b89cff'], storm: ['#262c3c', '#8fa6d0'], verdant: ['#22381c', '#86c55a'] }; // Gardens: maple, blossom (78g-gardens.js)
  const S = { lang: 'zh', topics: TOPICS.map(t => t[0]), pack: '', ptopics: {}, psum: {}, stats: {}, seq: 0, total: 0, right: 0, loadout: DEFAULT_LOAD.slice(), name: '', bestStreak: 0, bestWave: 0, bestFloor: 0, set: { shake: true, lite: false } };
  const Q = { on: false, mode: 'normal', want: null, drawer: null, floorSel: 0, cxTab: 'm', cxSel: null, freshT: 0, freshList: [], resetArm: false, lroot: null, view: null, cur: null, pending: null, recent: [], run: null, root: null, card: null, defeatShown: false, lockT: 0, choices: null, toast: null, toastEl: null, toastT: 0 };
  const newRun = () => ({ asked: 0, right: 0, streak: 0, bestStreak: 0, gold: 0, wrong: [] });
  Q.run = newRun();

  function load() {
    try {
      const j = JSON.parse(localStorage.getItem(KEY) || 'null'); if (!j) return;
      if (j.lang === 'en' || j.lang === 'zh') S.lang = j.lang;
      if (Array.isArray(j.topics)) { const ok = j.topics.filter(t => TOPICS.some(x => x[0] === t)); if (ok.length) S.topics = ok; }
      if (j.stats && typeof j.stats === 'object') S.stats = j.stats;
      // Question packs: the last pack chosen, each pack's ticked topics, and a progress summary per pack.
      if (typeof j.pack === 'string') S.pack = j.pack;
      if (j.ptopics && typeof j.ptopics === 'object') S.ptopics = j.ptopics;
      if (j.psum && typeof j.psum === 'object') S.psum = j.psum;
      if (Array.isArray(S.ptopics[PACK_ID])) { const ok = S.ptopics[PACK_ID].filter(t => TOPICS.some(x => x[0] === t)); if (ok.length) S.topics = ok; }
      S.seq = +j.seq || 0; S.total = +j.total || 0; S.right = +j.right || 0;
      if (Array.isArray(j.loadout)) { const ok = j.loadout.filter(k => TOWER[k]); if (ok.length) S.loadout = ok.slice(0, SLOTS); }
      // Banner → standard: the banner's quick-bar slot goes to another owned tower, in the same place.
      { const bi = S.loadout.indexOf('banner'); if (bi >= 0) { const sub = DEFAULT_LOAD.concat(ALL_KINDS).find(k => k !== 'banner' && TOWER[k] && !S.loadout.includes(k) && META.D.owned.includes(k)); if (sub) S.loadout[bi] = sub; else S.loadout.splice(bi, 1); save(); } }
      if (typeof j.name === 'string') S.name = j.name.slice(0, 16);
      S.bestStreak = +j.bestStreak || 0; S.bestWave = +j.bestWave || 0; S.bestFloor = +j.bestFloor || 0;
      if (j.set && typeof j.set === 'object') S.set = { shake: j.set.shake !== false, lite: !!j.set.lite };
    } catch (e) {}
  }
  function save() { S.ptopics[PACK_ID] = S.topics.slice(); try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }

  const L = (zh, en) => S.lang === 'en' ? en : zh;
  const esc = s => String(s).replace(/[&<>"']/g, ch => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[ch]));
  function inline(t) {
    return t.split(/(`[^`\n]+`)/).map((seg, i) => i % 2 ? '<code>' + esc(seg.slice(1, -1)) + '</code>' : esc(seg).replace(/\*\*([^*]+)\*\*/g, '<b>$1</b>').replace(/\n/g, '<br>')).join('');
  }
  function md(src) {
    return String(src || '').split(/```[\w-]*\n?([\s\S]*?)```/).map((p, i) => {
      if (i % 2) return '<pre>' + esc(p.replace(/\n+$/, '')) + '</pre>';
      return p.trim() ? p.trim().split(/\n{2,}/).map(par => '<p>' + inline(par) + '</p>').join('') : '';
    }).join('');
  }
  // A question's diagram (inline SVG drawn for the game), in the current language when it has two.
  function figHTML(q) { const fg = (q[S.lang] && q[S.lang].fig) || q.fig || (q.zh && q.zh.fig) || (q.en && q.en.fig); return fg ? '<div class="qz-fig" data-act="fig" aria-hidden="true">' + fg + '<i></i></div>' : ''; }
  const norm = v => String(v).normalize('NFKC').toLowerCase().replace(/\s+/g, '').replace(/[，、]/g, ',').replace(/^\$/, '');
  const text = (q, f) => (q[S.lang] && q[S.lang][f]) || q.zh[f];
  const anyOf = a => a[Math.floor(Math.random() * a.length)];

  function pool() { const p = BANK.filter(q => S.topics.includes(q.t)); return p.length ? p : BANK; }
  // Missed questions come back after a few others; otherwise unseen first, then least recently asked.
  // duePack: missed questions in the current pack (a review run asks these); dueCount: in every pack.
  const duePack = () => BANK.filter(q => S.stats[q.id] && S.stats[q.id].w).length;
  const dueCount = () => duePack() + (typeof PACKS !== 'undefined' ? PACKS.dueElsewhere() : 0);
  // Switch the question bank to another pack (74p-packs.js). `topics` rows: [code, short zh, zh, short en, en].
  function setBank(id, questions, topics) {
    if (id === PACK_ID) return;
    S.ptopics[PACK_ID] = S.topics.slice();
    PACK_ID = id; BANK = questions; BY = new Map(BANK.map(q => [q.id, q]));
    TOPICS = topics.filter(t => BANK.some(q => q.t === t[0]));
    const want = (S.ptopics[id] || []).filter(t => TOPICS.some(x => x[0] === t));
    S.topics = want.length ? want : TOPICS.map(t => t[0]);
    Q.pending = null; save();
  }
  function pick(pref) {
    if (Q.mode === 'review') {
      const last = Q.recent[Q.recent.length - 1], wr = BANK.filter(q => S.stats[q.id] && S.stats[q.id].w), due = wr.length > 1 ? wr.filter(q => q.id !== last) : wr;
      if (due.length) return due.sort((a, b) => (S.stats[a.id].n || 0) - (S.stats[b.id].n || 0))[0];
      if (!BANK.some(q => S.stats[q.id] && S.stats[q.id].w)) { Q.mode = 'normal'; Q.toast = '<b>' + esc(L('錯題全部清完了！', 'Every missed question is cleared!')) + '</b><span>' + esc(L('之後會出一般題目。', 'From now on you get the usual mix.')) + '</span>'; }
    }
    const all = pool(), hold = new Set(Q.recent.slice(-Math.min(30, Math.floor(all.length / 2))));
    const base = all.filter(q => !hold.has(q.id)).length ? all.filter(q => !hold.has(q.id)) : all;
    const due = base.filter(q => { const st = S.stats[q.id]; return st && st.w && S.seq - (st.n || 0) >= 4; });
    if (due.length && Math.random() < .5) return anyOf(due);
    let cand = base.filter(q => q.d === pref);
    if (cand.length < 3 || Math.random() < .2) cand = base.filter(q => Math.abs(q.d - pref) <= 1);
    if (!cand.length) cand = base;
    const unseen = cand.filter(q => !S.stats[q.id]);
    if (unseen.length) return anyOf(unseen);
    cand = cand.slice().sort((a, b) => (S.stats[a.id].n || 0) - (S.stats[b.id].n || 0));
    return anyOf(cand.slice(0, Math.max(3, cand.length >> 2)));
  }

  function bonusFor(q, streak) { return 4 + 3 * Math.min(streak - 1, 5) + (q.d === 3 ? 6 : q.d === 2 ? 2 : 0); }

  function init() {
    load(); if (HASH.lang === 'en' || HASH.lang === 'zh') S.lang = HASH.lang;
    if (HASH.topics && (!HASH.pack || HASH.pack === PACK_ID)) { const want = String(HASH.topics).split(/[,+ ]/).map(t => t.toUpperCase()).filter(t => TOPICS.some(x => x[0] === t)); if (want.length) S.topics = want; }
    const root = Q.root = document.createElement('div'); root.id = 'quiz'; root.hidden = true;
    root.innerHTML = '<div class="qz-card" role="dialog" aria-modal="true" aria-labelledby="qz-title" tabindex="-1"></div>';
    document.body.appendChild(root); Q.card = root.firstChild;
    Q.toastEl = document.createElement('div'); Q.toastEl.id = 'cw-toast'; Q.toastEl.setAttribute('role', 'status'); Q.toastEl.hidden = true; document.body.appendChild(Q.toastEl);
    // Keep the battlefield's own pointer, touch and wheel handlers out of the card.
    for (const ev of ['pointerdown', 'pointermove', 'pointerup', 'pointercancel', 'touchstart', 'touchmove', 'touchend', 'touchcancel', 'wheel', 'dblclick', 'contextmenu', 'gesturestart', 'gesturechange', 'gestureend']) root.addEventListener(ev, e => e.stopPropagation(), { passive: true });
    root.addEventListener('click', onClick);
    root.addEventListener('change', onChange);
    window.addEventListener('keydown', onKey, true);
    const lr = Q.lroot = document.createElement('div'); lr.id = 'lobby'; lr.hidden = true; document.body.appendChild(lr);
    for (const ev of ['pointerdown', 'pointermove', 'pointerup', 'pointercancel', 'touchstart', 'touchmove', 'touchend', 'touchcancel', 'wheel', 'dblclick', 'contextmenu', 'gesturestart', 'gesturechange', 'gestureend']) lr.addEventListener(ev, e => e.stopPropagation(), { passive: true });
    lr.addEventListener('click', onClick); lr.addEventListener('change', onChange);
    lr.addEventListener('pointerover', e => { const b = e.target.closest && e.target.closest('.lb-dk,.lb-start,.lb-mi,.lb-chip,.lb-arr'); if (b && b !== Q.hoverEl && !b.disabled) { Q.hoverEl = b; sfx('uiHover', CAM.x, CAM.z, .35); } });
    lr.addEventListener('submit', onSubmit);
    lr.addEventListener('click', e => { if (e.target === lr && Q.drawer) setDrawer(null); });
    applySettings();
    if (!HASH.demo && BANK.length) show('lobby');
    LB.ping().then(() => { syncName(); if (Q.view === 'lobby') renderLobby(); });
  }

  const blocking = () => !!Q.view && Q.view !== 'lobby';
  function show(view) {
    Q.view = view; UI.dropTouches(); UI.keys.clear();
    if (view === 'lobby') { Q.floorSel = Math.min(DUNGEON.length - 1, Math.max(0, S.bestFloor - 1)); Q.drawer = null; Q.dback = null; Q.root.hidden = true; Q.card.innerHTML = ''; Q.card.dataset.v = ''; Q.lroot.hidden = false; Q.resetArm = false; renderLobby(true); return; }
    Q.lroot.hidden = true; Q.root.hidden = false; render();
  }
  function hide() { Q.view = null; Q.root.hidden = true; Q.lroot.hidden = true; Q.lroot.innerHTML = ''; Q.card.innerHTML = ''; Q.card.dataset.v = ''; try { R.canvas.focus(); } catch (e) {} }

  function topicRows() {
    return TOPICS.map(([k, code, zh, codeEn, en]) => {
      const n = BANK.filter(q => q.t === k).length, seen = BANK.filter(q => q.t === k && S.stats[q.id]), c = seen.reduce((a, q) => a + (S.stats[q.id].c ? 1 : 0), 0);
      return '<label class="qz-topic"><input type="checkbox" data-topic="' + k + '"' + (S.topics.includes(k) ? ' checked' : '') + '><span><b>' + esc(L(code, codeEn)) + '</b> ' + esc(L(zh, en)) +
        '</span><small>' + (seen.length ? L('答對 ', '') + c + '/' + n + L('', ' right') : n + L(' 題', ' questions')) + '</small></label>';
    }).join('');
  }
  function mistakesHTML(ids, max) {
    const seen = new Set(), list = [];
    for (let i = ids.length - 1; i >= 0 && list.length < max; i--) { const q = BY.get(ids[i]); if (q && !seen.has(q.id)) { seen.add(q.id); list.push(q); } }
    if (!list.length) return '';
    return '<details class="qz-review"' + (list.length <= 3 ? ' open' : '') + '><summary>' + L('重溫答錯的題目', 'Review the questions you missed') + ' (' + list.length + ')</summary>' +
      list.map(q => '<div class="qz-rev">' + md(text(q, 's')) + figHTML(q) + '<p class="qz-ans">' + L('答案：', 'Answer: ') + answerHTML(q) + '</p>' + md(text(q, 'x')) + '</div>').join('') + '</details>';
  }
  function answerHTML(q) { return q.k === 'm' ? (q.yn ? '' : '<b>' + 'ABCDEFG'[q.a] + '.</b> ') + inline(text(q, 'o')[q.a]) : '<code>' + esc(q.a[0]) + '</code>'; }
  function langSwitch() {
    return '<div class="qz-lang" role="group" aria-label="語言 Language">' + [['zh', '中文'], ['en', 'English']].map(([k, n]) => '<button type="button" data-act="lang" data-lang="' + k + '" aria-pressed="' + (S.lang === k) + '">' + n + '</button>').join('') + '</div>';
  }

  function render() {
    const v = Q.view, r = Q.run; let h = '';
    if (v === 'panel') {
      const pend = Object.values(S.stats).filter(s => s.w).length, acc = S.total ? Math.round(S.right / S.total * 100) : 0;
      h += langSwitch() + '<h1 id="qz-title">Cinderwatch <span>' + L('燼守 · ICT 問答守城', 'ICT quiz defence') + '</span></h1>';
      h += '<p class="qz-lead">' + L('每次建塔、升級、出售，或提早召喚下一波，都要先答對一題 HKDSE ICT 題目。答對就執行，還有額外金幣，連續答對越多越多；答錯則取消，看完解說後那題稍後會再出現。答題時戰場會暫停。',
        'Every command (building, upgrading or selling a tower, or calling the next wave early) needs one HKDSE ICT question answered first. A right answer carries it out and pays bonus gold, more for a streak. A wrong one cancels it, shows the explanation, and the question comes back later. The battle pauses while you answer.') + '</p>';
      if (v === 'panel' && r.asked) h += '<p class="qz-run">' + L('今局：答對 ', 'This run: ') + r.right + ' / ' + r.asked + L('，最長連對 ', ' right, best streak ') + r.bestStreak + L('，獎勵金幣 ', ', bonus gold ') + r.gold + '</p>';
      h += '<fieldset class="qz-topics"><legend>' + L('選擇課題', 'Topics') + '</legend>' + topicRows() + '</fieldset>';
      h += loadoutHTML();
      h += '<p class="qz-stat">' + (S.total ? L('累計答題 ', 'All time: ') + S.total + L('，正確率 ', ' answered, ') + acc + '%' + L('', ' right') + (pend ? L('，待重溫 ', ', ') + pend + L(' 題', ' to review') : '') : L('題目全部是原創的 HKDSE ICT 風格練習題（中英對照）。', 'All questions are original HKDSE ICT-style practice, in Chinese and English.')) + '</p>';
      if (v === 'panel') h += runHTML() + mistakesHTML(r.wrong, 12);
      h += '<div class="qz-row"><button type="button" class="qz-go" data-act="resume" autofocus>' + L('繼續', 'Continue') + '</button><button type="button" class="qz-alt" data-act="lobby">' + (Q.on ? L('放棄今局，返回大廳', 'Leave this run for the lobby') : L('返回大廳', 'Back to the lobby')) + '</button></div>';
      h += '<p class="qz-keys">' + L('提示：按 Q 打開這個面板；答題時可用 1–4 或 A–D 選擇，Enter 確定，Esc 取消。', 'Tip: Q opens this panel. While answering, 1-4 or A-D picks an option, Enter confirms, Esc cancels.') + '</p>';
    } else if (v === 'ask') {
      const c = Q.cur, q = c.q, top = TOPICS.find(t => t[0] === q.t) || ['', q.t, '', q.t, ''];
      h += '<div class="qz-head"><span class="qz-act">' + esc(L(c.spec.zh, c.spec.en)) + '</span>' + (typeof PACKS !== 'undefined' ? PACKS.chip() : '') + '<span class="qz-chip">' + esc(L(top[1], top[3])) + '</span><span class="qz-chip d' + q.d + '">' + DIFF[q.d][S.lang === 'en' ? 1 : 0] + '</span>' + (r.streak > 1 ? '<span class="qz-chip streak">' + L('連對 ', 'Streak ') + r.streak + '</span>' : '') + '</div>';
      h += '<div class="qz-stem" id="qz-title">' + md(text(q, 's')) + '</div>';
      h += figHTML(q);
      if (!c.done) {
        if (q.k === 'm') h += '<div class="qz-opts' + (q.yn ? ' yn' : '') + '">' + text(q, 'o').map((o, i) => '<button type="button" class="qz-opt' + (q.yn ? (i ? ' no' : ' yes') : '') + '" data-act="opt" data-i="' + i + '"' + (i === 0 ? ' autofocus' : '') + '><b>' + (q.yn ? i + 1 : 'ABCDEFG'[i]) + '</b><span>' + inline(o) + '</span></button>').join('') + '</div>';
        else h += '<form class="qz-fill" data-act="fill"><input type="text" inputmode="text" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="' + L('答案', 'Answer') + '" placeholder="' + L('輸入答案', 'Type your answer') + '" autofocus><button type="submit" class="qz-go">' + L('提交', 'Submit') + '</button></form>';
        h += c.draft ? '<p class="qz-hint">' + L('答對：三個祝福任選一個，題目越難，稀有度越高。答錯：只有兩個普通祝福。', 'Right: pick 1 of 3 boons, with better odds for harder questions. Wrong: pick 1 of 2 common boons.') + '</p>'
          : '<div class="qz-row"><button type="button" class="qz-alt" data-act="cancel">' + L('取消行動', 'Cancel') + '</button><span class="qz-hint">' + L('答對可得 ', 'Right answer: +') + bonusFor(q, r.streak + 1) + L(' 金幣', ' gold') + '</span></div>';
      } else {
        if (q.k === 'm') h += '<div class="qz-opts' + (q.yn ? ' yn' : '') + '">' + text(q, 'o').map((o, i) => '<div class="qz-opt' + (i === q.a ? ' right' : i === c.resp ? ' wrong' : ' dim') + '"><b>' + (q.yn ? i + 1 : 'ABCDEFG'[i]) + '</b><span>' + inline(o) + '</span></div>').join('') + '</div>';
        else h += '<p class="qz-yours">' + L('你的答案：', 'Your answer: ') + '<code>' + esc(c.resp || '—') + '</code></p>';
        h += '<div class="qz-verdict ' + (c.ok ? 'ok' : 'no') + '" role="status">' + (c.ok ? L('答對了！', 'Right!') + ' <b>+' + c.bonus + L(' 金幣', ' gold') + '</b>' : (c.draft ? L('未答對。答案：', 'Not quite. Answer: ') : L('未答對，行動取消。答案：', 'Not quite, so the command is cancelled. Answer: ')) + answerHTML(q)) + '</div>';
        h += (c.ok ? '<details class="qz-explain"><summary>' + L('看解說', 'Explanation') + '</summary>' + md(text(q, 'x')) + '</details>' : '<div class="qz-explain">' + md(text(q, 'x')) + '</div>');
        h += '<div class="qz-row"><button type="button" class="qz-go" data-act="next" autofocus' + (c.ok ? '' : ' disabled') + '>' + L('繼續', 'Continue') + '</button></div>';
      }
    } else if (v === 'draft') {
      h += '<h1 id="qz-title">' + L('選一個祝福', 'Choose a boon') + '</h1><p class="qz-lead">' + L('祝福效果維持到烽火熄滅為止。', 'Boons last until the beacon goes out.') + '</p><div class="qz-boons">';
      Q.choices.forEach((b, i) => { const d = BOON_BY[b.id], ra = RARITY[b.r]; h += '<button type="button" class="qz-boon r-' + ra.key + '" data-act="boon" data-i="' + i + '"' + (i === 0 ? ' autofocus' : '') + ' style="--rc:' + ra.col + '"><span class="qz-rar">' + esc(L(ra.zh, ra.en)) + '</span><b>' + esc(L(d.zh, d.en)) + '</b><span>' + esc(S.lang === 'en' ? d.de(d.v[b.r]) : d.dz(d.v[b.r])) + '</span><kbd>' + (i + 1) + '</kbd></button>'; });
      h += '</div>' + (RUN.boons.length ? '<p class="qz-stat">' + L('已有祝福：', 'Boons so far: ') + RUN.boons.map(b => esc(L(BOON_BY[b.id].zh, BOON_BY[b.id].en))).join(L('、', ', ')) + '</p>' : '');
    } else if (v === 'summary') {
      h += '<h1 id="qz-title">' + L('烽火熄滅了', 'The beacon is out') + (S.name ? '<span>' + esc(L(S.name + '，辛苦了！', 'Good effort, ' + S.name + '!')) + '</span>' : '') + '</h1><p class="qz-run">' + L('今局答對 ', 'This run: ') + r.right + ' / ' + r.asked + L('，最長連對 ', ' right, best streak ') + r.bestStreak + L('，止步第 ', ', stopped on floor ') + (G.level + 1) + L(' 層（第 ', ' (wave ') + Math.max(1, waveNumber()) + L(' 波）。最深紀錄：第 ', '). Deepest ever: floor ') + S.bestFloor + L(' 層。', '.') + '</p>' + (typeof PACKS !== 'undefined' ? PACKS.summaryLine() : '') + '<p class="qz-lead">' + L('地城要由第 1 層重新開始。祝福已經消失，但答對的題目和圖鑑紀錄都會保留。', 'The dungeon starts again from floor 1. Your boons are gone, but your right answers and codex entries stay.') + '</p>';
      h += gainHTML(L, esc);
      h += '<p class="qz-stat">' + (LB.player ? esc(L('今局成績已記錄到排行榜（' + LB.player.name + '）。', 'This run is on the leaderboard as ' + LB.player.name + '.')) : LB.online ? L('在大廳登記名字，下一局的成績就會上排行榜。', 'Register a name in the lobby and your next run goes on the leaderboard.') : '') + '</p>';
      h += mistakesHTML(r.wrong, 12) || '<p class="qz-lead">' + L('今局沒有答錯，做得好！', 'No mistakes this run. Well done!') + '</p>';
      h += '<div class="qz-row"><button type="button" class="qz-go" data-act="again" autofocus>' + L('由第 1 層重新出發', 'Start again from floor 1') + '</button><button type="button" class="qz-alt" data-act="lobby">' + L('返回大廳', 'Back to the lobby') + '</button></div>';
    }
    const same = Q.card.dataset.v === v && v !== 'ask', keep = same ? Q.card.scrollTop : 0;
    Q.card.innerHTML = h; Q.card.className = 'qz-card v-' + v; Q.card.dataset.v = v; Q.card.scrollTop = keep;
    paintIcons();
    if (!same) { const f = Q.card.querySelector('[autofocus]:not([disabled])') || Q.card; try { f.focus({ preventScroll: true }); } catch (e) {} }
    document.documentElement.lang = S.lang === 'en' ? 'en' : 'zh-Hant-HK';
    if (v === 'ask' && Q.cur.done && !Q.cur.ok) { const b = Q.card.querySelector('[data-act=next]'), t = Q.lockT = performance.now(); setTimeout(() => { if (Q.lockT === t && b.isConnected) { b.disabled = false; b.focus(); } }, 1400); }
  }

  function onChange(e) {
    const k = e.target.dataset && e.target.dataset.topic; if (!k) return;
    const on = e.target.checked, set = new Set(S.topics); if (on) set.add(k); else set.delete(k);
    if (!set.size) { e.target.checked = true; return; }
    S.topics = TOPICS.map(t => t[0]).filter(t => set.has(t)); save();
    if (Q.view === 'lobby') renderLobby();
  }
  function onClick(e) {
    const el = e.target.closest('[data-act]'); if (!el || el.tagName === 'FORM' || el.disabled) return;
    const a = el.dataset.act; audioUnlock();
    const lob = Q.view === 'lobby', box = lob ? Q.lroot : Q.card;
    if (a === 'fig') { el.classList.toggle('big'); return; }
    if (a === 'lang') { S.lang = el.dataset.lang; save(); if (lob) renderLobby(); else render(); const b = box.querySelector('[data-lang="' + S.lang + '"]'); if (b) b.focus({ preventScroll: true }); }
    else if (a === 'play') startGame('normal');
    else if (a === 'review') startGame('review');
    else if (a === 'demo') { Q.on = false; UI.setManual(false); hide(); }
    else if (a === 'page') PAGES.open(el.dataset.page);
    else if (a === 'endless') startEndless();
    else if (a === 'lobby') leaveRun();
    else if (a === 'tab') { const t = el.dataset.tab; if (Q.drawer === t) setDrawer(null); else setDrawer(t, (Q.drawer === 'more' || Q.dback === 'more') && el.closest('.lb-drawer') ? 'more' : null); }
    else if (a === 'close') setDrawer(null);
    else if (a === 'back') { const t = Q.drawer; setDrawer('more'); const b = Q.lroot.querySelector('.lb-drawer [data-tab="' + t + '"]'); if (b) b.focus({ preventScroll: true }); }
    else if (a === 'qclaim') { const i = +el.dataset.i; if (QUEST.claim(i)) { sfx('coin', CAM.x, CAM.z, 1, 1.2); try { navigator.vibrate && navigator.vibrate(30); } catch (er) {} } else sfx('uiDeny', CAM.x, CAM.z, .6); renderLobby(); const b = Q.lroot.querySelector('[data-act=qclaim]') || Q.lroot.querySelector('.lb-drawer .lb-next'); if (b) b.focus({ preventScroll: true }); }
    else if (a === 'landprev' || a === 'landnext') { stepFloor(a === 'landprev' ? -1 : 1); refocus('[data-act=' + a + ']'); }
    else if (a === 'floor') { Q.floorSel = +el.dataset.i; sfx('uiClick', CAM.x, CAM.z, .6); refocus('[data-act=floor][data-i="' + Q.floorSel + '"]'); }
    else if (a === 'cxtab') { Q.cxTab = el.dataset.t; Q.cxSel = null; sfx('uiClick', CAM.x, CAM.z, .6); refocus('[data-act=cxtab][data-t="' + Q.cxTab + '"]'); }
    else if (a === 'cx') { Q.cxSel = el.dataset.k; sfx('uiClick', CAM.x, CAM.z, .5); refocus('[data-act=cx][data-k="' + Q.cxSel + '"]'); const b = Q.lroot.querySelector('.lb-dbody'); if (b) b.scrollTop = 0; }
    else if (a === 'set') { const k = el.dataset.k; if (k === 'sound') { AU.setMuted(!AU.muted); try { localStorage.setItem('cinderwatch.muted', AU.muted ? '1' : '0'); } catch (e) {} } else { S.set[k] = !S.set[k]; save(); applySettings(); } refocus('[data-act=set][data-k="' + k + '"]'); sfx('uiClick', CAM.x, CAM.z, .6); }
    else if (a === 'reset') { if (!Q.resetArm) { Q.resetArm = true; refocus('[data-act=reset]'); } else resetProgress(); }
    else if (a === 'lbby') { Q.lbBy = el.dataset.by; loadBoard(); sfx('uiClick', CAM.x, CAM.z, .6); refocus('[data-act=lbby][data-by="' + Q.lbBy + '"]'); }
    else if (a === 'pmode') { Q.pmode = el.dataset.m; Q.perr = null; refocus('[data-act=pmode][data-m="' + Q.pmode + '"]'); }
    else if (a === 'pgo') { Q.pmode = 'reg'; setDrawer('player', Q.dback); }
    else if (a === 'signout') { if (!Q.outArm) { Q.outArm = true; refocus('[data-act=signout]'); } else { Q.outArm = false; LB.signOut(); syncName(); Q.lbData = {}; renderLobby(); } }
    else if (a === 'resume') hide();
    else if (a === 'opt') answer(+el.dataset.i);
    else if (a === 'cancel') { Q.cur = null; hide(); sfx('uiHover', CAM.x, CAM.z, .6); }
    else if (a === 'next') finish();
    else if (a === 'again') { Q.run = newRun(); LB.newRun(); hide(); }
    else if (a === 'boon') pickBoon(+el.dataset.i);
    else if (a === 'tw') toggleTower(el.dataset.k);
    else if (a === 'bup') { if (BEACON.buy(el.dataset.k)) { sfx('coin', CAM.x, CAM.z, .9, 1); fxUnlock(); } else sfx('uiDeny', CAM.x, CAM.z, .5); renderLobby(); refocus('[data-act=bup][data-k="' + el.dataset.k + '"]'); }
  }
  function refocus(sel) { renderLobby(); const b = Q.lroot.querySelector(sel); if (b) b.focus({ preventScroll: true }); }
  function audioUnlock() { if (!AU.ready) AU.unlock(); }

  function onKey(e) {
    if (!Q.view) { if ((e.key === 'q' || e.key === 'Q') && !e.ctrlKey && !e.metaKey && !e.altKey && G.phase !== undefined) { e.stopPropagation(); e.preventDefault(); show('panel'); } return; }
    if (Q.view === 'lobby' && ((typeof PAGES !== 'undefined' && PAGES.isOpen()) || document.querySelector('.gp-pop'))) { if (!(e.key === 'Escape' && PAGES.isOpen() && !document.querySelector('.gp-pop'))) e.stopPropagation(); return; }
    e.stopPropagation(); audioUnlock();
    if (Q.view === 'lobby') { lobbyKey(e); return; }
    const k = e.key, inInput = e.target && e.target.tagName === 'INPUT';
    if (k === 'Escape') { e.preventDefault(); if (Q.view === 'ask' && !Q.cur.done && !Q.cur.draft) { Q.cur = null; hide(); } else if (Q.view === 'panel') hide(); else if (Q.view === 'ask' && Q.cur.done) { const b = Q.card.querySelector('[data-act=next]'); if (b && !b.disabled) finish(); } return; }
    if (Q.view === 'ask' && !Q.cur.done && Q.cur.q.k === 'm' && !inInput) {
      const n = text(Q.cur.q, 'o').length, lk = k.toLowerCase(), i = k >= '1' && k <= '9' ? +k - 1 : Q.cur.q.yn ? ('yt'.includes(lk) ? 0 : 'nf'.includes(lk) ? 1 : -1) : 'abcdefg'.indexOf(lk);
      if (k.length === 1 && i >= 0 && i < n) { e.preventDefault(); answer(i); }
    }
    if (Q.view === 'draft' && Q.choices) { const i = +k - 1; if (k.length === 1 && i >= 0 && i < Q.choices.length) { e.preventDefault(); pickBoon(i); } return; }
    if (k === 'Enter' && inInput) { e.preventDefault(); answer(e.target.value); }
    else if ((k === 'Enter' || k === ' ') && Q.view === 'ask' && Q.cur.done && !(e.target && e.target.tagName === 'BUTTON')) { e.preventDefault(); const b = Q.card.querySelector('[data-act=next]'); if (b && !b.disabled) finish(); }
  }
  // Submitting the short-answer form.
  document.addEventListener('submit', e => { if (e.target.dataset && e.target.dataset.act === 'fill') { e.preventDefault(); const inp = e.target.querySelector('input'); answer(inp ? inp.value : ''); } });

  // Ask before a command. `spec` = { zh, en, pref }; `run` performs the command.
  function ask(spec, run) {
    if (!Q.on || (DEV.on && DEV.skipQ)) return run();
    let q = Q.pending && BY.get(Q.pending);
    if (!q || !S.topics.includes(q.t)) q = pick(spec.pref || 1);
    if (!q) return run();
    Q.pending = q.id; Q.cur = { q, spec, run, done: false, ok: false, resp: null, bonus: 0 };
    sfx('uiHover', CAM.x, CAM.z, .9); show('ask'); return true;
  }
  function answer(resp) {
    const c = Q.cur; if (!c || c.done) return;
    if (c.q.k === 'f' && !String(resp).trim()) return;
    const q = c.q, ok = q.k === 'm' ? resp === q.a : q.a.some(a => norm(a) === norm(resp)), r = Q.run;
    c.done = true; c.ok = ok; c.resp = resp; Q.pending = null; S.seq++;
    const st = S.stats[q.id] || (S.stats[q.id] = { a: 0, c: 0 }); st.a++; st.n = S.seq; if (ok) { st.c++; st.w = false; } else st.w = true;
    S.total++; r.asked++; Q.recent.push(q.id); if (Q.recent.length > 60) Q.recent.shift();
    if (ok) { S.right++; BEACON.earn(1); if (S.right % 20 === 0) giveCharm(1, true); QUEST.add('right'); QUEST.add('streak', r.streak + 1, true); WARDEN.add(XP.right); if (!OPEN_ALL) for (const k in UNLOCK) if (UNLOCK[k] === S.right && Q.on) Q.toast = '<b>' + esc(L('新塔解鎖：' + TNAME[k][0] + '！', 'New tower unlocked: ' + TOWER[k].name + '!')) + '</b><span>' + esc(L('按 Q 把它加入出戰塔。', 'Press Q to add it to your loadout.')) + '</span>'; r.right++; r.streak++; r.bestStreak = Math.max(r.bestStreak, r.streak); S.bestStreak = Math.max(S.bestStreak, r.streak); if (!OPEN_ALL && Object.values(UNLOCK).includes(S.right)) fxUnlock(); c.bonus = bonusFor(q, r.streak); sfx('coin', CAM.x, CAM.z, .9, 1); }
    else { r.streak = 0; r.wrong.push(q.id); sfx('uiDeny', CAM.x, CAM.z, .8); }
    save(); render();
  }
  function finish() {
    const c = Q.cur; Q.cur = null;
    if (c && c.draft) { if (artOn('book')) c.bonus = Math.round(c.bonus * 1.3); if (c.ok && G.phase !== 'defeat') { G.gold += c.bonus; Q.run.gold += c.bonus; } fxAnswer(G.B.beacon, c.ok, Q.run.streak, c.ok ? c.bonus : 0); Q.choices = rollBoons(c.ok ? 3 : 2, draftWeights(c.ok, c.q.d, c.draft.boss)); show('draft'); return; }
    hide(); if (!c) return;
    if (!c.ok) { fxAnswer(c.spec.at, false, 0, 0); return; }
    c.run();
    if (artOn('book')) c.bonus = Math.round(c.bonus * 1.3);
    if (G.phase === 'play' && c.bonus) { G.gold += c.bonus; Q.run.gold += c.bonus; fxAnswer(c.spec.at, true, Q.run.streak, c.bonus); }
  }

  function update() {
    toastUpdate();
    if (Q.want !== null && newCampaign(Q.want)) { Q.want = null; G.level = Q.wantLevel || 0; applyEndless(); }
    lobbyTick();
    if (Q.on && G.phase === 'play' && G.k > 0 && waveNumber() > S.bestWave) { S.bestWave = waveNumber(); save(); }
    if (Q.on && G.phase === 'play' && !(Q.run && Q.run.start) && !DEV.on && !RUN.endless && G.level + 1 > S.bestFloor) { S.bestFloor = G.level + 1; save(); }
    if (Q.on && G.phase !== 'rise') reportRun(G.phase === 'defeat');
    codexToast(); achToast();
    if (RUN.draftDue && !Q.view && (G.phase === 'play' || G.phase === 'clear')) {
      const boss = RUN.draftDue === 'boss'; RUN.draftDue = null;
      if (!Q.on) { const c = rollBoons(3, draftWeights(true, 2, boss)), p = c[Math.floor(Math.random() * c.length)]; takeBoon(p.id, p.r); UI.banner(L('祝福：' + BOON_BY[p.id].zh, 'Boon: ' + BOON_BY[p.id].en), 2.6); }
      else startDraft(boss);
    }
    if (!Q.on) return;
    if (G.phase === 'defeat' && G.phaseT > 2.2 && !Q.defeatShown && !Q.view) { Q.defeatShown = true; show('summary'); }
    if (G.phase === 'play' && Q.defeatShown) Q.defeatShown = false;
  }

  // Towers are owned: six to start with, the rest drawn at 山神祈願 (89p-meta.js).
  const isUnlocked = k => !!HASH.demo || DEV.on || HASH.unlock === 'all' || META.D.owned.includes(k);
  // The six towers on the quick bar (keys 1-6), topped up with the defaults.
  function loadout() {
    const out = S.loadout.filter(k => TOWER[k] && ALL_KINDS.includes(k) && isUnlocked(k)).slice(0, SLOTS);
    for (const k of DEFAULT_LOAD.concat(ALL_KINDS)) if (out.length < SLOTS && !out.includes(k) && isUnlocked(k)) out.push(k);
    return out;
  }
  // Quick bar swap: put tower k in slot i; if it is already in another slot, the two trade places.
  // Leave the run for the lobby (the Q panel's button and the battle's home button).
  function leaveRun() { if (Q.on) reportRun(true); Q.on = false; Q.cur = null; G.paused = false; UI.setManual(false); show('lobby'); }
  function setSlot(i, k) {
    if (!TOWER[k] || !isUnlocked(k)) return;
    const cur = loadout().slice(), j = cur.indexOf(k);
    if (j === i) return; if (j >= 0) cur[j] = cur[i]; cur[i] = k; S.loadout = cur; save();
  }
  function toggleTower(k) {
    if (!TOWER[k] || !isUnlocked(k)) { sfx('uiDeny', CAM.x, CAM.z, .5); return; }
    const sel = S.loadout.filter(x => TOWER[x] && isUnlocked(x)).slice(0, SLOTS), j = sel.indexOf(k);
    const re = () => Q.view === 'lobby' ? renderLobby() : render();
    if (j >= 0) sel.splice(j, 1); else if (sel.length >= SLOTS) { Q.loadFull = true; sfx('uiDeny', CAM.x, CAM.z, .5); re(); return; } else sel.push(k);
    Q.loadFull = false; S.loadout = sel; save(); sfx('uiClick', CAM.x, CAM.z, .6); re();
    const b = (Q.view === 'lobby' ? Q.lroot : Q.card).querySelector('.qz-tw[data-k="' + k + '"]'); if (b) b.focus({ preventScroll: true });
  }
  function loadoutHTML() {
    const cur = S.loadout.filter(k => TOWER[k] && isUnlocked(k)).slice(0, SLOTS);
    let h = '<fieldset class="qz-load"><legend>' + L('出戰塔 · 1–6', 'Loadout · 1-6') + ' · ' + cur.length + '/' + SLOTS + '</legend><div class="qz-tws">';
    for (const k of ALL_KINDS) {
      const open = isUnlocked(k), i = cur.indexOf(k), need = UNLOCK[k] || 0;
      h += '<button type="button" class="qz-tw' + (i >= 0 ? ' on' : '') + (open ? '' : ' locked') + '" data-act="tw" data-k="' + k + '" aria-pressed="' + (i >= 0) + '"' + (open ? '' : ' aria-disabled="true"') + '>' +
        '<canvas data-icon="' + TOWER[k].icon + '" width="26" height="26" aria-hidden="true"></canvas><span class="qz-twn"><b>' + esc(L(TNAME[k][0], TOWER[k].name)) + '</b>' +
        (open ? '<small>' + esc(L(TDESC[k][0], TDESC[k][1])) + '</small>' : '<small class="qz-lock">' + esc(L('累計答對 ' + need + ' 題解鎖（現 ' + S.right + '）', 'Unlocks at ' + need + ' right answers (now ' + S.right + ')')) + '</small>') + '</span>' +
        (i >= 0 ? '<kbd>' + (i + 1) + '</kbd>' : '') + '</button>';
    }
    return h + '</div>' + (Q.loadFull ? '<p class="qz-full" role="status">' + L('已滿：先取消一座。', 'Full: remove one first.') + '</p>' : '') + '</fieldset>';
  }
  function paintIcons() { for (const cv of Q.card.querySelectorAll('canvas[data-icon]')) { const c = cv.getContext('2d'); c.imageSmoothingEnabled = false; c.clearRect(0, 0, 26, 26); PX.icon(c, cv.dataset.icon, 0, 0, 2); } }
  function startDraft(boss) {
    const q = pick(boss ? 3 : 2); if (!q) return;
    Q.cur = { q, spec: boss ? { zh: '首領倒下！答題換取祝福', en: 'The boss is down! Answer for a boon' } : { zh: '戰場補給：答題換取祝福', en: 'Supplies: answer for a boon' }, run: null, draft: { boss }, done: false, ok: false, resp: null, bonus: 0 };
    sfx('horn', CAM.x, CAM.z, .5); show('ask');
  }
  function pickBoon(i) { const b = Q.choices && Q.choices[i]; if (!b) return; Q.choices = null; takeBoon(b.id, b.r); hide(); UI.banner(L('祝福：' + BOON_BY[b.id].zh, 'Boon: ' + BOON_BY[b.id].en), 2.4); }
  function effectLine(name, desc) { return '<li><b>' + esc(name) + '</b> ' + esc(desc) + '</li>'; }
  function runHTML() {
    if (!G.B) return '';
    const key = G.B.bio.key, land = LAND[key];
    let h = '<details class="qz-review" open><summary>' + L('戰場狀態', 'This battlefield') + '</summary><ul class="qz-fx">';
    if (land) h += effectLine(L(LANDZH[key] || G.B.bio.name, G.B.bio.name) + ' · ' + L(land.zh, land.en), L(land.dz, land.de));
    for (const id of RUN.omens) { const o = OMEN_BY[id]; h += effectLine(L('預兆 ', 'Omen: ') + L(o.zh, o.en), L(o.dz, o.de)); }
    { const hz = HAZARD[key], w = wxNow(); if (hz) h += effectLine(L('地區災害 ', 'Hazard: ') + L(hz.zh, hz.en), L(hz.dz, hz.de) + (hz.good ? '' : L('第 4 級或以上的塔只會失效。', ' Level 4+ towers are only knocked out.'))); h += effectLine(L('天氣 ', 'Weather: ') + L(w.zh, w.en), wxDesc(w, S.lang) || L('沒有影響', 'No effect')); }
    h += '</ul>';
    if (RUN.boons.length) h += '<ul class="qz-fx">' + RUN.boons.map(b => { const d = BOON_BY[b.id], ra = RARITY[b.r]; return '<li><b style="color:' + ra.col + '">' + esc(L(d.zh, d.en)) + '</b> ' + esc(S.lang === 'en' ? d.de(d.v[b.r]) : d.dz(d.v[b.r])) + '</li>'; }).join('') + '</ul>';
    else h += '<p class="qz-stat">' + L('未有祝福。每個戰場打完第 3 波及首領後，可答題換取祝福。', 'No boons yet. After wave 3 and after each boss you can answer for one.') + '</p>';
    return h + '</details>';
  }
  function landToast() {
    if (!G.B) return; const key = G.B.bio.key, land = LAND[key];
    let h = '<b>' + (Q.on ? esc(L('第 ' + (G.level + 1) + ' 層 · ', 'Floor ' + (G.level + 1) + ' · ')) : '') + esc(L(LANDZH[key] || G.B.bio.name, G.B.bio.name)) + '</b>';
    if (land) h += '<span>' + esc(L(land.zh, land.en)) + '：' + esc(L(land.dz, land.de)) + '</span>';
    for (const id of RUN.omens) { const o = OMEN_BY[id]; h += '<span>' + esc(L('預兆・', 'Omen · ') + L(o.zh, o.en)) + '：' + esc(L(o.dz, o.de)) + '</span>'; }
    { const hz = HAZARD[key]; if (hz) h += '<span>' + esc(L('災害・' + hz.zh, 'Hazard · ' + hz.en)) + '：' + esc(L(hz.dz, hz.de)) + '</span>'; }
    { const f = LAND_FEAT[key]; if (f) h += '<span>' + esc(L('機關・' + FEAT_INFO[f][0], 'Feature · ' + FEAT_INFO[f][1])) + '：' + esc(L(FEAT_INFO[f][2], FEAT_INFO[f][3])) + '</span>'; }
    Q.toast = h;
  }
  function toastUpdate() {
    const el = Q.toastEl; if (!el) return;
    if (Q.toast && !Q.view) { el.innerHTML = Q.toast.replace(/：/g, S.lang === 'en' ? ': ' : '：'); Q.toast = null; el.hidden = false; el.style.top = Math.round(((R.hudTop || 60) / (R.dpr || 1)) + 8) + 'px'; el.classList.remove('out'); Q.toastT = performance.now(); }
    if (!el.hidden && Q.toastT && performance.now() - Q.toastT > 8000) { el.classList.add('out'); if (performance.now() - Q.toastT > 8600) { el.hidden = true; Q.toastT = 0; } }
    if (Q.view && !el.hidden) el.hidden = true;
  }

  // ---- Lobby -------------------------------------------------------------------------------
  // A title screen over the live battlefield: the AI keeps playing behind it, and choosing a land
  // reshapes the battlefield itself (after a short pause, so flicking through lands stays cheap).
  function applySettings() { FX.shakeK = S.set.shake ? (window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches ? .25 : 1) : 0; FX2.lite = !!S.set.lite; }
  const landIdx = key => Math.max(0, BIOMES.findIndex(b => b.key === key));
  // The lobby's route panel only previews floors; every run starts on floor 1.
  function stepFloor(d) { const n = DUNGEON.length; Q.floorSel = (Q.floorSel + d + n) % n; sfx('uiClick', CAM.x, CAM.z, .6); }
  // Students unlock floors in order by reaching them. In dev mode (#dev=1) every floor is open and a
  // run can start from any of them (such runs skip the leaderboard).
  const openLands = () => DEV.on;
  const floorOpen = i => openLands() || i < Math.max(1, S.bestFloor);
  // The endless trial starts on the floor picked in the dungeon route (any floor reached so far).
  function startEndless() {
    const f0 = floorOpen(Q.floorSel) ? Q.floorSel : 0; Q.floorSel = f0; Q.endlessWant = true; startGame('normal', f0);
  }
  // Every start (normal, review, endless) first shows the question-pack picker (74p-packs.js); it calls back
  // once a pack is loaded. Open Day and single-pack builds go straight in.
  function startGame(mode, force) {
    const ew = !!Q.endlessWant; Q.endlessWant = false;
    const go = () => { Q.endlessWant = ew; startGameNow(mode, force); };
    if (typeof PACKS !== 'undefined' && PACKS.gate(ew ? 'endless' : mode, go)) return;
    go();
  }
  // Applied once the new run has really begun (runReset clears it).
  function applyEndless() {
    if (!Q.endlessWant) return; Q.endlessWant = false; RUN.endless = true; RUN.endlessFrom = G.level; if (Q.run) Q.run.start = G.level + 1;
  }
  function startGameNow(mode, force) {
    if (mode === 'review' && !duePack()) { Q.endlessWant = false; return; }
    const f0 = force !== undefined ? force : openLands() ? Q.floorSel : 0, key = DUNGEON[f0];
    Q.on = true; Q.mode = mode; Q.run = newRun(); Q.run.start = f0; Q.wantLevel = f0; LB.newRun(); Q.pending = null; Q.defeatShown = false; Q.cur = null; Q.drawer = null; CODEX.takeFresh();
    UI.setManual(true); UI.titleT = 0; hide(); sfx('horn', CAM.x, CAM.z, .8);
    if (f0 === 0 && G.B.bio.key === key && G.phase === 'play' && G.pendingLand === undefined) { freshBattle(); applyEndless(); }
    else { Q.want = landIdx(key); if (newCampaign(Q.want)) { Q.want = null; G.level = Q.wantLevel || 0; applyEndless(); } }
    if (mode === 'review') Q.toast = '<b>' + esc(L('錯題特訓', 'Review run')) + '</b><span>' + esc(L('先出你答錯過的 ' + duePack() + ' 題，清完後轉回一般題目。', 'Your ' + duePack() + ' missed questions come first, then the usual mix.')) + '</span>';
  }
  function lobbyTick() {}
  // New codex entries are gathered for a few seconds and announced together.
  function codexToast() {
    const f = CODEX.takeFresh(); if (f.length) { Q.freshList.push(...f); Q.freshT = performance.now(); }
    if (!Q.freshList.length || Q.view || performance.now() - Q.freshT < 1200) return;
    const names = Q.freshList.map(cxName); Q.freshList = [];
    Q.toast = '<b>' + esc(L('圖鑑新增 ' + names.length + ' 項', names.length + ' new codex entr' + (names.length > 1 ? 'ies' : 'y'))) + '</b><span>' + esc(names.join(L('、', ', '))) + '</span><span>' + esc(L('在大廳打開「圖鑑」查看。', 'Open the codex in the lobby to read about them.')) + '</span>';
  }
  function achToast() {
    ACH.tick(R.frameDt || .016);
    const f = ACH.takeFresh(); if (f.length) Q.achList = (Q.achList || []).concat(f);
    if (!Q.achList || !Q.achList.length || Q.view || Q.toast || performance.now() - (Q.toastT || 0) < 3200) return;
    const a = Q.achList.shift();
    Q.toast = '<b>' + esc(L('成就解鎖：' + a[2], 'Achievement: ' + a[3])) + '</b><span>' + esc(L(a[4], a[5])) + '</span>';
    sfx('coin', CAM.x, CAM.z, .9, 1); if (G.B) fxFirework(G.B.beacon.x, G.B.beacon.y + 3, G.B.beacon.z, [2.4, 1.9, .8]);
  }
  function achHTML() {
    const [a, b] = ACH.count();
    let h = '<p class="lb-note">' + L('成就只在學習模式中獲得，記錄保存在這部電腦。已獲得 ' + a + ' / ' + b + ' 個。', 'Achievements are earned in learning runs and kept on this computer. ' + a + ' of ' + b + ' earned.') + '</p><ul class="lb-ach">';
    for (const x of ACH.LIST) {
      const got = ACH.has(x[0]), p = got ? null : ACH.progress(x);
      h += '<li class="' + (got ? 'got' : '') + '"><canvas data-icon="' + x[1] + '" width="26" height="26" aria-hidden="true"></canvas><span><b>' + esc(L(x[2], x[3])) + '</b><small>' + esc(L(x[4], x[5])) + '</small>' +
        (got ? '<em>' + esc(L('已獲得 ', 'Earned ') + new Date(ACH.when(x[0])).toLocaleDateString(S.lang === 'en' ? 'en-GB' : 'zh-HK')) + '</em>'
          : p ? '<span class="lb-meter" aria-hidden="true"><i style="width:' + Math.min(100, Math.round(p[0] / p[1] * 100)) + '%"></i></span><em>' + Math.min(p[0], p[1]) + ' / ' + p[1] + '</em>' : '<em>' + L('未獲得', 'Not yet') + '</em>') + '</span></li>';
    }
    return h + '</ul>';
  }
  function resetProgress() {
    S.stats = {}; S.seq = 0; S.total = 0; S.right = 0; S.bestStreak = 0; S.bestWave = 0; S.bestFloor = 0; S.loadout = DEFAULT_LOAD.slice(); S.name = LB.player ? LB.player.name : ''; CODEX.reset(); ACH.reset(); TUT.reset(); INTRO.reset(); Q.cxSel = null; Q.floorSel = 0;
    Q.recent.length = 0; Q.resetArm = false; save(); renderLobby();
  }
  function rankOf(n) { let i = 0; while (i + 1 < RANKS.length && n >= RANKS[i + 1][0]) i++; return i; }
  const landName = b => L(LANDZH[b.key] || b.name, b.name);

  // A title drawn as pixel art: the glyphs are rendered small, thresholded, shaded like embers
  // and outlined, then scaled up with crisp pixels. Works with whatever CJK font the computer has.
  function pixelTitle(cv, str) {
    const fs = 30, font = '900 ' + fs + 'px "Noto Serif TC","Noto Serif CJK TC","Source Han Serif TC","PMingLiU","MingLiU","Songti TC",serif';
    const o = document.createElement('canvas'), oc = o.getContext('2d'); oc.font = font;
    const w = Math.ceil(oc.measureText(str).width) + 8, h = fs + 12; o.width = w; o.height = h;
    oc.font = font; oc.textBaseline = 'middle'; oc.fillStyle = '#fff'; oc.fillText(str, 4, h / 2 + 1);
    const src = oc.getImageData(0, 0, w, h).data, on = (x, y) => x >= 0 && y >= 0 && x < w && y < h && src[(y * w + x) * 4 + 3] > 120;
    let top = h, bot = 0; for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if (on(x, y)) { top = Math.min(top, y); bot = Math.max(bot, y); }
    cv.width = w; cv.height = h + 2; const c = cv.getContext('2d'), img = c.createImageData(w, h + 2), d = img.data;
    const stops = [[0, [255, 246, 214]], [.3, [255, 205, 90]], [.62, [255, 128, 44]], [1, [176, 46, 22]]];
    const grad = t => { for (let i = 1; i < stops.length; i++) if (t <= stops[i][0]) { const a = stops[i - 1], b = stops[i], k = (t - a[0]) / (b[0] - a[0]); return a[1].map((v, j) => v + (b[1][j] - v) * k); } return stops[3][1]; };
    const put = (x, y, r, g, b, a) => { const i = (y * w + x) * 4; d[i] = r; d[i + 1] = g; d[i + 2] = b; d[i + 3] = a; };
    for (let y = 0; y < h + 2; y++) for (let x = 0; x < w; x++) {
      if (on(x, y)) { const col = grad((y - top) / Math.max(1, bot - top)); const hi = !on(x, y - 1) ? 1.12 : 1; put(x, y, Math.min(255, col[0] * hi), Math.min(255, col[1] * hi), Math.min(255, col[2] * hi), 255); }
      else if (on(x - 1, y) || on(x + 1, y) || on(x, y - 1) || on(x, y + 1) || on(x - 1, y - 1) || on(x + 1, y - 1)) put(x, y, 26, 10, 5, 255);
      else if (on(x, y - 2) || on(x - 1, y - 2)) put(x, y, 0, 0, 0, 150);
    }
    c.putImageData(img, 0, 0); cv.style.setProperty('--w', w); cv.style.setProperty('--h', h + 2);
  }
  function pixelLatin(cv, str, col) {
    const w = PX.measure(str) + 2, h = PX.LINE + 2; cv.width = w; cv.height = h; const c = cv.getContext('2d'); c.imageSmoothingEnabled = false;
    PX.text(c, str, 1, 1, 1, col, { outline: '#1a0a05' }); cv.style.setProperty('--w', w); cv.style.setProperty('--h', h);
  }
  // A tiny pixel landscape for each land: sky, ridges, ground, the beacon, and the land's own touch.
  const SCENE = {
    oasis: ['#2a1828', '#c88a5a', '#8a5a3a', '#e8b46a', '#7fd090'], thaw: ['#0e1626', '#3b5670', '#2a4a22', '#4a7a34', '#ffffff'],
    gloom: ['#020306', '#0a1018', '#101820', '#16222a', '#9ab8ff'], deep: ['#000000', '#120e0a', '#2a2018', '#3a2e22', '#ffb050'], rift: ['#140c12', '#3a2a3a', '#4a3a4a', '#5a4040', '#bfe4ff'],
    ashen: ['#1a1016', '#4a2a24', '#3a2a26', '#6a4a3a', '#ff8a3c'], frost: ['#0e1626', '#3b5670', '#7a9ab8', '#d8ecf8', '#ffffff'],
    fen: ['#0c1612', '#2c4436', '#2a3a30', '#4a6a4e', '#a8d8b0'], ember: ['#140806', '#3a1a12', '#2a120c', '#4a1e12', '#ff6a2a'],
    dunes: ['#2a1828', '#c88a5a', '#8a5a3a', '#e8b46a', '#ffe2a0'], crystal: ['#0c0a1c', '#2e2450', '#3a2e66', '#4a3a7a', '#c8a8ff'],
    storm: ['#0a0c14', '#262c3c', '#3a4256', '#4a5266', '#cfe0ff'], verdant: ['#0a140a', '#22381c', '#2a4a22', '#4a7a34', '#86c55a'],
    maple: ['#6cbcec', '#d6eef8', '#6aa040', '#86bc4c', '#f07a2c'], blossom: ['#8ccff2', '#f6e6f0', '#78b450', '#96ca5e', '#f6a8c4'], // Gardens: 78g-gardens.js
  };
  function landScene(cv, key) {
    const P = SCENE[key] || SCENE.ashen, W = 48, H = 26, c = cv.getContext('2d'); cv.width = W; cv.height = H;
    const hex = s => [1, 3, 5].map(i => parseInt(s.slice(i, i + 2), 16)), mix = (a, b, k) => 'rgb(' + hex(a).map((v, i) => Math.round(v + (hex(b)[i] - v) * k)).join(',') + ')';
    for (let y = 0; y < H; y++) { c.fillStyle = mix(P[0], P[1], y / H); c.fillRect(0, y, W, 1); }
    const seed = key.length * 7.3; let r = 1; const rnd2 = () => (r = (r * 16807 + seed * 97) % 2147483647) / 2147483647;
    if (key === 'dunes') { c.fillStyle = P[4]; c.fillRect(34, 5, 4, 4); c.fillRect(33, 6, 6, 2); }
    if (key === 'storm') { c.fillStyle = P[4]; for (const [x, y] of [[30, 2], [29, 3], [29, 4], [28, 5], [29, 5], [29, 6], [28, 7], [27, 8]]) c.fillRect(x, y, 1, 1); }
    for (let x = 0; x < W; x++) { const m = 13 + Math.round(Math.sin(x * .19 + seed) * 3 + Math.sin(x * .47 + seed * 2) * 1.5); c.fillStyle = P[2]; c.fillRect(x, m, 1, H - m); if (key === 'frost' && Math.sin(x * .19 + seed) > .5) { c.fillStyle = P[4]; c.fillRect(x, m, 1, 1); } }
    for (let x = 0; x < W; x++) { const g = 19 + Math.round(Math.sin(x * .13 + seed * 3) * 1.2); c.fillStyle = P[3]; c.fillRect(x, g, 1, H - g); }
    c.fillStyle = P[4];
    if (key === 'ember') for (let x = 0; x < W; x++) c.fillRect(x, 22 + Math.round(Math.sin(x * .3) * .8), 1, 1);
    if (key === 'crystal') for (const x of [6, 14, 37, 43]) { c.fillRect(x, 15, 1, 5); c.fillRect(x - 1, 17, 3, 3); }
    if (key === 'verdant') for (const x of [5, 11, 36, 42]) { c.fillStyle = '#1a2e14'; c.fillRect(x, 18, 1, 3); c.fillStyle = P[4]; c.fillRect(x - 2, 14, 5, 4); c.fillRect(x - 1, 13, 3, 1); }
    if (key === 'fen') { c.globalAlpha = .35; c.fillRect(0, 17, W, 2); c.globalAlpha = 1; }
    if (key === 'gloom') { c.fillStyle = '#ff5040'; for (const [x, y] of [[8, 20], [10, 20], [38, 21], [40, 21]]) c.fillRect(x, y, 1, 1); c.fillStyle = '#05080a'; for (const x of [3, 14, 33, 44]) { c.fillRect(x, 10, 2, 11); c.fillRect(x - 3, 8, 8, 4); } }
    if (key === 'deep') { c.fillStyle = '#5a3a1c'; for (const x of [6, 36]) { c.fillRect(x, 11, 1, 10); c.fillRect(x + 7, 11, 1, 10); c.fillRect(x, 11, 8, 1); } c.fillStyle = P[4]; c.fillRect(9, 13, 2, 2); c.fillRect(39, 13, 2, 2); }
    if (key === 'oasis') { c.fillStyle = '#3a8a4a'; for (let x = 28; x < W; x++) c.fillRect(x, 20 + Math.round(Math.sin(x * .2) * .8), 1, 1); c.fillStyle = '#2a6a3a'; for (const x of [34, 41]) { c.fillRect(x, 14, 1, 6); c.fillRect(x - 2, 13, 5, 2); } }
    if (key === 'thaw') { c.fillStyle = '#ffffff'; for (let x = 26; x < W; x++) c.fillRect(x, 19 + Math.round(Math.sin(x * .13) * 1.2), 1, 1); c.fillStyle = '#5a9a3a'; for (const x of [6, 13]) { c.fillRect(x - 2, 14, 5, 4); c.fillRect(x, 18, 1, 3); } }
    if (key === 'rift') { c.fillStyle = '#d8ecf8'; for (let x = 26; x < W; x++) c.fillRect(x, 19 + Math.round(Math.sin(x * .13) * 1.2), 1, 1); c.fillStyle = '#ff6a2a'; for (let x = 0; x < 22; x++) c.fillRect(x, 22 + Math.round(Math.sin(x * .3) * .8), 1, 1); }
    if (key === 'frost' || key === 'ashen' || key === 'storm') for (let i = 0; i < 14; i++) { c.globalAlpha = key === 'storm' ? .5 : .85; c.fillRect(Math.floor(rnd2() * W), Math.floor(rnd2() * 18), 1, key === 'storm' ? 2 : 1); c.globalAlpha = 1; }
    if (typeof GARDEN !== 'undefined' && GARDEN.scene[key]) GARDEN.scene[key](c, W, H); // Gardens: their trees and landmark (78g-gardens.js)
    c.fillStyle = '#14100c'; c.fillRect(21, 12, 6, 9); c.fillRect(20, 11, 8, 2); c.fillRect(20, 9, 2, 2); c.fillRect(26, 9, 2, 2);
    c.fillStyle = '#ff8a3c'; c.fillRect(23, 8, 2, 3); c.fillStyle = '#ffe2a0'; c.fillRect(23, 9, 2, 1); c.fillStyle = '#ffb04a'; c.fillRect(23, 14, 2, 2);
  }

  // ---- Codex drawer --------------------------------------------------------------------------
  function cxName(key) {
    const id = key.slice(2), k = key[0];
    if (k === 't') return L(TNAME[id] ? TNAME[id][0] : id, TOWER[id] ? TOWER[id].name : id);
    if (k === 'e') return L(EZH[id] ? EZH[id][0] : id, ELITE[id] ? ELITE[id].name : id);
    return L(MZH[id] ? MZH[id][0] : id, MON[id] ? MON[id].name : id);
  }
  const CXTABS = [['m', '怪物', 'Monsters'], ['b', '首領', 'Bosses'], ['t', '塔', 'Towers'], ['e', '精英', 'Elites']];
  function cxKeys(t) { return t === 'm' ? CODEX.MONS.map(k => 'm:' + k) : t === 'b' ? CODEX.BOSSES.map(k => 'm:' + k) : t === 't' ? ALL_KINDS.map(k => 't:' + k) : ELITE_KEYS.map(k => 'e:' + k); }
  function cxPic(key, big) {
    const id = key.slice(2), k = key[0], im = CODEX.has(key) && CODEX.img(key);
    if (!CODEX.has(key)) return '<span class="cx-pic lock' + (big ? ' big' : '') + '" aria-hidden="true"><i>?</i></span>';
    if (im) return '<span class="cx-pic' + (big ? ' big' : '') + '" aria-hidden="true"><img alt="" src="' + im + '"></span>';
    if (k === 'e') { const c = ELITE[id].hex; return '<span class="cx-pic el' + (big ? ' big' : '') + '" aria-hidden="true" style="--ec:' + c + '"><i></i></span>'; }
    return '<span class="cx-pic' + (big ? ' big' : '') + '" aria-hidden="true"><canvas data-icon="' + (k === 't' ? TOWER[id].icon : 'skull') + '" width="26" height="26"></canvas></span>';
  }
  function floorName(f) { const i = (f - 1) % DUNGEON.length, b = BIOMES.find(x => x.key === DUNGEON[i]); return floorOpen(i) && b ? landName(b) : '？？？'; }
  function cxHint(key) {
    const id = key.slice(2), k = key[0];
    if (k === 't') return isUnlocked(id) ? L('在戰場上建造一次就會記錄。', 'Build it once in a run to record it.') : L('累計答對 ' + UNLOCK[id] + ' 題解鎖，然後建造一次。', 'Unlocks at ' + UNLOCK[id] + ' right answers; then build it once.');
    if (k === 'e') return L('精英怪物隨機出現，越深越常見。', 'Elites turn up at random, more often deeper down.');
    if (MON[id].boss) { const f = CODEX.bossFloor[id]; return f ? L('第 ' + f + ' 層的首領（' + floorName(f) + '）。', 'The boss of floor ' + f + ' (' + floorName(f) + ').') : L('深處的首領。', 'A boss from deep down.'); }
    const f = CODEX.firstFloor(id); return f ? L('最早在第 ' + f + ' 層出沒（' + floorName(f) + '）。', 'First turns up on floor ' + f + ' (' + floorName(f) + ').') : L('繼續深入地城就會遇到。', 'Go deeper to meet it.');
  }
  function cxTraits(d) {
    const t = [], ab = (zh, en) => t.push(L(zh, en));
    if (d.fly) ab('飛行', 'Flying'); if (d.armor) ab('護甲 ' + Math.round(d.armor * 100) + '%', 'Armour ' + Math.round(d.armor * 100) + '%'); if (d.slowRes) ab('難以減速', 'Hard to slow');
    if (d.split) ab('死後分裂', 'Splits on death'); if (d.summon) ab('召喚' + (MZH[d.summon.type] ? MZH[d.summon.type][0] : ''), 'Summons ' + (MON[d.summon.type] ? MON[d.summon.type].name.toLowerCase() + 's' : ''));
    if (d.regen) ab('回血', 'Regenerates'); if (d.ghost) ab('隱沒', 'Fades'); if (d.slip) ab('溜過步兵', 'Slips past footmen'); if (d.hop) ab('跳躍', 'Hops');
    if (d.explode) ab('自爆', 'Explodes'); if (d.aura) ab('加速光環', 'Haste aura'); if (d.frenzy) ab('越傷越快', 'Frenzy'); if (d.stomp) ab('冰封踏地', 'Freezing stomp');
    if (d.hex) ab(d.hex.fx === 'web' ? '蛛網' : d.hex.fx === 'curse' ? '詛咒' : '藤蔓', d.hex.fx === 'web' ? 'Webs' : d.hex.fx === 'curse' ? 'Curse' : 'Vines'); if (d.ward) ab('水晶護盾', 'Crystal shields'); if (d.storm) ab('召雷', 'Lightning'); if (d.enrage) ab('瀕死狂暴', 'Enrages');
    return t;
  }
  function cxDetail(key) {
    const id = key.slice(2), k = key[0], has = CODEX.has(key);
    let h = '<div class="cx-card">' + cxPic(key, true) + '<div class="cx-info"><h3>' + esc(has ? cxName(key) : '？？？') + (has && S.lang !== 'en' ? '<small>' + esc(k === 't' ? TOWER[id].name : k === 'e' ? ELITE[id].name : MON[id].name) + '</small>' : '') + '</h3>';
    if (!has) return h + '<p>' + esc(L('尚未發現。', 'Not discovered yet.')) + '</p><p class="cx-hint">' + esc(cxHint(key)) + '</p></div></div>';
    const stat = (a, b) => '<span><b>' + b + '</b>' + esc(a) + '</span>';
    if (k === 't') {
      const d = TOWER[id], hits = d.air && d.ground ? L('地面及飛行', 'Ground and air') : d.ground ? L('只打地面', 'Ground only') : L('不攻擊', 'No attack');
      h += '<p>' + esc(L(TDESC[id][0], TDESC[id][1])) + '</p><div class="cx-stats">' + stat(L('造價', 'Cost'), d.cost[0]) + stat(L('射程', 'Range'), d.range[0] + '–' + d.range[TOWER_MAX]) + (d.dmg ? stat(L('傷害', 'Damage'), d.dmg[0] + '–' + d.dmg[TOWER_MAX]) : d.aura ? stat(L('增益', 'Aura'), '+' + Math.round(d.aura[0] * 100) + '–' + Math.round(d.aura[TOWER_MAX] * 100) + '%') : stat(L('金幣', 'Gold'), '+' + d.gold[0] + '–' + d.gold[TOWER_MAX])) + stat(L('生命', 'Health'), (TOWER_HP[id] || 180) + '–' + Math.round((TOWER_HP[id] || 180) * TIER_HP[TOWER_MAX])) + stat(L('等級', 'Levels'), TOWER_MAX + 1) + stat(L('已建造', 'Built'), CODEX.builds(id)) + '</div><p class="cx-tr"><em>' + esc(hits) + '</em></p>';
    } else if (k === 'e') {
      h += '<p>' + esc(L(EZH[id][1], ELITE[id].tip)) + '</p><p class="cx-hint">' + esc(L('精英怪物生命多 60%，掉落雙倍金幣。', 'Elites have 60% more health and drop double gold.')) + '</p>';
    } else {
      const d = MON[id], m = MZH[id] || ['', '', d.tip || ''];
      h += '<p>' + esc(L(m[1], m[2] || d.tip || '')) + '</p><div class="cx-stats">' + stat(L('生命', 'Health'), d.hp) + stat(L('速度', 'Speed'), d.spd) + stat(L('金幣', 'Gold'), d.bounty) + stat(L('擊敗', 'Defeated'), CODEX.kills(id)) + '</div>';
      const tr = cxTraits(d); tr.push(L('漏走扣 ' + d.lives + ' 點烽火', 'Costs ' + d.lives + ' li' + (d.lives > 1 ? 'ves' : 'fe') + ' if it gets through'));
      h += '<p class="cx-tr">' + tr.map(x => '<em>' + esc(x) + '</em>').join('') + '</p>';
    }
    const f = CODEX.firstSeen(key); if (f) h += '<p class="cx-hint">' + esc(k === 't' ? L('首次建造於第 ' + f + ' 層', 'First built on floor ' + f) : L('首次遇見於第 ' + f + ' 層', 'First met on floor ' + f)) + '</p>';
    return h + '</div></div>';
  }
  function codexHTML() {
    const [n, all] = CODEX.count(), keys = cxKeys(Q.cxTab), sel = keys.includes(Q.cxSel) ? Q.cxSel : (keys.find(k => CODEX.has(k)) || keys[0]);
    let h = '<div class="cx-top"><span class="lb-meter" aria-hidden="true"><i style="width:' + Math.round(n / all * 100) + '%"></i></span><small>' + esc(L('完成度 ' + n + ' / ' + all, n + ' of ' + all + ' found')) + '</small></div>';
    h += '<div class="cx-tabs" role="tablist">' + CXTABS.map(([t, zh, en]) => { const ks = cxKeys(t), c = ks.filter(k => CODEX.has(k)).length; return '<button type="button" role="tab" class="lb-btn sm" data-act="cxtab" data-t="' + t + '" aria-selected="' + (Q.cxTab === t) + '">' + esc(L(zh, en)) + ' <small>' + c + '/' + ks.length + '</small></button>'; }).join('') + '</div>';
    h += cxDetail(sel) + '<div class="cx-grid">';
    for (const k of keys) h += '<button type="button" class="cx-tile' + (k === sel ? ' on' : '') + (CODEX.has(k) ? '' : ' lock') + '" data-act="cx" data-k="' + k + '" aria-pressed="' + (k === sel) + '">' + cxPic(k) + '<span>' + esc(CODEX.has(k) ? cxName(k) : '？？？') + '</span></button>';
    return h + '</div><p class="lb-note">' + esc(L('在學習模式中遇見怪物、建造新塔，圖鑑就會記錄，並拍下它第一次清楚出現在戰場上的樣子。', 'Meeting a monster or building a tower in a learning run records it, with a snapshot from the first time it stands in clear view.')) + '</p>';
  }

  // An unexplored floor: the scene sunk in darkness with a question mark.
  function fogScene(cv) {
    const c = cv.getContext('2d'), W = cv.width, H = cv.height; c.fillStyle = 'rgba(4,4,8,.86)'; c.fillRect(0, 0, W, H);
    const Qm = [' #### ', '##  ##', '    ##', '   ## ', '  ##  ', '  ##  ', '      ', '  ##  '];
    Qm.forEach((row, y) => [...row].forEach((ch, x) => { if (ch === '#') { c.fillStyle = y === 0 || Qm[y - 1][x] !== '#' ? '#b8a8c0' : '#7a6a84'; c.fillRect(21 + x, 7 + y * 1.5 | 0, 1, 2); } }));
  }
  const DRAWER = { codex: ['圖鑑', 'Codex'], towers: ['出戰塔', 'Towers'], topics: ['課題', 'Topics'], how: ['玩法', 'How to play'], set: ['設定', 'Settings'], board: ['排行榜', 'Leaderboard'], player: ['玩家名字', 'Player name'], ach: ['成就', 'Achievements'], beacon: ['烽火育成', 'Grow the beacon'] };
  function drawerBody(t) {
    if (t === 'beacon') return beaconHTML(L, esc);
    if (t === 'topics') {
      let h = '<p class="lb-note">' + L('只會出已勾選課題的題目（至少選一個）。橫條是你在該課題答對過的比例。', 'Questions come only from the ticked topics (at least one). Each bar is how much of that topic you have got right.') + '</p><div class="lb-topics">';
      for (const [k, code, zh, codeEn, en] of TOPICS) {
        const all = BANK.filter(q => q.t === k), c = all.filter(q => S.stats[q.id] && S.stats[q.id].c).length, w = all.filter(q => S.stats[q.id] && S.stats[q.id].w).length, pc = all.length ? Math.round(c / all.length * 100) : 0;
        h += '<label class="lb-topic"><input type="checkbox" data-topic="' + k + '"' + (S.topics.includes(k) ? ' checked' : '') + '><span class="lb-tn"><small>' + esc(L(code, codeEn)) + '</small>' + esc(L(zh, en)) + '</span><span class="lb-tm"><span class="lb-meter" aria-hidden="true"><i style="width:' + pc + '%"></i></span><small>' + c + '/' + all.length + (w ? ' · ' + L('錯 ', 'missed ') + w : '') + '</small></span></label>';
      }
      return h + '</div>';
    }
    if (t === 'towers') return loadoutHTML();
    if (t === 'board') return boardHTML();
    if (t === 'ach') return achHTML();
    if (t === 'player') return playerHTML();
    if (t === 'codex') return codexHTML();
    if (t === 'how') {
      const li = (a, b) => '<li><b>' + esc(a) + '</b><span>' + esc(b) + '</span></li>';
      return '<ol class="lb-how">' +
        li(L('先答題，後行動', 'Answer first, then act'), L('建塔、升級、出售或提早召喚下一波，都要先答對一題。答對就執行，還有金幣獎勵；連續答對越多，獎勵越多。', 'Building, upgrading, selling or calling the next wave early all need one right answer. It pays bonus gold, more for a streak.')) +
        li(L('答錯不要緊', 'Wrong is fine'), L('行動取消，你會看到解說，那題稍後會再出現。「錯題特訓」會先出你答錯過的題目。', 'The command is cancelled, you see the explanation, and the question comes back. A review run asks your missed questions first.')) +
        li(L('祝福', 'Boons'), L('第 3 波後及打倒首領後，答一題換一個祝福，維持到烽火熄滅。題目越難，越易抽到稀有祝福。', 'After wave 3 and after each boss, answer for a boon that lasts until the beacon goes out. Harder questions give better odds.')) +
        li(L('地形與預兆', 'Lands and omens'), L('每個戰場有地形效果，開戰時再抽兩個預兆，可能幫你，也可能幫怪物。', 'Every land has an effect, plus two omens that can help you or the monsters.')) +
        li(L('精英怪', 'Elites'), L('彩色外框的怪物有特殊能力：護盾、迅捷、再生、抗性或復仇（死時令附近的塔暈眩）。', 'A coloured frame means a trait: shield, swift, regenerating, warded or vengeful (stuns nearby towers when it dies).')) +
        li(L('地城征途', 'The dungeon'), L('地城有 ' + DUNGEON.length + ' 層，每層 5 波，第 5 波是首領。打倒首領就下到下一層，祝福會一直保留；烽火熄滅就要由第 1 層重新開始。', 'The dungeon has ' + DUNGEON.length + ' floors of 5 waves; the fifth is a boss. Beat it to go down a floor, keeping your boons. If the beacon goes out, you start again from floor 1.')) +
        li(L('天氣與災害', 'Weather and hazards'), L('每個地區有自己的天氣：下雨令電系塔（風暴尖塔、雷鳴鐘樓）更強、火系塔更弱；下雪幫冰系；熱浪幫火系；濃霧和沙暴令射程變短。每個地區還有自己的災害，例如山泥傾瀉、沼澤吞噬、古樹倒塌，會先發出警告；第 4 級或以上的塔只會失效，不會被摧毀。', 'Every land has its own weather: rain makes shock towers (storm spire, thunder bell) stronger and fire towers weaker; snow helps ice; heat helps fire; fog and sandstorms shorten range. Each land also has a hazard, such as a rockslide, a sinkhole or a falling tree, with a warning first. Towers of level 4 or more are only knocked out, not destroyed.')) +
        li(L('元素反應', 'Reactions'), L('兩種元素先後擊中同一怪物：雨中電＝導電、冰後火＝融化、火後冰＝蒸氣爆、冰後鋼＝碎冰、火後風＝火旋風、毒後火＝毒爆。', 'Two elements on one monster: rain+shock = conduct, ice then fire = melt, fire then ice = steam, ice then steel = shatter, fire then wind = firestorm, poison then fire = toxic blast.')) +
        li(L('絕技與弱點', 'Ultimates, weak points'), L('第 6 級塔：升級鍵變成絕技（U）。首領出現：按骷髏鍵（B）答題，暴露弱點。', 'Level-6 towers: the upgrade button becomes an ultimate (U). Bosses: press the skull (B) and answer to expose a weak point.')) +
        li(L('地圖機關', 'Map machines'), L('地圖機關從第 3 層起逐一出現，第一次遇到時會有說明。洪水令淹水的塔變弱：開動抽水機。橋上可以放下閘門。較深的樓層會有黑暗：塔只打得到燈光下的怪物，點擊烽燈並答題。', 'Map machines appear one by one from floor 3, with a card the first time. Floods weaken towers in water: run the pump. Drop the gate on the bridge. Deeper floors bring darkness: towers only hit lit monsters, so click a lamp post and answer.')) +
        li(L('地形', 'Terrain'), L('地道：怪物在石頂下看不見也打不中。泥沼減速、冰面加速。巢穴會在路中段放出怪物。發光的符文塔位：傷害、射程或攻速提升。', 'Tunnels hide monsters under rock. Mud slows them and ice speeds them up. Nests release monsters partway along. Glowing rune pads boost damage, range or speed.')) +
        li(L('素材', 'Materials'), L('首領、精英和重型怪物會掉素材（精鐵、魔晶、首領之核），點擊拾取。第 5、6 級和強力的塔升級要用素材。', 'Bosses, elites and heavy monsters drop materials (iron ore, arcane crystal, boss core); click to pick them up. Levels 5 and 6, and strong towers, need them.')) +
        li(L('烽火育成', 'Grow the beacon'), L('答題、過波、過層賺烽火精華，在大廳升級烽火：火箭、新星（N）、生命、光環、金幣、照明。', 'Earn embers from answers, waves and floors; spend them in the lobby on the beacon: bolt, nova (N), lives, aura, gold and light.')) +
        li(L('塔的生命', 'Tower health'), L('首領和重型怪物會攻擊路邊的塔。生命歸零的塔會失效冒煙，幾秒後自行恢復；失效期間再受重創、或被首領和破城巨漢擊中，塔就會倒塌被摧毀，只退回四分之一造價。按「修理」（R 鍵）答對一題就立即修好。升級會補滿生命。', 'Bosses and heavy monsters attack towers beside the road. A tower at zero health is knocked out for a few seconds, then recovers. Hit hard while knocked out, or struck by a boss or wallbreaker, it collapses and only a quarter of its cost comes back. Repair (R) fixes it at once for one right answer. Upgrading also restores health.')) +
        li(L('六級升級', 'Six levels'), L('每座塔可升到第 6 級。每一級塔座都會換上新的裝飾：銅環、銀環和旗、金環和寶石、藍寶石符文，第 6 級頭頂還有光環。塔座前的光點就是等級。', 'Every tower goes up to level 6. Each level changes how its base looks: bronze, then silver with pennants, gold with gems, sapphire runes, and a halo at level 6. The glowing studs in front show the level.')) +
        li(L('目標與成就', 'Targets and achievements'), L('弓箭塔、炮台等單體攻擊的塔，可在塔的選單（或按 T）切換目標：最前面、最強、最弱或最近的怪物。大廳的「成就」記錄你的里程碑。', 'Towers that shoot one monster at a time can switch target in their menu (or with T): first, strongest, weakest or nearest. The lobby Achievements page records your milestones.')) +
        li(L('排行榜', 'Leaderboard'), L('登記一個暱稱和 PIN，每局的最深層數、答對題數和最長連對就會上排行榜。換電腦時用同一名字和 PIN 登入。', 'Register a nickname and PIN and each run counts on the leaderboard: deepest floor, right answers and best streak. Sign in with the same name and PIN on another computer.')) +
        li(L('圖鑑', 'Codex'), L('遇見的怪物和建造過的塔會記入圖鑑，未遇見的會一直鎖著。', 'Monsters you meet and towers you build go into the codex. The rest stay locked.')) +
        li(L('新塔', 'New towers'), OPEN_ALL ? L('測試期間全部 ' + ALL_KINDS.length + ' 座塔已經開放，可在「出戰塔」或快捷列選 6 座。', 'While testing, all ' + ALL_KINDS.length + ' towers are open: pick any 6 under Towers or on the quick bar.') : L('累計答對越多，解鎖越多新塔（首座在 10 題）。', 'More right answers unlock more towers (the first at 10).')) +
        '</ol><div class="lb-keys">' + [['1–6', L('建塔', 'build')], ['U', L('升級／絕技', 'upgrade/ultimate')], ['B', L('首領弱點', 'boss weak point')], ['R', L('修理', 'repair')], ['T', L('目標', 'target')], ['X', L('出售', 'sell')], [L('空白鍵', 'Space'), L('提早召喚', 'call early')], ['Q', L('面板', 'panel')], ['P', L('暫停', 'pause')], ['Tab', L('加速', 'speed')], ['M', L('靜音', 'mute')]].map(([k, v]) => '<span><kbd>' + esc(k) + '</kbd>' + esc(v) + '</span>').join('') + '</div>' +
        '<p class="lb-note">' + L('老師：網址加上 <code>#topics=D,EC</code> 預設課題，<code>#unlock=all</code> 開放全部塔，<code>#lang=en</code> 轉英文。', 'Teachers: add <code>#topics=D,EC</code> to the address to set topics, <code>#unlock=all</code> to open every tower, <code>#lang=en</code> for English.') + '</p>';
    }
    const tog = (k, on, name, desc) => '<button type="button" class="lb-tog" data-act="set" data-k="' + k + '" aria-pressed="' + on + '"><span><b>' + esc(name) + '</b><small>' + esc(desc) + '</small></span><span class="lb-sw" aria-hidden="true"></span></button>';
    return '<div class="lb-sets">' + tog('sound', !AU.muted, L('聲音', 'Sound'), L('音效及背景聲（M 鍵亦可切換）', 'Effects and ambience (M also toggles)')) +
      tog('shake', S.set.shake, L('鏡頭震動', 'Screen shake'), L('爆炸及首領出場時鏡頭震動', 'The camera shakes on blasts and boss arrivals')) +
      tog('lite', S.set.lite, L('精簡特效', 'Lighter effects'), L('減少粒子，較舊的電腦更流暢', 'Fewer particles, smoother on older computers')) + '</div>' +
      '<div class="lb-danger"><p>' + L('進度只保存在這部電腦的瀏覽器內。共用電腦用完可以清除。', 'Progress is kept only in this browser on this computer. Clear it when you finish on a shared computer.') + '</p><button type="button" class="lb-btn' + (Q.resetArm ? ' warn' : '') + '" data-act="reset">' + (Q.resetArm ? L('再按一次確認清除', 'Press again to clear') : L('清除本機進度', 'Clear progress on this computer')) + '</button></div>';
  }
  // ---- Player names and the leaderboard (network side in 73-board.js) ----
  function syncName() { const n = LB.player ? LB.player.name : ''; if (S.name !== n) { S.name = n; save(); } }
  function reportRun(now) {
    if (!LB.player || !Q.run || Q.run.start || DEV.on || RUN.endless) return;
    LB.report({ floor: G.level + 1, wave: Math.max(1, waveNumber()), right: Q.run.right, asked: Q.run.asked, streak: Q.run.bestStreak }, now);
  }
  function loadBoard() {
    const by = Q.lbBy = Q.lbBy || 'floor'; Q.lbData = Q.lbData || {}; Q.lbLoad = by;
    LB.board(by).then(d => { Q.lbData[by] = d; }).catch(e => { Q.lbData[by] = { error: e.code || 'offline' }; })
      .finally(() => { if (Q.lbLoad === by) Q.lbLoad = null; if (Q.view === 'lobby' && Q.drawer === 'board') renderLobby(); });
  }
  const PERR = {
    name_taken: ['這個名字已有人用，換一個吧。', 'That name is taken. Try another.'],
    name_bad: ['名字要 2–12 個字，只可用中英文字、數字、空格、- 或 _。', 'Names are 2-12 characters: letters, Chinese characters, digits, spaces, - or _.'],
    name_rude: ['這個名字不適合，請換一個。', 'Please pick a different name.'],
    pin_bad: ['PIN 要 4 至 6 位數字。', 'The PIN must be 4 to 6 digits.'],
    login_bad: ['名字或 PIN 不正確。', 'That name and PIN do not match.'],
    locked: ['錯太多次了，請 15 分鐘後再試。', 'Too many tries. Wait 15 minutes and try again.'],
    slow: ['太頻密了，請稍後再試。', 'Too many requests. Try again in a moment.'],
    offline: ['連不上遊戲伺服器。', 'Cannot reach the game server.'],
  };
  async function onSubmit(e) {
    const f = e.target; if (!f.dataset || f.dataset.act !== 'pform') return; e.preventDefault();
    if (Q.pbusy) return;
    const name = (f.elements.pname.value || '').trim(), pin = f.elements.ppin.value || '';
    if (Q.pmode === 'reg' && pin !== (f.elements.ppin2 ? f.elements.ppin2.value : pin)) { Q.perr = L('兩次輸入的 PIN 不一樣。', 'The two PINs do not match.'); renderLobby(); refocus('[name=ppin2]'); return; }
    Q.pbusy = true; Q.perr = null; renderLobby();
    try { await (Q.pmode === 'reg' ? LB.register(name, pin) : LB.login(name, pin)); syncName(); Q.lbData = {}; Q.formClear = true; sfx('coin', CAM.x, CAM.z, .9, 1); Q.toast = '<b>' + esc(L('歡迎，' + LB.player.name + '！', 'Welcome, ' + LB.player.name + '!')) + '</b><span>' + esc(L('之後每局的成績都會上排行榜。', 'Your runs now count on the leaderboard.')) + '</span>'; }
    catch (err) { const m = PERR[err.code]; Q.perr = m ? L(m[0], m[1]) : L('出錯了（' + err.code + '），請再試。', 'Something went wrong (' + err.code + '). Try again.'); sfx('uiDeny', CAM.x, CAM.z, .6); }
    Q.pbusy = false; renderLobby(); if (Q.perr) refocus('[name=pname]');
  }
  function playerHTML() {
    const p = LB.player;
    if (p) return '<p class="lb-note">' + L('你已登記為', 'You are signed in as') + '</p><p class="lb-me-name">' + esc(p.name) + '</p>' +
      '<p class="lb-note">' + L('在其他電腦或手機，用同一個名字和 PIN 登入，成績就會合併計算。忘記 PIN 可以請老師重設。', 'On another computer or phone, sign in with the same name and PIN and your runs add up. If you forget your PIN, ask your teacher to reset it.') + '</p>' +
      '<button type="button" class="lb-btn' + (Q.outArm ? ' warn' : '') + '" data-act="signout">' + (Q.outArm ? L('再按一次確定登出', 'Press again to sign out') : L('在這部電腦登出', 'Sign out on this computer')) + '</button>';
    if (LB.online === false) return '<p class="lb-note">' + L('連不上遊戲伺服器，暫時不能登記名字。遊戲照樣可以玩，進度會保存在這部電腦。', 'The game server cannot be reached, so names cannot be registered right now. You can still play; progress stays on this computer.') + '</p>';
    const reg = Q.pmode !== 'login', fv = k => esc((Q.form && Q.form[k]) || '');
    let h = '<div class="lb-seg" role="group">' + [['reg', L('登記新名字', 'New name')], ['login', L('已有名字', 'I have a name')]].map(([m, n]) => '<button type="button" class="lb-btn sm" data-act="pmode" data-m="' + m + '" aria-pressed="' + ((m === 'reg') === reg) + '">' + n + '</button>').join('') + '</div>';
    h += '<form class="lb-form" data-act="pform" autocomplete="off">';
    h += '<label><span>' + L('名字（2–12 個字）', 'Name (2-12 characters)') + '</span><input name="pname" data-keep="pname" maxlength="12" value="' + fv('pname') + '" required spellcheck="false" autocapitalize="off"></label>';
    h += '<label><span>' + L('PIN（4–6 位數字）', 'PIN (4-6 digits)') + '</span><input name="ppin" data-keep="ppin" type="password" inputmode="numeric" pattern="[0-9]{4,6}" maxlength="6" value="' + fv('ppin') + '" required></label>';
    if (reg) h += '<label><span>' + L('再輸入一次 PIN', 'PIN again') + '</span><input name="ppin2" data-keep="ppin2" type="password" inputmode="numeric" pattern="[0-9]{4,6}" maxlength="6" value="' + fv('ppin2') + '" required></label>';
    if (Q.perr) h += '<p class="lb-err" role="alert">' + esc(Q.perr) + '</p>';
    h += '<button type="submit" class="lb-btn"' + (Q.pbusy ? ' disabled' : '') + '>' + (Q.pbusy ? L('請稍候…', 'One moment…') : reg ? L('登記', 'Register') : L('登入', 'Sign in')) + '</button></form>';
    h += '<p class="lb-note">' + (reg ? L('請用暱稱，不要用真實姓名：排行榜上所有人都看得到這個名字。記住你的 PIN，換電腦時要用。', 'Use a nickname, not your real name: everyone can see it on the leaderboard. Remember your PIN; you need it on another computer.')
      : L('輸入登記時的名字和 PIN。', 'Enter the name and PIN you registered with.')) + '</p>';
    return h;
  }
  function boardHTML() {
    const by = Q.lbBy || 'floor', d = Q.lbData && Q.lbData[by];
    const TABS = [['floor', L('最深層數', 'Deepest')], ['right', L('累計答對', 'Right answers')], ['streak', L('最長連對', 'Best streak')]];
    let h = '<div class="lb-seg" role="group" aria-label="' + L('排名方式', 'Rank by') + '">' + TABS.map(([k, n]) => '<button type="button" class="lb-btn sm" data-act="lbby" data-by="' + k + '" aria-pressed="' + (k === by) + '">' + n + '</button>').join('') + '</div>';
    if (!LB.player && LB.online !== false) h += '<p class="lb-note lb-cta">' + L('未登記名字，成績不會上榜。', 'Your runs are not on the board until you register a name.') + ' <button type="button" class="lb-btn sm" data-act="pgo">' + L('登記名字', 'Register a name') + '</button></p>';
    if (!d) return h + '<p class="lb-note">' + L('載入中…', 'Loading…') + '</p>';
    if (d.error) return h + '<p class="lb-note">' + (d.error === 'offline' ? L('連不上遊戲伺服器，排行榜暫時看不到。', 'The game server cannot be reached, so the leaderboard is not available.') : L('排行榜載入失敗，請再試。', 'The leaderboard did not load. Try again.')) + '</p>';
    const val = r => by === 'floor' ? L('第 ' + r.value + ' 層', 'Floor ' + r.value) : by === 'right' ? r.value + L(' 題', '') : r.value + L(' 連', '');
    const sub = r => by === 'floor' ? L('第 ' + r.wave + ' 波', 'wave ' + r.wave) : by === 'right' ? L('正確率 ', '') + r.acc + '%' + L('', ' right') : '';
    const row = (r, me) => '<li class="' + (me ? 'me' : '') + (r.rank <= 3 ? ' top' + r.rank : '') + '"><span class="lb-rk">' + r.rank + '</span><span class="lb-nm">' + esc(r.name) + '</span><span class="lb-v"><b>' + esc(val(r)) + '</b>' + (sub(r) ? '<small>' + esc(sub(r)) + '</small>' : '') + '</span></li>';
    if (!d.rows.length) return h + '<p class="lb-note">' + L('暫時未有人上榜。完成一局就會成為第一個！', 'Nobody is on the board yet. Finish a run to be the first!') + '</p>';
    h += '<ol class="lb-board">' + d.rows.map(r => row(r, r.me)).join('') + '</ol>';
    if (d.me && !d.rows.some(r => r.me)) h += '<ol class="lb-board lb-mine">' + row(d.me, true) + '</ol>';
    else if (LB.player && !d.me) h += '<p class="lb-note">' + L('你未有成績。開始守城，答對題目就會上榜。', 'You have no score here yet. Start a run and answer some questions.') + '</p>';
    return h + '<p class="lb-note">' + L('共 ' + d.players + ' 位玩家。成績在遊戲中途及每局結束時更新。', d.players + ' player' + (d.players === 1 ? '' : 's') + '. Scores update during a run and when it ends.') + '</p>';
  }
  // ---- Lobby v3 (approved concept "v3-1") ------------------------------------------------------
  // The live battlefield fills the screen. On top of it: a small player chip (top left), the title and
  // the language switch (top right), and at the bottom one big start button beside a five-icon dock
  // (祈願 · 工坊 · 烽火 · 任務 · 更多). Everything else opens on demand in a small pixel drawer above the
  // dock (or under the chip), so most of the scene stays visible. Text that is drawn as pixel art is
  // a canvas (aria-hidden) with the same words in the button's label for screen readers.
  const lpx = (str, s, col, sh) => '<canvas class="lb-px" data-px="' + esc(str) + '" data-s="' + s + '" data-c="' + (col || '#ffd27a') + '"' + (sh ? ' data-sh="' + sh + '"' : '') + ' aria-hidden="true"></canvas>';
  const lic = (name, s) => '<canvas class="lb-ic" data-ic="' + name + '" data-s="' + (s || 2) + '" aria-hidden="true"></canvas>';
  function lobbyPaint(root) {
    const dpr = Math.max(1, Math.round(window.devicePixelRatio || 1));
    for (const cv of root.querySelectorAll('canvas.lb-px')) {
      const s = +cv.dataset.s, k = s * dpr, str = cv.dataset.px, w = PX.measure(str) + 2, h = PX.LINE + 2;
      cv.width = w * k; cv.height = h * k; cv.style.width = w * s + 'px'; cv.style.height = h * s + 'px';
      const c = cv.getContext('2d'); c.imageSmoothingEnabled = false; PX.text(c, str, 0, 0, k, cv.dataset.c, cv.dataset.sh === '0' ? {} : { shadow: cv.dataset.sh || '#05060a' });
    }
    for (const cv of root.querySelectorAll('canvas.lb-ic')) {
      const n = +cv.dataset.s, [iw, ih] = PX.iconSize(cv.dataset.ic), k = n * dpr;
      cv.width = iw * k; cv.height = ih * k; cv.style.width = iw * n + 'px'; cv.style.height = ih * n + 'px';
      const c = cv.getContext('2d'); c.imageSmoothingEnabled = false; PX.icon(c, cv.dataset.ic, 0, 0, k);
    }
  }
  // What is waiting behind each dock icon: the same checks the next-goal line uses (nextGoal, 89v-warden.js).
  function lobbyBadges() {
    const D = META.D, b = {}, em = BEACON.ember();
    if (D.charms > 0) b.draw = D.charms > 99 ? '99' : String(D.charms);
    if (D.owned.some(k => [0, 1, 2].some(i => { const l = perkLv(k, i); return l < PERK_MAX && matOK(PERK_COST[l]); }))) b.workshop = '!';
    if (BEACON.SK.some(s => BEACON.lv(s[0]) < BEACON.MAX && em >= BEACON.cost(s[0])) || Object.keys(BELEM).some(e => !D.elems.includes(e) && em >= BELEM[e][4])) b.beacon = '!';
    const qr = QUEST.ready(); if (qr) b.quests = String(qr);
    return b;
  }
  // [page or drawer, icon, short label zh, en, full name zh, en]
  // English labels that do not fit a phone's dock have a shorter twin (SHORT), shown under 760 px.
  const DOCK = [['draw', 'wish', '祈願', 'Wish', '山神祈願', "Mountain God's Blessing"], ['workshop', 'hammer', '工坊', 'Forge', '工坊', 'Workshop'], ['beacon', 'flame', '烽火', 'Beacon', '烽火育成', 'Grow the beacon'], ['quests', 'scroll', '任務', 'Quests', '今日任務', 'Daily quests'], ['more', 'gear', '更多', 'More', '更多', 'More']];
  const SHORT = { Beacon: 'Fire', Quests: 'Tasks' };
  const DTITLE = { quests: ['今日任務', 'Daily quests'], more: ['更多', 'More'], route: ['地城征途', 'The dungeon'], me: ['守城者', 'Warden'] };
  const SMALL = { quests: 1, more: 1, route: 1, me: 1 };
  const rwMini = r => Object.keys(r).filter(k => r[k]).map(k => '<span class="lb-rw">' + lic(k === 'charms' ? 'star' : k === 'embers' ? 'flame' : MATS[k].icon, 2) + lpx('x' + r[k], 2, '#ffe2a0') + '</span>').join('');
  function chipHTML() {
    const D = META.D, ri = rankOf(S.right), rk = RANKS[ri], wn = WARDEN.need(D.wlv), nm = LB.player ? LB.player.name : L('守城者', 'Warden');
    const cur = [['star', D.charms, L('祈願符', 'charms')], ['flame', BEACON.ember(), L('烽火精華', 'embers')], ...MAT_KEYS.map(k => [MATS[k].icon, G.mats[k] || 0, L(MATS[k].zh, MATS[k].en)])];
    const lab = L('守城者 ' + nm + '，等級 ' + D.wlv + '，' + rk[1] + '。', 'Warden ' + nm + ', level ' + D.wlv + ', ' + rk[2] + '. ') + cur.map(c => c[2] + ' ' + c[1]).join(L('，', ', '));
    let h = '<button type="button" class="lb-chip" data-act="tab" data-tab="me" aria-expanded="' + (Q.drawer === 'me') + '" aria-label="' + esc(lab) + '"><span class="lb-chr">';
    h += '<span class="lb-lv" aria-hidden="true"><span>' + lpx(String(D.wlv), 2, '#2a1408', '#ffe2a0') + '</span></span><span class="lb-chn"><span class="lb-chw">' + lpx(nm, 2, '#ffe2a0') + lpx(L(rk[1], rk[2]), 2, '#a79e8a') + '</span>';
    h += '<span class="lb-wxp" aria-hidden="true"><i style="width:' + Math.round(Math.min(1, D.wxp / wn) * 100) + '%"></i></span></span></span>';
    h += '<span class="lb-cur" aria-hidden="true">' + cur.map(([ic, n]) => '<span>' + lic(ic, ic === 'star' ? 2 : 1) + lpx(String(n), 2, n ? '#ffe2a0' : '#8f8676') + '</span>').join('') + '</span></button>';
    return h;
  }
  function questsHTML() {
    const QQ = QUEST.roll(), D = META.D;
    let h = '<ul class="lb-qs">';
    QQ.list.forEach((q, i) => {
      const can = !q.claimed && q.n >= q.goal, f = Math.min(1, q.n / q.goal);
      h += '<li class="' + (can ? 'hot' : q.claimed ? 'done' : '') + '"><div class="lb-qm"><div class="lb-qt"><b>' + esc(QUEST.text(q)) + '</b><small>' + Math.min(q.n, q.goal) + ' / ' + q.goal + '</small></div><span class="lb-qbar' + (f >= 1 ? ' ok' : '') + '" aria-hidden="true"><i style="width:' + Math.round(f * 100) + '%"></i></span></div>';
      h += can ? '<button type="button" class="lb-claim" data-act="qclaim" data-i="' + i + '">' + esc(L('領取', 'Claim')) + '</button>' : q.claimed ? '<em class="lb-qok">' + esc(L('已領', 'Done')) + '</em>' : '<span class="lb-qr" aria-label="' + esc(L('獎勵', 'Reward')) + '">' + rwMini(QUEST.reward(q)) + '</span>';
      h += '</li>';
    });
    h += '</ul><p class="lb-qb">' + esc(QQ.bonus ? L('今日任務全部完成！明天再來。', 'All done for today. Come back tomorrow!') : L('全部完成再得 2 個祈願符', 'Finish all three for 2 more charms')) + ' · ' + esc(L('連續登入 ' + (D.streak || 1) + ' 天', 'Login streak: ' + (D.streak || 1) + ' day' + ((D.streak || 1) > 1 ? 's' : ''))) + '</p>';
    const g = nextGoal();
    h += '<button type="button" class="lb-next" data-act="page" data-page="' + g[2] + '"><span class="lb-tri" aria-hidden="true"></span><span><small>' + esc(L('下一個目標', 'Next goal')) + '</small>' + esc(L(g[0], g[1])) + '</span></button>';
    h += '<button type="button" class="lb-btn lb-wide" data-act="page" data-page="goals">' + esc(L('守城者等級與全部目標', 'Warden level and all goals')) + '</button>';
    return h;
  }
  function moreHTML() {
    const due = dueCount(), [cxN, cxAll] = CODEX.count(), [ga, gb] = ACH.count(), deep = Math.max(1, S.bestFloor), fe = floorOpen(Q.floorSel) ? Q.floorSel : 0;
    const mi = (act, ic, label, sub, o = {}) => '<button type="button" class="lb-mi" data-act="' + act + '"' + (o.tab ? ' data-tab="' + o.tab + '"' : '') + (o.page ? ' data-page="' + o.page + '"' : '') + (o.dis ? ' disabled' : '') + '>' + lic(ic, 2) + '<span class="lb-mt"><b>' + esc(label) + '</b>' + (sub ? '<small>' + esc(sub) + '</small>' : '') + '</span>' + (o.badge ? '<i class="lb-bdg">' + lpx(String(o.badge), 2, '#fff6dc', '#7a2a14') + '</i>' : '') + '</button>';
    let h = '<div class="lb-mg">';
    h += mi('endless', 'hourglass', L('無盡試煉', 'Endless trial'), L('最佳第 ' + (META.D.bestEndless || 0) + ' 波 · 由第 ' + (fe + 1) + ' 層', 'Best wave ' + (META.D.bestEndless || 0) + ' · from floor ' + (fe + 1)));
    h += mi('review', 'bell', L('錯題特訓', 'Review run'), due ? L(due + ' 題待重溫', due + ' to review') : L('未有答錯的題目', 'Nothing missed yet'), { dis: !due, badge: due || '' });
    h += mi('tab', 'lantern', L('地城征途', 'The dungeon'), L('最深第 ' + deep + ' 層 · 樓層一覽', 'Deepest: floor ' + deep + ' · floors'), { tab: 'route' });
    h += mi('tab', 'skull', L('圖鑑', 'Codex'), cxN + ' / ' + cxAll, { tab: 'codex' });
    h += mi('tab', 'banner', L('排行榜', 'Leaderboard'), LB.online === false ? L('未連上伺服器', 'Server offline') : LB.player ? LB.player.name : L('登記名字就可上榜', 'Register to join'), { tab: 'board' });
    h += mi('tab', 'archer', L('塔與出戰', 'Towers'), QZ_loadNames(), { tab: 'towers' });
    h += mi('tab', 'prism', L('課題', 'Topics'), L('已選 ' + S.topics.length + ' / ' + TOPICS.length, S.topics.length + ' of ' + TOPICS.length), { tab: 'topics' });
    h += mi('tab', 'star', L('成就', 'Achievements'), ga + ' / ' + gb, { tab: 'ach' });
    h += mi('tab', 'hand', L('玩法', 'How to play'), L('規則與按鍵', 'Rules and keys'), { tab: 'how' });
    h += mi('tab', 'gear', L('設定', 'Settings'), L('聲音、震動、特效', 'Sound, shake, effects'), { tab: 'set' });
    h += mi('demo', 'marksman', L('看 AI 示範', 'Watch the AI'), L('不用答題', 'No questions'));
    h += mi('tab', 'helm', LB.player ? L('玩家名字', 'Player name') : L('登記名字', 'Your name'), LB.player ? LB.player.name : L('上排行榜用', 'Register for the board'), { tab: 'player' });
    if (DEV.on) h += mi('page', 'coin', L('地圖一覽', 'All maps'), L('開發者', 'Developer'), { page: 'maps' });
    return h + '</div><p class="lb-note lb-mf">' + esc(L('HKDSE ICT 問答守城 · 題目全部原創 · 共 ' + BANK.length + ' 題 · 中英對照', 'HKDSE ICT quiz defence · ' + BANK.length + ' original questions · Chinese and English')) + '</p>';
  }
  function routeHTML() {
    const fi = Q.floorSel, fk = DUNGEON[fi], fopen = floorOpen(fi), fb = BIOMES[landIdx(fk)], ld = LAND[fk], deep = Math.max(1, S.bestFloor), boss = fb.boss[0], bossKnown = CODEX.has('m:' + boss);
    let h = '<p class="lb-note">' + esc(L('最深 第 ' + deep + ' 層 · 共 ' + DUNGEON.length + ' 層 · 輸了由第 1 層重來', 'Deepest: floor ' + deep + ' of ' + DUNGEON.length + ' · lose and start from floor 1')) + '</p>';
    h += '<ol class="lb-path">' + DUNGEON.map((k, i) => { const op = floorOpen(i), sw = SWATCH[k] || ['#333', '#999']; return '<li><button type="button" class="lb-node' + (op ? '' : ' lock') + (i === fi ? ' cur' : '') + (i + 1 === deep && S.bestFloor ? ' deep' : '') + '" data-act="floor" data-i="' + i + '" aria-pressed="' + (i === fi) + '" aria-label="' + esc(L('第 ' + (i + 1) + ' 層', 'Floor ' + (i + 1))) + '" style="--a:' + sw[0] + ';--b:' + sw[1] + '">' + (op ? i + 1 : '?') + '</button></li>'; }).join('') + '</ol>';
    h += '<div class="lb-dsel"><button type="button" class="lb-arr" data-act="landprev" aria-label="' + L('上一層', 'Previous floor') + '"><i></i></button><canvas class="lb-scene" aria-hidden="true"></canvas><div class="lb-lt"><small>' + L('第 ' + (fi + 1) + ' 層', 'Floor ' + (fi + 1)) + '</small><b>' + esc(fopen ? landName(fb) : '？？？') + '</b>' + (fopen ? (ld ? '<span><em>' + esc(L(ld.zh, ld.en)) + '</em>' + esc(L(ld.dz, ld.de)) + '</span>' : '') + '<span><em>' + L('首領', 'Boss') + '</em>' + esc(bossKnown ? cxName('m:' + boss) : '？？？') + '</span>' : '<span>' + esc(L('攻破第 ' + fi + ' 層後揭曉。', 'Revealed once you clear floor ' + fi + '.')) + '</span>') + '</div><button type="button" class="lb-arr r" data-act="landnext" aria-label="' + L('下一層', 'Next floor') + '"><i></i></button></div>';
    h += '<div class="lb-ra">';
    if (openLands()) h += '<button type="button" class="lb-btn" data-act="play">' + esc(L('由第 ' + (fi + 1) + ' 層開始守城', 'Start on floor ' + (fi + 1))) + '</button>';
    h += '<button type="button" class="lb-btn" data-act="endless"' + (fopen ? '' : ' disabled') + '>' + esc(L('在第 ' + (fopen ? fi + 1 : 1) + ' 層開始無盡試煉', 'Endless trial from floor ' + (fopen ? fi + 1 : 1))) + '</button></div>';
    return h + (openLands() ? '' : '<p class="lb-note">' + esc(L('開始守城一定由第 1 層出發；無盡試煉可以由已到達的樓層開始。', 'A normal run always starts on floor 1; the endless trial can start on any floor you have reached.')) + '</p>');
  }
  function meHTML() {
    const ri = rankOf(S.right), rk = RANKS[ri], nx = RANKS[ri + 1], acc = S.total ? Math.round(S.right / S.total * 100) : 0, D = META.D, wn = WARDEN.need(D.wlv);
    const xp = nx ? Math.round((S.right - rk[0]) / (nx[0] - rk[0]) * 100) : 100;
    const nextT = OPEN_ALL ? null : Object.keys(UNLOCK).filter(k => S.right < UNLOCK[k]).sort((a, b) => UNLOCK[a] - UNLOCK[b])[0];
    let h = '<div class="lb-ph"><span class="lb-hex" aria-hidden="true"><b>' + (ri + 1) + '</b></span><div class="lb-who"><small>' + L('稱號', 'Rank') + ' ' + (ri + 1) + '/' + RANKS.length + '</small><b>' + esc(L(rk[1], rk[2])) + '</b></div><button type="button" class="lb-nmb' + (LB.player ? ' on' : '') + '" data-act="tab" data-tab="player">' + (LB.player ? esc(LB.player.name) : L('登記名字', 'Register')) + '</button></div>';
    h += '<div class="lb-xp" role="progressbar" aria-label="' + L('稱號進度', 'Rank progress') + '" aria-valuemin="0" aria-valuemax="100" aria-valuenow="' + xp + '"><i style="width:' + xp + '%"></i></div><p class="lb-xpl">' + esc(nx ? L('再答對 ' + (nx[0] - S.right) + ' 題升為「' + nx[1] + '」', (nx[0] - S.right) + ' more right answers to ' + nx[2]) : L('已達最高稱號', 'Top rank reached')) + '</p>';
    h += '<div class="lb-warden"><b>' + esc(L('守城者 Lv ' + D.wlv, 'Warden Lv ' + D.wlv)) + '</b><span class="lb-wxp"><i style="width:' + Math.round(Math.min(1, D.wxp / wn) * 100) + '%"></i></span><span>' + D.wxp + '/' + wn + '</span></div>';
    h += '<dl class="lb-stats">' + [[L('答對', 'Right'), S.right], [L('正確率', 'Accuracy'), S.total ? acc + '%' : '–'], [L('最長連對', 'Best streak'), S.bestStreak], [L('最深層數', 'Deepest'), S.bestFloor ? L('第 ' + S.bestFloor + ' 層', 'F' + S.bestFloor) : '–']].map(([a, b]) => '<div><dd>' + b + '</dd><dt>' + a + '</dt></div>').join('') + '</dl>';
    if (nextT) h += '<p class="lb-nt"><canvas data-icon="' + TOWER[nextT].icon + '" width="26" height="26" aria-hidden="true"></canvas><span>' + esc(L('下一座新塔：' + TNAME[nextT][0], 'Next tower: ' + TOWER[nextT].name)) + '</span><b>' + esc(L('還差 ' + (UNLOCK[nextT] - S.right) + ' 題', (UNLOCK[nextT] - S.right) + ' to go')) + '</b></p>';
    h += '<div class="lb-ra"><button type="button" class="lb-btn" data-act="page" data-page="goals">' + esc(L('等級獎勵', 'Level rewards')) + '</button><button type="button" class="lb-btn" data-act="tab" data-tab="ach">' + esc(L('成就', 'Achievements')) + '</button></div>';
    return h;
  }
  function renderLobby(first) {
    const el = Q.lroot; if (!el) return;
    if (Q.formClear) { Q.form = {}; Q.formClear = false; } else { Q.form = Q.form || {}; for (const i of el.querySelectorAll('[data-keep]')) Q.form[i.dataset.keep] = i.value; }
    const ob = el.querySelector('.lb-dbody'), keep = ob && ob.dataset.d === Q.drawer ? ob.scrollTop : 0;
    const en = S.lang === 'en', N = DUNGEON.length, f0 = openLands() ? Q.floorSel : 0, bf = BIOMES[landIdx(DUNGEON[f0])], bd = lobbyBadges(), d = Q.drawer;
    let h = (LOBBY_REEL ? '<div class="lb-bg" aria-hidden="true"><i class="lb-reel-slot"></i></div>' : '') + '<div class="lb-vig" aria-hidden="true"></div>';
    h += chipHTML();
    h += '<div class="lb-top"><h1 class="lb-h1"><span class="sr">' + L('燼守 Cinderwatch', 'Cinderwatch 燼守') + '</span><canvas class="lb-big" aria-hidden="true"></canvas><canvas class="lb-small" aria-hidden="true"></canvas></h1>';
    h += '<div class="lb-lang" role="group" aria-label="語言 Language">' + [['zh', '中文'], ['en', 'EN']].map(([k, n]) => '<button type="button" class="lb-btn sm" data-act="lang" data-lang="' + k + '" aria-pressed="' + (S.lang === k) + '">' + n + '</button>').join('') + '</div></div>';
    // The start button, with the start floor and the dungeon route in miniature (one segment a floor).
    const sub = L('第 ' + (f0 + 1) + ' 層 / ' + N + ' · ' + landName(bf), 'Floor ' + (f0 + 1) + ' / ' + N + ' · ' + landName(bf));
    const strip = DUNGEON.map((_, i) => '<i class="' + (i === f0 ? 'cur' : i < S.bestFloor ? 'on' : '') + (S.bestFloor && i === S.bestFloor - 1 ? ' deep' : '') + '"></i>').join('');
    h += '<div class="lb-dock"><button type="button" class="lb-start" data-act="play" autofocus aria-label="' + esc(L('開始守城，', 'Start defending: ') + sub + L('。按 Enter 開始', '. Press Enter to start')) + '"><span class="lb-st1">' + lic('flame', 3) + lpx(L('開始守城', 'START'), 4, '#2a1408', '0') + '</span>' + lpx(sub, 2, '#4a2414', '0') + '<span class="lb-strip" aria-hidden="true">' + strip + '</span></button>';
    h += '<nav class="lb-icons" aria-label="' + L('大廳', 'Lobby') + '">' + DOCK.map(([k, ic, zh, enS, fz, fe]) => {
      const open = k === 'quests' || k === 'more', on = open && (d === k || (k === 'more' && Q.dback === 'more' && d)), b = bd[k];
      return '<button type="button" class="lb-dk' + (on ? ' on' : '') + '" data-act="' + (open ? 'tab' : 'page') + '" data-' + (open ? 'tab' : 'page') + '="' + k + '"' + (open ? ' aria-expanded="' + on + '"' : '') + ' aria-label="' + esc(L(fz, fe) + (b ? L('（' + (b === '!' ? '有可以做的事' : b + ' 項待處理') + '）', ' (' + (b === '!' ? 'something to do' : b + ' waiting') + ')') : '')) + '">' + lic(ic, 2) + (en && SHORT[enS] ? '<span class="lb-dl">' + lpx(enS, 2, on ? '#2a1408' : '#efe4cd', on ? '#ffe2a0' : '#05060a') + '</span><span class="lb-ds">' + lpx(SHORT[enS], 2, on ? '#2a1408' : '#efe4cd', on ? '#ffe2a0' : '#05060a') + '</span>' : lpx(L(zh, enS), 2, on ? '#2a1408' : '#efe4cd', on ? '#ffe2a0' : '#05060a')) + (b ? '<i class="lb-bdg">' + lpx(b, 2, '#fff6dc', '#7a2a14') + '</i>' : '') + '</button>';
    }).join('') + '</nav></div>';
    if (d) {
      const t = DTITLE[d] || DRAWER[d], back = Q.dback === 'more' && d !== 'more', QQ = d === 'quests' ? QUEST.roll() : null;
      const title = QQ ? L(t[0] + ' ' + QQ.list.filter(q => q.claimed).length + ' / 3', t[1] + ' ' + QQ.list.filter(q => q.claimed).length + ' / 3') : L(t[0], t[1]);
      h += '<aside class="lb-drawer ' + (d === 'me' ? 'at-chip' : 'at-dock') + (SMALL[d] ? ' sm' : ' lg') + ' d-' + d + '" aria-labelledby="lb-dt">';
      h += '<header>' + (back ? '<button type="button" class="lb-btn sm lb-back" data-act="back" aria-label="' + L('返回更多', 'Back to More') + '">' + lpx('<', 2, '#e8b04a') + '</button>' : '') + (d === 'quests' ? lic('scroll', 2) : '') + '<h2 id="lb-dt"><span class="sr">' + esc(title) + '</span>' + lpx(title, 2, '#ffd27a') + '</h2><button type="button" class="lb-btn sm lb-x" data-act="close" aria-label="' + L('關閉', 'Close') + '">' + lpx('X', 2, '#d8cdb6') + '</button></header>';
      h += '<div class="lb-dbody" data-d="' + d + '">' + (d === 'quests' ? questsHTML() : d === 'more' ? moreHTML() : d === 'route' ? routeHTML() : d === 'me' ? meHTML() : drawerBody(d)) + '</div></aside>';
    }
    const reel = LOBBY_REEL ? Q.reel || (Q.reel = lobbyReel()) : null;
    el.innerHTML = h;
    if (reel) { const slot = el.querySelector('.lb-reel-slot'); if (slot) { if (reel.err) slot.parentNode.hidden = true; else { slot.replaceWith(reel.cv); reel.go(); } } }
    const big = el.querySelector('.lb-big'), small = el.querySelector('.lb-small');
    if (en) { pixelLatin(big, 'CINDERWATCH', '#ffd27a'); pixelTitle(small, '燼守'); } else { pixelTitle(big, '燼守'); pixelLatin(small, 'CINDERWATCH', '#e8b04a'); }
    const sc = el.querySelector('.lb-scene'); if (sc) { landScene(sc, DUNGEON[Q.floorSel]); if (!floorOpen(Q.floorSel)) fogScene(sc); }
    for (const cv of el.querySelectorAll('canvas[data-icon]')) { const c = cv.getContext('2d'), [iw, ih] = PX.iconSize(cv.dataset.icon); c.imageSmoothingEnabled = false; c.clearRect(0, 0, 26, 26); PX.icon(c, cv.dataset.icon, Math.max(0, Math.round((26 - iw * 2) / 2)), Math.max(0, Math.round((26 - ih * 2) / 2)), 2); }
    lobbyPaint(el);
    const nb = el.querySelector('.lb-dbody'); if (nb) nb.scrollTop = keep;
    document.documentElement.lang = en ? 'en' : 'zh-Hant-HK'; el.classList.toggle('en', en); lobbyTick();
    if (first) { const f = el.querySelector('[autofocus]'); if (f) try { f.focus({ preventScroll: true }); } catch (e) {} }
  }
  // Open or close a drawer. `from` is the button that asked; focus goes into the drawer when it opens
  // and back to the button that opened it when it closes.
  function setDrawer(t, back) {
    const was = Q.drawer; Q.drawer = t; Q.dback = t && back ? back : null; Q.resetArm = false; Q.perr = null; Q.outArm = false;
    if (t === 'board') loadBoard();
    renderLobby(); sfx('uiClick', CAM.x, CAM.z, .6);
    if (t) { const f = Q.lroot.querySelector('.lb-dbody button:not(:disabled), .lb-dbody input, .lb-dbody [tabindex]') || Q.lroot.querySelector('.lb-drawer .lb-x'); if (f) f.focus({ preventScroll: true }); }
    else focusOpener(was);
  }
  function focusOpener(t) {
    const b = Q.lroot.querySelector('.lb-dock [data-tab="' + t + '"], .lb-chip[data-tab="' + t + '"]') || Q.lroot.querySelector('.lb-dk[data-tab="more"]');
    if (b) b.focus({ preventScroll: true });
  }
  // The lobby's background is the gameplay montage (media/montage.webm), not the live game: while it plays
  // the 3D battlefield is not stepped or drawn at all (see reelLive and frame() in 90-main.js). The video
  // stays off the page and its frames go onto a canvas; the clip captions along the bottom are cropped off.
  // If the video cannot load, the live battlefield shows instead.
  // Off: the 960x540 montage looked too soft full screen, so the lobby shows the live battlefield again.
  const LOBBY_REEL = false;
  function lobbyReel() {
    const v = document.createElement('video'), cv = document.createElement('canvas'), c = cv.getContext('2d', { willReadFrequently: true }), R = { cv, v, err: false, on: false };
    cv.width = 960; cv.height = 425; cv.setAttribute('aria-hidden', 'true');
    v.src = 'media/montage.webm'; v.muted = true; v.loop = true; v.playsInline = true; v.preload = 'auto';
    v.onerror = () => { R.err = true; const r = cv.closest('.lb-bg'); if (r) r.hidden = true; };
    const loop = () => {
      if (Q.view !== 'lobby' || !document.contains(cv)) { R.on = false; v.pause(); return; }
      if (v.readyState >= 2) c.drawImage(v, 0, 0, 960, 425, 0, 0, 960, 425);
      requestAnimationFrame(loop);
    };
    R.go = () => { if (R.err) return; if (v.paused) v.play().catch(() => {}); if (!R.on) { R.on = true; requestAnimationFrame(loop); } };
    return R;
  }
  function QZ_loadNames() { return loadout().map(k => S.lang === 'en' ? TOWER[k].name : TNAME[k][0]).join(S.lang === 'en' ? ', ' : '、'); }
  // Keys in the lobby: Enter starts (unless a button or field has focus, which then acts itself),
  // Left/Right move along the dock (or step floors inside the route drawer), Up/Down move inside an
  // open drawer, Esc closes it.
  function lobbyKey(e) {
    const k = e.key, t = e.target && e.target.closest ? e.target : document.body, inInput = (t.tagName === 'INPUT' && t.type !== 'checkbox') || t.tagName === 'TEXTAREA';
    if (k === 'Escape' && Q.drawer) { e.preventDefault(); setDrawer(null); return; }
    if (inInput) return;
    const inDrawer = !!t.closest('.lb-drawer');
    if (k === 'Enter' && !t.closest('button, a, input, select, textarea, summary, label')) { e.preventDefault(); startGame('normal'); return; }
    if (k === 'ArrowLeft' || k === 'ArrowRight') {
      if (inDrawer && Q.drawer === 'route') { e.preventDefault(); stepFloor(k === 'ArrowLeft' ? -1 : 1); refocus(k === 'ArrowLeft' ? '[data-act=landprev]' : '[data-act=landnext]'); return; }
      if (inDrawer) return;
      const list = [...Q.lroot.querySelectorAll('.lb-dock button')], i = list.indexOf(document.activeElement);
      e.preventDefault(); const n = i < 0 ? list[0] : list[(i + (k === 'ArrowRight' ? 1 : -1) + list.length) % list.length]; if (n) n.focus(); sfx('uiHover', CAM.x, CAM.z, .4); return;
    }
    if (k === 'ArrowUp' || k === 'ArrowDown') {
      const dr = Q.lroot.querySelector('.lb-drawer'); if (!dr) return;
      const list = [...dr.querySelectorAll('button:not(:disabled), input, summary')].filter(x => x.offsetParent !== null); if (!list.length) return;
      const i = list.indexOf(document.activeElement), n = i < 0 ? (k === 'ArrowUp' ? list.length - 1 : 0) : (i + (k === 'ArrowDown' ? 1 : -1) + list.length) % list.length;
      e.preventDefault(); list[n].focus(); sfx('uiHover', CAM.x, CAM.z, .4);
    }
  }

  return {
    init, ask, update, blocking, leaveRun, openPanel: () => show('panel'), setSlot, unlocked: k => isUnlocked(k), openLobby: () => show('lobby'), refreshLobby: () => { if (Q.view === 'lobby') renderLobby(); }, landScene: (cv, k) => landScene(cv, k), startAt: i => { Q.floorSel = i; startGame('normal'); }, demoAt: k => { Q.on = false; UI.setManual(false); hide(); Q.want = landIdx(k); if (newCampaign(Q.want)) Q.want = null; }, reelLive: () => Q.view === 'lobby' && !!Q.reel && Q.reel.on && !Q.reel.err && Q.reel.v.readyState >= 2, landPref: () => HASH.demo ? -1 : landIdx(DUNGEON[0]), inLobby: () => Q.view === 'lobby', landToast, loadout,
    get on() { return Q.on; }, get run() { return Q.run; }, get size() { return BANK.length; },
    tower: (kind, i) => TNAME[kind] ? TNAME[kind][i] : kind,
    // Language helpers for the canvas HUD and banners (the DOM cards use L directly).
    get lang() { return S.lang; }, L,
    stats: () => ({ right: S.right, total: S.total, bestStreak: S.bestStreak, bestFloor: S.bestFloor }),
    topicRight: () => ICT_TOPICS.map(t => [t[0], ICT_BANK.filter(q => q.t === t[0] && S.stats[q.id] && S.stats[q.id].c).length]),
    tname: k => S.lang === 'en' ? (TOWER[k] ? TOWER[k].name : k) : (TNAME[k] ? TNAME[k][0] : k),
    tdesc: k => S.lang === 'en' || !TMENU[k] ? TOWER[k].desc : TMENU[k],
    mname: k => S.lang === 'en' || !MZH[k] ? (MON[k] ? MON[k].name : k) : MZH[k][0],
    mtip: k => S.lang === 'en' || !MZH[k] ? (MON[k] && MON[k].tip) || (MZH[k] && MZH[k][2]) || '' : MZH[k][1],
    ename: k => S.lang === 'en' || !EZH[k] ? ELITE[k].name : EZH[k][0],
    etip: k => S.lang === 'en' || !EZH[k] ? ELITE[k].tip : EZH[k][1],
    land: b => S.lang === 'en' ? b.name : (LANDZH[b.key] || b.name),
    setLang: l => { S.lang = l; }, // Open Day: switch the language in memory only (never saved here)
    // Question packs (74p-packs.js): the bank switch and the state it needs.
    packs: { setBank, save, duePack, S, Q, L, esc, get id() { return PACK_ID; }, get bank() { return BANK; }, get topics() { return TOPICS; }, show, hide },
    _debug: Q,
  };
})();
