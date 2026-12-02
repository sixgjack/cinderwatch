# Porting Cinderwatch to Unity — feasibility assessment

**Short answer:** yes, it can be done, but the two realistic routes are very different in cost.
A full native Unity rewrite is a 4–6 month solo project; wrapping the existing build in a Unity
WebView is a few days. This note sets out what each one costs and what carries over.

## What the game is made of today

| Part | Where | Portability |
| --- | --- | --- |
| Simulation (maps, waves, towers, monsters, siege, boons) | `src/*.js`, ~10.6k lines / 46 files | Logic ports well to C#; almost no third-party dependencies |
| 3D models | `Soup` procedural mesh builder in `src/00-util.js` + tower/monster/prop files | Portable, but must be rewritten first — every visual depends on it |
| Rendering | three.js r170 + custom post FX (dither, tilt-shift, bloom, pixelation) | Rebuild as a URP renderer feature set |
| HUD / pixel font | canvas drawing in `src/70-pixelfont.js`, `src/72-ui.js` | Rebuild in uGUI or UI Toolkit |
| Pages / lobby | DOM + CSS in `src/shell.html`, `src/89q-pages.js` | Rebuild as Unity UI |
| Questions | `data/questions.json` (275 base + extras, zh/en, explanations) | Reuse as-is; write an importer |
| Saves | `localStorage` (`cinderwatch.*`) | Reuse schema in `PlayerPrefs` or a JSON file |
| Leaderboard | `server/app.py`, stdlib + SQLite | Keep it; or move to Unity Gaming Services |

## Route A — WebView container (3–5 days)

Ship the current `index.html` inside a Unity project with a WebView plugin
(Android `WebView`, iOS `WKWebView`, Windows WebView2).

- **Pros:** identical game, no gameplay rewrite, one build for tablets and desktop.
- **Cons:** no Unity rendering or content pipeline; it is a website in a window, with the
  touch latency of a browser. Some app stores are cool on WebView-only apps; a school
  deployment through a managed device program has no such problem.
- **Use it if** the goal is "run it on the classroom tablets as an app" next month.

## Route B — native Unity rewrite (4–6 months solo, 2–3 months for a small team)

Order the work so risk decreases each week:

1. **`Soup` port + one tower** (1–2 weeks). This proves the art pipeline. Use an
   orthographic camera at the same 45° yaw / 38° elevation, with a flat-shaded material and
   a stepped post-process.
2. **Map generation** (2–3 weeks). `src/30-layout.js`, `31-terrain.js`, `32-props.js`,
   `86-world.js`, `89-machines.js`. The path curve, pads and features are deterministic
   functions of a seed — port them as pure C# so runs stay reproducible.
3. **Simulation** (4–6 weeks). Towers, monsters, bosses, siege damage, boons, omens,
   land effects. Keep the same tick (30 Hz fixed step) and the same damage formulas; a
   headless test harness comparing wave outcomes per seed is worth more than any polish here.
4. **Quiz + progression** (3–4 weeks). Question bank, topics, streaks, warden levels,
   workshop, shrine, codex, achievements. Import `questions.json`; the logic is simple but broad.
5. **UI** (3–4 weeks). Lobby, battle HUD, pages. UI Toolkit is the better fit for the
   data-driven pages; the canvas pixel font can be rebuilt as a bitmap font asset.
6. **Effects, audio, platform** (3–4 weeks). Particles, flames, weather, saves, leaderboard.

**Reuse without rewriting:** question data, all balance tables (costs, damage curves,
boss stats), the save schema, the README rules, and the audio design.

**What does not carry over:** the exact look. The current look is a single shader stack
(dither + bloom + tilt-shift + pixel snapping). Unity can reproduce it, but it is its own
2–3 week art task, and it should be treated as such rather than assumed.

## Recommendation

- If the immediate goal is classroom deployment: **Route A**, and spend the saved months on
  content and question quality.
- If the goal is a long-lived product with a store presence: **Route B**, but start with the
  `Soup` port and a headless simulation harness, not with UI. Do not commit to Unity until
  a tower and a wave reproduce in-frame next to the browser build.

## Migration risks

- **Save data:** students' progress lives in browser `localStorage`. Plan an export/import
  bridge (`index.html#export`) before any move, or progress is lost.
- **Touch feel:** the current code has custom touch handling and a 30 Hz step; Unity input
  needs its own tuning, especially for the drag-to-pan camera.
- **Question bank growth:** the importer should tolerate duplicate ids and the
  `questions-extra*.json` merge order, exactly as `tools/build.py` does.
