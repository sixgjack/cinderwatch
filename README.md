# Cinderwatch

A self-playing 3D isometric tower defense in a single HTML file.

A handful of firelit towers hold the great beacon of a ruined keep against endless columns of monsters, across five lands from a dark mountain pass to a snowfield, a bog, a lava scar and a desert at dusk. An AI commander plays from the moment the page loads, and you can take over at any time.

**[Play it in your browser](https://kevintngo.github.io/cinderwatch/)** · [Watch 20 seconds of gameplay](https://kevintngo.github.io/cinderwatch/media/gameplay-20s.mp4)

![A bone giant falls apart between the towers](media/screenshot.jpg)

## Learning mode (ICT quiz defence)

This fork turns Cinderwatch into a revision game for HKDSE ICT. The page opens on a start card (中文 / English) where students pick topics, then **every command waits on one question**:

| Command | Question |
| --- | --- |
| Build a tower | easy |
| Upgrade to level 2 / level 3 | medium / hard |
| Sell a tower | easy |
| Call the next wave early | easy |

- The battle freezes while a question is open, so it tests knowledge, not reading speed.
- A right answer carries the command out and pays bonus gold (4 gold, +3 per answer in a streak up to +15, +2 for medium, +6 for hard).
- A wrong answer cancels the command, shows the answer and the worked explanation, and locks *Continue* for a moment. The question comes back a few questions later.
- Cancelling keeps the same question waiting for the next command, so students can't skip a hard one by cancelling.
- When the beacon goes out, a summary lists the run's mistakes with answers and explanations. `Q`, or the star counter / *Learning mode* plate, opens topics, progress and the review list at any time.
- Progress (per-question history, accuracy, missed questions) stays in the browser's `localStorage`. Nothing is sent anywhere.
- Multiple choice takes `1`-`4` or `A`-`D`, `Enter` confirms, `Esc` cancels.

URL options: `#demo=1` for the original self-playing game, `#lang=en`, and `#topics=D,EC` to preset topics (`A`-`E` compulsory, `EA` `EB` `EC` electives), which is handy for a link handed out to a class.

**Question packs.** Before each run (normal, review or endless) students pick a question pack in a game-style picker; one tap on the last-used pack goes straight in. HKDSE ICT is built in (embedded in `index.html`); other subjects are JSON files in `data/packs/`, which teachers can make from an Excel / Google Sheets CSV with `tools/pack_from_csv.py` and check with `tools/check_questions.py`. `tools/build.py` writes them to `packs/<id>.json` next to `index.html`, and the game fetches a pack only when it is chosen, so **deploy `index.html` together with the `packs/` folder**. Progress, missed questions and the review run are kept per pack; tower unlocks, warden level and the leaderboard are shared. `#pack=<id>&topics=T1,T2` preselects a pack for a lesson link. A 20-question sample pack (`s1-computing-sample`) shows the format. Guide (中文 / English): [docs/QUESTION-PACKS.md](docs/QUESTION-PACKS.md).

**Questions.** `data/questions.json` holds 275 original HKDSE ICT-style questions (multiple choice and short answer, Chinese and English, with explanations), covering Compulsory A-E and Electives A-C. They come from the 學誌 · 編程書院 practice bank and were written for this, not copied from past papers. Pseudocode is shown in DSE style in each language. To refresh them:

```sh
node --experimental-strip-types tools/import_questions.mjs /path/to/codelab
python3 tools/build.py
```

## Open Day mode (開放日模式)

A five-minute version for a school open day booth, for primary pupils (about P3–P6) and their
parents: open **https://tower.sixgjack.com/#openday=1** on booth PCs, tablets or phones (QR code).

- Start screen with one big 開始 button, three picture steps and a 中文 / English switch; no lobby,
  names, logins, gifts or level-ups.
- One fixed map, five short waves ending with a small boss, four towers (archer, bombard, frost,
  guard), generous gold. Building and upgrading each ask one question; a wrong answer shows the right
  one and offers another question. Speed, selling, materials, artifacts, quests, weather, omens and
  the other advanced parts are hidden.
- A pixel result card (stars, questions right, monsters defeated, castle safe or not, a rank and
  today's best on this browser), then back to the start screen after 30 s; 60 s with no input during
  a game also returns there.
- Kiosk-safe: the mode never writes the normal saves (it keeps only `cinderwatch.openday.v1`, today's
  best score).

To change it:
- **Title text** under the game name: `OPENDAY_TITLE` at the top of `src/89w-openday.js`
  (default 開放日 / Open Day). **Map**: `OPENDAY_MAP` (biome key and seed) just below it; an unknown
  key falls back to `OPENDAY_MAP_FALLBACK`.
- **Questions**: edit `tools/openday_questions.py`, then run it to write `data/openday-questions.json`,
  check with `python3 tools/check_questions.py data/openday-questions.json` (and `--preview ... OUTDIR`
  for the pictures), and rebuild. These questions are embedded on their own (`QBANK_OPEN`) and never
  appear in a normal run; the HKDSE bank never appears in Open Day mode.

## Land curriculum: one mechanic a floor

The dungeon teaches one map mechanic at a time instead of stacking every hazard on every map.
Each land owns a single feature (`LAND_FEAT` in `src/89m-materials.js`); the first floor is plain,
and every later floor adds exactly one idea to manage. The floor's own hazard and land effect still
apply, but they no longer arrive alongside two or three extra systems.

| Floor | Land | Mechanic |
| --- | --- | --- |
| 1 | Ashen Pass | none — learn the basics |
| 2 | Thornwild | rune pads (+20% damage / +15% range / +15% speed) |
| 3 | Nightfall | monster nests |
| 4 | Mirefen | floods and the pump |
| 5 | Duskmesa | quagmires, on two islands joined by a bridge |
| 6 | Deepvein | tunnels the towers cannot shoot into |
| 7 | Frostfall | ice on the road |
| 8 | Stormcrag | monster nests |
| 9 | Frostfire Rift | ice, across two elemental halves |
| 10 | Glimmerdeep | rune pads |
| 11 | Emberscar | monster nests |

Omens are drawn once on the first two floors and twice after that, so the opening stays calm.
Dev mode (`DEV.on`) still shows every feature everywhere.

**Two-island floors.** Duskmesa and Mirefen are split by a gorge or a tidal channel: the board has
two land masses with their own ground palette, joined by a single bridge the road crosses once.
The halves carry no elemental bonus — the split is a layout, not another rule.

## Storybook gardens (daylight lands)

Two bright lands in a flat, saturated storybook-garden style (`src/78g-gardens.js`): round puffy
trees, ball bushes, flower beds, pale paths with a cream kerb and striped steps, and a warm sun
instead of the moon.

- **Maple Court 楓林庭園** (`maple`) — autumn reds, oranges and yellows, a green-roofed pavilion and
  a gazebo. Floor 2: a friendly, plain floor right after the tutorial. Effect: +12% gold.
- **Blossom Vale 櫻花茶庭** (`blossom`) — pinks and whites, a tea house, stone lanterns and an arched
  bridge over each pond. Floor 9 (rune pads), a bright breather just before Gloomwood.

Their hazards are friendly (a tower gets double attack speed for 10 s) and they never turn to
night. The generic board props (ruins, graves, bones, gibbets) are swapped for garden pieces only
while a garden board is dressed. The full order is now: Ashen Pass, Maple Court, Thornwild,
Winter's Edge, Mirefen, Oasis Verge, Duskmesa, Frostfall, Blossom Vale, Gloomwood, Stormcrag,
Hollow Deep, Frostfire Rift, Glimmerdeep, Emberscar (15 floors).

## Boons, omens, elites and three more lands

These come from earlier tower defense design notes (3-pick-1 buffs, land effects, status effects, special enemies), rebuilt for Cinderwatch.

- **Boon draft.** After wave 3 of each battlefield, and after each boss, students answer one harder question (hard after a boss) and then pick a boon. A right answer offers 3 boons, and harder questions give better odds of rare, epic and legendary ones. A wrong answer offers 2 common boons. There are 14 boons: damage, attack speed, range, critical hits, burning arrows, frost shells, armour break, gold from kills, cheaper building, slower monsters, tougher footmen, longer lightning chains, extra lives, and gold now. Boons last until the beacon goes out. In demo mode the AI picks one at random.
- **Land effects.** Every land changes the fight. Frostfall's cold slows reloads and monsters, Emberscar hits harder but reloads slower, Duskmesa's sand cuts range but pays more gold, and so on.
- **Omens.** Two random omens are drawn for each battlefield (Blood Moon, Thick Fog, Smiths' Fair, Elite Tide and others). They appear in a note when the battlefield starts and in the `Q` panel.
- **Elite monsters.** From wave 4, a growing share of monsters are Shielded, Swift, Regenerating, Warded (can't be slowed or set alight) or Vengeful (stuns nearby towers as it dies). Elites have a coloured aura and a coloured frame on their health bar, and pay double gold.
- **Bosses that hit towers.** The Brood Queen webs and the Buried King curses nearby towers so they reload slower. New bosses: the Prism Warden puts crystal shields on monsters around it, the Storm Herald calls lightning down on towers, and the Thornmother's vines slow towers while she heals.
- **Three new lands:** **Glimmerdeep** (violet crystal caverns), **Stormcrag** (rain and lightning that sometimes strikes monsters on the road) and **Thornwild** (overgrown ruins, mushrooms and fireflies), for eight lands in all. `#biome=crystal`, `#biome=storm` or `#biome=verdant` starts in one.

## Deeper tricks: two elite traits, the Crystal Husk, four boons and three monsters

Ideas taken from the owner's older tower defense game and rebuilt under new names. Nothing here appears on floors 1-3.

- **Elite traits (floor 4+, ground monsters).** **閃現 Blinking**: a violet rune lights the road ahead for one second, then the elite jumps 15-25% of the road onto it (twice at most, never into the last stretch). **分裂 Splitting**: on death it splits into two smaller copies with a third of its health each; the copies are not elites and pay a quarter of the bounty.
- **晶殼形態 Crystal Husk (floor 4+).** At half health a boss grows crystal shards worth 25% of its health, shown as a cyan bar over its health bar. Damage breaks the husk first. A right answer on the weak point (`B`) shatters it at once; a wrong answer leaves it.
- **Four boons** in the draft: **分矢 Twin Fletch** (archers and repeaters may loose a second, cyan-trailed arrow at 60% damage), **透甲矢 Through-Shot** (arrows fly on to 1-3 more monsters at 70%, red-gold trail), **引雷 Static Charge** (tower hits may arc lightning to a nearby monster at 50%), **石膚 Stoneskin** (each wave every tower gets a stone shield of 10-40% of its health, shown as a ring and orbiting stones).
- **Three monsters:** **逃竄地精 Skulker** (floor 4+: badly hurt, it runs back up the road to heal under a gold ring; kill it while it flees for a bag of gold), **衝角野豬 Tuskcharger** (floor 5+: charges at speed the first time a tower can reach it, then tires), **裂隙狐 Riftfox** (floor 6+: a shimmer opens a few steps ahead and it blinks there). Each has a codex entry and a first-sighting card.

## Six levels, tower health and five more towers

**Six upgrade levels.** Every tower now goes up to level 6. `extendLevels` (`src/66-tiers.js`) carries each tower's own stat curve from levels 1-3 on to 4-6. The three hand-built models map to levels 1 / 2-3 / 4-6 (`FORM`), and every level adds dressing on top: glowing level studs on the pad, then a bronze ring, silver with pennants, gold with gem posts, sapphire with orbiting rune stones, and at level 6 a golden halo and a glowing ground ring. Each level-up plays a column of light, sparks and a "LV n" marker, with fireworks at level 6.

**Tower health.** Towers have health that grows with level (`TOWER_HP`, `TIER_HP`). Bosses and heavy monsters (troll, golem, knight, mummy and others) swing at towers beside the road, sapper kegs damage nearby towers, and boss powers (stomp, lightning, curses, vines) hurt them too (`src/65-siege.js`). At zero health a tower is knocked out: it smokes and stays silent for 9 seconds, then comes back at 40%. Towers mend slowly when left alone. Repair (R, or the button in the tower menu) fixes one at once for gold, and in learning mode for one right answer. Upgrading also restores health.

**Five more towers (18 in all),** each based on a mechanic from the old tower-defense plans, with its own name, model and effects (`src/67-towers2.js`):

| Tower | What it does |
|---|---|
| 連弩塔 Repeater | Rapid steel bolts on a turning crossbow; hits flyers. |
| 月刃祭壇 Moon glaive | Throws a spinning blade that flies out in a line and back, cutting everything in its path both ways. |
| 地雷工兵營 Sapper's den | Lobs rune mines onto the road nearby; they blink, then blow up under the first monster. |
| 隕星觀星台 Star observatory | Huge range, long cooldown: marks the thickest crowd, then a meteor falls on it. |
| 煉金工坊 Alchemy works | No attack. Brews gold while monsters are on the road. |

## Siege monsters, targeting and achievements

- **破城巨漢 Wallbreaker:** a red-skinned brute with a huge club. It slows to a crawl to smash towers, reaches as far as a boss, and hits towers almost twice as hard as a troll.
- **搗蛋小鬼 Saboteur imp:** a small purple flyer that perches on the nearest tower and jams it for 6 seconds, unless another tower shoots it down first.
- **Targeting:** towers that shoot one monster at a time (archer, bombard, spire, ballista, altar, cauldron, prism, repeater, glaive) can aim at the first, strongest, weakest or nearest monster. Use the tower menu or T.
- **成就 Achievements (`src/76-achieve.js`):** 20 badges for learning milestones (right answers, streaks, a flawless run, every topic), dungeon depth, bosses, imps, a level-6 tower, repairs, building every tower, the codex, a five-kill meteor and alchemy gold. They are earned only in learning runs, kept on the device, and shown in the lobby with progress bars.

## Weather, hazards, destroyable towers and more monsters

**Questions.** 406 in all. `tools/extra_questions.py` writes `data/questions-extra.json`, which `tools/build.py` merges over the imported bank: the same id replaces an imported question, a new id is added. That adds 131 original DSE-style questions across every topic. It also rewrites the one question that leaned on "the previous question" and turns yes/no and TRUE/FALSE questions into two big buttons (`yn: true`; keys 1/2, Y/N or T/F).

**Destroyable towers.** A knocked-out tower that keeps taking damage (60% of its health) or is struck by a boss or a wallbreaker collapses. It leaves an empty pad and a quarter of its cost as salvage.

**Weather (`src/68-lands.js`).** Each land cycles through its own weather, which shows on the HUD. Towers have elements (`ELEM`). Rain and thunderstorms boost shock towers and weaken fire; snow and blizzards help ice; heat and ash help fire; fog and sandstorms cut range; crystal glow boosts light and shock.

**Hazards.** One per land, announced a few seconds ahead:

| Land | Hazard |
|---|---|
| 灰燼山口 Ashen Pass | Rockslide: a boulder crushes a tower |
| 霜落之地 Frostfall | Avalanche: a tower is buried for 14 s, monsters slowed |
| 迷霧沼澤 Mirefen | Sinkhole: the bog swallows a tower |
| 焦土裂谷 Emberscar | Lava eruption: blast plus burning ground |
| 暮色台地 Duskmesa | Shifting sands: a tower is buried for 12 s |
| 晶光深淵 Glimmerdeep | Crystal surge: two towers fire twice as fast for 10 s |
| 雷鳴峭壁 Stormcrag | Thunderstrike: the tallest tower is hit |
| 荊棘遺林 Thornwild | Falling tree: a tree crushes a tower |

Towers of level 4 or more are reinforced and are only knocked out.

**More monsters and bosses (`src/69-bestiary2.js`):**
- 腐爆屍 Blight bloater: bursts on death, damaging towers and footmen.
- 骨巫 Bone shaman: heals and shields monsters around it.
- 盾衛 Shieldbearer: nearby monsters take a third less damage.
- 掘地蟲 Burrower: dives underground, where nothing can hit it.
- 骸骨巫王 Bone Lich: a new boss on floor 3 that raises skeletons and drains a tower to knock it out.

Every boss now dies its own way: bone avalanche, shockwaves, ice shatter, goo burst, lava eruption, a golden pillar, crystal rays, a lightning storm, a petal burst that heals towers, a soul vortex.

## Reactions, ultimates, dark lands and the quick bar

- **Elemental reactions** (`src/77-combo.js`): a second element on a marked monster sets off a reaction: shock in rain = conduct, ice then fire = melt, fire then ice = steam burst, ice then steel = shatter, fire then wind = firestorm, poison then fire = toxic blast, shock then light = overload, ice then shock = superconduct.
- **Ultimates**: at level 6 the upgrade button becomes the tower's ultimate (U), on a 50 s cooldown, for example Inferno, Thunderfall, Deep freeze, Barrage, Judgement, Rally, War cry and Midas touch. In learning mode it needs a right answer.
- **Boss weak point**: while a boss is on the road a red skull button (B) appears. Answer a hard question to expose it: +50% damage for 20 s.
- **Three new lands** (`src/78-realms.js`): Gloomwood (dark forest), Hollow Deep (underground mine with timber frames, lamps and cave-ins) and Frostfire Rift (half scorched, half frozen; ice +30% on the frozen half, fire +30% on the scorched half). The dungeon is now 11 floors.
- **Darkness**: in dark lands, unseen monsters show only their eyes, take 35% less damage, and are shot last. (The lantern tower from this round was later replaced by lamp posts on the map.)
- **Quick bar**: six loadout slots along the bottom (click or 1-6), a swap button that opens every tower to drop into a slot, and the weak-point button.

## Wave preview, gold thief and first-run tutorial

- **Wave preview** (`src/79-extras.js`): between waves, chips under the wave counter show what is coming (codex portrait once seen, otherwise the name, plus a count; red border = boss, blue = flyer, grey = armoured). Hover for its trait.
- **Gold thief**: from wave 2, now and then a golden rat dashes down the road. Catch it for a pile of gold; if it escapes it steals some gold (never a life).
- **Tutorial**: in learning mode, an arrow points once at each control as it becomes useful: a pad, the quick bar, the wave call, upgrading, the boss weak point and an ultimate. Resetting progress replays it.

## The lobby (大廳)

The lobby (`renderLobby` in `src/74-quiz.js`, `.lb-*` rules in `src/shell.html`) is a thin pixel overlay on the live battlefield: the AI battle keeps playing and about 89% of a 1280×720 screen stays clear.

- **Player chip** (top left): warden level, name, rank title, warden XP bar and the currencies (祈願符, 烽火精華, 精鐵, 魔晶, 首領之核). Clicking it opens the 守城者 drawer (rank, stats, next tower, name, achievements, level rewards).
- **開始守城** (bottom centre): starts a run; under it the start floor ("第 1 層 / 13 · 地名") and a 13-segment strip of the dungeon route (reached floors dark, deepest marked).
- **Dock**: 祈願 (draw page), 工坊 (workshop page), 烽火 (beacon page), 任務 (drawer: today's quests with claim buttons, the bonus, login streak, the next goal, a link to the goals page), 更多 (drawer: 無盡試煉, 錯題特訓, 地城征途 floor picker, 圖鑑, 排行榜, 塔與出戰, 課題, 成就, 玩法, 設定, 看 AI 示範, 登記名字, and 地圖一覽 in dev mode). A drawer opened from 更多 has a back button.
- **Badges** (`lobbyBadges`): charms on 祈願, "!" on 工坊 when a perk is affordable, "!" on 烽火 when a skill or element is affordable, and the number of claimable quests on 任務.
- **Keys**: Enter starts (unless a button has focus), ←/→ move along the dock (or step floors in the route drawer), ↑/↓ move inside a drawer, Esc closes it. Clicking the open scene also closes a drawer. On a phone (≤ 760 px) the start button is full width with the five icons in a row under it.
- Dock icons `wish`, `hammer`, `scroll` and `gear` are in `src/70-pixelfont.js`.

## Game-style pages, the draw ceremony, battle visibility and the warden level

- **Pages in the game's own look** (`src/89q-pages.js`): the lobby's 9-slice pixel frames, pixel-font headings, pixel icons, and a real 3D scene on the left (`src/89t-stage.js`): the mountain shrine for the draw, a forge island with the real tower model for the workshop (it is rebuilt with its upgrade animation and evolves one look every 3 upgrade levels), and the camera on the castle of the live battlefield for the beacon page.
- **Draw ceremony** (`shrineTick` in `src/89t-stage.js`): the god wakes (its eye slits snap open), lifts its head and roars with its jaw wide open, with shockwaves, falling rock and a shaking island, while the camera pushes in on its face. Then it breathes a stream of light into its cupped hands, where an orb grows; its eyes, mouth and both waterfalls take the colour of the best result as a hint. The orb bursts into a pillar of light (fireworks for SR/SSR) and the cards are dealt face down along the bottom, under the god's gaze, and turned one by one; a new tower links to the workshop. A tap skips ahead.
- **Visible in battle** (`src/89u-show.js`): equipped artifacts orbit the castle as relics in their rarity colour (and flash when they act); the castle flame takes its element's colour; towers carry their workshop progress (bronze/silver/gold pad ring, gold glints for stars); picked-up materials fly to the HUD counter; the HUD shows equipped artifacts and today's quests.
- **守城者等級 Warden level** (`src/89v-warden.js`): XP from answers, waves, bosses, floors, quests, workshop upgrades and achievements; every level pays out (charms, materials, embers; big rewards every 5) with a celebration in battle and a level-up card in the lobby. The Goals page shows the next five rewards; the run summary lists what the run earned; the lobby always shows the next goal.

## Daily quests and the endless trial

- **每日任務** (`src/89r-quests.js`): three quests a day from a pool of ten (right answers, bosses, kills, building, upgrading, machines, materials, reactions, streaks, waves), the same three for everyone on that date. Each pays charms, materials or embers; all three give a bonus charm. Progress counts in learning runs.
- **無盡試煉**: starts on the floor picked in the dungeon route (any floor reached). After each boss the board stays and the difficulty rises; elites and heavy monsters drop materials twice as often. The best wave is saved; endless runs don't count for the leaderboard or deepest floor.

## Workshop, lucky draw, artifacts and the beacon page

- **Lasting progress** (`src/89p-meta.js`, localStorage `cinderwatch.meta.v1`): materials are kept between runs, so players farm them on any floor.
- **工坊 Workshop**: three upgrades per tower kind (power, reach and one of its own, e.g. the guard post's forged blades: footmen +8% health and damage a level), paid with materials. Tower stars from duplicate draws add +3% damage each.
- **Workshop page, "forge bench with work orders"** (`shopHTML` in `src/89q-pages.js`, `.wk-*` in `src/shell.html`): a stone top bar with the currencies; a wooden 兵器架 rack of every tower that can be owned (pips show its look level; towers not owned are dark with a lock and, when picked, say they come from 山神祈願 with a button there); the real 3D tower on the forge plinth in the open middle (`forgeAim` in `src/89t-stage.js` frames it inside the page's `.wk-hole`, so nothing covers it on any screen); a hanging wooden plaque with name and stars; 造型之路, the six looks (one every 3 upgrade levels); and three parchment 工單, one per upgrade: level pips, current → next value (computed from the same numbers the battle uses), the materials needed against what is owned, and either a 鍛造 hammer button (with a READY tab) or a "素材不足" plate and a 去刷 line naming where the missing material drops. All text is pixel text; the frames are 9-slice pixel SVGs (`--wood`, `--parch`, `--stone`, `--slot` on `.gp-workshop`). On a phone the rack scrolls sideways, the tower sits in the middle and the orders stack below.
- **山神祈願 Lucky draw** (`src/89q-pages.js`, `src/89s-shrine.js`): the mountain god's shrine, a 3D island in the game's own style. The god is the mountain itself: a mossy stone giant with a carved face, tusks, glowing eyes, a hinged jaw and two hands cupped round an offering bowl, with waterfalls off its shoulders, a shrine gate with a straw rope, stone lanterns with real flames, and pines. The stage brings its own sun (with shadows) and bare ground, so it looks the same whichever land the battle is on. Tap the god to draw: pixel-font cards reveal a tower, star, artifact, materials or embers (SR or better within 10 draws, shown on a pity bar). Six towers to start; the rest are drawn. Charms come from bosses, every 20 right answers, achievements, quests, level-ups and a daily gift (more for a streak).
- **Artifacts**: the castle equips up to three (e.g. +3 lives, +6% attack speed, +12% fire damage, a shield that blocks the first leak each wave); they last the whole battle.
- **烽火育成 page**: the beacon's element (fire burns, ice slows, thunder chains, light pierces a line with +50% against bosses), its skills and the artifact slots, with an animated beacon.
- **Two-land maps**: a straight gorge splits the board into two big lands with pads on both, crossed by the road once on a bridge in the middle third.
- **Dev map gallery**: in dev mode the lobby has 地圖一覽 — every land, with "Play" (a learning run from that floor) and "AI".

## Features revealed floor by floor, intro cards and materials

- **One new thing per floor** (`FEAT` in `src/89m-materials.js`): floors 1-2 are plain; 3 two lands, the bridge gate and rune pads; 4 floods (pump) and mud; 5 nests; 6 tunnels; 7 ice; 8 darkness with lamp posts (Gloomwood); 9 and later, night can fall on other lands. Dev mode shows everything everywhere.
- **Intro cards**: the first time a student meets a feature, a short card explains it (the game pauses until "Got it").
- **Darkness is strict**: towers can't hit monsters that no light reaches. Lit lamp posts give nearby towers +10% attack speed.
- **Floods weaken instead of stopping**: towers in water attack 30% slower, fire towers do half damage and shock towers 25% more.
- **Materials (素材)**: bosses (core + crystal), elites and heavy monsters drop iron ore, arcane crystal and boss cores; click the bubble to pick one up. Level 5 needs iron ore (strong towers also a crystal), level 6 needs a crystal and a boss core, and strong towers (observatory, hawk's nest, prism, glaive, ballista, sapper, alchemy) need iron ore for level 4. Materials last for the run.

## Two-land maps and map machines

- **Two lands, one bridge** (`src/31-terrain.js`): on two-land maps (Frostfire Rift, Oasis Verge, Winter's Edge) the board splits into the land nearer the first half of the road and the land nearer the second half. A deep gorge (lava, sea water or an icy river at the bottom) runs between them, and the road crosses it once on a long bridge. Each land has its own colours, dressing, element bonus and hazard.
- **Map machines** (`src/89-machines.js`), switched on by answering a question (nothing to build):
  - **Lamp posts (烽燈)**: light a wide circle for 90 s; in the dark, lit monsters can be seen and hit in full, lit monsters take +12% damage, and wraiths lose their ghost form. They replace the lantern tower.
  - **Pump (抽水機)**: on some lands the low ground floods and the towers standing in it stop. Run the pump to drain it at once and keep it dry for a minute.
  - **Bridge gate (閘門)**: on two-land maps, drop the gate to hold monsters at the bridge for 8 s (45 s cooldown).
  - Each machine shows a small button over it on the map; the AI commander uses them in demo mode.

## Environs: hazards that take sides, floods on the road and three map events

`src/89n-environs.js` (with the soaked-monster rules in `src/77-combo.js`).

- **Fair hazards**: a land's hazard still comes on its own timer, but now it picks a side. Floors 1-2: it always lands on the road and hurts monsters (`落石砸中 3 隻怪物`), never a tower. From floor 3 it alternates, balanced over the floor: a **green ring** means monsters are in danger, a **red ring** a tower. A red warning lasts 2.5 s longer and puts a **加固 / Brace** button (one question) over the tower; a braced tower shrugs the hazard off. Floors 3-6 never destroy: a hit tower is pinned for 5 s and repairs itself. Floor 7+ keeps the old strength for unbraced towers.
- **Flood on the road** (pump lands: Mirefen, Stormcrag): the flood also covers 8 units of road. Soaked monsters (blue droplet) move 30% faster and take half fire damage, but shock does x1.6 and its conduct chain reaches 5 monsters within 5, and slows and freezes last twice as long. Run the pump, or keep the flood and lean on shock and ice; the HUD plate under the weather shows the rule while it lasts.
- **Frozen stream (冰河, Winter's Edge)**: monsters slide 30% faster on it; one fire hit melts it into slush for 30 s (45% slower, soaked).
- **Dust bank (沙塵, Oasis Verge)**: monsters inside are hidden from towers (burning and poison still tick) but 35% slower; a gale tower in range blows it away.
- **Oil slick (油漬, Emberscar)**: monsters slip 20% faster; a fire hit ignites it for 12 s and every monster crossing burns, but after 4 s the flames scorch the nearest tower (-40% attack speed for 12 s); the oil seeps back 25 s later.
- Each is that land's one feature (`LAND_FEAT`) with its own first-encounter card. The AI commander braces most threatened towers, keeps a flood when two shock or ice towers cover it, and builds a gale tower next to a dust bank.

## Buff stations: war standards and lamp posts

The war banner is no longer a tower. Lamp posts and war standards are **buff stations** (`src/89-machines.js`): they stand on the map, a right answer switches them on for a while, and towers inside their ring get stronger.

- **War standard (戰旗台)**: click 升旗 and answer. The flag unrolls, a horn sounds, and towers within 7 get **+20% damage and attack speed for 40 s**; then it furls and rests 20 s. It shares the old banner's aura slot, so two standards never stack on one tower.
- **Lamp post (烽燈)**: click 點燈 and answer. For 90 s towers in the light attack 10% faster and lit monsters take 12% more damage (and in the dark, lit monsters can be hit at all). Besides dark lands, some lit lands now have a lamp as a buff (`MACH_LANDS.glow`).
- **Placement**: when the board is built, each station is put where its ring covers at least two tower pads, never on the road, a pad, water or the gap (`stationSpot`). `MACH_LANDS.standard` / `.glow` say how many each land gets; floors 1-2 of a learning run have none, and the first floor with one shows its card.
- **On the map**: the ring shows while a station is on, hovered or being asked about; buffed towers carry a gold glow (lamp) or a red pennant glow and ground ring (standard); the label shows the action, then a countdown.
- **Old saves**: a save that owned the banner loses it and is refunded once (5 charms, +1 per star, and the workshop materials spent on it), with a notice; its quick-bar slot goes to another owned tower.

## Changing world, beacon growth and the lobby montage

- **Weather you can see** (`src/86-world.js`): each kind changes the light, colour and haze, and lasts 1.5-2.5 minutes. Night is a weather in several lands, and the Bone Lich, spider queen, warden and mummy king cast a 12-second eclipse; both make any land dark, so lanterns matter everywhere.
- **Terrain**: tunnels (monsters can't be seen or hit under the rock), mud (slower) and ice (faster) stretches of road, a nest beside the road that releases monsters partway along, and three rune pads per map (+20% damage, +15% range, +15% attack speed for the tower built on them).
- **Two more two-land maps** (`src/87-lands2.js`): Oasis Verge (sand / marsh) and Winter's Edge (spring / snow); every split map now shows its seam (a lava crack, a rock ridge, a snow line). The dungeon is 13 floors, always in the same order; students open floors by reaching them (dev mode opens all).
- **Grow the beacon (烽火育成)** (`src/88-beacon.js`): the beacon fires at monsters near it. Embers come from right answers (+1), waves (+3) and floors (+10); the lobby's beacon drawer spends them on its skills (bolt, lives, tower aura, starting gold, light, and the castle abilities below).
- **Gameplay montage**: `media/montage.webm` (37 s, VP8, 960x540). It was tried as the lobby background but looked too soft full screen, so the lobby shows the live battlefield (`LOBBY_REEL = false` in `src/74-quiz.js` turns it back on). It was recorded in dev mode with `window.__rec` (frame by frame with WebCodecs) and packed by `tools/mux_montage.py`. The server serves `/media/*` with byte ranges.
- **Questions**: 226 more original questions written from the workbook chapter list (`tools/workbook_questions.py` → `data/questions-extra2.json`); the bank is now 632.

## Two-block maps and grand tower levels

- **Two-land maps are two separate blocks** (`src/31-terrain.js`): the gorge now cuts right through the board, top to bottom and edge to edge, so each land is its own prism of rock and the bridge is the only link. Ponds and tower pads keep clear of the edge; the gorge floor, river tiles and long bridge piers are gone.
- **Every tower level looks different** (`src/66-tiers.js`): the whole tower grows with each level (`TIER_SCALE`, up to 1.28x), and each level adds a structure on top of the three hand-built forms: a crenellated ring wall at level 3, four corner turrets with pointed roofs and gems at level 4, taller turrets joined to the tower by flying buttresses with banners at level 5, and at level 6 gold roofs, a golden dais with glowing studs, a wide halo and a beam of light. `Tower.w()` and `towerTop()` follow the scale, so shots and labels still line up.

## Castle abilities (烽火施法)

- **Three aimed abilities** (`src/88-beacon.js` `CAST`, buttons and aiming in `src/72-ui.js`): a column of buttons at the right edge. **天火隕擊 Skyfire strike** (`Z`) drops a fireball on a circle and hits everything in it, ground and air, throwing ground monsters back; **烽煙毒霧 Toxic smoke** (`X`) leaves a cloud for a few seconds that poisons and slows whatever walks through; **烽火光矛 Beacon lance** (`C`) fires a beam from the beacon along the dragged direction, piercing the whole line.
- **Aiming**: drag a button onto the battlefield and let go. The ground shows the real circle (and the reach around the beacon) or the beam's line, red when out of reach; drag back onto the button or press `Esc` to cancel. A tap on the button and then a tap on the map works too, and so do the keys followed by a click. The view does not move while aiming.
- **Growth**: each has 5 levels on the 烽火育成 page (damage, size and cooldown improve; the page shows this level's and the next level's numbers). The strike is free from the first learning run (it replaces the old beacon nova and keeps its levels; `N` still arms it); the smoke and the lance need their first level. Outside learning mode all three work, so the lobby's AI battle uses them too.
- **Element**: the beacon's element colours the effects and adds a twist: fire burns, ice slows, thunder stuns briefly, light reveals ghosts.

## Workbook-wide question bank and diagrams

- **1,549 more questions** (`tools/wb3_*.py` → `data/questions-extra3-*.json`, one file per slice of Compulsory A-E). For every exercise item in a set of HKDSE ICT workbooks, including each sub-part of the long questions, there is an original counterpart: the same concept, question type and difficulty, but new wording, numbers, scenario, data and code. Nothing is copied or translated from the workbooks. Open "discuss" items became scenario multiple-choice questions. The bank is now 2,181.
- **Diagrams in questions**: a question can carry `fig`, an inline SVG drawn for this game (149 of the new questions do: flowcharts, networks, tables, spreadsheets, circuits). It goes at the top level when the labels are language-neutral, or in `zh.fig` / `en.fig`. Lines and text use `currentColor`. On a phone, tap the diagram (magnifier icon) to enlarge it and scroll sideways.
- **`tools/check_questions.py`** checks every question file: schema, unique ids across files, answer keys, closed code blocks, and safe SVG (no script, style, href, image or `url()`). `--list C` prints the stems already in the bank for a topic, `--stats` counts questions per file, and `--preview FILE DIR` renders each figure to PNG as the game shows it.

## Testing: all floors open and dev mode

- Every floor is open in the lobby (`OPEN_LANDS` in `src/74-quiz.js`), and a run starts from the floor you pick. Runs that start past floor 1 do not count for the leaderboard or "deepest floor".
- **Dev mode** (`src/85-dev.js`): open the game with `#dev=1` (remembered on the device; `#dev=0` turns it off), then press `` ` `` or the DEV button. The panel can jump to any land; add gold; switch on god mode or no questions; set the speed up to 8x; call the next wave, a boss wave, kill all or win the floor; spawn any monster or boss, a gold thief or an elite; set any weather or fire the hazard now; build every tower, max them all, make ultimates ready, repair or sell all; expose the boss; set up a reaction test; and replay the tutorial. Dev runs never reach the leaderboard.

## Leaderboard and player names

Players can register a public nickname (2–12 characters) with a 4–6 digit PIN, then sign in with the same pair on another device. Every learning run then counts on three boards: deepest floor, total right answers and best streak. Scores go up during a run (at most every 15 seconds) and as soon as it ends. Runs played while the server is unreachable are queued in the browser and sent later.

This needs `server/app.py`, a Python standard-library server that serves `index.html` and a small JSON API backed by SQLite. On a plain static host the game still works; the lobby just says the leaderboard is offline. PINs are stored only as PBKDF2 hashes and sign-in tokens only as SHA-256 hashes. Rude or misleading names are refused, and `app.py --list / --hide / --rename / --reset-pin / --delete` covers moderation (see `deploy/README.md`).

## More towers, a loadout and unlocks

- **Four new towers** next to the archer tower, bombard, storm spire and guard post. Each has three levels with its own model:
  - **Frost obelisk:** cold pulses slow everything in range, flyers too.
  - **Ballista:** very long range. Its bolts pierce a line of monsters and ignore armour.
  - **Fire altar:** short-range fire spray that keeps monsters burning.
  - **War banner:** does not attack. Towers within its reach hit 15-30% harder and faster.
- **Five more towers (round 6).** Their mechanics come from the old tower-defense plans, rebuilt with their own names and models:
  - **Hawk's nest (鷹眼哨塔):** a sniper with very long range that targets the toughest monster in range, bosses first. Targets below 30% health take double damage.
  - **Thunder bell (雷鳴鐘樓):** its toll stuns ground monsters nearby for 0.7-1.2 s. Bosses get 30% of the stun.
  - **Plague cauldron (瘟疫大釜):** lobs poison that leaves a pool for 3 s. Poison stacks up to 3 times.
  - **Sun prism (熾陽稜鏡):** a steady beam that hits harder the longer it stays on one monster, up to x3-x4 after 3 s. Hits flyers.
  - **Gale shrine (疾風神龕):** a gust blows ground monsters back along the road. Heavy monsters move less, and bosses barely move.
- **Loadout.** The build bar holds 4 towers (keys `1`-`4`). Students choose them on the start card or in the `Q` panel.
- **Unlocks from learning, not luck.** The new towers open up as students get answers right on that device: frost obelisk at 10, ballista at 25, fire altar at 45, war banner at 70, then plague cauldron 95, thunder bell 120, gale shrine 150, hawk's nest 180 and sun prism 220. While `OPEN_ALL` is on (testing), all of them are open. A note announces each one. `#unlock=all` opens them all, for a lesson. In demo mode everything is open.

## What is in it

- **Thirteen towers, three levels each**, raised piece by piece inside scaffolding: archer tower, bombard, storm spire and guard post, plus the frost obelisk, ballista, fire altar, war banner, hawk's nest, thunder bell, plague cauldron, sun prism and gale shrine added in this fork.
- **Twenty kinds of monster**, each with its own model and trick. Skeletons, giant rats, slimes that split, shield-bearing knights and bats are joined by:
  - ghouls that run faster as they are hurt, dire wolves, and cave spiders and scarabs that slip past the guards
  - sappers whose powder keg blows up friend and foe, and wraiths that arrows and swords pass through while they fade
  - war drummers that speed up everything near them, and necromancers that raise more skeletons
  - bog toads, mummies that burst into scarabs, and brood mothers that burst into spiders
  - trolls that heal, stone golems that shrug off arrows, and gargoyles and glowing wisps in the air
- **A boss on every fifth wave, one per land**: the Bone Giant, the Frost Jotun that freezes towers, the Brood Queen, the Magma Colossus and the Buried King, with the Ogre waiting on a second visit to Ashen Pass. Each land also favors its own monsters, and tints some of them to match.
- **Battlefields that rebuild themselves.** After each boss the slab crumbles away and a new one, with a different road, assembles out of the dark.
- **Eight lands** (five original, three added in this fork). Each new battlefield is in the next one: Ashen Pass, Frostfall (snow, a frozen stream and falling snow), Mirefen (bog pools, willows, glowing mushrooms and fireflies), Emberscar (a lava river, charred trees and ash) and Duskmesa (dunes, palms and an oasis). A page opened without a seed starts in a random one.
- **Light as the main character.** A flickering beacon, a brazier on every tower, flaming arrows, cannon flashes and chain lightning, with moving shadows.
- **A miniature look.** The scene is drawn at about half resolution, then given an ordered dither, a depth-aware tilt-shift blur, a vignette and film grain.
- **No asset files.** Every model, texture and sound is generated in code.
- **Small comforts.** The first time each monster appears, a line says what it does. Tower menus show what the next level brings. The wave plate shows the gold for calling a wave early. Your best wave and your mute setting are remembered.

![Frostfall, Mirefen, Emberscar and Duskmesa](media/biomes.jpg)

![The battlefield breaking apart](media/crumble.jpg)

## Controls

In learning mode you are always in command and the AI commander is off. In demo mode (`#demo=1`) the game needs no input: your first command puts you in charge, and the AI commander stays out until you hand the battle back.

| Input | Action |
| --- | --- |
| Hover a pad or tower | Highlight it and show its range |
| Click or tap an empty pad | Open the build menu |
| Click or tap a tower | Upgrade or sell |
| `1` to `4` | Pick a tower from your loadout |
| `U` | Upgrade the hovered or selected tower |
| `X` | Sell the selected tower (press twice, or click Sell twice, to confirm); with no tower open, arm the toxic smoke |
| `Z`, `X`, `C` then click the map | Castle abilities: strike, toxic smoke, lance (`Esc` cancels) |
| `Space` | Call the next wave early |
| Click the commander plate (or `C` before the lance is learned) | Hand command back to the AI, or take it (learning mode: open topics and progress) |
| `Q` | Topics, progress and missed questions (learning mode) |
| `M` | Mute (remembered for next time) |
| `P` | Pause; you can still look around and build |
| `Tab` | Game speed: 1x, 2x, 3x |
| Mouse wheel or trackpad pinch | Zoom toward the pointer |
| `+` and `-`, or the buttons in the corner | Zoom in and out |
| Drag the ground, arrow keys or `W` `A` `S` `D` | Move the view |
| Double-click the ground | Zoom in there; again to zoom back out |
| `F`, `0`, or the Follow the fight button | Hand the view back to the camera |
| `Esc` | Close the menu |
| Gamepad | Stick or D-pad selects a pad, A opens and confirms, B closes, X upgrades, Y calls the next wave |

Browsers keep audio off until a gesture, so the first click, tap or key press turns the sound on.

### On a phone or tablet

The game plays in portrait and in landscape, and follows the screen when it turns.

| Touch | Action |
| --- | --- |
| Tap an empty pad | Open the build menu |
| Tap a tower in the menu | Show what it does and its range; tap it again to build |
| Tap a built tower | Upgrade, or sell (sell asks for a second tap) |
| Tap the wave plate | Call the next wave early |
| Tap the commander plate | Hand command back to the AI, or take it |
| Drag | Move the view |
| Pinch, or the + and - buttons | Zoom, out to the whole battlefield |
| Double-tap the ground | Zoom in there; again to zoom back out |
| Follow the fight | Hand the view back to the camera |
| Drag a castle-ability button onto the field | Aim and cast it; drag back to the button to cancel (or tap the button, then the field) |
| The buttons along the bottom | Pause, game speed, sound, zoom and, where the browser allows it, full screen |

The layout keeps clear of notches and home indicators, buttons are sized for fingers, the screen is asked to stay awake while the game is open, and sound stops when the page is in the background. Added to the home screen, it opens full screen.

The browser's own double-tap and pinch zoom are turned off on the page, so the view can never get stuck zoomed in; zooming is done by the game, and every way in has a way back out.

Touch was tested with Chrome's phone emulation, not on real phones. Gamepad input has not been tested on real hardware.

## Run it

Open `index.html`. It works from `file://` with no server, no build step and no network.

With the leaderboard: `python3 server/app.py` (port 8080; `CW_PORT`, `CW_DB` and `CW_ROOT` change it). `deploy/` runs the same server behind a Cloudflare Tunnel with Docker Compose.

## Build it

```bash
python3 tools/build.py
```

This joins `src/*.js` into `index.html` and inlines three.js from `vendor/`.

## Layout

| Path | Contents |
| --- | --- |
| `index.html` | The built game |
| `src/00-util.js` | Math, random numbers, noise |
| `src/10-gfx.js` | Procedural textures, the lit material, the geometry builder |
| `src/20-post.js` | Renderer and post-processing |
| `src/29-biome.js` | The five lands: palettes, light, weather and water settings |
| `src/30-layout.js`, `31-terrain.js`, `32-props.js`, `33-flora.js` | Road, stream and pad layout, terrain, scenery, plants and props of each land |
| `src/40-fx.js`, `41-weather.js` | Lights, particles, lightning, decals, snow, ash, dust and fireflies |
| `src/50-rig.js`, `51-bestiary.js` | Characters built from instanced parts, debris, the models of the later monsters |
| `src/60-towers.js`, `61-monsters.js`, `62-game.js` | Towers, monsters and the crowd, waves and the AI commander |
| `src/70-pixelfont.js`, `72-ui.js` | Pixel font, HUD, menus, input |
| `src/80-audio.js` | Synthesized sound |
| `src/90-main.js` | Camera and main loop |
| `tools/` | Build script and test tools |

## Development tools

Both tools drive headless Chrome and need Node 22 or newer. Set `CHROME` if Chrome is not in the default macOS location, and `FFMPEG` if `ffmpeg` is not on your path.

```bash
node tools/cdp.js "seed=4&ff=30" wait:2000 shot:battle eval:"__cw.G.lives"
```

`cdp.js` runs the game in real time and accepts `wait`, `shot`, `eval`, `click`, `move` and `key` steps. Screenshots go to `tools/shots/`. With `MOBILE=1` (and `DPR=3` for a phone's pixel density) it emulates a touch screen of the given size and also accepts `tap`, `drag`, `pinch`, `rotate` and `safe` steps:

```bash
MOBILE=1 DPR=3 node tools/cdp.js "seed=4" 390,844 wait:2000 tap:195,500 shot:phone rotate:844,390 shot:phone-wide
```

```bash
node tools/record.js scan 4 200
node tools/record.js capture 4 5130-5490,9870-10230 out.mp4
```

`record.js` steps the game at a fixed 1/60 s, so a seed always replays the same way. `scan` logs what happens when, `stills` saves frames, and `capture` writes a video of the given frame ranges with the game's own audio.

URL flags, for example `index.html#seed=4&fps=1`:

| Flag | Effect |
| --- | --- |
| `seed=N` | Fix the battlefield and the run (starts in Ashen Pass) |
| `biome=NAME` | Start in `ashen`, `frost`, `fen`, `ember` or `dunes` |
| `level=N`, `k=N` | Start at a later battlefield or wave |
| `ff=S` | Fast-forward S seconds before the first frame |
| `fps=1` | Show frame rate and draw calls |
| `nodof=1` | Turn off the tilt-shift blur |
| `noscale=1` | Turn off automatic resolution scaling |
| `noopt=1` | Refresh every shadow map every frame and blur every pixel, for comparing speed |
| `manual=1` | Do not start the loop (used by `record.js`) |

## License

[MIT](LICENSE). The build includes [three.js](https://threejs.org) r170, also MIT ([notice](vendor/LICENSE-three.txt)).

## Lobby and effects

- **Lobby (大廳).** The game opens on a pixel-art title screen over the live battlefield, where the AI keeps playing. It has:
  - a pixel title, drawn from the computer's own CJK font and thresholded into crisp pixels;
  - a game-style menu: start, a **review run** (missed questions first), towers, topics, how to play, settings, and watch the AI;
  - a profile plate: rank title, nickname, stats and the next tower unlock;
  - a dungeon route panel: the 8 floors in order, with a little pixel scene, the land effect and the boss for each floor already reached.
  Menu entries open a slide-out drawer. Up/Down moves through the menu, Left/Right previews floors, and Esc closes the drawer.
- **The dungeon (地城征途).** A learning run always starts on floor 1 and goes down the lands in a fixed order (`DUNGEON` in `src/29-biome.js`): Ashen Pass, Thornwild, Mirefen, Duskmesa, Frostfall, Stormcrag, Glimmerdeep, Emberscar. Each floor is 5 waves, and the fifth is its boss. Beating the boss takes you down a floor and you keep your boons. If the beacon goes out, the run ends and the next one starts again from floor 1. After floor 8 the lands repeat, harder. Floors you have not reached show as "?" in the lobby. The HUD shows the floor next to the wave number.
- **Codex (圖鑑).** It covers 21 monsters, 9 bosses, 8 towers and 5 elite traits (`src/75-codex.js`). Each entry stays locked until it is met in a learning run, or for a tower, built in one; the AI demo does not count. A locked entry gives a hint, such as the floor where that monster first turns up. When an entry first appears, the game takes a close-up portrait from the battlefield: for one hidden frame the camera zooms in on it. Entries show stats, traits, how many you have defeated or built, and the floor you first met it on. Records are kept in `localStorage` (`cinderwatch.codex.v1`, with the images in `cinderwatch.codex.img.v1`).
- **All towers open (testing).** `OPEN_ALL = true` in `src/74-quiz.js` opens all 8 towers. Set it to `false` to bring back the unlocks at 10/25/45/70 right answers.
- **Settings.** Sound, screen shake, and *lighter effects* (fewer particles, for older computers). **Clear progress** wipes this browser's record, for shared computers. Everything is stored in this browser only.
- The Q panel and the defeat summary both have a *Back to the lobby* button.
- **Answer effects.** A right answer raises a pillar of light where the command happens, coins fly to the gold counter, and "+gold" floats up. Streaks of 3 and 5 change colour, and streaks of 5/10/15 set off fireworks over the beacon. A wrong answer gives a small red ring.
- **Other effects.**
  - Boons: a beacon pillar, a wave across the board, and sparkles on every tower; epic and legendary boons add fireworks.
  - New tower unlocks: fireworks.
  - Frost obelisk: ice spikes, and a frosted glow with snow on slowed monsters.
  - Ballista: a straight bolt with muzzle smoke and a ground impact.
  - Fire altar: a scorch ring with smoke, and flames on burning monsters.
  - War banner: golden beams to the towers it boosts.
  - Elites: a burst in their colour when they die.
