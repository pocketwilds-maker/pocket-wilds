# Galewild – build plan (agreed with Carlos, Dec 19 2026)

Rule #1: CONSISTENCY. One definition per character drives map sprite, portrait, cutscene pose and battle intro. Same pixel style, palette, outline and menu panels everywhere. Full playthrough + PC/tablet/phone check before every release.

## READ THIS FIRST (every chat, before touching anything) – updated Dec 24, 2026

### Rules
1. **Carlos's PC has 16 GB of RAM** (7700X, 1660 Super). One Roblox Studio window only. NEVER start a multi-player / local-server test (`StudioTestService:ExecuteMultiplayerTestAsync`, "Clients and Servers"): it opens extra Studio windows and took his PC offline on Dec 24. Test with the pretend partners (`ServerStorage.GalewildTrade`, `GalewildDuel`) or on the server only. Keep browser tabs few.
2. `git pull` before editing; other chats edit this repo too. The website is the main game; Roblox follows it, except where this file says otherwise.
3. Roblox: saving is fine. **Publishing needs his yes every single time**, and nobody changes who can play without his yes (PUBLIC since Dec 25, 2026, ages 16+: every publish now reaches real players).
4. No pay-to-win on the website, ever. Robux items are Roblox only. Passes can't be traded. No 2x radiant / 2x legendary items for now.
5. Website only: dialogue faces. The Roblox audience is 17+, so ask before bringing over anything cute or young-looking.
6. The name is Galewild. The old name stays only in the GitHub username, the repo name (until he renames it) and the code that moves old saves over.
7. Everything original, nothing from other monster games. Same style in all menus (Roblox: `UIX.shell`). Test only what changed.
8. (Before EVERY Studio playtest: set `GalewildTestSave` on Workspace in its own step and read it back. On Dec 26 a script that failed halfway never set it, and a test opened his real save.) Never touch players' saves in Supabase, his real Roblox save, or his passwords / keys / tokens. This file is public: no private details in it.

### Where things stand
- Roblox published: version 211 (Dec 27: new loading screen + main menu; before that, 209: Dec 26: small map fixes; before that, 207: Dec 26: battle lighting + effects, slim side menu, gift + shop icons, once-a-day Daily popup, new player list + popup, bigger phone tap areas; before that, 198: Dec 26: living map + color pass; before that, 197: battle ground shadows; 196: new names, leftover dialogue-face code removed; before that, 194: stability pass + 30-day account rule, controller support + bug check; before that: lab start, shorter intro, skip hint; before that: Dec 25: menus, Fair Battle picker, Warden rematches + Hard Mode, Move Tutors, Quests, phone fixes, new moves + balance pass, gifting passes). Also in it: phone layouts, the Mystery Gift fix, and the player list showing the highest Seal (blank with none) instead of the lead Wildkin, name colors from group roles. In 209: every tree planted 14% deeper (trunks narrowed to a point at the ground), the 3 Emberwick decks lowered to road level, birds don't land on lava, trail gates fully invisible (the 10 Gate_* parts, MapV2, WorldBuilder and updateGates; they still block and still talk). In 211: new loading screen (`ReplicatedFirst.GalewildLoading`; every new picture must be added to its `Pictures` list or its menu opens blank the first time) and new main menu (`ReplicatedStorage.Galewild.TitleUI`: the camera circles Linden Town, Continue / New Game). SAVED, NOT PUBLISHED (version 212, Dec 27): new-player tracking (`ServerScriptService.Galewild.Funnel`, 16 steps from joining to Champion; the chart is in Creator Hub > Analytics > Funnel; saves from before it aren't counted; don't renumber the steps once live). Always ask Carlos before publishing.
- Tested Dec 24 in one window with a pretend player: trade / battle on-off switches (block requests, survive a rejoin), the picker, 60 more battles. The crashed test's scripts and attributes are gone; no Roblox script uses the old name.
- Pretend player asks you through the real request code: `ServerStorage.GalewildDuel:Invoke("request", player, "50" | "100" | "real" | "trade")` (set `GalewildTestSave` and `GalewildTestGroup` on Workspace first; clear both before saving).
- Still to test on Roblox: trading and battling between two real people on their own devices, and on a real phone (checked on Studio's iPhone preview Dec 24).
- Gifting passes are built (Dec 24). Ask Carlos what's next, and before creating any new product.

## Session 1 – Characters & story (DONE Dec 19: looks, portraits, Juno scenes + journal + Lucky Charm + rematch, shoes, bike from Rico, dev menu at ?dev. Not done: Juno 2v2 → session 3 double battles)
- Unique look for every NPC (no cap clones). Player = Carlos look (curly dark hair w/ fade, tan skin, navy hoodie, no beard). Juno = girlfriend look (long wavy red hair, fair rosy skin, black top). Already in game.
- Prof. Linden: gray swept hair, glasses, lab coat, green vest — map sprite must match intro portrait.
- Mom: hair tied back, apron, sweater. Vex: long dark high-collar coat, silver hair, storm-blue scarf. Grunts: hoods w/ lightning badge.
- Wardens: Fern (flower crown, green overalls), Marina (ponytail, sailor jacket), Basalt (big, hard hat), Nyx (purple hood, pale), Gale (windswept hair, goggles, sky cape). Nurse + clerk outfits. Varied townsfolk.
- Talking portraits for every dialogue character.
- Juno cutscenes after each of her 4 battles (lab cocky → Fernbrook pond secret → Stonereach egg stolen + 2v2 grunt → Galecrest final, gives lucky charm) + post-game rematch. Her team evolves, scarf after scene 3, Journal in Quest panel.
- Running shoes = first Seal gift from Warden Fern (2x speed, Run button/Shift). Bike = mid-game Marisport quest (3x, not indoors/grass), sprite matches player.

## Session 2 – Wildkin (DONE Dec 19: 78 species, per-line evolution levels, Kindle Stone, SPAWN tables + shoreline + Ridge Cavern, Vaelshade final boss, Vaelstrix roams post-game, Aurorath post-game at peak, twins with angled front/back sprites. NOT DONE: hand-redraw of the original 51 sprites; night/location evolutions wait for day-night in session 3)
- 78 species: Fire/Water/Grass 6 each; Normal/Bug/Flying 5; other 11 types 4 each; + legendaries.
- Dual types (Dec 20): only where obvious. Pyrowl/Blazeroc Fire/Flying, Glacimoth Ice/Bug, Cryolith Ice/Rock, Leviathorn Water/Dragon, Ampshell Electric/Water, Rimewisp Ice/Ghost, Blightcap Poison/Grass, Dunewyrm Ground/Dragon, Lanternis Ghost/Fire, Aurorath Dragon/Electric, Vaelstrix + Vaelshade Dragon/Psychic. Set via sp.type2; damage multiplies both types, STAB and immunities check both.
- Stars: Vaelstrix (green Dragon/Psychic: emerald body, cream belly, gold horns and shoulder/hip plates, two pairs of lime leaf wings, fern-frond tail) and its clone twin Vaelshade (violet body, lavender belly, pink-tipped horns, pink crystals on shoulders/hips, bat wings with a cream crescent moon and stars, pink crystal tail). Both use 96x96 art (TWIMG vf/vb/sf/sb): side view facing left for front, top-down back view for back. Vaelshade made by Stormcallers from a stolen scale; final boss at peak, catchable. Vaelstrix roams post-game. Aurorath = extra post-game legendary. Twins on title screen.
- Evolution levels by strength: fast bugs 7/10, normal 16/36 (starters), early 2-stage ~20, late 2-stage 30-40, pseudo-legend 30/55, non-evolvers, stone/night/location evolutions.
- Area-consistent spawns per trail with rarity tiers 60/30/9/1, level curve, night-only spawns, no final forms wild. Caves area.
- Sprite redraw DONE (Dec 20): all 76 regular Wildkin have new 96px front+back art (ChatGPT-polished from the old sprites, twins as style reference) in sprites/wildkin.png (16 cols, cell = id*2 + back). Sized by stage: base 60px, middle 76px, final 90px, Aurorath 94px. Redesigned for originality: Zappik line (was Pikachu-like), Oozle line (was Grimer/Muk), Drakling line (was Spyro), Scampit line (was Eevee). Pudlorn and Bouldrax redrawn as proper middle stages. Old 32px generator stays as fallback if the sheet fails to load.

## Session 3 (+4 if needed) – Systems
(3b DONE Dec 19: storage in Rest Centers, nicknames + rename, region map + Skyway fast travel (Trail Pass from Fern), Cut bushes + Surf (Lakeshore Seal + water Wildkin), lake island, abilities (Type Heart + 9 others), held items (Mendberry, Clearberry, Brawn/Mind Band, Gale Feather), 5 move tutors, Trail Spray, Warp Cord, Saved indicator.)
(3a DONE Dec 19: 6 stats + new temperaments, 102 original moves w/ power/acc/PP/category/effects, learnsets, stat stages, burn/poison/paralysis/sleep/freeze, priority, faint-switch prompt, forget-move prompt, capsules Sturdy/Tide/Prime/Twilight/Swift/Apex, status cures, 4-tab summary, armored twins at 96px. NEXT 3b: storage PC, nicknames, fast travel, town map, field abilities, abilities, held items/berries, move tutors, Repel/Escape Rope, auto-save. 3c: day/night, weather, eggs, doubles (Juno 2v2), Summit League, achievements, trainer card, Codex rewards, rematches)
- Split stats: HP/Atk/Def/SpA/SpD/Spe. Moves overhaul (~100): power, accuracy, PP, category, effects, status moves; burn/poison/paralysis/sleep/freeze. Use ORIGINAL move names (Rush 40, Cinder 45...). Status moves like Growl/Leer must get original names too (e.g. Snarl, Glare).
- Abilities, held items, berries, status heal items, Repel, Escape Rope.
- Capsules (original names, no franchise names): Pocket x1, Sturdy x1.5, Prime x2, Twilight x3 (night/Hollow), Tide x3 (water/bug), Swift x4 turn 1, Apex (always catches, 1, story).
- Summary screen 4 tabs: Info / Stats / Moves / Memo.
- Wildkin Storage (PC in Rest Centers), auto-save, move tutors, nicknames, faint switch prompt, forget-move prompt, town map, fast travel, field abilities (cut trees, surf).
- Day/night cycle, battle weather, eggs/daycare, double battles, trainer rematches.
- Summit League post-game, Codex rewards (25/50/100%), achievements (e.g. catch all Fire types), trainer card.

## Originality rules (for a possible Roblox release)
- No names, lines, items, moves, characters or designs copied from the other franchise. Renamed Dec 19: Potion→Tonic, Super Potion→Mega Tonic, Revive→Rally Seed, Great Capsule→Sturdy Capsule, Pocket Comm→Trail Comm, Shiny→Radiant, Tackle→Rush, Ember→Cinder, Gust→Breeze Cut, Bite→Snap, Spark→Static Jab, Night Slash→Shade Slash, Dragon Claw→Drake Talon, Sky Dive→Sky Strike, Frost Bite→Rime Nip. Prof intro rewritten. Juno is no longer the Prof's grandkid (neighbor/lab helper). Nurse wears teal scrubs.
- Every new Wildkin sprite gets a side-by-side check so none resemble an existing franchise monster.
- Consider renaming the game away from "Pocket" before a commercial/Roblox release.

## Future Roblox version (notes only)
- 3D walkable world; Wildkin hidden in tall grass with area-specific spawns (same tables as web version); battles on a separate turn-based screen with our own GUI and sprites; catching via the battle menu only.
- Avoid patent-risk mechanics: no aim-and-throw capture in the overworld, no real-time creatures fighting while the player moves, no creature mount switching.
- Rename the game (drop "Pocket") and the Pocket Capsule before release.

## Session 3c status: DONE
- Physical/special now follow each Wildkin's specialty (higher of Attack or Sp. Atk), 39 physical / 39 special. Summary shows Fighting style.
- Day/night from the device clock (dawn, day, dusk, night tint). Night-only spawns (Lanternis, Duskprowl, Mothlet in Meadow). Mothlet evolves at night. Twilight Capsule works at night.
- Weather by area: rain (Lakeshore/Marisport), sun (Meadow/Fernbrook), sandstorm (Ridge/Stonereach), snow (Summit/Galecrest). Rain/sun boost or weaken water/fire; sand/snow chip damage.
- Double battles; Juno + player vs Stormcaller Duo at the Duskhollow entrance (flag tag1).
- Daycare in Fernbrook house 2: two Wildkin make an Egg every 200 steps; eggs hatch after 300 steps at Lv 5.
- Summit League in Galecrest house 2 after the storm: 4 Elites + Champion Aria back to back (flag champ).
- Warden rematches once per day after the storm, with stronger evolved teams.
- 31 achievements, Codex rewards at 20/39/78 caught (Radiant Charm at 78), trainer card with play time. Dev menu: time and weather switches.

## Renamed to Galewild (Dec 20, 2026)
- Game title is now Galewild; the starter capsule is the Kin Capsule. Browser saves are now under galewild_save; index.html moves old-name saves over automatically, so keep that block. Never change the 'pw' in rollTraits: it is the seed for every Wildkin's stats. The debug object is window.__gale.
- Domain: galewild.com (registry check said not found on Dec 20; buy at Cloudflare or Porkbun). Still to do before Roblox: trademark search, Roblox name search, lawyer review.

## Polish pass (Dec 20, 2026)
- Balance: trail trainers now give XP, so mid-game bosses went up: Marina ace 19, Stormcaller Captain 19, Basalt ace 27, Juno (Stonereach) 28, Nyx ace 34, Vex (Duskhollow) 35. Simulated team of 3 stays 1-4 levels ahead; early game kept gentle.
- Weather message once per area (chip still shows), night tint lighter (.30), tidier double-battle cards.
- Home Screen app: manifest.webmanifest + icons (Vaelstrix), iPhone tip on first full-screen tap.
- Dev menu: battle/add any Wildkin, win battle, fill Codex, reset trainers, instant egg, map problem scanner.
- Encounters (Dec 20): grass 11% per step, caves 8%, after a 3-step cooldown since the last battle (avg ~11 grass steps per encounter, was ~18). Meadow has no encounters until Prof. Linden's lesson (tutStart).

## Data overhaul (Dec 20, 2026)
- Typings checked against the new sprites: only change was Ashwarden to Fire/Rock. One hand-picked coverage type per evolution line (DEXFIX table), no more random coverage (Embit line = Ground, so no more Mind Pulse at 12).
- Hand-tuned 6-stat bases on a sensible scale: base ~300, middle ~405, final ~520, single-stage ~460, Apexwyrm 600, legends 600-655.
- Moves have fixed Physical/Special categories now (no per-Wildkin override). 45 new moves (147 total) so every type has weak/mid/strong options in both categories, plus Second Wind (heal 50%). Learnsets built from type, second type, coverage and each Wildkin's stronger attack stat.
- Every move has a description; Move info button in battle; descriptions in summary, tutor and forget-move lists.
- Abilities hand-picked per species. New: Hover, Bedrock, Rain Dash, Sun Dash, Insulated, Volt Sink.
- Capsule art (sprites/capsules/*.png) used for bag, shop and throw animation. New Bloom Capsule (Marisport+, fully heals what it catches). Tide Capsule now checks both types.
- Shop: tabs (Capsules/Healing/Status/Held/Other/Sell), quantity stepper, locked items preview, sell for half price, buy 10 Kin Capsules get 1 free.
- Starter lines only appear with the player and rival Juno: replaced on Scout Finn, Fisher Ray, Ranger Theo, Explorer Tom, Fern (Mossback ace), Marina (Shoalguard ace), Elite Torren, Champion Aria.
- Battle remembers Fight/Bag menu between turns; Back returns to the main menu.

## UI pass (Dec 20, 2026)
- Navy & gold look from the ChatGPT mockup: gold-framed battle cards and message box (diamond corners), gold Fight button, type-tinted move buttons with a type icon, Power/PP chips and Strong/Weak/No effect tags, pill Move info/Back. Panels get a gold edge.
- 17 simple SVG type icons (ticon/TIC), also used in every type badge. Swap for ChatGPT art later.
- Storage rebuilt: open from Team > Storage anywhere. Grid of team (6 slots) and stored Wildkin; tap to select, then Store / Add to team / Swap / Summary. Search by name, filter by type, sort (newest, oldest, level, Codex no., name, type). Always keeps at least one non-egg Wildkin on the team.

## Evolution scene + Codex marks (Dec 20, 2026)
- Level-up evolutions are queued (EVQ) and play after the battle ends: "What? X is evolving!", white silhouette flicking between old and new forms faster and faster, light rays and sparkles, white flash, reveal, fanfare, "Congratulations!" Stop button cancels (it tries again next level). New-form moves for the current level are learned after. Kindle Stone uses the same scene (no Stop).
- Codex: eye = seen, Kin Capsule = caught, on tiles, the header and the wild foe's battle card (eye only if seen before this battle). Seen-only entries show the colored image and name, nothing else; caught entries show type, habitat, ability etc.
- Capsule throw (Dec 20): JS-driven arc from the player's side with spin and shrink, pops open above the foe with a flash and sparkles while the Wildkin is pulled in, falls onto the platform with two bounces, wobbles with a glint each time, gold stars on a catch, light burst on break-free (capThrow/capSpark/capReset).

## Boy/girl choice (Dec 20, 2026)
- New game asks "Are you a boy or a girl?" before the name (S.gender 'm'/'f'; old saves count as boy).
- Boy: player = Carlos look (ME), rival = Juno (girl). Girl: player = Juno look, rival = Kai, a boy with the Carlos look (gets a scarf after Stonereach like Juno does).
- Rival lines keep "Juno" + pronoun tokens {She}/{she}/{her_o}/{her_p}; rvT() swaps name and pronouns at display time in say() and openPanel(). Rival looks go through RIVAL_L / RIVAL_L2, player through PME(). Rival boy name lives in RVN().
- Map items (Dec 20): drawn as a 16px pixel Kin Capsule made from the capsule art (outline, bob, glint). They block movement; walking into one picks it up.
- Animations (Dec 20): no longer turned off by the OS "reduce motion" setting (Windows "Animation effects" off was killing every battle animation). Settings > Animations: On (default) / Reduced; html.rmo class + `reduce` flag.
- Admin progress report (Dec 20): only with ?dev (Quest > Progress report, or top of the Dev menu). Ready/On track/Behind gauge vs the next Warden's levels, team stats/moves/abilities, storage, bag, Copy report button (plain text to paste to Claude).
- Puddlit now evolves at 28 (was 34).

## Custom domain (Dec 20, 2026)
- Bought galewild.com at Porkbun ($11.81/yr). DNS: 4 GitHub A records (185.199.108-111.153) + CNAME www -> pocketwilds-maker.github.io. CNAME file in repo. Supabase Site URL/redirects need https://galewild.com.


## Dec 21, 2026 – New region, rebalance, lore (done)
- Region after Galecrest: Cinder Trail > Emberwick (Ash) > Frostmere Trail > Frostmere (Rime) > Bog Trail > Mirebottom (Vela) > Circuit Road > Voltara (Vex, Stormcaller HQ) > Summit Peak. 8 Seals.
- Vex: first fight at Duskhollow, final fight in Voltara HQ (flag vexhq) gives the Stormcall Orb, the key to the peak's shrines.
- Peak: Vaelshade Lv 72 (Dragon/Dark), then Vaelstrix Lv 72 (Dragon/Grass) and Aurorath Lv 75. All three return if knocked out.
- Lore: the sky has two halves. Vaelstrix keeps the calm, Vaelshade (grown by Vex from a Vaelstrix scale) carries the storm. The sky rests only when both are at peace. Catching both plays a Twin Bond scene.
- 102 Wildkin. Stat totals by tier: base 285-320, middle 395-420, 3-stage final 515-540, 2-stage final 480-515, single 455-490, Apexwyrm 600, legends 600-655.
- Movepools v2 (types + physical/special lean + coverage + FLAVOR moves). Move animations by category (physical contact, special projectile/beam, status glow/haze).
- Roblox port (Project-style layout) mirrors all of this; its Data module is generated from this file.

## Review fixes (Dec 23, 2026)
- Prof. Linden gives the other two starters (Lv 5) after the storm (flag starters2), so the Codex can be finished.
- Summit League +16 levels (Elites 74-78, Aria 79-80). Juno's post-storm rematch 74-76. Warden rematches 65-82 by Seal order.
- Late-game XP: ×(1 + (foe level − 40)/25) above level 40. Simulated team of 3 now meets Ash/Rime/Vela/Vex HQ/Vaelshade within ±2 levels.
- Quest header shows Seals x / 8. Prof's intro, starter pick and ending panels use the new prof portrait.
- Phones/tablets in portrait: taller game screen (4:5, 16×20 tiles). Small rooms zoom in to fill the screen.
- Trails list and type chart moved from under the game into Codex tabs (Wildkin / Trails / Type chart).
- Dialogue: speaker name shown as a gold nameplate above the line instead of "Name:".
- Starter pick: smaller sprites on phones, buttons scroll into view.
- WebP: sprites/wildkin.webp (lossless) and sprites/people/*.webp (q90). PNGs kept for the Roblox port. Load ~3.7 MB → ~1.9 MB.

## Town makeovers (Dec 23, 2026)
- TOWNART: every town after Linden Town has its own hand-made layout, landmark (props in m.bld with b.prop) and hidden item. Building order (hall, center, house2, house3) must stay the same: interiors and saves depend on it.
- New ground: b planks, d paving, i ice (slides until something stops you), v lava, h cliff, y gravestone, = fence, l lamp.
- 26 townsfolk + 4 one-time favors (fav_ember: show a Water type, fav_frost: give a Tonic, fav_mire: have a nickname, fav_volt: show an Electric type).
- Saves standing on a spot that is now solid are moved to the Rest Center door (onEnter).
- The Roblox port still has the old town layouts.

## Portraits (Dec 23, 2026)
- Dialogue portraits are the head and shoulders of the battle sprites (NAME_full.png) at true pixel size, saved 4x as sprites/people/NAME.webp (?v=4). Same face in dialogue and battle. The older painted 3/4-view portraits looked too AI; originals kept as NAME.png.
- Expressions: Juno and Kai (player art) sad/angry/happy/shocked, Vex sad/angry/shocked, all 8 Wardens NAME_win (shown on their Seal line).
- Rule from Carlos: it must look like the real sprite making the face. Only move the sprite's own pixels: lids close over its own eyes, its own brows tilt, small mouth in the skin's darker tone. No teeth, tears or blush.
- tools/portraits.py makes everything: python3 tools/portraits.py sprites/people
- MOODS table in index.html maps the start of a story line to a face. If a line's wording changes, update its entry or it falls back to the normal face.

## Legendaries (agreed with Carlos, Dec 23, 2026; live on the website)
- Code: search index.html for lgSlot. Ids 102-107. Originals from Carlos in sprites/src, made into sprites by tools/legend_sprites.py. lgSlot, the Roblox Legends module and the Discord bot must use the same sum.
- Each can be caught once from the event; after that it lets you pass unless that spawn is radiant (1 in 100 spawns).
- Every legendary is half of a pair of forces. No plain sun/moon, no time/space (another game's ideas).
  - Calm Vaelstrix / Storm Vaelshade. Waking Solvane (Fire/Psychic stag) / Dreaming Noctelle (Ghost/Flying owl).
  - Growth Eldermoss (Grass/Ground bison with a hill on its back) / Memory Fathomere (Water/Ghost whale). Stillness Rimeholm (Ice/Steel glacier with a gate) / Motion Galvarn (Electric/Steel beetle, coil horn).
  - Aurorath is the Balance. Vex throwing off Calm and Storm woke the other pairs.
- 30-minute event: at :00 and :30, same time and place in every server; Solvane, Noctelle, Fathomere take turns; stays 10 minutes; own battle for everyone; one try per spawn; about 1 in 20 per capsule when weak. Level matches the trail. Discord bot can ping.
- Rimeholm (Frostmere), Eldermoss (bog), Galvarn (Voltara, after Vex) are hidden with small puzzles.
- The world reacts when one appears. Catch both halves: Codex story page and a title. All four pairs: radiant Aurorath.
- Apex Capsules: never sold for in-game money. Earned by first League win and Codex rewards. Robux on Roblox only.
- The website never sells anything that helps you win.
- DONE Dec 24 (both games): Chimekeeper Odell in Galecrest changes a temperament for $100,000 after the storm; each Elite pays in full once a day then 25%; Warden rematches pay x12 (first win x20); losing costs 10%, max $5,000; held bands/feather $2,500, Kindle Stone $2,000 (sell values unchanged).

- Roblox differs on purpose: there the legendaries (event and hidden three) are found in the tall grass of that trail; on the website they stand on the map like Vaelshade, with a story scene first.
- Roblox Summit League (Dec 23): floating islands above Galecrest, reached by the wind column (LeagueBuild makes them, League runs it). Same Elites, teams and rewards as the website. On Roblox the crown/Champion title now means beating the League, not Vex.

## Finding bugs (Dec 24, 2026)
- **Website:** `python3 tools/bug_finder.py` checks all data, maps and menus, talks to everyone at every point of the story and plays random battles and walks. Run it after every bigger change. `--seed N` replays a run, `--trail` shows the taps that led to each bug.
- **Live website:** errors players hit go to `report_bug()` in Supabase (table `bug_reports`); the Discord bot posts each new kind in #bug-reports. A battle that crashed is freed after a few seconds.
- **Roblox:** `Watch` (always on: errors, broken saves, falling through the map, getting stuck) and `Doctor` (full check on demand). Both are in the admin panel, tab "Bugs".
- Rules that came out of it: a battle takes one turn at a time (set `B.busy` before the first `await`), check numbers from a Roblox client with `int()`, Flail hits every type.

## Trading on Roblox (Dec 24, 2026)
- Leaderboard > a name > TRADE / BATTLE / INFO. Server: `Trade`; screen: `TradeUI` (own file, the client script is near Roblox's 200,000 character limit). Wildkin only, up to 6 each way, gifts allowed. Needs the FrameDrop group and the Meadow Seal.
- Any change to an offer cancels both Readys; every press carries the offer's version number.
- Saves are locked to one server at a time (`_lock` in DataService), so nobody can duplicate Wildkin by hopping servers.

## Player battles on Roblox
- Leaderboard > a name > BATTLE > a fair battle (everyone Lv 50, or everyone Lv 100) or real levels. The other player sees which before accepting.
- Server: `ServerScriptService.Galewild.Duel` (uses `BS.Core` from BattleService). Windows and clock: `ReplicatedStorage.Galewild.DuelUI`.
- Both teams are healed copies: no XP, money, items or HP changes on real Wildkin. Wins are kept in `p.duel.w/l` and shown on the Info card.
- 45 seconds a turn; the third missed turn in a row loses. No bag items. Leaving or giving up loses.
- Test in Studio (server, during play): `ServerStorage.GalewildDuel:Invoke("many", nil, 400)` plays 400 whole battles; `"start", player, "50"` starts one against a pretend player.

## Roblox menus
- Party cards, Codex, Trainer Card, player Info, Mystery Gift, rename and first partner live in `ReplicatedStorage.Galewild.MenusUI`; all menus use `UIX.shell` (slate frame, coloured bar, white cards).
- In Studio: `PlayerGui.GalewildMenus:Invoke("openCodex", view)` opens a menu by name for testing.

## Website only (decided)
- Dialogue faces stay on the website. Do not add them to Roblox: the Roblox audience is 17+ and they would not look right there.

## Warden rematches on Roblox (Dec 24, 2026)
- After the storm (flag `legend`), talking to a beaten Warden opens Rematch or Hard Mode. Each is once a day per Warden (after a win; resets at midnight UTC = 7 PM Eastern in winter). Server: `ServerScriptService.Galewild.Rematch`; window: `DuelUI`.
- Rematch: the website's rules (Lv 65-82, x20 money the first time, then x12).
- Hard Mode: copies at Lv 100, six Wildkin, no items, losing costs nothing; the Warden is `Duel.Think`. $5,000 a win. First win against each Warden: their ace, radiant, Lv 50. Titles at 1 / 4 / 8 Wardens: Challenger, Storm Breaker, Grand Warden (player list, Trainer Card, Info; earned only, never sold). All eight: Apex Capsule + Nature Change.
- Test: `GalewildDuel:Invoke("wardens", nil, 20)` plays every Hard Mode team; `"storm"` unlocks rematches on a throwaway save; `"weaken"` speeds up a win.
- Studio must be on screen (not minimized) while testing, or the game does not draw and prompts do not work.

## Move Tutors and Quests on Roblox (Dec 24, 2026)
- Move Tutor: beside every Rest Center door except Linden Town, across from the Skyway Guide (`WB.PlaceSkyway`). Same four moves per town and same prices as the website ($300 x town number). `handlers.tutor` / `req.tutor` in Main, `Rules.canTeach`, screen `UIX.openTutor` in MenusUI.
- Quests: first button in the side menu. Goals are the website's, in order (STEPS in MenusUI); later steps show ???. After the storm it also shows rematches left today and Hard Mode wins. A "New goal" message shows when the goal changes. No journal.

## Moves v3 (Dec 24, 2026; both games)
- Carlos: "Some common kin dont need super op moves... but 100-120 is fine for example". 209 moves now (0-208). The 62 new ones are mostly tricks, not raw power.
- `KIT` in index.html is a hand-written list per FINAL form (its whole line shares it); `learnset()` adds the basics of its types. 14 signature moves (100-120 power) belong to one line only: the three starters, Apexwyrm, Overclox and the nine legendaries. 17 of 57 finals never get a move of 90 or more. Keep it that way when adding Wildkin.
- New effects: `hits` 2-5 times (average 3), `crit` 33%, `low` x1.8 at a third of HP or less, `prey` x1.5 on a target with a status, `fresh` x1.5 on a target at full HP. Foes heal when under 40% HP.
- `fixMoves(m)` (Roblox: `Rules.fixMoves`, run in `DataService.Load`) swaps moves a Wildkin can't have. Running it again changes nothing. Moves taught by a tutor stay.
- Roblox has the same ids, learnsets and tutor lists in `ReplicatedStorage.Galewild.Data` (`D.Moves`, `D.Species[i].learn`, `D.Tutors`). Change both games together.
- Balance rules (Carlos: "everything balanced from the moves, to the power, to the accuracy"). Keep new moves inside them: 40 = weak, 100% / 30 PP. 65 = normal, 95-100% / 20 PP. 70 = has a trick (crit, fresh). 90-95 = strong, 90% / 10 PP. 100-120 = one per line at most, 80-90% / 5 PP. Apexwyrm winning as much as the top legendaries is fine with him ("it's earned at Lv 55").
- First forms never learn a move above 70 power, middle forms never above 80 (`capOf`, Roblox `Rules.cap`), so staying unevolved is no shortcut. What they missed is taught when they evolve. Tutors teach nothing above 70, and a 70 needs a Lv 20 Wildkin.

## Gifting passes on Roblox (Dec 24, 2026)
- Carlos: cheaper than the pass, even if people gift their own second account. Prices: 2x XP 239, 2x Money 199, Extra Boxes 119, Skyway Anywhere 119, VIP 319 (about 20% off). Each gift is its own developer product (`gift` in `ShopInfo`). Passes can never be traded.
- Robux Shop > Gift > pick a player in the server (`GiftUI`). The gift is written into its own DataStore `GalewildGifts_v1` (key `g_<userId>`), so it lasts through New Game and works if the friend leaves first. `Shop.Join` gives a pass if Roblox says they own it OR it was gifted.
- If the friend already got the pass, the gift is kept (`p.shop.gifts`) and the button says "Gift (1)" instead of a price. Tests: `ServerStorage.GalewildGift` in Studio.

## Phones (Dec 24, 2026; Carlos: "make sure absolutely everything fits on mobile devices")
- Website: `python3 tools/phone_check.py` opens every screen on seven phone sizes. Run it after changing a screen. The small-screen styles are the last block of CSS in index.html. In a battle or while walking, every button has to be on screen without scrolling.
- Roblox: `UIX.small()` = a phone-sized screen, `UIX.onSize(fn)` = lay something out now and again when the size changes. Never read the screen size only once while the script starts: it isn't known yet. Checked in Studio's preview on iPhone 7 (narrowest) and Galaxy S22 (shortest).
- Every `UIX.something` name is shared by all the Roblox menu files. Search for a name before using it: the pass-gifting window once took `UIX.openGift` from Mystery Gift (it is `UIX.openPassGift` now).

## Name colors in the Roblox player list (Dec 24, 2026)
- Carlos: everyone's name is white; any other color comes from a role in the Roblox group (not Discord). `ServerScriptService.Galewild.NameColors` has the list: Owner sage green, Admin orange, Manager purple, Moderator blue, Champion red. The highest one in that order is the color; after them VIP (gold), then Kin Trainer (dark green: anybody in the group, automatic, whatever the base role is called), then white for people outside the group. It checks on join and every 3 minutes.
- Champion: beat the Champion, send proof in the Discord, and Carlos or staff give the group role named exactly "Champion". He has to make that role in the group himself.
- VIP is also gold in chat, with the [VIP] tag. Tests: `GalewildTestRoles` on Workspace ("Champion,Admin" or "none").

## Creator Hub settings (checked Dec 25, 2026)
- Max players per server: 20 (was 50).
- Content rating: digital purchases = Yes, paid random items = No, trading items for money = No. Still Mild. If the shop ever sells anything random or trades ever use money, this form has to be updated first.
- Genre RPG is right. Subgenre is still None and locked until Jan 21, 2027: set it to Turn-based RPG then.
- Passes, products, chat, thumbnails and permissions checked, nothing to fix. Optional and still empty: promotional text, gameplay video.

## Gameplay video for the Roblox page (made Dec 25, 2026)
- 52 s, 1080p, all real gameplay, no HUD. Uploaded Dec 25, 2026 and under Roblox review (asset 98554661398987, Creator Hub > Places > Videos, free, 2 of 3 uploads left until Jan 24, 2027).
- Roblox's rules: 60 s max, 16:9, 1080p max, 100 MB max, no ad text, no voice-over, no lyrics, nothing that isn't in the game.
- Music in the video is the website's own songs. The Roblox game has the same songs since version 176.

## Music on Roblox (Dec 25, 2026: published, version 176)
- Same 15 songs as the website plus a victory jingle, rendered as seamless loops (.ogg, on his PC in Downloads/galewild-battle). All 16 are uploaded as Audio assets under zclyh and their ids are in Rules.Music. An id of 0 is just silent.
- Shared.Music picks the song: title > battle (Wardens and legendaries get "seal") > building (Rest Center, Warden Hall, other) > town or trail. It fades between songs, and a trail's song carries on where it was after a battle.
- Music ON / OFF button in the Players list (bottom left), saved with the player (opts.music). The Mute button in battle still mutes everything.

## Release check on Roblox (Dec 24, 2026; published as version 167, public for ages 16+ since Dec 25)
- Played start to Champion through the real map and battles: Juno, all 8 Wardens, Vex x2, the three peak legends, the League. No errors. Not played one by one: about half the trail trainers, the Hall trainers, Juno at Galecrest.
- Bike: new model `ServerStorage.GalewildAssets.Bike` + shared module `Bike` (Fit / Attach / Animate). Wheels, pedals, steering and the rider's hands and feet are done on each player's own game. Works with old (Motor6D) and new (AnimationConstraint) avatar joints.
- Intro uses the lab's Prof. Linden (`ReplicatedStorage.GalewildIntro.Linden`). If his look changes, copy him there again.
- Starter pick: Choose only marks a card, the button in the header makes it final.
- Fixed: leaving before beating Juno the first time skipped the tutorial and its 5 capsules; one battle could teach the same move twice; ceiling lights could cover the camera.

## Title, ranks, dialogue and evolution on Roblox (Dec 25, 2026; published as version 171)
- Title logo fits under the top bar on every screen size.
- Trainer Card and Info show the group rank in the player-list color (attribute `Rank`, set in NameColors), or VIP, or Kin Trainer. Nothing if not in the group.
- Q (also E, Space, Enter, or clicking the box) goes to the next line of dialogue, in Linden's intro too.
- Evolution scene: shared module `EvoScene`. Sprites are held by the middle of their artwork (table MIDDLE, measured from the pixels): new or redrawn sprites need their numbers there. The battle closes behind the scene, and trainers and grass leave the player alone until it's over.

## Group prompt + game page (Dec 25, 2026: published, version 178)
- Shared.GroupUI: a small "Unlock trading" card with Join group / Not now. Shows once per save after the first Seal if the player isn't in the group (flag grpAsk), and every time someone outside the group presses TRADE. Join uses GroupService:PromptJoinAsync (Roblox's own window).
- After joining, NameColors.Joined lets them trade right away in that server (the server's own group answer is cached). The next server asks Roblox again.
- Studio tests: GalewildTestRoles = "none" on Workspace also counts as "not in the group" for trading.
- Game page: new short description, no emojis. Discord is under Social Links (titled "Galewild Community"; Roblox filters the word Discord in the title, and links aren't allowed in the description). The invite in use is the permanent one (game page and group).

## Group cleanup + sign-in bug (Dec 25, 2026)
- Website bug from #bug-reports (reading 'started' in syncOnSignIn): the sign-in answer could arrive before the sprite sheet had loaded, so the save (S) didn't exist yet. syncOnSignIn now waits for S. Tested old vs new with slow pictures, with and without a cloud save.
- FrameDrop Interactive: new description, Discord link, "Champion" role (red). Clicker Fanatics' name no longer has [UPDATE!!].
- Galewild was moved into the group on Dec 25, 2026 and set back to public (16+). Checked after: test save, all 16 songs, sprite sheets, passes and products. It can't move again for 30 days, and Robux from it now goes to the group's funds. New uploads for the game should be made under the group (creator groupId 1017532520) or granted to the game.

## Roblox badges + daily reward (Dec 25, 2026: published, version 180)
- ServerScriptService.Galewild.Badges: save flag -> badge id. Checks 4 s after a Seal or the League, and every 20 s, so old saves get theirs on the next join. In Studio it only prints. Legend Catcher = flag lgc (set when a legendary is caught; old saves: any legendary in the Codex, once).
- Made: Meadow, Lakeshore, Ridge, Hollow, Summit. Still to make (5 free a day): Cinder, Frost, Mire, League Champion, Legend Catcher. Their ids are 0 in IDS until then. Pictures: sprites/seals (upscaled to 512) and sprites/badges.
- Daily (server) + Shared.DailyUI: 7 rewards in a row, then again. Missing a day doesn't reset it. Changes at midnight UTC like the rematches. Needs a first Wildkin. Opens by itself once when there is one to claim; also menu > Daily. Kept through New Game (p.daily).
- UIX.calm() (in DailyUI) = no battle, talk, menu or window open. GroupUI uses it too.
- Roblox only: the website has Mittens' daily gift.
- Team Create turned itself off when the game moved to the group, so save after every change.

## Robux shop check (Dec 25, 2026: published, version 181)
- Checked after the move to the group: all 5 passes, 5 gifts and 3 items match the Creator Hub (id, price, on sale). 2x XP, 2x Money (wild, trainer), Extra Boxes, Skyway Anywhere, VIP gift + gold name, Apex (40 of 40 catches), Nature Change, Team Heal and gifting all work in Studio, and a receipt sent twice pays once. No real Robux purchase has been made yet.
- Fixed: New Game now keeps Apex Capsules that were bought (p.shop.apex counts them) and not thrown yet.
- Studio hook GalewildGift has two more ops: "buy" (a pretend one-time purchase) and "profile".

## Bug finders, second round (Dec 25, 2026)
- Website: `bug_finder.py signin` opens the site with a pretend cloud, 6 kinds of save x slow pictures / slow cloud / nothing slow. Finds the old syncOnSignIn bug.
- Roblox Doctor: also checks the Robux shop (prices, on sale, 2x XP, 2x Money, Extra Boxes, Apex, what New Game keeps), the daily reward and the badges. Tested by breaking five things on purpose. Watch checks shop counts and the daily reward in every save.
- Roblox Watch now sends each new kind of bug to report_bug too ("[Roblox] ..."), so it reaches #bug-reports. No player names. Needs HttpEnabled (on). From Studio only with GalewildTestBugs on Workspace. Published in version 182.
- Discord bot (version 21): says if a bug is from the website or Roblox, posts a green note when it's fixed and an orange one if it comes back. To mark a bug fixed: `update bug_reports set fixed_at = now(), fix_note = '...' where key = '...'`.

## Move button + double battle start (Dec 25, 2026)
- Website (live): the Walk / Run / Bike button can be tapped and clicked (it was drawn but ignored presses), bigger on touch screens. Still hidden until the Running Shoes.
- Website (live): a trainer's battle can't start twice (`calling` in interact, `if(B)return` in startBattle / startDouble), and a double tap on "Choose your next Wildkin!" sends in one Wildkin (sendIn locks the buttons).
- Bug finder: `panels` checks that buttons on screen can really be pressed; `signin` tries 18 ways to sign in.
- Roblox (published, version 183): the phone move button is hidden until the Running Shoes or bike. Its battles already refuse a second start.

- Dec 25, 2026: Wildkin #66 (sid 65) renamed Flitlet -> Skypip (too close to Fliffet, #28). Website and Discord bot live, Roblox published (version 184).

- Dec 25, 2026: radiant odds are now 1 in 1,000 for everything (wild, eggs, fishing) and 1 in 100 for legendaries (also the 30-minute ones: `% 100` must match in index.html, Roblox Legends and the bot). Website Radiant Charm still x3. Was 1 in 100, eggs 1 in 50, events 1 in 48.
- Published on Roblox in version 185. Beta announcement posted in Discord #announcements (Dec 25, 2026). TikTok: @galewild3, profile picture Solvane. Vertical clips: tour, evolution, starters.

## Roblox fishing revamp (Dec 25, 2026, published in version 186)
- Server rules: `ServerScriptService.Galewild.Fishing` (areas, odds, rods, log in `p.fish`). Looks, camera, reeling, menu: `ReplicatedStorage.Galewild.FishingUI`. Server only writes attributes on a folder in `workspace.FishingGear`; every client draws the rods itself.
- Cast -> nibbles -> bite -> hold to reel / let go when the line is red. Never in the red = Perfect (rare ones x2.5). Items: it casts again by itself. Wildkin: battle.
- Menu > Fishing: Log (5 areas) and Rods (Twig, Harbor $1,500, Tidecaller $6,000, Galewind $20,000; in-game money only, 0/1/3/6 Seals).
- Trainers and grass leave you alone while fishing. The INTERACT button is hidden too.
- Studio test: Workspace attribute `GalewildTestReel` reels by itself. Bug finder has a "fishing" part.
- Website still has no fishing (on purpose).
- Fishing fixes (published in version 188): cast only within 5 studs of the edge and only while standing still; people don't count as ground, you sit next to them instead of on top.
- All 10 Roblox badges exist now (last 5 made Dec 25, 2026, free) and are in `Badges` IDS. Published in version 188.
- TikTok clip 4 (Juno / fishing joke) made Dec 25, 2026. Notes from @roblox: characters big in the frame, one idea per post, short lowercase captions, jokes.
- Four more badges made Dec 26, 2026 (free), ids in `Badges` IDS, published in version 207: First Catch (fca), Radiant (rad), Gone Fishing (fsh), Master Angler (ang). fca and rad are set on a catch (old saves: any capsule-caught Wildkin, once, flag bgm); fsh and ang are read from the fishing log. Pictures: sprites/badges. The Doctor checks all four. A Full Codex badge waits until more Wildkin are added. Title screen: the version label keeps clear of phone corners (placeVer).
- Time to 100% the Roblox game (simulation, estimate): story 5 to 8 h, full Codex 9 to 14 h more, fishing log 4 to 7 h, Hard Mode 4 to 6 h. About 23 h fast, 36 h relaxed. Two of the three starter lines need trades.
- Title screen links (Dec 25, 2026): Discord, TikTok @galewild3, Facebook.com/Galewild. If a handle changes, update the .soc links in index.html.
- Discord (Dec 25, 2026): links post in announcements, welcome message now lists browser, Roblox, TikTok and Facebook, /play has a Roblox button. Bot version 29.
- Roblox start (published in version 191): new players without a partner spawn in Linden's lab beside his desk (Main labSpot), not in Your Room. ReplicatedStorage.Galewild.StartUI shows the banner, arrow and glow until view.started. Mom's morning step is marked done; she still heals later. The website still starts at home.
- Same update (published in version 191): Linden's intro is 3 lines, his lab line 1, then one unbroken talk: received, Linden, Juno (2 lines), first battle. UIX.skipHint puts 'Click or press Q to skip' (Tap / Press A) above every text box. Backups: *_prelabstart, *_prejuno.
- Controller support (published in version 193; Console is still off in the Creator Dashboard, Advanced settings). ReplicatedStorage.Galewild.PadUI drives every menu: gold frame on one button of the top window, D-pad / stick moves, A presses, B presses Close/Back, right stick scrolls. World: A talk, B run, Y menu, L1 bike, R1 players, X fish. New buttons must use UIX.onClick(button, fn), not MouseButton1Click, or B can't press them. UIX.pad / UIX.btn("ButtonA") / UIX.padText for wording. Backups: *_prepad.
- Testing it: Studio's viewport bar, gamepad icon = PS5 preview, icon on the right = controller simulator (1234 D-pad, 9 A, 0 B, 7 Y, 8 X, R L1, WASD left stick). R1 is not sent by the simulator. Turn the simulator off again after. Before turning Console on: play it on a real controller (R1, typing a name or code, reeling in a fish). Tested with the simulator: trade and battle requests, trade screen (B only goes to Stop), Give up box, move tutor, learning a move with four, renaming, Skyway, right stick.
- Bugs fixed in 193: learning two moves in one battle showed the forgotten move on the second screen; clicks beside a menu could press a button behind it; the side menu stayed in the wrong place when the window was resized.
- Version 194 (published): trading and Mystery Gift codes need a Roblox account older than 30 days (Main MIN_AGE / oldEnough, canTrade returns "age"; Studio test: GalewildTestAge on Workspace). Server fixes: the server waits for the last save before closing (DS.Leaving), changes to Wildkin are closed while trading (NOT_IN_TRADE in Main), at most 80 requests at once then 25 a second, Save at most every 8 s, player battles end instead of hanging on an error (Duel.Resolve), a wrong pick after a faint asks again, one player's error can't stop grass, trainers or autosave for everyone, battle/trade/Warp Cord end fishing first, releasing gives the held item back. Backups: *_prehunt.

## Name changes and Discord welcome (Dec 26, 2026)
- Names too close to another franchise were changed on the website (live) and on Roblox (published in version 196): Grudge -> Old Score, Gear Grind -> Cog Crush, Magnet Pull -> Magnet Haul, Psi Beam -> Mind Ray, Psi Wave -> Thought Ripple, Shade Claw -> Wraith Talon, Shade Sneak -> Dusk Slip, Swift Feather -> Gale Feather, Power Band -> Brawn Band, nature Gentle -> Mellow, Bug Catcher Wade -> Bug Chaser Wade, Ace Trainer Lena -> Pro Trainer Lena. Ids are the same, so saves are not affected. The NPC outfit models on Roblox keep their old names inside Studio.
- Checked against the full official lists (npm package @pkmn/dex): no Wildkin name matches. Check new names the same way.
- Discord bot version 30: greets people the minute they join, even before they accept the rules (it used to skip them silently). The Player role still waits until they accept. The minute check reports `pending` = how many are still on the rules screen.
- Trading on Roblox stays as it is (Carlos, Dec 26): Wildkin caught with a bought Apex Capsule or with a bought Nature Change can be traded.

## Battle ground shadows (Dec 26, 2026: live on the website, published on Roblox in 197)
- Every Wildkin stands on its own pixel shadow that stays on the ground while it breathes, lunges, shrinks into a capsule or faints. Hover-ability Wildkin (Wispy line, Rimewisp, Lanternis, Mistrel) float above a smaller, lighter shadow. The old bounce lifted everyone's feet: replaced by breathing in place.
- Website: `feetOf` measures the feet from the picture; the `.shd` canvases follow the sprites (2v2 too).
- Roblox: `ReplicatedStorage.Galewild.BattleShadow` (feet table made from the website's numbers; new Wildkin need a row). Your own Wildkin moved up a little so its feet show. AnchorPoint can't go past 1 in Roblox, so pictures are held 10% above their bottom edge. Old client: `ServerStorage.GalewildBackup.GalewildClient_preshadow`.

## Living map + color pass (Dec 26, 2026: Roblox only, published in 198)
- New client module `ReplicatedStorage.Galewild.MapLife` (loaded by GalewildClient with the other modules). Runs only on each player's device. Grass and flowers bend away from walkers and sway in gusts, rustle + leaves, bushes shake, birds that fly off, butterflies, one particle set per area (pollen, leaves, fireflies, snow, embers, spores, sparks, cave dust), background sound per area by day/night, water sound at the nearest shore. All of it follows the music on/off setting and stops in battle.
- It does less when the frame rate drops (`load`, 1 down to 0.3). Check it with the attributes of the MapLife folder under the camera (Load, Fps, Ms, Moving). Measured in Studio: 0.75 ms per update in thick grass, at most 31 updates a second; draw calls meadow 390 -> 368, town 697 -> 689.
- Color: calmer grass, lighter paths, a mood for every area (MOOD in GalewildClient), warm dawn/dusk and blue nights (DAY table in MapLife), amber windows. Neon parts show much paler and yellower than their Color: pick darker, redder values.
- UI: one bright button on the title screen (Load Game when there's a save), calmer Menu button. Battles: the background dims while a move plays (`UIX.dimScene`).
- Terrain colors live in both `setMaterialColors()` in WorldBuilder and the live Terrain: change both. Backups: `ServerStorage.GalewildBackup` *_prelife.
- Not tested on a real phone yet.
- Carlos wants pictures or a short clip whenever something is finished.

## Battle lighting + attack staging (Dec 26, 2026: Roblox only, published in 207)
- New module `ReplicatedStorage.Galewild.BattleScene` (`UIX.Set` in GalewildClient): a colour wash over the Frost, Summit, Lake and Hollow backdrops so the Wildkin there stand out, backdrop dim + slow zoom during a move, a knock on hits, drifting specks per area. Ridge, Cavern, Meadow, Cinder, Bog, Circuit have no wash: measured, it made them worse.
- `BattleFX`: special moves wind up first (colours gather at the attacker), projectiles have tails, beams have flares, `FX.impact` (super effective = bigger with a gold ring, not very effective = small grey puff), `FX.stage` (gold chevrons up, blue down). Hits knock the target back. Fainting drains the colour first. Your health bar pulses at 25% or less.
- Backups: `ServerStorage.GalewildBackup` *_prefx.
- Waiting for Carlos to pick: recolours (shapes untouched) for the Shadepup line, Gearhound, Dunewyrm, Duskprowl, Cinderling line, Rivetto line. Would need new sheets on the website AND Roblox, radiants checked too.
- Known: Calderox's back sprite (id 80) has a stray red speck at its left edge (17 pixels, x 1-3, y 57-63). Clean it with the next sheet upload.

## Side menu + Gift button (Dec 26, 2026: Roblox only, published in 207)
- Menu: one slim column, 5 buttons: Party, Bag, Codex, Quests, Trainer (Carlos: the 8-button two-column version was still too many and too wide). Skyway shows only with its pass; Gifts and Robux Shop only with a controller. Fishing log = button in the Codex header. Save game = button on the Trainer Card. Robux Shop = cart icon beside the Gift button.
- Daily and Mystery Gift left the menu: Gift button in Roblox's top bar (`GalewildGift`, made in DailyUI, ScreenInsets TopbarSafeInsets so it always sits right of Roblox's own buttons). Red dot = a daily reward is waiting. Hidden in battles, windows, dialogs, fishing and on the title screen.
- The Daily window opens by itself once a day, also after rejoining (`p.dseen`, `req.dailySeen`). A tap beside it closes it. "Enter a code" opens Mystery Gift.
- Checked on Studio's iPhone preview.
- Player list: same slate look as the menu. Name colors are untouched on purpose (Carlos): white with no rank, every rank keeps its color. Under it one row of switches (Trades, Battles, Music); no Close or Refresh button (tap Players again; it refreshes itself). Tapping a player opens a small plain box: TRADE, BATTLE, INFO. Carlos wants these simple.
- Menu is in the middle of the left side, 4 past what the phone calls safe (camera hole, notch, island), 8 from the edge where there's nothing: `UIX.sideGap()`. (The top-left corner was tried: Carlos wanted it back here.) Players and the money mirror Roblox's own button on the right (his idea). `UIX.edges()` gives what each side loses to a camera; it adjusts live. Checked on Studio's Galaxy S25 Ultra, iPhone 13, iPhone 17 Pro and PC.

## Map and menu standards check (Dec 26, 2026: Roblox only, published in 207)
- Map checked and left alone on purpose: 39,509 parts, no duplicates, nothing loose except NPC bodies, no unions, about 100 meshes reused, one folder per area. All 9 town-to-town routes walk without jumping in 33 to 60 seconds; all 40 buildings can be reached. Jumping is off, so jump gaps don't matter. Turning off shadows on tiny indoor parts gained nothing.
- Menus: no text was cut off. `UIX.pad4(button, left, top, right, bottom)` adds an invisible bigger tap area on phones only (Close, summary arrows, Bag tabs, Fishing log, Save game). It must follow the screen size: windows made at startup don't know it yet.
- Menu windows are 2:1 on phones (`UIX.small()`), 16:9 everywhere else. Battle is not changed.
- Flex / UIListLayout / AutomaticSize were NOT forced onto the menu, player list or popup: their buttons use UIScale press animations, which can jitter with those.
