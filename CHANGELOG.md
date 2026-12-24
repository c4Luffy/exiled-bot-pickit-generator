# Changelog

All notable changes to **Exiled Bot Pickit Generator**.
Versions link to their release, where the `ExileBot2PickitGenerator.exe`
download lives.

---

## [v4.60.2] — 2026-12-24 — Pickup checks and saved profiles

- Item Check no longer counts rare gear as a match for normal-only Craft or Chance rules. It checks Exceptional quality, socket count and item level, and respects disabled Waystones.
- Fracture previews use the selected gear type. Item Check now considers eligible Magic and Rare bases even when they are not already fractured. Two-handed mace examples appear under the right category.
- New profiles remember the minimum rare tier, scoring settings, gear switches and flask settings. Older profiles keep your current choices for missing settings.
- Item Check warns when pickup settings have changed since generation. Generate once with this version to start tracking changes.
- Renamed Currency only to Currency focus. Craft, Chance, Fracture and flask switches still work independently.

Save your profile again to include the new settings.

## [v4.60.1] — 2026-12-23 — Choose the minimum rare item tier

- Choose the minimum rare item tier in Magic & Rare. The default stays at tier 4. Lower it to check more drops without changing the score. Jewels and Fracture rules are unchanged.
- The item checker now shows your chosen tier and score, including per-slot settings.
- Disabled slots show as off. Copy enabled rules skips them and respects the main switch.

Generate a new pickit to apply changes.

## [v4.60.0] — 2026-12-23 — More PoE 2 gear and updated rare rules

- Added 18 endgame bases across one-handed swords, two-handed swords, daggers, traps, talismans and bucklers in Magic & Rare, Fracture, Exceptional and Craft Bases.
- Added rare and fracture rules for shields. Expanded crafting choices for maces, sceptres, shields, belts and quivers.
- Updated rare scoring and fracture rules using current PoE 2 item stats, including caster skill levels, glove critical chance and quiver damage.
- The default rare equipment rule still requires item tier 4 or higher. Map tier is separate. Three new spell damage stats are left out because the bot's supported list does not include them.

Generate a new pickit after updating. Existing files keep their old rules.

## [v4.59.0] — 2026-11-23 — Create your filter works for Path of Exile 1

- **Create your filter is back in PoE 1, and now writes a real PoE 1 filter.**
  It was hidden in v4.47.0 because the converter only spoke PoE 2. It now
  writes Path of Exile 1's own vocabulary: PoE 1 item classes, `MapTier`
  instead of `WaystoneTier`, and Chaos prices on the value ladder. Every class
  and condition it can write was checked against NeverSink's live PoE 1 filter.
- **Exiled Bot 1's `[UniqueName]` rules get a label.** A loot filter cannot
  name a unique, only its base, so each unique is matched as `Rarity Unique` +
  its base type, read from the cached poe.ninja prices. Other uniques on the
  same base get the label too, and the report counts those rules as "shown
  wider". A unique with no cached base is still shown, through one "every
  unique" block — never dropped.
- **Saving starts in the PoE 1 filter folder** ("My Games/Path of Exile").
- Converting a real generated PoE 1 pickit: 2,958 of 2,958 rules translated,
  none untranslatable, every unique's base found. PoE 2 conversion is unchanged.

## [v4.58.1] — 2026-11-23 — Charts leave Path of Exile 1 pickits

- **Charts are no longer always picked.** Coral Forest, Coral Reef and Sandy
  Seabed Charts (Fathomless Depths) were removed from Path of Exile 1, so
  generated PoE 1 pickits no longer write rules for them, and the Economy
  tab's PoE 1 "Always pick → Charts" group is gone. PoE 2 is unchanged.

## [v4.58.0] — 2026-11-23 — Path of Exile 1 fetches 14 more poe.ninja categories

- **Fourteen priced PoE 1 categories were never fetched.** Checked against
  poe.ninja's own PoE 1 sidebar (Covens league, 2026-11-23): Djinn Coins,
  Ducats, Enshrouding Crystals, Astrolabes, Threads, Wombgifts, Corpses,
  Viscera, Temples, Memories, Scrying Orbs, Forbidden Jewels, Shrine Belts and
  Unique Tinctures had no rule at any floor — a 3,560c Perfect Forest Tiger
  corpse, a 333c Merrick's Ducat and every ~160c temple were walked past.
- **Variant-priced categories use one median rule.** Temples (84 room layouts,
  one "Chronicle of Atzoatl" base), Scrying Orbs, Forbidden Flame/Flesh (165
  passives each), Viscera, Wombgifts and Shrine Belts are priced per variant
  the bot cannot read, so each base or unique gets one rule at the median of
  its variants — the same rule cluster jewels use — and the Economy tab lists
  those same names and prices.
- **Left out on purpose:** Imbued Gems (the gem name is already a Skill Gems
  rule), Blighted / Blight-ravaged Maps (same "Map (Tier N)" base, covered by
  the Maps tiers), Valdo Maps (made in your inventory, never dropped) and Base
  Types / Flasks (priced by item level and influence — one name rule would
  pick up every white copy).
- **Turning off currency pickup keeps prices for everything else.** Other
  categories still get their Divine rate and values when Currency is off.
- **The game switch explains itself.** While a generate or price lookup runs it
  says why it is unavailable, and if the new choice cannot be saved the current
  game stays selected instead of half-switching.
- **Scheduled runs use the selected game's league and currency**, older PoE 1
  map-tier selections carry forward, and startup keeps existing `latest.ipd`
  files.
- **Generate and Economy recover from failures.** Generate gives its controls
  back when a request fails or its status cannot be read, and Economy offers a
  retry when prices fail to start loading.

## [v4.57.3] — 2026-10-10 — Clearer layout across both games

- **Cards and controls fit the window more cleanly.** Generate presets use an even grid; Craft, Settings, and the rule category rails give their content more room at the normal window size. The Preview rule viewer and Magic & Rare strictness controls stack when the window narrows.
- **Economy rows are readable again.** An HTML price fragment was inserted into the “under floor” button's tooltip, breaking its shape and spilling text across the table. The tooltip now uses plain text; narrow layouts also give item names and values more space.
- These are presentation changes. Generated pickit rules and saved settings are unchanged.

## [v4.57.2] — 2026-08-09 — A missing WebView2 runtime says so instead of opening a dead window

- **Without the Edge WebView2 runtime the app opened, drew, and did nothing —
  with no error at all.** pywebview does not fail when WebView2 is absent: it
  falls back to MSHTML (Internet Explorer 11), so `webview.start()` *succeeds*
  and the existing "couldn't start its window" dialog never fired. The app then
  rendered `app.html` in a 2013 engine, which broke it two ways at once. IE11
  has no CSS custom properties, so every `var(--bg)` / `var(--text)` /
  `var(--font)` resolved to nothing — a white, black and serif window whose
  plain flex and padding rules still applied, so it looked half-styled rather
  than obviously broken. And IE11's ES5-only parser rejects the page's arrow
  functions outright, killing the entire script — which is why the league
  dropdown sat on its hardcoded "Loading…" option forever and the version label
  stayed blank.
- **The app now checks which renderer pywebview will use before it builds the
  window.** If the answer is IE11 it shows the real fix — install the WebView2
  runtime, with the download link — and exits, instead of spending a config
  load and a watchdog thread on a launch that cannot work. The check reads the
  renderer out of pywebview itself rather than re-implementing its registry
  probe, so it cannot drift from the decision it is predicting, and it acts only
  on a positive MSHTML identification — an unrecognised renderer is always
  allowed to start.
- **Who this was hitting: Windows 10.** Windows 11 bundles WebView2. On
  Windows 10 it normally arrives with Microsoft Edge, but it is missing on
  fresh, LTSC, N and debloated installs — so the app was reported as "just
  showing a white page" by users whose PCs were fine and only needed a 2 MB
  runtime.
- **The start-failure dialog stopped misleading people.** It described a missing
  WebView2 runtime as "rare on updated Windows" — precisely backwards for the
  people reading it. A missing runtime now has its own message, so that dialog
  is left with the causes it can still be: an old copy still running, an
  unwritable folder, or a runtime that is installed but won't start.

## [v4.57.1] — 2026-08-08 — The slot count stops saying seventeen

- **Magic & Rare told you it had 17 slot recipes while listing 18.** Adding the
  Jewel slot in v4.57.0 left the count hardcoded in six places — three code
  comments, the README feature list, and two hints on the Magic & Rare page
  itself, one of them directly above the rail that now shows eighteen entries.
- **The two in-app hints now read the count from the API** instead of the
  markup, so the nineteenth slot cannot reintroduce this. The number in the
  HTML is only the pre-script fallback.

## [v4.57.0] — 2026-08-08 — Jewels join Magic & Rare

- **Rare jewels are now scored like every other slot.** Magic & Rare gains an
  18th slot, **Jewel**, covering the three droppable bases — Sapphire, Emerald
  and Ruby — with a 14-stat WeightedSum: max Energy Shield, Triggered Spell
  Damage, Elemental / Spell / Lightning / Projectile Damage, Ailment Magnitude,
  Projectile Speed, Crit Damage Bonus, Spell Crit Damage, chance to Pierce,
  Crit Chance, Spell Crit Chance and Cast Speed. Every id and every T1 max-roll
  was read from the live GGPK mod dump, not a wiki.
- **Jewels carry no [ItemTier], so the Jewel slot writes no tier gate.** Every
  other slot gates on `[ItemTier] >= "4"`; emitting that against a property the
  item does not have is the silent way to write a rule that never matches, so
  `item_tier` is now optional and the tab shows "—" for it.
- **The game-data checker was blind to jewels entirely.** Jewel affixes and
  jewel bases live in the GGPK's `misc` domain, and the checker filtered on
  `domain == "item"` — so the moment the Jewel recipe landed it reported the
  three real bases as "isn't in the game at all" and two ordinary jewel
  prefixes as removed. Twelve more stat ids had been passing only because the
  same id also rolls on equipment. It now indexes jewel-domain mods and bases,
  and reports 0 critical / 0 advisory again.
- **Two dead stat ids corrected on the way in**: `projectile_speed_+%` does not
  exist in the game (the real id is `base_projectile_speed_+%`), and
  `recover_%_maximum_mana_on_kill` is real but never rolls on a jewel. Both
  score zero forever with no error — the exact failure mode this repo's
  checker exists to catch.
- **The embedded syntax guide now documents `[UniqueName]`.** It is read after
  the `#` (the name is only known once the item is identified), which the guide
  never said. It also documents the disenchant idiom from Exiled Bot's own
  `default.ipd`: `[Rarity] == "Unique" # [UniqueName] == "PICK ME AND DISENCHANT
  ME"` uses a name that can never match **on purpose** — the pickup half takes
  every unique, nothing is stashed by that rule, and any unique no other rule
  kept is left to disenchant for Chance Shards. Both new lines are written as
  `Example:` comments — the disabled-rule counter only exempts that exact
  prefix, so any other wording would have shown up as rules you had switched off.

## [v4.56.0] — 2026-07-29 — Charts you can actually find, with their own art

- **The Charts category was buried.** Its key is `_charts`, and the Economy
  sidebar groups by an `_ap_` prefix — so it fell through to "General" and
  landed **29 entries down**, below the fold of the rail, while the section it
  belongs to did not appear at all. Confirmed by querying the running UI rather
  than reasoning about it: the sidebar read `GENERAL 22 | EQUIPMENT 7` with
  Charts as General's last row.
- **"Always pick" now sits first.** It used to be last, after poe.ninja's three
  sections, on the reasoning that it is this app's own addition rather than
  theirs. But it is also the smallest group and the one nothing else points at,
  so it was the hardest to reach. poe.ninja's General / Equipment / Atlas keep
  their exact order after it.
- **Charts have their real item art**, embedded in the exe like every other icon
  so it works offline. poe.ninja carries no Chart category, so there is no
  payload icon to fall back on and the rows had been drawing a generic emoji.

## [v4.55.1] — 2026-07-29 — Charts have somewhere to be looked at

- **Charts had nowhere in the app to see or switch them.** v4.55.0 wrote the
  three rules into the pickit and stopped there, so the only way to find them
  was to search Preview, and the only way to turn one off was to edit the file.
  Every visible surface in this app is driven by poe.ninja prices and Charts
  have none — but "no price" is a poor reason for "invisible".
- They are now their own **Charts** category in the Economy sidebar, the same
  always-pick shape PoE 2 uses for its unpriced groups: each chart is a row
  reading "No price · always kept", and switching one off comments that rule out
  of the pickit like any other.
- The always-pick machinery was PoE 2-only in three places (the sidebar build,
  the category-enabled map, and the disabled-name walk), so a Path of Exile 1
  group could be defined and still never appear — or appear and have its
  switches ignored. All three now use the active game's groups, with a test for
  the toggle actually reaching the written rules.

## [v4.55.0] — 2026-07-29 — Charts, and a notice that never ran

- **Charts are picked up.** Path of Exile 1's Fathomless Depths mechanic — item
  class `DeepwaterChart`, brought to Valerie to explore the Depths and combined
  on the Voyage Board. Three bases: `Coral Forest Chart`, `Coral Reef Chart`,
  `Sandy Seabed Chart`, all confirmed drop-enabled in the game's own item table.
  poe.ninja does **not** price this category — there is no Chart type on its
  PoE 1 economy API, and none of the 28 categories the app fetches carries one —
  so unlike every other section these cannot be valued or floored. They are
  taken on sight, and the file says so above the rules. When poe.ninja starts
  pricing them this becomes a normal priced category.
- **The map-tier notice from v4.51.0 never ran.** It was written into
  `_generate`, which hands off to `_generate_poe1` on its second line for an
  economy-only game — and maps are Path of Exile 1 only. So the notice sat in
  code that game never reaches, and every test passed because they all checked
  the wording of a helper nothing called. It now lives in the PoE 1 path where
  maps actually are, and a test asserts it is wired in rather than merely
  well-worded.

## [v4.54.0] — 2026-07-28 — Tablets are not uniques, and neither are seven other categories

- **A category's value floor came from which poe.ninja endpoint it uses, not
  from what it is.** The `is_unique` flag on a category answers "stash endpoint
  or exchange endpoint" — the Precursor Tablets entry says so in its own
  comment, "purely for endpoint routing: this is not a real unique category" —
  but `effective_min()` also used it to choose between the items floor and the
  unique floor. So **eight ordinary categories sat behind the unique floor**:
  Precursor Tablets, and in Path of Exile 1 skill gems, beasts, incubators,
  vials, cluster jewels, invitations and maps.
  Reported from a real setup: with a 100 ex unique floor, tablets worth 75-90 ex
  were written commented out while the Economy tab showed them kept. On that
  setup the fix takes tablets from **9 of 21 rules active to all 21**.
- The floor is now chosen from the category key, which is the honest signal and
  the same test the Path of Exile 1 rule writer already uses to decide between
  `[UniqueName]` and `[Type]`. Real uniques are unaffected.
- Maps had a one-off workaround for exactly this, added when the same problem
  was noticed for them alone. It is gone — every stash-routed category now gets
  the right floor for free, and a new test fails if a future category is added
  with the same conflation.

## [v4.53.0] — 2026-07-28 — Every session, and what each one earned

- **Bot Activity now keeps a per-session history.** The bot overwrites
  `lastrun.log` every time it starts, so what the previous session earned was
  gone the moment the next one began — the tab could only ever describe the
  session running now. Each session is snapshotted under its start timestamp
  and updated in place while it grows, giving a table of every session (items,
  sold, earned) and a career total beside the current one.
- **A read taken before prices load can no longer erase what a session
  earned.** The price lookup reads a cache that is empty until the Economy tab
  or a generate has warmed it, so an early read values every pickup at zero —
  and writing that over an already-recorded session wiped the figure. Seen
  live: a session recorded at 2.0c came back as 0.0c after one cold read. The
  earnings figure now only moves when the read actually had prices.
- The history is per game (the two are different bot installs), capped at 60
  sessions so it cannot grow the config without bound, and an unchanged session
  does not rewrite the config on every visit to the tab.
- Honest about its limit, in the tab itself: a session is only captured while
  the app can still see it. If the app is closed for a whole session, that one
  cannot be recovered — the bot has already overwritten the file.

## [v4.52.0] — 2026-07-28 — Bot Activity gets its own tab, and concurrent writes stop failing

### Bot Activity

- **It has its own tab now**, instead of a card buried under History's charts.
  The session's value leads — a single large figure with what made it up
  underneath — then the "is the bot running your pickit" verdict, then four
  tiles (picked up / sold / pickit rules loaded / map rules loaded), then the
  itemised list. Before the bot has ever run it explains itself and offers the
  Settings button rather than showing a blank tab.

### From the full audit

- **Concurrent writes could fail outright, and a unique temp name was only half
  the fix.** Five places still swapped through a shared `<target>.tmp` — the
  pickit and map runner copied into the bot folder, the bot's `config.ini`, the
  remote game-data cache. Worse, reproducing the collision showed `os.replace`
  **itself** raises `PermissionError` on Windows when a second writer holds the
  destination for an instant, so even the paths that already used unique temps
  (the .ipd, the price cache) could silently not be written. Every writer now
  uses a unique temp *and* retries the swap. Five tests reproduce the race with
  concurrent threads instead of trusting the fix.
- Verified clean and unchanged: quote escaping on every rule builder that
  interpolates a poe.ninja name, no type-less `[StashItem]` rule in a full
  generate, the anchored backup-name matcher at all seven call sites,
  `save_config` reporting the real outcome, `game_data.json` against the code,
  and the stat ids and weights against the live patch.
- **CLAUDE.md's page list was stale again** — the file that warns "this list has
  gone stale before" was missing `p-maps` and `p-bot`.

## [v4.51.2] — 2026-07-28 — The price shown is the price the pickit used

- **The pickup list priced gems at their best variant, not the one that
  dropped.** v4.50.0 fixed this for the rules but the History panel kept its own
  lookup, which took poe.ninja's first row per name — and poe.ninja sorts
  dearest-first. So a Stormbind the bot scooped off the ground was reported at
  **124.10c**, the value of the single listed level-21/quality-23 **corrupted**
  copy, while the rule beside it correctly said 1c. A real session's haul read
  **134.1c** when it was worth **2c**.
- **There is now one definition of "what is this worth as it drops"**
  (`drop_value_index`), used both to write the rules and to show the prices, so
  the two can no longer disagree. A test asserts they match. Categories that
  list one row per name are unaffected.

## [v4.51.1] — 2026-07-28 — The pickup list leads with what was worth something

- **The value columns showed a dash on every visible row.** The list was sorted
  by how many of each item the bot took, so a real session opened with ten
  Portal Scrolls and four Orbs of Alteration — none of which poe.ninja prices —
  while the single Stormbind carrying **124 of the run's 134 chaos** sat below
  the fold. The two columns added last release therefore looked broken, and
  fairly so. Sorted by what the pickups were worth now, so the rows that paid
  for the session are the ones you see.
- **An unpriced item shows a dash, not `0.00`.** A column of zeroes reads as a
  broken table rather than "poe.ninja does not price Portal Scrolls". Anything
  real but under a hundredth now reads `<0.01` instead of rounding itself away
  to nothing.
- The line above the table says the order and what a dash means.

## [v4.51.0] — 2026-07-28 — The run says which map tiers it wrote

- **Map tiers default to T16 alone, and nothing said so.** Maps are the one
  category whose scope is a *selection* rather than a value floor, so a new user
  generated, saw a cheerful `✓ Maps` in the run log, and their bot then walked
  past every T1-T15 map on the ground — which reads as "the app does not do
  maps". The run now names the tiers it actually wrote (`✓ Maps: T16`), and when
  the selection is narrow enough to look like nothing it adds that every other
  tier is left on the ground and where to change it. An empty selection says so
  outright instead of passing silently.
- The default itself is unchanged. It is deliberate — the Maps tab argues that
  "tier 1 and up" is the single biggest cause of a full stash — so the fix is to
  stop being silent about it, not to flip it.

## [v4.50.2] — 2026-07-28 — What's new stops being a wall of text

- **The in-app "What's new" showed every release ever.** It was prepended by
  hand each time and never pruned, so it had reached **53,000 characters and 63
  "Also in" sections reaching back to v4.38.0** — all of it compiled into the
  exe and poured into one dialog. Its ordering had drifted too (v4.48.4 sat
  above v4.50.0). It now shows the **two most recent releases**, generated from
  the CHANGELOG by `tools/build_highlights.py` as part of the release, so it is
  correct by construction and cannot grow again. 53,695 characters to 2,327.
- **The repo offered four issue templates.** A YAML form and a legacy markdown
  template existed for both bug and feature, so filing an issue showed two "Bug"
  choices and two "Feature" choices. The markdown pair is gone, and a
  `config.yml` now points questions at Discord instead of the tracker.
- **The bug template gave instructions that do not work.** It said to find your
  version under "Help → About", which the app does not have, and suggested
  `v2.6.21` as an example while the app is on v4.50.x. It now points at the
  sidebar, notes that the `.exe` filename deliberately never changes, and its
  reproduction example uses tabs that still exist.

Audited but found current: `game_data.json` (the drift checker reports 0
critical / 0 advisory against the live patch), and both runtime dependency
ranges, which already admit the newest `requests` and `pywebview`.

## [v4.50.1] — 2026-07-28 — Columns that say what they mean

- **The bot-activity table headers were a puzzle.** "Times / Each / Worth" left
  you guessing — "each" reads just as naturally as the count as it does as the
  unit price. They are now **How many** (shown as `×10`), **Price each** and
  **Total**, with the currency named once in the header so the cells stay clean,
  and a line above the table saying what it is. The haul tile names its unit too,
  instead of hardcoding "chaos" in a dual-game app.

## [v4.50.0] — 2026-07-28 — Gems priced as they drop, and a pill that stops lying

- **Skill gems were priced at their best variant instead of what drops.**
  poe.ninja lists a gem once per (level, quality, corrupted) combination and
  returns them dearest-first; the generator kept the first row. So Frostblink
  was written as `ExValue = 7853.00` — a level-20/quality-20 **corrupted** one —
  when the gem that falls on the ground is worth 1. Measured on a live league,
  **666 of 810 gems** were overstated by 10x or more, and Heavy Strike of
  Trarthus (2c on the ground) was written as 36,810c.
  This was not cosmetic: it made the value floor useless for gems, since every
  gem cleared any floor on the strength of a corrupted 21/23 variant it will
  never be — so the bot picked up all 810. Gems are now priced from the row a
  dropped gem actually matches (uncorrupted, quality 0, lowest level; 729 of 810
  have one, the rest fall back to their cheapest variant), with the best roll
  still disclosed in the comment. At a 20 ex floor: **68 gems, not 810**.
- **The Economy table's "keep" pill described the wrong thing.** It reflected
  only the manual include/exclude toggle, never the value floor — so an item
  under your floor sat in the table in green saying "keep" while the generator
  wrote that same rule commented out. The tab and the `.ipd` disagreed about the
  same item, which is how someone discovers their tablets "stopped being picked
  up". Rows that are enabled but under the floor now read **under floor**, and
  the tooltip says the rule is written commented and how to include it.
- **The bot-activity list is readable.** Item art, each item's current price, what
  the whole haul was worth, and a button to expand past the top twelve.
- **The chance outcome list labels its target.** The curated unique was already
  gold, but in most pools it is also the dearest outcome, so the colour read as
  "the highest number is highlighted" rather than "this is what you are chancing
  for". It now carries a `target` tag.

## [v4.49.1] — 2026-07-28 — One number, one format

- **The bot-activity card printed the same figure two ways.** Its headline read
  "it loaded all **3,444** rules" while the tile directly beneath it read
  "**3 444**" — the sentence was built in Python with `"{:,}"`, the tiles by the
  browser with `toLocaleString()`, which on this machine's locale is a space.
  The verdict and the raw numbers now cross the bridge and the sentence is built
  in the UI beside the tiles, so the two can never disagree again whatever the
  user's regional settings are.

## [v4.49.0] — 2026-07-28 — What your bot actually did, and 850 rules that could never match

- **History now reads Exiled Bot's own log.** Everything this app reported until
  now was about what it *wrote*. The bot keeps `Log/lastrun.log`, and two lines
  in it are the only evidence any of it reached the game:
  `Loaded 3444 pickit rules from poe1_pickit.ipd` and `Picking item: ...`.
  The rule count the bot reports is **exactly** this app's "active rules"
  figure — verified on a real install, where a regenerate from 3452 to 3444
  showed up in the log as precisely that switch. That makes the drift check
  exact rather than a guess: if the bot last loaded a different number than you
  last wrote, it is still running the older pickit and the card says so. It also
  confirms the map runner was loaded, lists what was picked up and sold, and
  needs no setup — the log is found from the bot folder you already set. It is
  read-only and best-effort: no bot, no log, or an unreadable log hides the card
  rather than raising an error.
- **850 cluster-jewel rows were being written as rules that could never match.**
  poe.ninja prices cluster jewels by their **enchantment**, so a row is named
  *"Minions deal 10% increased Damage"* while the item is a plain
  `Large Cluster Jewel`. Those sentences went straight into `[Type]`, which is
  not an item type — 41 dead rules in a shipped pickit, the same silent failure
  the pre-3.28 map bases had. Rules now name the real base.
  The base alone cannot carry the decision either: in a live league the 425
  Large variants run from 1c to 1289c with a **median of 1c**, and Exiled Bot
  has no condition that can read an enchantment — so a rule naming the base
  picks up all of them. Each base is therefore priced at the **median** of its
  variants, what a random drop is actually worth, which leaves it commented out
  below any real floor with the reason written beside it, rather than silently
  dropped or silently dead. The best roll is still disclosed in the comment.
- A new test rejects any rule whose `[Type]` is obviously mod text rather than
  an item name — the check that would have caught this on the day it was
  written, without anyone knowing that category was special.

## [v4.48.5] — 2026-07-28 — Loading and empty states

- **Tables that are still loading show their shape instead of nothing.** Economy
  filled ~100 rows in one go, reflowing the page under the cursor; the two Maps
  tables just read `Loading…`. They draw skeleton rows now, so nothing jumps
  when the data lands. Three details matter: a *refresh* keeps the existing rows
  (replacing a readable table with grey bars is a downgrade), a **failed** load
  clears the skeleton and names the error with a Retry button, and a new test
  enforces that — a skeleton that outlives its request is the old
  "Loading prices…" hang wearing a nicer coat.
- **History has a real empty state.** `No runs yet.` in a bare table cell became
  an explanation of what the tab records plus the button that gets you there.
  Economy's failure states use the same treatment, which only the price card had.
- **The stat tiles count up** rather than snapping from `–` to `2,214`. It
  respects `prefers-reduced-motion` (honoured app-wide since v4.48.4), keeps
  `toLocaleString` grouping, and animates only the seven tiles that hold real
  numbers — file size and validation are left alone.

## [v4.48.4] — 2026-07-28 — Polish: the keyboard, and affordances that lied

A sweep over every tab, fixing what it turned up. Nothing here moves or resizes
an element — the changes are additive, so no layout can shift.

- **You can see where the keyboard is.** Text boxes picked up a gold border on
  `:focus`, but buttons, selects, textareas and links had nothing at all, and
  three rules explicitly set `outline:none` — so tabbing through the app was a
  guess. Everything focusable now draws a ring via `:focus-visible`, which fires
  only for keyboard interaction: clicking with a mouse looks exactly as before.
  An outline is used rather than a border or shadow, so nothing can reflow.
- **The tab rail answers the keyboard.** It is a column of plain `<div>`s, so it
  was not focusable at all — the only keyboard route to a tab was `Ctrl+1..0`,
  and that reaches ten of the sixteen. Tab and Enter/Space now work, and the
  active tab carries `aria-current` for screen readers.
- **Sixteen of nineteen table headers stopped pretending to be clickable.** Only
  the three Economy columns are wired to sort, but the bare `th` rule set
  `cursor:pointer` and a hover colour for all of them — every table on Maps,
  History, Preview and Item Check invited a click that does nothing.
- **Selected text uses the app's own colour** instead of the browser's default
  blue — the one colour that appears nowhere else in the design.
- **`prefers-reduced-motion` is honoured.** Thirty-two transitions and three
  keyframe animations never asked whether this user wants motion.
- **Setting the bot's switches asks first.** It writes into your bot install, so
  it now confirms like deleting a profile or clearing backups already did.
- The Economy sort arrow no longer inherits the header's letter-spacing, which
  left it floating a space away from the label.

## [v4.48.3] — 2026-07-28 — Quality of life: the bot's switches, and the keyboard

- **The Maps page can set the bot's two switches for you.** It already read
  `map_profile` and `enable_map_tier_upgrading` and told you what to change,
  which still left you hand-editing an INI inside your bot install to finish a
  job this app started. A **Set these for me** button now does it, shown only
  when something is actually wrong. Because it is someone else's config file, it
  is edited the careful way: the original is backed up first, the file is read
  and written byte-for-byte (so non-UTF-8 bytes, comments, ordering and unknown
  sections survive exactly), only those two keys are rewritten, a missing key is
  created under its real section, and the write is atomic. Verified against a
  copy of a real 11 KB `config.ini`: exactly two lines changed.
- **`Ctrl+R` refreshes the league list, as the button has always claimed.** The
  tooltip has advertised it all along with nothing behind it, so the key fell
  through to WebView2 and reloaded the entire app — losing the run summary and
  dropping you back on Generate.
- **Escape clears the search box you are typing in.** `Ctrl+F` focuses one of
  six of them and none could be emptied except by selecting the text by hand.
- **The shortcuts are discoverable.** Only `Ctrl+G` was shown anywhere in the
  UI; an "all shortcuts" link beside it now lists the rest.
- **The Maps page stopped calling the map runner "not written by this app"** —
  it has written it since v4.47.1, while the card still said it never touches
  those files.

## [v4.48.2] — 2026-07-28 — The 7-day column shows the seven-day change

- **"7d Δ" was showing something other than what it says.** The column's tooltip
  reads *"7-day trend and total change (poe.ninja)"*, but for currency, fragments,
  scarabs and every other exchange category it showed the change since **your last
  generate** — so right after a run the whole table read a flat `0%` or `–` and
  looked broken. poe.ninja sends the real seven-day figure for those rows too,
  under a lowercase `sparkline` key (uniques use `sparkLine`); it was never read.
  Now 91 of 100 currency rows carry a genuine move, verified line-for-line against
  the raw API response. Uniques are unchanged — they already used it. The existing
  ±500% implausible-swing guard still applies.
- **The map-runner's backups rotate.** Every PoE 1 run copied the previous runner
  file into `backups/` and never pruned it, so the folder grew by one file per run.
  It now honours `backup_count` like the pickit's own backups, and the rotation is
  anchored to its own filenames so it can never delete a pickit backup.
- **A test now rejects invisible control characters in source.** This is the one
  corruption every other gate misses: `ruff` parses it, `node --check` parses it,
  `grep` prints the line as if it were fine, and the editor shows nothing. A
  scripted edit turned `backslash-b` into a literal backspace (0x08) inside a regex during
  this cycle — the pattern silently matched nothing while looking perfect.

## [v4.48.1] — 2026-07-27 — No "less than" on [MapTier], and the bot's own priority rules

- **A tier block no longer uses `<=` on `[MapTier]`.** The map runner's own
  documentation warns that using "less than" on `[MapTier]` hits a bot bug unless
  paired with a large `>=` ("never less than 66"). Selecting T11–T13 wrote
  `[MapTier] >= "11" && [MapTier] <= "13"`, exactly the shape that warning is
  about. It now writes one `==` rule per tier, and keeps the open-ended `>=` for a
  run reaching the top — no magic number, and no operator the bot mishandles. The
  same applies to the runner's `[RunMap]` lines and the no-selection fallback.
- **The generated runner carries the bot's own priority list**
  (`[UpgradeMapTier] >> [IgnoreMap] >> [UpgradeToRare] >> [UpgradeToMagic] >>
  [RunMap]`) and the two gotchas printed alongside it: upgrading only happens to a
  map the bot has actually selected to farm, and marking a map for *both*
  upgrading and running means it gets run — which is why the tiers you select are
  never also marked for upgrading.
- **The optional levers are written out, commented.** `[UpgradeToRare]` (which
  outranks `[UpgradeToMagic]`) and `[UpgradeQuality]` are there ready to switch on
  rather than something you have to know about.

## [v4.48.0] — 2026-07-27 — Map tier upgrading, and the bot's own switches checked

- **The map runner upgrades the tiers you don't run.** Every tier below your
  selection now gets an `[UpgradeMapTier]` rule, so low maps are traded up toward
  the ones you actually farm rather than filling a tab. Exiled Bot ships about
  twenty upgrade examples in its own map file, but every one is commented out
  *and* names a pre-3.28 base (`Arena Map`, `Barrows Map`, …) that no longer
  exists — the same dead-name trap as the pickup rules — so they would match
  nothing even uncommented. Ours name the current `Map (Tier N)` base.
- **The Maps page checks the bot's own settings.** Writing the file is only half
  the job: the bot chooses its map file by `map_profile` in `config.ini`, and tier
  upgrading needs `enable_map_tier_upgrading=true` (it ships `false`). Both are
  now read from your install and shown with a tick or a warning and the exact
  value to set, rather than leaving a correctly generated file silently unread.
  It also shows `minimum_map_number_to_upgrade_tier`, the count the bot needs
  before it will trade a tier up.

## [v4.47.3] — 2026-07-27 — Click anywhere on an Economy row again

- **A click anywhere on a row turns that rule on or off, in both games.** It used
  to, then it was narrowed to the keep/skip pill because clicking was *also* how
  you pinned the detail card — so people turned rules off by accident while trying
  to read one. Now that the card is docked and hovering shows everything, the
  click has nothing else to do. The copy button and the pill keep their own
  behaviour (they stop the event), and right-click still copies the rule.
  On a narrow window the card still floats and still needs pinning, so the row
  click keeps pinning there.
- **The screenshot tool's logger survives a non-UTF-8 console.** Printing an item
  name containing `●` killed a run mid-capture with `UnicodeEncodeError` — the
  same failure the headless `--cli` / `--regenerate` modes were fixed for in
  v4.41.27. Its output is wrapped as UTF-8 now.

## [v4.47.2] — 2026-07-27 — The Economy detail card stops covering the table

- **The hover card had its own column now, instead of floating over the rows.**
  It was `position:fixed` and placed next to the cursor, so by construction it
  covered the rows you were reading. v4.41.29 capped its right edge to stop it
  sitting on the keep/copy buttons, but that only fixed one edge — it still hid
  rows above and below. It now lives in a sticky third column beside the table:
  it never moves, never covers anything, and stays readable while the mouse is
  somewhere else. Hovering a row fills it in and the panel keeps that item until
  another row is hovered, rather than blanking the moment the cursor leaves.
- **Falls back to the floating card on a narrow window** (under 1240px), where
  there is no room for a third column.

## [v4.47.1] — 2026-07-27 — The bot's map runner is generated too

- **Every Path of Exile 1 run now writes the map-runner config as well.**
  `<output>_maps.ipd` — the file that decides which maps the bot **runs**, rerolls
  or skips — is written beside the pickit and copied into the bot's `Maps` folder.
  It follows Exiled Bot's own `Maps/default.ipd` rule for rule: upgrade normal and
  magic maps, run the tiers picked on the Maps page, skip uniques, reroll the
  reflect and no-regen mods on a magic map and skip the map outright when it is
  rare. Until now the app only ever wrote pickup rules and left that folder alone.
- **The bot's own `default.ipd` is never overwritten.** The app writes its own
  profile file, so the shipped default stays as a fallback — which means the bot's
  `map_profile` in `config.ini` has to name the new file. The run log says so
  explicitly when it still points elsewhere, rather than leaving a written-but-
  unused file behind.
- **An empty tier selection can't stop the bot.** With nothing selected the runner
  keeps the bot's own 1–16 range instead of writing a rule that would run no maps
  at all.
- **The last PoE 1 loot-filter traces are gone** — the `.filter` button on Generate
  and the run-summary line that promised a file PoE 1 never writes.

## [v4.47.0] — 2026-07-27 — Path of Exile 1 map pickup actually works

- **The map rules v4.45.0/v4.46.0 generated matched nothing.** Since 3.28's Atlas
  rework every ordinary map of a tier shares one base, literally named
  `Map (Tier N)` — the old named bases (Strand Map, Cemetery Map, …) are gone —
  and **Exiled Bot v0.102 does not resolve `[MapTier]` on those bases**. So the
  `[Category] == "Map" && [MapTier] >= "N"` rule the app wrote could never match a
  map. The bot's own `default.ipd` documents exactly this trap and ships `[Type]`
  lines as the fix; the app now does the same, naming the base directly:
  `[Type] == "Map (Tier 16)"`. The `[MapTier]` rules are still written alongside —
  they cost nothing and still catch named bases that do carry a tier. **Regenerate
  any PoE 1 pickit built on 4.45 or 4.46.**
  Found because the generated rules were checked against a real Exiled Bot
  install's own pickit rather than assumed correct.
- **Path of Exile 1 drops the loot-filter features.** PoE 1 writes only the pickit,
  so "Create your filter" and Settings → In-game filter are hidden in PoE 1 rather
  than sitting there explaining why they do nothing. PoE 1 is 8 tabs again.
- **Switching games no longer shows the other game's run.** The Generate page kept
  the previous game's rule counts, validation state, price-move lines and
  freshness pill, so flipping to PoE 1 displayed PoE 2's numbers for a pickit PoE 1
  never built. The run summary is reset on switch and restored from that game's
  own history.

## [v4.46.0] — 2026-07-27 — Pick any map tiers, and the wizard covers both games

- **`[MapTier]` was reported as an invalid mod.** The validator's list of pickit
  *keys* (as opposed to item mods) was PoE 2-only — it carried `WaystoneTier` but
  not PoE 1's `MapTier` — so every map rule the previous release generated came
  back as `Invalid mod: "MapTier"`, a validation **error** on a correct file. The
  key list now covers Exiled Bot 1's documented vocabulary as well (`MapTier`,
  `Linked`, `Influence`, `ForceSellItem`, the Armor/Evasion/Energy Shield family)
  plus the map-runner actions an imported pickit can carry.
- **Map tiers are a multi-select now.** It was one "this tier and up" floor, so
  "T16 and T14, nothing in between" was impossible. Pick any set of tiers: each
  contiguous run collapses into one rule (`T11–T13` → one `>=`/`<=` rule) and gaps
  become separate rules. Quick presets (T16 only, T14 and up, Red, Yellow, Every
  map, None) just set a selection, so they and a hand-picked set are the same
  thing to the builder. Configs written before this still work — the old integer
  is read as "that tier and above".
- **The top of the ladder stays open-ended.** A run reaching the highest tier
  emits `[MapTier] >= "16"` rather than `== "16"`: Exiled Bot's own `default.ipd`
  notes conqueror and boss maps drop **T14–18**, so an exact top bound would have
  silently walked past T17 and T18.
- **The first-run wizard asks which game.** It only ever set up whichever game was
  active — PoE 2 on a fresh install — and `setup_done` is global, so a Path of
  Exile 1 player was never guided and never would be. It now opens with a
  game choice and the league step follows the game you picked.

## [v4.45.1] — 2026-07-27 — The .exe finally says which version it is

- **A downloaded update looked identical to the copy it replaced.** The exe's
  filename is deliberately constant (`ExileBot2PickitGenerator.exe` — the in-app
  updater's download URL depends on it), so Windows' version *resource* is the only
  thing that can tell two builds apart in Explorer, SmartScreen or Task Manager. It
  was never being written: PyInstaller was run without `--version-file`, so
  right-click → Properties → Details was **blank** on every release ever shipped.
  Verified on the v4.44.0 download — `FileVersion` and `ProductVersion` both empty.
- **Now generated from `version.py` at build time** by `tools/make_version_file.py`
  and passed to PyInstaller in both the release workflow and `build.exe.bat`, so the
  number in the exe's properties cannot drift from the release it was built at. A
  test build reports `FileVersion 4.45.0`, `ProductVersion 4.45.0`,
  `ProductName Exiled Bot Pickit Generator`.

No app behaviour changed in this release.

## [v4.45.0] — 2026-07-26 — Path of Exile 1 maps, and a whole category that was missing

- **Maps are generated for Path of Exile 1, on their own page under Economy.**
  PoE1 has ~120 map bases and poe.ninja prices most of them as
  `Drox Map (Tier 16)` — a price for *any* tier-16 map carrying that influence,
  not an item you can name. Writing those as `[Type]` rules would emit rules that
  match nothing, so the app does what Exiled Bot's own `default.ipd` does: you
  pick a tier and it writes one
  `[Category] == "Map" && [MapTier] >= "N" # [StashItem] == "true"` rule, with the
  other tiers written out commented so you can swap one by hand. On top of that,
  every map poe.ninja prices under a **real base type** (Vaal Temple, Nightmare,
  Shaper Guardian) gets its own `[Type]` rule when it clears the Economy floor, so
  it is taken even when it drops below the tier gate. Influenced copies collapse
  into their base — Baran, Drox and the plain version become one
  `Vaal Temple Map` rule at the highest of their prices.
- **The Maps page shows the real thing, not a description of it.** A live preview
  is rendered by calling the same builder that writes the file, so the page and
  the generated `.ipd` cannot disagree. Alongside it: tier cards with a
  recommendation each, a what-to-keep / what-to-skip guide, the named maps with
  today's values, and how many priced rows are influence buckets.
- **It finds your bot's map-runner folder.** Which maps get *run*, rerolled or
  skipped lives in Exiled Bot's own `Maps/*.ipd` (`RunMap`, `IgnoreMap`,
  `RerollMods`) — a different file this app never writes. The page locates it by
  deriving the sibling of the Pickit folder already detected, so it resolves on
  any install rather than a hardcoded path.
- **Runegrafts were never fetched for Path of Exile 1.** 30 of them price in the
  current league, every one with live trade volume and worth at least 5 chaos —
  the top three between 450 and 700 — and not one had a rule at any floor. The
  same shape as the Verisium miss: a category nobody asked poe.ninja for. Found by
  diffing our category list against the community's AHK generator, then confirmed
  against the live API.
- **Screenshot tool hardened.** `tools/capture_shots.py` now refuses to save a
  frame when the app is not the foreground window — it had silently captured the
  editor instead — and scrolls each page to the top before grabbing.

## [v4.44.0] — 2026-07-26 — Both games are officially done 🎉

- **Path of Exile 1 and Path of Exile 2 both run end to end.** Every tab of both
  games was checked in the running app — 14 in Path of Exile 2, 8 in Path of Exile 1
  — each fetching live poe.ninja prices and writing a validated pickit Exiled Bot
  reads. Nothing is half-built, and there is no known issue open against either game.
  Dual-game support landed in v4.42.0 and took five releases to finish; this release
  is the line under it. **From here the work is bug hunting and new features.**
- **Said once, in the three places it belongs** — the in-app "What's new" dialog, the
  release notes, and a one-time banner on the website. That banner carries a
  `<!-- one-time-banner vX.Y.Z -->` marker and `tools/release.py` strips it the moment
  a later release is cut, so a celebration can't quietly become stale copy the way the
  site's v4.20.0 upgrade notice did.

No behaviour changed in this release.

## [v4.43.0] — 2026-07-26 — Every tab of both games, and an empty category stops crying wolf

- **An empty price category no longer claims it was renamed.** poe.ninja prices no
  Incubators in some Path of Exile 1 leagues, and the coverage banner told the user
  the category "may have been renamed and stopped pricing. Please report it." The
  type is correct — `Incubator` returns 29 items in Standard — it simply doesn't
  drop in that league. The premise was wrong too: a renamed type returns a **404**,
  which never reaches the coverage check (it is reported as a failed fetch), so an
  empty-but-valid payload never meant a rename. Both the banner and the run log now
  say poe.ninja prices nothing in this league for that category, that nothing was
  left out by mistake, and to report it only if it does sell in your league.
- **The website shows every tab of both games.** All 22 tabs — 14 in Path of Exile 2,
  8 in Path of Exile 1 — captured from the running app, behind a **PoE 1 / PoE 2
  switch on the screenshot frame**. Previously three of the fourteen frames were
  Path of Exile 1 captures sitting inside a Path of Exile 2 tour, every one of them
  labelled with a version none of them were taken on, and the social preview image
  had the same mismatch.
- **The release tool now points the website at the release it just cut.** Nothing
  updated `docs/index.html`, so the landing page sat on **v4.42.0 while v4.42.4 was
  out** — the eyebrow, the release panel and all six download links, meaning every
  Download button on the site served a stale build. `tools/release.py` now rewrites
  those mechanical spots and warns when the hand-written release entry doesn't
  mention the version being shipped. The site's release panel also had v4.41.29's
  Economy-card fix printed under a **v4.42.0** heading, with the real v4.42.0 (Path
  of Exile 1 support) missing entirely; both are corrected.
- **The site and README drop what had gone out of date.** The "Using v4.20.0 or
  v4.21.0? Update manually once" callout was 23 releases old and is gone from both;
  the site's release panel is down to five entries and the README's visible history
  to five, with the rest folded away and the full record left to this file. The
  screenshot switch reads **PoE 1 · PoE 2**, matching the app's own sidebar, and the
  page opens on Path of Exile 1. `tools/release.py` now keeps the README's download
  badge, header link and checksum link on the current version too — they were still
  on v4.42.4 after v4.43.0 shipped.
- **The landing page carousel is covered by a behaviour test.** `tests/test_site_carousel.mjs`
  runs the page's own script against a DOM stub and checks the game switch really
  re-slices slides, dots and counts both ways — the hero is driven by one inline
  script where a single null lookup leaves a dead frame.

## [v4.42.4] — 2026-07-26 — Chaos and Divine in every rule comment

- **Priced rule comments now show Chaos and Divine, not just one number.** A
  line that read `// ExValue = 23.88` now reads `// ExValue = 23.88 c · 0.03 div`
  in PoE 1 (the value is Chaos there) and `// ExValue = 23.88 ex · 5.4 c ·
  0.03 div` in PoE 2 (Exalt, with the Chaos and Divine worked out from the live
  rates). The bare number stays first, so Exiled Bot's loot filter reads the
  `ExValue` exactly as before. Cheap items drop the negligible "0.000 div".

## [v4.42.3] — 2026-07-26 — Path of Exile 1 detail pass

- **Copy-rule and the Economy hover card now match what's actually written.**
  Right-clicking a PoE 1 unique (or the hover card's rule line) showed the PoE 2
  `[Type] == base && [Rarity] == "Unique" # [UniqueName]` form; PoE 1 writes
  `[UniqueName] == name` alone. `rule_for` is now game-aware.
- **Preview rule detail reads PoE 1 rules.** A `[UniqueName]`-only rule showed
  the title "Condition rule" (the parser only matched `[Type]`) and priced it in
  "ex". It now names the unique and prices it in Chaos.
- **Top-pick cards stopped showing Chaos twice** in PoE 1 (the base-unit column
  is Chaos there, same as the Chaos column), and the floor reference line drops
  the redundant "chaos" echo when the floor itself is already in Chaos.

## [v4.42.2] — 2026-07-26 — More Path of Exile 1 polish

- **Number-key shortcuts match the visible sidebar in PoE 1.** `Ctrl+1…0` were
  counting the hidden Item Check tab, so every shortcut was one off (Ctrl+6, not
  Ctrl+5, opened Economy). They now walk only the tabs actually shown.
- **Chaos everywhere it was still Exalt.** The History "1 Divine in …" chart
  header and the profile "What's in it?" floors now say Chaos in PoE 1.
- **The "Keys" lens is PoE 2 only.** That Economy lens groups PoE 2 pinnacle
  keys, which don't exist in PoE 1 — it no longer appears there.
- **Preview tier colours read the right rate in PoE 1.** The value-ladder parser
  looked only for "1 Divine = N Exalted"; PoE 1 headers say "Chaos", so it fell
  back to a default. It now reads both.

## [v4.42.1] — 2026-07-25 — Path of Exile 1 polish

- **The Economy tab defaults to Chaos in PoE 1** (its base currency) and hides
  the Exalt toggle — so PoE 1 prices read in `c` everywhere, not the meaningless
  exalt-equivalent. Chaos and Divine remain.
- **Settings explains the missing filter in PoE 1.** PoE 1 writes only the
  pickit (`poe1_pickit.ipd`); a short note now says so where the in-game-filter
  card sits in PoE 2, instead of leaving a blank.
- **Fresh Path of Exile 1 screenshots** on the README and the website (Generate,
  Economy, History), and the site copy now speaks to both games.

## [v4.42.0] — 2026-07-25 — Path of Exile 1 support: one app for both games

- **A PoE 1 / PoE 2 switch at the top of the sidebar makes this one app for both
  games.** Pick PoE 1 and it prices Path of Exile 1 live from poe.ninja (currency,
  fragments, scarabs, fossils, essences, divination cards, uniques and the rest)
  and writes a pickit in **Exiled Bot's native PoE1 format** — uniques by
  `[UniqueName]`, everything else by `[Type]` — verified against a real Exiled Bot
  install's own generated pickit. Currency/market lines are byte-identical to what
  EB1 writes; uniques use `[UniqueName]` alone (no base/rarity prefix), which is
  what EB1 expects and what the PoE2 builder does NOT do.
- **Each game keeps its own state.** League, value floors, output file
  (`poe1_pickit.ipd` vs `poe2_pickit.ipd`), run history and profiles are stored
  per game, so switching never overwrites the other. The config migrates any
  existing (PoE2) settings into their own section with no loss.
- **PoE 1 is economy-only** — no rare-gear / craft / chance / fracture pages —
  prices in **Chaos**, and has its own setup guide. It defaults to a league
  poe.ninja actually prices (Standard), and an empty-league banner explains any
  league poe.ninja lists but doesn't trade. No in-game `.filter` is written for
  PoE1 (poe.ninja names PoE1 tattoos by mod text, which isn't a valid filter
  base type); the `.ipd` is what Exiled Bot reads.
- **Renamed** to *Exiled Bot Pickit Generator* (repo `exiled-bot-pickit-generator`)
  now that it serves both games. The `.exe` filename is **unchanged**, so the
  in-app updater keeps working across the rename.
- Each game fetches its own poe.ninja API (`/poe1/` vs `/poe2/`) with a
  game-keyed price cache, so a PoE1 fetch can never be served PoE2 data.

## [v4.41.29] — 2026-07-24 — The Economy hover card stops covering a row's keep/copy buttons

- **The detail card that pops up when you hover an Economy row could sit on top of
  the keep/skip and copy buttons, so you couldn't click them.** The card followed
  the cursor toward the right edge of the table and overlapped the whole action
  column — worse on a high-DPI or scaled display, where it covered several rows'
  buttons at once and left nothing clickable. The card now caps its right edge at
  the left edge of that action column, so it never overlaps the keep/copy buttons;
  it still appears beside the cursor as before. Both the hover tooltip and the
  pinned card respect the limit. (The coordinate math reuses the app's existing
  `getBoundingClientRect`-vs-`clientX` convention, so the `zoom:1.1` body doesn't
  throw the boundary off.)

## [v4.41.28] — 2026-07-24 — Every rule builder now escapes quotes in item names

Found by a full audit pass against the project's own checklist.

- **A unique whose name or base type contained a literal `"` would have corrupted
  its pickit rule.** `build_unique_lines` interpolated the poe.ninja `name` and
  `baseType` straight into `[Type] == "…" && [Rarity] == "Unique" # [UniqueName]
  == "…"` with no escaping. This is the one builder the v4.41.18 audit fixed for
  `force_names` but left with raw quoting — and that release's own notes admitted
  quote escaping was "still incomplete elsewhere in the current source." A quote
  in either value would unbalance the rule's own quoting and Exiled Bot's
  validator would reject the whole file.
  Both values now go through `_quote_ipd`, matching every other builder.
  `build_uncut_gem_lines` interpolates an external name too — regex-gated, so a
  quote can't currently reach it — and is wrapped as well, so "every builder that
  writes an external name escapes it" is now literally true rather than true by
  luck. No live item has a quote today; this closes the latent case the audit
  had flagged as still open.
- **Regression test added**: a unique whose name *and* base both contain `"`
  still produces a rule whose structural quotes stay balanced.

## [v4.41.27] — 2026-07-24 — Scheduled and piped runs stop crashing on a non-UTF-8 console

- **A headless `--cli` / `--regenerate` run aborted before writing a single file
  on a console that wasn't UTF-8.** Both modes print progress with `✓` and `·`.
  On Windows a console that isn't UTF-8 — cp1252, which is exactly what Task
  Scheduler and a redirected pipe (`> log.txt`) hand you — raised
  `UnicodeEncodeError` on the *first* ticked category and killed the run before
  any output was generated. `--regenerate` is documented for Task Scheduler, so
  its intended environment was the one that broke it.
  Both entry points now wrap `stdout`/`stderr` as UTF-8 with `errors="replace"`
  — the same wrapper `tools/check_game_data.py` already uses — so an exotic
  console degrades a glyph instead of aborting the run. Only a stream that isn't
  already UTF-8 is touched, so a normal terminal is unaffected.

## [v4.41.26] — 2026-07-24 — Concurrent writes stop failing, plus a pass of visual polish

Found by a full audit pass against the project's own checklist.

- **Two runs writing the same output collided and the write failed.**
  `write_text_atomic()` created its temp file as `<target>.tmp` — a name derived
  from the destination, so two runs writing the same file used the *same* temp
  name. That covers **every generated file**: the `.ipd`, the `.filter`, the CSV
  item report, profile exports and the bot's own `pickit.ini`.
  This is not theoretical: the app ships `--regenerate` for Task Scheduler, so
  the GUI generating while the scheduled run fires is an ordinary overlap.
  **Reproduced** with two threads writing one path — the old code raised
  `PermissionError` (Windows refuses the second open/replace while the first
  holds the file), i.e. the write simply failed. On POSIX the same clash can
  interleave instead. `os.replace` being atomic never helped, because the
  collision happens *before* the swap.
  Each write now gets a uniquely named temp file (`mkstemp` + `fsync`, with
  cleanup on failure) — the same protection `ui/config.py` adopted after this
  exact bug repeatedly damaged `config.json`. The identical two-writer test now
  completes with **no exceptions, a clean single-writer result and no leftover
  temp files**.
- **Visual polish, no layout changes.** The KPI tiles on Preview, History and
  Debug gain a hairline accent, a subtle gradient and a lift on hover, so a row
  of numbers reads as one designed panel rather than separate grey boxes.
  Section headings inside cards gain a small accent bar (paired with the hairline
  that already ran to their right), making long pages like Exceptional and
  Settings faster to scan. All of it is driven by the theme's own `--gold`, so
  every theme keeps its own voice.
- **The sidebar fits again.** `.nav-btn` spent 9px of vertical padding per
  button; across 14 buttons that pushed the theme picker and the Discord /
  Exiled Bot links off the bottom of shorter windows. Trimmed to 6px —
  **~104px reclaimed** — and the whole rail now fits without scrolling.
  Horizontal padding is untouched on purpose: `.nav-btn.on` matches it with
  `padding-left:12px` + a 2px border, and changing it makes every label jump
  sideways on tab switch.
- Considered and **rejected**: zebra striping on the Economy and History tables.
  Both interleave rows the user never sees (History's hidden `.hdet` detail row,
  Economy's `.secrow` section headers), so `nth-child` banding would have
  striped the *hidden* rows and looked broken. The gold row-hover it was meant
  to complement already ships.

## [v4.41.25] — 2026-07-24 — The Exceptional tab explains its own exceptions

- **Belts and quivers looked like they didn't belong.** That tab is explained
  entirely in terms of the extra rune socket an exceptional base rolls — three
  sockets for body armour and two-handers, two for gloves, boots, shields, foci
  and one-handers. Belts and quivers take **no runes at all** (the bridge
  reports `sockets: 0` for both), so seven bases sat in a list whose stated
  premise did not apply to them, with nothing on the page saying why.
- They are listed because they are still the **strongest base of their slot to
  craft on**, which is the tab's actual subject — the card now says so directly,
  instead of leaving the reader to assume a mistake.
- Wording only: no base was added, removed, or re-gated, and no generated rule
  changes.

## [v4.41.24] — 2026-07-24 — A gate you couldn't lower, and two more counts that lied

Completing a pass over every tab. Three real findings:

- **Create your filter reported "11 disabled rules" for a pickit with nothing
  disabled.** All eleven were the embedded syntax guide's own documentation —
  its worked `// Example:` lines and its Special Flags legend
  (`// [StashItem] == "true"  - Put item in stash`). Those are comments that
  carry a real action or type token, so the disabled-rule counter read them as
  rules the user had switched off. This is the **fourth** place the guide added
  in v4.41.18 produced a wrong number, after Preview, the Generate tile and the
  `--cli` total fixed in v4.41.22. The v4.39.5 fix had already cut this from 202
  to 11; the guide then reintroduced it from the other side.
  The exclusion is deliberately narrow — it strips only the two shapes the guide
  writes. A genuinely commented-out rule still counts, **including** one using
  `[Salvage]` or `[StashUnid]` instead of `[StashItem]`, or written without the
  `#` split, as hand-made and imported pickits often are. Verified both ways: the
  real pickit now reports **0**, and three deliberately commented-out rules of
  those shapes still report **3**.
- **The Craft tab could not lower the item-level gate on three jewellery bases.**
  Solar Amulet, Gold Amulet and Gold Ring had no `BASE_STATS` row, so the
  stepper's minimum fell back to a hardcoded `75` — while the control's own code
  promises to floor at "this base's own drop level". Those bases drop from
  **30**, **35** and **40**, so every value below 75 was unreachable. All three
  now carry their real drop level from the game's `base_items` table, the same
  authority used for the v4.41.23 staff fix.
- **History under-reported once you passed 30 runs.** `_generate` keeps the last
  **50** (`del hist[:-50]`) and the tab states "last 50 kept", but the bridge
  returned only `[:30]`. So "runs logged" stuck at 30, and **"average rules" and
  "peak rules" were computed over a window that silently excluded the oldest 20
  kept runs** — hiding a genuine peak. The cap now matches what is stored.
- Also checked and found healthy: **Item Check** (every historically-buggy case —
  Waystones, `Superior` quality bases, Uncut Gems — still answers correctly, and
  junk is still rejected), **Fracture** (79 targets, 0 unverified stat ids),
  **Settings** (33 controls, none dead) and **Setup guide**.

## [v4.41.23] — 2026-07-24 — Two exceptional staff bases stop rendering blank

- **Sanctified Staff and Paralysing Staff showed as empty cards on the
  Exceptional tab** — an icon and a name, and nothing else. No item level, no
  stats, no implicit, while every other one of the 121 bases showed at least a
  level.
- **Cause:** both were added to the staff slot in v4.39.1 (replacing
  Permafrost/Reflecting Staff, which never drop) but were never given a
  `BASE_STATS` row. The tab reads the level from that table with a `0` fallback,
  and `0` renders as nothing — so the gap was invisible in code and obvious only
  on screen. It shipped that way for 13 releases.
- **Fix:** both now carry their real drop level — Sanctified Staff **56**,
  Paralysing Staff **52** — read from the game's own base-item table
  (`base_items.min.json`), the same authority the rest of the tab uses. Verified
  the existing rows match that source exactly (Ravenous Staff 65, Wrath Sceptre
  49) before adding, rather than guessing. Staves carry no armour/evasion/energy
  shield, so the stats string stays empty like the other caster weapons.
- Checked the whole tab while there: the game-data drift checker reports **0
  critical, 0 advisory**, all 121 bases have artwork, and the column layout and
  best-stat-first ordering behave correctly.

## [v4.41.22] — 2026-07-24 — Three UIs stop reporting skipped rules that were never skipped

- **Preview claimed "9 skipped" for a pickit with nothing disabled.** Those nine
  lines were the `// Example:` entries of the Exiled Bot syntax guide that
  v4.41.18 began writing into every generated `.ipd`. They contain
  `[StashItem]` and start with `//`, so a bare substring test counted each one
  as a rule the user had switched off. The **"Skipped" filter chip** listed
  them as your disabled rules, and the total rule count was inflated by nine.
- **The same miscount was in three places, not one.** It also fed the Generate
  tab's "skipped" tile and the `--cli` "Commented out:" total, so three
  separate UIs reported a number that had never been real. All three now share
  one `assembly.is_rule_line()` helper: a line is a rule only if it carries the
  `[StashItem]` action **and** the `#` identify split, and isn't a guide
  example. Same class of miscount the conversion report fixed in v4.39.5.
- **The Chance tab shows the real outcome pool.** Every base now lists each
  unique that shares it, dearest first, with live prices — so the tab's own
  warning ("a Utility Belt is far more often an Ingenuity than a Mageblood") is
  now visible data: Mageblood at ~328 div sitting directly above the 5 ex and
  1 ex outcomes. The curated jackpot is highlighted, the list is built from the
  `baseType` already present in the fetched poe.ninja payload (no extra network
  calls), and it is read-only so reading it can never toggle the base off.
- **Chance prices no longer flip units at an arbitrary point.** A ~46 ex unique
  rendered as a useless "0,1 div" while a 13 ex one correctly read "13,5 ex" —
  divine was used whenever a divine rate existed, no matter how small the
  result. Divine now appears only at 1 divine or more.
- **Pasted diagnostics are readable.** The report ended with 30 identical
  `INFO config saved` lines, pushing the one line that explained the problem
  off the end — the opposite of what a paste-for-help is for. Repeated messages
  collapse to `(x30)` and any `ERROR`/`WARNING` is kept even when it falls
  outside the tail window. Applied to both the copy link and the pre-filled
  GitHub issue.
- The curated chance-base list itself is unchanged.

## [v4.41.21] — 2026-07-23 — Prices load in the background, so the Economy tab opens instantly

- **The price fetch now starts at launch instead of when you open Economy.**
  Opening the Economy tab used to fetch **24 separate poe.ninja category price
  lists** on the spot — only five at a time, each subject to a back-off wait
  whenever poe.ninja rate-limited — and you sat on "Loading prices…" while it
  finished. That identical fetch is now kicked off in the background shortly
  after the app opens, while you're still on the Generate tab, so the Economy
  tab is normally fully populated the instant you click it.
- **Everything that reads prices shares the same 15-minute cache**, so the one
  background fetch also gives a head start to **Generate**, the **Chance** tab
  (which prices the unique you're chancing for) and **Auto-floor** suggestions —
  not just Economy.
- Fire-and-forget and non-blocking: if the pre-fetch fails or the app is offline
  it changes nothing, the tab simply loads the way it always did. Price
  freshness is unchanged (the same 15-minute cache as before), and **Refresh
  prices** still forces a live re-fetch.
- The tabs that never touched the network — Craft, Exceptional, Fracture, Magic
  & Rare, Preview, Item Check, History, Debug — read bundled game data and were
  already instant; they are unaffected.

## [v4.41.20] — 2026-07-23 — Economy tab overhaul: hover cards, value bars, collapsible groups

- **Hover cards on Economy rows.** Hover any item and a card shows its art, live
  price, 7-day trend, keep/skip status, and the exact pickit rule that catches
  it — so it's obvious at a glance what any row does. Unpinned, the card is a
  pass-through tooltip (it never covers the row's own keep/copy buttons); click a
  row to **pin** it into a stable panel with a Copy button and its own keep/skip
  toggle, closed by ✕, Esc, or a click anywhere else. The card flips above/left
  near the screen edges so it can never spill off-screen.
- **Right-click a row to copy its pickit rule** instantly, without opening the card.
- **Value bars behind each price.** A faint fill, scaled **logarithmically**,
  reads as relative worth at a glance. Prices span huge magnitudes (a one-ex
  common vs a multi-thousand-ex chase item), so a linear fill flattened
  everything but the top few into identical slivers; the log scale spreads the
  low and mid range so every row's bar means something.
- **Collapsible Economy sidebar groups.** General, Equipment, Atlas and Always
  pick each fold with a click on their header, so the whole category list fits
  without scrolling. Group headers are bigger and bold, with a caret and count.
- **No more accidental toggles.** Clicking a row no longer flips its keep/skip —
  only the keep/skip button does. A stray click while reading the table can't
  silently drop a rule anymore; the column header reads "click to toggle".
- **Faster Economy tab.** The pickit-rule lookup behind hovers, right-click copy
  and the row Copy button is cached per item, so repeat interactions are instant
  instead of calling into the engine every time (the cache key includes the price,
  so a Refresh still gets fresh rules).
- **Generate is never silent.** A toast fires the moment a run starts and again
  when it finishes (with the rule count and time), so the button gives feedback
  whether you press it on the Generate tab or via Ctrl+G.
- **Theme picker previews.** Each theme in the picker shows a mini preview (its
  accent as a dot and two bars) instead of a bare swatch, so themes read by look.

## [v4.41.19] — 2026-07-23 — Tablets are priced live now, not hardcoded

- **Regular and unique tablets are no longer a hardcoded always-pick list.**
  poe.ninja added real pricing for both — Precursor Tablets (Overseer, Abyss,
  Breach, Ritual, Irradiated, Temple, Delirium; priced separately per rarity,
  Normal/Magic/Rare) and Unique Tablets (Visions of Paradise, The Grand
  Project, and the rest of the nine) — so generated pickits now respect the
  normal value floor for tablets, the same as every other market item, instead
  of force-picking every rarity regardless of what it's actually worth. Some
  of these are genuinely valuable (a Normal Ritual Tablet has been worth close
  to a Divine), so seeing a real price and being able to set a floor is a real
  improvement, not just tidiness.
- **Both show up as their own Economy categories now — filed under Atlas**,
  matching how poe.ninja itself groups them (separate from its General and
  Equipment sections), with live prices, 7-day trend arrows, and per-item
  switches, instead of one undifferentiated always-pick bucket.
- Confirmed live via a real network capture (2026-07-23): poe.ninja's
  `PrecursorTablets` category prices all 21 (type x rarity) rows, and
  `UniqueTablets` prices all nine uniques — both under the same endpoint shape
  this app already uses for unique items.
- **The Economy sidebar now matches poe.ninja's own layout exactly** — section
  names, section order, and item order within each section (GENERAL,
  EQUIPMENT, ATLAS), checked directly against the live site. Waystones moved
  out of General into Always pick, next to Wombgifts and Exotic Bases, since
  poe.ninja doesn't price it at all — every tier is always kept regardless of
  value, so it belongs with the app's other unconditional picks, not filed as
  if it were a priced market category.
- **Precursor Tablets are grouped by tablet type** (Overseer, Abyss, Breach,
  Ritual, Irradiated, Temple, Delirium), with each type's Normal/Magic/Rare
  rows kept together underneath — instead of one flat 21-row list a value sort
  could scatter, same idea as Exotic Bases grouping by gear slot.

---

## [v4.41.3] — 2026-07-20 — Revert the Economy grouping

- **The item grouping added in v4.41.2 is removed.** Collapsing families like
  "Thaumaturgic Flux (Level 8…20)" and the Reliquary Keys into labelled blocks
  sounded tidy and made the tab worse to use in practice. Every Economy category
  now reads exactly as it did in v4.41.1.
- **Raven's Reflection keeps its artwork**, which shipped in the same release and
  is unrelated.

---

## [v4.41.2] — 2026-07-20 — Level families read as one thing

- **"Thaumaturgic Flux (Level 8…20)" is thirteen rows that read as one item**,
  and a value sort scattered them all through the Economy table — you could
  never see the set at a glance or tell which levels you already had. Each
  family now sits in one block under a labelled rule.

  The block is positioned where its **best-priced member** ranked, so grouping
  never buries something expensive at the bottom. Sorting by name runs them
  8, 9, 10… in true level order (a text sort would put "Level 10" before
  "Level 8"); sorting by value reorders them inside the block, so clicking a
  column still does what you asked. Top movers is left alone — it is a
  leaderboard, and regrouping it would break the one thing it promises.

  Families of fewer than three stay in the normal sort; two rows don't need a
  heading.
- **Raven's Reflection has its artwork.** It has no poe.ninja price row, so the
  Economy tab's usual fallback to poe.ninja art never fired for it. The icon is
  embedded from the game's own `visual_identity` instead, so it works offline
  like every other shipped icon.

---

## [v4.41.1] — 2026-07-20 — The Necrotic Catalysts come back

- **Refined Necrotic Catalyst (~136 ex) is picked up again.** Both Necrotic
  Catalysts were suppressed twice over — in the skip list *and* flagged as
  invalid base types — on the grounds that "Exiled Bot's pickit validator
  rejects these base types". That is a claim about the **validator**, not about
  whether the item drops, and it was costing a real pickup every time one fell.

  Two things settled it: the shipped pickit already carries five names that same
  validator flags (the four Orbs of Sacrifice and Tethering Bands) and the bot
  loads the file perfectly well, so the warning is cosmetic; and the app already
  picks up **Refined Sibilant Catalyst at ~2374 ex**, the identical family and
  naming pattern. Both are released `StackableCurrency` at drop levels 30 and 50.

  The cheaper plain Necrotic Catalyst (~8 ex) is emitted too, and your value
  floor decides it as usual.

---

## [v4.41.0] — 2026-07-20 — A whole price category was never being fetched

The owner noticed loot going unpicked in game. Chasing it found one missing item
and then something much larger behind it.

- **poe.ninja serves a "Verisium" category and this app never asked for it.**
  All **24** of its items therefore had no rule at any floor — nothing failed,
  because a category you don't fetch produces no error, it simply isn't in your
  pickit. Your bot was walking past:

  | Item | Value |
  | --- | --- |
  | Celestial Alloy | **~308 ex** |
  | Warding Starlit Ore | ~143 ex |
  | Veridical Starlit Ore | ~67 ex |
  | Sovereign Alloy | ~66 ex |
  | Adaptive Alloy | ~61 ex |

  …and 11 more above 1 ex. Every one is ordinary `StackableCurrency`, so they
  drop like any other currency. Now fetched like every other category, which
  means they price and update themselves from here on.
- **Raven's Reflection is picked up.** The Delirium pinnacle key, dropped from
  Simulacrum, had no rule at all — poe.ninja prices it in *no* category, and
  almost every rule this app writes comes from a price. An unpriced valuable is
  invisible to the whole pipeline unless it's named in the always-pick list,
  which is exactly what that list is for and where the Abyss and Ritual
  equivalents already lived.
- Two guards added: every always-pick entry must emit a validating rule, and the
  category list is pinned against duplicate keys and typos — the likeliest way
  to lose one again.

A live generate goes from 1,173 to **1,185 active rules**, validation passing.

---

## [v4.40.1] — 2026-07-20 — The quality-of-life pass

The rest of what the QoL audits turned up. Mostly small, all things that made
the app harder to trust or to use.

- **"Hide everything else" remembers your choice, and starts OFF.** It was
  hardcoded ON in the markup and the handler never saved it — so anyone who
  turned it off (which the warning directly beneath it tells botters to do) got
  it back at every launch and on every revisit to the tab.
- **Restoring a backup no longer claims "nothing is lost".** It replaces the
  file only; your settings are untouched, so the next Generate overwrites it.
  The dialog says that now instead of implying the opposite.
- **Item Check warns when your floors changed since the pickit was built.** It
  answers with your *current* settings while the tab reads as answering about
  the pickit your bot is running — which is exactly the sequence you hit after
  tightening a floor to stop the bot grabbing junk.
- **"Disable all" in Economy asks first.** It flipped up to ~1,900 items with no
  confirmation and no undo. It now uses the same danger dialog as Delete profile.
- **An empty search says so.** A no-match search left a blank table that looked
  identical to a failed price load or a broken app.
- **Craft: set the item level on every base at once.** 27 separate steppers meant
  54 clicks to move them all from 82 to 80. The bulk field respects the current
  search, so it only touches what you can see.
- **Create your filter scrolls to the result.** It rendered below a full-width
  screenshot, so the viewport never moved and the main action looked like a no-op.
- **Fracture grades say what they mean** — S+ best in slot, S excellent, A+
  strong, A worth keeping — instead of bare coloured badges.
- The Setup guide said "Four questions" while the wizard said "Three", and it
  promised nothing is destroyed by re-running; both are accurate now.
- `build_header_lines` is documented as unreachable rather than looking live —
  both writers hand-roll their own banner, and only its tests call it.

---

## [v4.40.0] — 2026-07-19 — Item Check tells the truth, and setup stops overwriting your floors

Found by a second round of audits aimed at quality-of-life rather than
correctness. Every fix below was reproduced before and verified after.

- **Item Check said the bot would walk past items your pickit actually takes.**
  Its promise is *"not a guess — it runs the same code that writes your pickit"*,
  and it consulted only the economy, base and rare paths:

  | Pasted item | It said | Reality |
  | --- | --- | --- |
  | Waystone | *ignored* | the pickit takes **every** waystone |
  | Uncut Skill Gem | *nothing targets this* | **20** active rules |
  | Magic life flask | *nothing targets this* | rules exist |

  Three causes: waystone rules are keyed on `[Category]` and carry no name to
  match; the in-game gem is named *"Uncut Skill Gem"* while the rules name
  *"Uncut Skill Gem (Level N)"*; and only Rare gear had a branch, so Magic
  flasks fell through. It now asks the rule builders themselves.
- **Item Check's error messages were invisible.** They rendered into a `.banner`
  element the stylesheet hides until a class is added, and that class was never
  added — so an unreadable paste cleared the previous result and showed nothing
  at all. The tab's primary button looked broken.
- **The setup wizard overwrote your floors on arrival at the loot step.** It
  applied Balanced before you chose anything, so a brand-new user went from 0/0
  to 2/6 by pressing Next — silently undoing v4.39.1's "first run picks up
  everything" — and re-running setup did the same to hand-tuned floors, despite
  the button promising nothing is destroyed. Balanced is still Recommended; it
  now waits for a click.
- **"Turn everything on" twice hid the undo button.** The backend fix in v4.38.4
  correctly keeps the FIRST snapshot, but the button was keyed to whether the
  click changed anything — and a second click flips nothing. The way back
  disappeared while the original settings were still held.
- **`--cli` wrote five duplicate rules and never validated.** The three Special
  Items and both splinters were emitted twice — once priced, once bare, with
  conflicting actions — because only the GUI deduped names poe.ninja prices.
  Headless runs now dedupe and validate, like the GUI always has.
- **Create your filter: `[Type]` and `[Category]` joined the "shown wider"
  accounting.** They were in the known-token list but missing from the parsed
  map, so an unreadable one escaped both nets: `[Category] != "Flask" &&
  [Rarity] == "Rare"` emitted a bare `Rarity = Rare` — every Rare item in the
  game — while reporting nothing widened.
- **The bot-connection check now looks at the file, not just the name.** "OK"
  was decided from `pickit.ini` and a checkbox alone, so a fresh setup that had
  never generated was told *"every Generate deploys it there"* while the bot had
  no copy at all. Two new states: **nothing deployed yet**, and **the bot's copy
  is older than yours**. It also runs after every generate now, not only when
  you open Settings.

---

## [v4.39.5] — 2026-07-19 — Two more honesty fixes in the conversion report

- **The report counted every comment line as a "disabled rule".** A normal
  generated pickit claimed **202 disabled rules** when the real answer was
  **zero** — section headers and the banner were all being counted. Only a
  commented-out *rule* counts now.
- **An imported value written as `1e3` was read as `1`.** The pattern matched
  digits, commas and dots only, so scientific notation lost everything after
  the first digit and a **1000 ex** item was painted with a 1 ex label. A
  negative value matched nothing at all and fell through to section colouring
  instead of quiet.
- Neither shape can come out of this app — the generator writes `f"{v:.2f}"` —
  so these only ever affected hand-edited and third-party pickits, which is
  exactly what that tab exists to read.

---

## [v4.39.4] — 2026-07-19 — Create your filter stops calling a dropped condition "converted"

- **A condition the converter recognised but couldn't read used to vanish
  silently.** The "shown wider" counter only tracked tokens it didn't recognise,
  so a *known* one that failed to parse was reported as a clean conversion while
  the gate was simply missing from the filter. Every one of these shapes is legal
  in a hand-written `.ipd` and every one was silently dropped:

  | Rule | What went missing |
  | --- | --- |
  | `[ItemLevel] >= 82` (unquoted) | the whole item-level gate |
  | `[WaystoneTier] >= 14` (unquoted) | the tier gate |
  | `[Quality] > "18"` (`>` not `>=`) | the quality gate |
  | `[Sockets] == "3"` (`==` not `>=`) | the socket gate |
  | `[Rarity] != "Normal"` | the rarity gate |
  | `[ItemLevel] >= "70" && [ItemLevel] <= "80"` | the ceiling |

  They now count as **shown wider**, which is what actually happened. The report
  promising "converted / shown wider / untranslatable" is the entire point of
  that tab, so it has to be true.
- **Pickits this app generates are unaffected.** Verified against real generated
  files: the widened count doesn't move by a single rule, because the generator
  writes quoted values with the operators the converter parses. The 528 already
  counted there come from `ItemTier`, a genuine bot-only condition the game's
  filter language cannot express.

---

## [v4.39.3] — 2026-07-19 — Implicits finished, and five that showed the wrong number

- **27 bases showed a blank line** where the game gives them a real implicit —
  52 entries became **79**. Several are facts that change how you use the item:
  **Corona Amulet** grants a *helmet* socket, **Grasping Ring** a *glove*
  socket, **Stalking Belt** a *boot* socket, **Forking / Invoking / Sinew Belt**
  an extra charm slot, and **Grasping Mail** can also roll ring modifiers. The
  nine Lake amulets now show the prefix/suffix trade they make.
- **Five implicits displayed the wrong number.** The game's stat id carries the
  unit and five entries had dropped it: Grand Spear read *"+25 Weapon range"*
  for `local_+%_weapon_range` — a flat 25 instead of +25%. Same for Striking
  Quarterstaff, Flexed Crossbow, Utility Belt (*20% of flask recovery is
  instant*) and Warlord Cuirass. **Thane Mail** rendered the trailing minus of
  `base_self_critical_strike_multiplier_-%` as literal text while keeping a
  leading plus; it is a reduction, so it now reads **-15-25%**.
- **Two-Stone Ring is three different bases** — fire+cold, fire+lightning and
  cold+lightning — and the cold+lightning roll was shown for all three.
- **Guarded by tests** that cross-check every implicit against the GGPK dump: a
  shipped base can no longer render blank, and a percentage stat can no longer
  lose its `%`. Those tests found two of the five wrong numbers on their own.

---

## [v4.39.2] — 2026-07-19 — The bot can buy the Ritual fragment from a Ritual

- **An Audience with the King no longer carries `[IgnoreRitual]`.** That flag
  tells the bot not to spend tribute buying an item back from a Ritual altar —
  but this item *is* the Ritual pinnacle fragment, so a Ritual reward window is
  exactly where you would want it. The flag could only cost: if the item appears
  in the window the bot walked past ~50 ex, and if it only ever drops on the
  ground the flag did nothing at all. Better-or-neutral either way, so it goes.
- **The other two keep the flag.** Expedition Logbook is a genuine ground drop
  (drop level 78), so declining to re-buy a copy with tribute is a real saving.
  Kulemak's Invitation is Abyss content, where the flag never applies.
- **One helper now decides the action for both writers.** These rules are
  emitted by two different builders — the static Special Items section, and the
  economy section when poe.ninja happens to price the item — and in v4.38.4 they
  disagreed, so the same item got contradictory rules depending on whether it
  was priced that day. `special_item_action()` is the single source of truth,
  guarded by a test that runs every Special Item through both paths.

---

## [v4.39.1] — 2026-07-19 — First run picks up everything, and four bases corrected

- **First run now picks up everything.** Both value floors were already 0 on a
  fresh install, but the two exceptional gates defaulted to quality 25 / item
  level 82 — so a brand-new user's very first pickit quietly skipped exceptional
  bases they had never chosen to skip, while the Generate tab said *"Picking up
  everything"*. They now open to **21 / 79**, the loosest legal values (quality
  rolls 21–30, item level 79–82) and the same pair "Turn everything on" sets.
  Anyone already running keeps their own settings — defaults only apply when no
  config file exists.
- **Permafrost Staff and Reflecting Staff removed.** Both exist *only* as
  uniques — The Whispering Ice and Atziri's Rule (an Atziri temple drop). A
  white or rare one never drops, so every non-unique rule naming them was dead.
  Reflecting Staff keeps its ungated rule in the exotic list, which is now the
  only place it appears, so the Exceptional-tab toggle that did nothing is gone.
- **Shrine Sceptre stays.** It was caught by the same sweep and that was wrong:
  it has three ordinary droppable variants (`FourSceptre6a/6b/6c`) alongside one
  unique host, so it drops normally. Restored the same day.
- **The staff slot is back to three bases** — Ravenous (65), Sanctified (56) and
  Paralysing (52) — matching how every other slot keeps its top three even when
  the levels fall off.
- **Crafting on staves never worked.** The only staff in the craft list was
  Permafrost Staff, which cannot drop as a Normal base, so the rule could never
  fire. Ravenous Staff replaces it.
- **The bundled lists and `game_data.json` can no longer drift apart unnoticed.**
  Every other section was checked; base types — the largest at 119 entries —
  was not, and a silently failed edit left the two disagreeing with the whole
  suite still passing. That is exactly how offline and online users end up
  generating different pickits.

---

## [v4.39.0] — 2026-07-19 — The second half of the audit: nine more bugs

v4.38.4 shipped the six most urgent findings. These are the rest, each
reproduced before and verified after against live poe.ninja data.

### Data safety

- **A broken `game_data.json` can no longer strip your base rules.** That file
  self-updates from GitHub, and `_apply` prunes any category the remote copy
  omits — so a truncated or half-edited copy passed validation and silently
  deleted **16 of 17** base categories, stripping almost every base rule from
  every user's pickit with no error anywhere. A remote copy may now add
  categories and change their contents, never remove or empty one. Base names
  carrying a newline are rejected too: they split one rule in two, and the
  second half has no `[Type]`, which Exiled Bot reads as matching *everything*
  on the ground. A cache whose payload fails validation no longer reports a
  fresh timestamp (one bad write used to suppress updates for 6 hours, and a
  future-dated stamp suppressed them forever).

### Fixed

- **Top movers can finally show uniques.** Prices were joined to an items table
  by id, but unique payloads ship `items: []` and carry the name on the row
  itself — so every unique was skipped and all **7 unique categories recorded
  zero prices**. Mageblood could double and the panel stayed empty, permanently,
  because the saved baseline was empty too. A full league now records **438**
  unique prices. A unique priced on several bases keeps its highest price
  instead of letting iteration order decide.
- **Backups stop touching other profiles.** Backups are `<output_base>-<stamp>.ipd`
  matched by prefix, but `-` is a legal output-name character — so with
  `pickit`, every `pickit-strict-*.ipd` matched. Rotation deleted its own
  backups while keeping the other profile's, Clear backups wiped files it didn't
  own, and Restore could put another profile's pickit over yours and copy it to
  the bot. One shared matcher now requires the exact `YYYYMMDD-HHMMSS` stamp.
- **A shared profile can no longer break your app.** Profile fields were copied
  into your config and saved *before* anything could raise, so a bad profile
  persisted, broke Generate for the rest of the session, and could set an
  `output_base` that wrote your `.ipd` outside the output folder permanently.
  Profiles are validated first and rejected with a message.
- **"Saved" now means saved.** `save_config` returned nothing whether it wrote
  the file or not, so ~25 actions answered a hard-coded success: with an
  unwritable config directory the toast said *Saved* while nothing was written
  and the setting vanished at next launch. The atomic-write and corruption
  recovery path is unchanged.
- **The Economy tab can no longer hang forever.** A failed price poll aborted
  before clearing its timer, so the tab pinned on "Loading prices…" and every
  revisit started another timer hammering the bridge every 250 ms — only a
  restart recovered.
- **Auto floor redraws its sliders** instead of leaving the fills frozen at the
  old position beside a changed number.
- **Ctrl+1…0 match the sidebar again.** The shortcut list omitted Create your
  filter, so Ctrl+4 opened History and everything above it was off by one. It is
  derived from the sidebar now, so it cannot drift again. With 14 tabs and 10
  digits, **Magic & Rare no longer has a binding** — it only had one because of
  that off-by-one.
- **"— no profile —" no longer pretends.** It did nothing and silently reverted;
  there is no way to clear the active profile from the bridge, so the option is
  disabled rather than misleading.
- **The command line stops passing off month-old prices as today's.** When
  poe.ninja was unreachable it fell back to the disk copy — kept up to 60 days —
  and printed nothing. It now names the affected categories.

---

## [v4.38.4] — 2026-07-19 — Six bugs found by a full audit of the app

Five parallel audits covered the rule engine, the Python↔JS bridge and config,
the UI, the game-data layer and the filter writers. Every fix below was
reproduced before and verified after, against live poe.ninja data.

- **The bot no longer spends Ritual tribute on Special Items.** When poe.ninja
  prices one of the three (An Audience with the King, Expedition Logbook,
  Kulemak's Invitation), the economy section emits it instead of the Special
  Items builder — and it wrote the rule *without* `[IgnoreRitual]`, the one flag
  those three exist to carry. Forced rules now carry their builder's action.
- **The `.filter` written beside your pickit keeps its item-level gates.** All
  262 `[ItemLevel]` conditions were dropped, so 68 base types showed from act 1
  onward, and that filter disagreed with the one **Create your filter** produces
  from the same pickit. Verified: 0 disagreements across 1,123 base names.
- **Clicking "Turn everything on" twice no longer destroys the undo.** The
  second click overwrote the snapshot with the already-on state, so "Put my
  switches back" restored all-on and your floors were gone. The first snapshot
  is now kept until it is used.
- **The item report no longer lists uniques the pickit doesn't contain.** The
  anvil guard added in 4.38.3 reached the rule builder but not the report, which
  claimed 440 uniques "included" where the file held 227. Excluded rows now say
  why.
- **A hand-edited or ANSI `.ipd` no longer breaks generating forever.** The
  added/removed diff read it as UTF-8; `UnicodeDecodeError` is a `ValueError`,
  not an `OSError`, so it escaped the guard and aborted the run *before* the
  write — leaving the bad file in place so every later run failed identically.
- **A bad saved window size no longer stops the app from opening.** Only the
  outer type was validated, so a non-numeric width raised before the window
  existed: no window, no message, on every launch.

---

## [v4.38.3] — 2026-07-19 — A unique on an anvil-only base no longer makes a dead rule

- **Uniques priced on a Runeforged/Runemastered base are skipped instead of
  rewritten.** Those bases are made at the anvil from dropped items, so they
  never appear as ground loot and Exiled Bot's validator rejects the name. The
  generator handled that by stripping the prefix and targeting the plain base —
  which assumes the plain base exists. It does not always: poe.ninja lists **The
  Prisoner's Manacles** on both `Runemastered Verisium Cuffs` and `Kalguuran
  Cuffs`, and the game has no plain `Verisium Cuffs` at all, so the rewrite
  invented a base type that exists nowhere. The rule could never fire, and it
  failed validation.

  Across current price data this removes exactly three rules, and every affected
  unique keeps a rule on a base that really drops:

  | Unique | Removed | Kept |
  | --- | --- | --- |
  | Rathpith Globe | Plumed Focus | **Sacred Focus** |
  | Voll's Protector | Ironclad Vestments | **Plated Vestments** |
  | The Prisoner's Manacles | Verisium Cuffs | **Kalguuran Cuffs** |

---

## [v4.38.2] — 2026-07-19 — An update announcement that actually says something

- **"What's new" no longer shows a bare link and nothing else.** When a release
  is published before its notes are attached, GitHub fills the body with a lone
  `Full Changelog: <compare url>`. The updater stashes that body at download
  time and the dialog prefers the stash over the highlights bundled in the exe,
  so the announcement was a version heading and one URL. A stashed body now has
  to contain actual prose to be used — strip the changelog line, bare URLs,
  headings and bullets, and if nothing survives, fall back to the bundled
  highlights. Genuinely short notes still win; the test is "is there anything
  at all", not "is there enough".

---

## [v4.38.1] — 2026-07-19 — Exceptional tab uses its full width

- **Shields and Foci no longer render into a third of the page.** Every
  category in the Exceptional tab was pinned to three equal columns so
  Str | Dex | Int would line up. Shields only has Str bases and Foci only Int,
  so a single filled column sat beside two empty ones. Each category now gets
  as many attribute columns as it actually has, and a category with only one
  group flows its cards as a normal grid. Body Armours, Helmets, Gloves and
  Boots keep their aligned Str | Dex | Int columns.

---

## [v4.38.0] — 2026-07-19 — "Everything on" means everything, plus a tab-by-tab cleanup

Every tab in the app was audited this cycle. The headline items are behaviour
fixes — things that were quietly answering wrong:

- **🔓 Turn everything on now really does.** It flipped every switch, but
  Adaptive market floors then recomputed a high floor on the next generate and
  threw away most of what had just been enabled. It now also drops both value
  floors to 0, switches Adaptive floors off, and opens the exceptional gates to
  their loosest legal values (quality 21 / item level 79). **Put my switches
  back** restores all of it, floors included.
- **A floor you set by hand sticks.** Typing or dragging a floor now switches
  Adaptive floors off instead of silently recomputing over your number.
- **Item Check stopped rejecting quality white bases.** Items copy from the game
  as `Superior <Base>` when they have quality, and that prefix was never
  stripped — so the exact bases the Exceptional tab exists to collect were
  reported as "no rule matches". Magic items (whose base is wrapped in affixes)
  now resolve too.
- **Create your filter** translates `ItemLevel` and `WaystoneTier` exactly
  instead of dropping them, so far fewer rules count as "shown wider" and Hide
  mode is safer.

New:

- **Implicits on every base** — Gold Ring `+6-15% Item Rarity`, Visceral Quiver
  `+20-30% Attack Crit Chance` — read from the game's own data files. 52 of the
  bases shipped have one; the rest genuinely have none.
- **Chance cards show what you're chancing for**: the live price of the target
  unique, with art for each possible outcome.
- **Profiles export and import.** Importing previews the profile first and names,
  in amber, everything it turns OFF — a shared profile can't quietly disable
  Divine Orb and cost you loot.
- **Preview**: click a rule to see why it's there and what it's worth, and diff
  the current pickit against any backup.
- **Economy → Top movers**: the 20 biggest 7-day swings across every category.
- **Create your filter**: one click loads the pickit the bot is actually running.
- **Settings**: Clear all saved backups.
- A **weekly automated game-data check** watches for PoE2 patches renaming or
  removing items, so data breaks get caught before they reach anyone's pickit.

Polish:

- **Debug** rebuilt around three plain-language actions instead of eight
  technical buttons, and it no longer alarms you with old, long-fixed errors.
- **Craft** and **Exceptional** lay out properly instead of one long column;
  Exceptional groups bases as Str / Dex / Int columns with hybrids separate.
- Browser popups (`127.0.0.1 says…`) replaced with proper in-app dialogs.
- The **Setup guide** now describes every tab — Create your filter and Item
  Check were never mentioned before.

Data:

- **Revelatory Wombgift removed** — it comes from combining Breach Splinters and
  is spent on the tree, so it never drops on the ground and a pickup rule for it
  could never fire.
- **White Grand Regalia removed** from exceptional bases (owner decision). The
  unique that uses that base is unaffected.

## [v4.37.0] — 2026-07-18 — Filters color by real value: the five-tier ladder

Every filter the app writes — generated next to the pickit or converted from
one — now colors each label by what the item is **actually worth**, read from
the rule's own recorded price and the file's own Divine rate:

- **The value ladder:** mythic (1+ Divine, purple), jackpot (10% of a Divine,
  red screamer), high (10+ ex, orange), useful (1+ ex, gold), quiet. Unpriced
  rules wear their purpose colors instead — chance, craft, fracture (pink),
  exceptional (cyan), curated, uniques.
- **Honest at league start:** when Divine is cheap the tiers keep their own
  bands instead of collapsing into each other — a 12-ex drop labels orange,
  never a false red jackpot; the ladder stays strictly ordered at any Divine
  rate. And if the price feed ever lacks a Divine rate, the generated pickit
  says so instead of writing a bogus 1.0 rate that would paint everything
  purple.
- **Converted pickits keep their tiers:** importing a generated `.ipd` on
  Create your filter reads the same prices, and the report shows exactly what
  got which look — count chips styled in the filter's real colors.
- **One theme, no sounds — owner's call.** The theme picker is gone; every
  filter wears the one community-classic look (the owner's own filter color
  codes). No `PlayAlertSound` anywhere, ever — the bot doesn't listen and
  pings annoy. Beams and minimap icons only where they earn their place.
- **The ground preview is the real thing:** the Create your filter page shows
  the owner's own in-game capture instead of synthetic labels.
- **🔓 All ON + Generate:** one click under the hero button flips every switch
  in the app back on — categories, items, chance/craft/exceptional/fracture,
  rare slots — keeps your floors untouched, and generates.

## [v4.36.0] — 2026-07-17 — Label themes: NeverSink's colors on every filter the app writes

Both filters the app writes — the one generated next to every pickit and the one
converted from any pickit — now share one **label theme**, picked once on the
Create your filter page with a live "how it looks on the ground" preview:

- **Four themes:** Community classic (default — colors, sizes and minimap icons
  taken verbatim from NeverSink's live PoE2 filter), Minimal (the previous quiet
  look), High contrast, and Colorblind safe (blue/orange, no red-vs-green).
- **Jackpot tier:** rules worth 50+ exalted at generate time — plus Mirror of
  Kalandra and Divine Orb always — get the red screamer with sound and beam.
  Sounds exist ONLY on this tier; cheap drops stay quiet on purpose.
- **Gold is never hidden** now also holds for the generated filter, not just
  converted ones.
- **Chance Bases:** every card now shows the unique you're chancing FOR (real
  game art, works offline), and the list was trimmed to the owner's four:
  Utility Belt, Heavy Belt, Gold Ring, Stellar Amulet.
- **Prices refresh themselves** every 15 minutes — no more wiggling a floor
  slider to see today's divine rate.
- **Small comforts:** Economy names wrap instead of vanishing behind "…", the
  run log wraps paths cleanly and is resizable, changing the theme after saving
  a converted filter warns that the saved file still wears the old look, and
  the CLI gained `--filter-theme`.

## [v4.35.2] — 2026-07-16 — Same-day audit: 12 fixes from two code audits + a live sweep

The new tab is hours old, so it got the full treatment the same day: an adversarial
code review, a 37-input attack battery against the converter, and a click-through of
every page in the running app. Everything found was fixed:

- **One divine, everywhere.** The floor slider's reference line and the LIVE bar could
  show two different divine rates (one live, one from your last run). Every fresh rate
  now updates all of them together — what you see is one number, the live one.
- **The Discord button wears the real Discord logo** now.
- **Converter hardening (Create your filter):**
  - a `#` inside an item name could silently drop that name from the filter — the one
    way an item your pickit wants could end up hidden with no warning. Names a filter
    can't express (`#` or `"`) are now excluded *and loudly reported*.
  - named rules translate **all** their conditions exactly — a rule with rarity AND
    quality kept only one before (the filter just showed a bit more than needed).
  - the "shown wider" count is now honest in both directions.
  - an unknown rarity word is dropped (shown wider) instead of being passed through,
    where it could have made the game reject the entire filter.
  - hand-made pickits saved as ANSI (accented item names) now decode correctly.
- **Small but real:** naming your output "latest" no longer collides with the
  duplicate-cleanup (it would have deleted the real pickit at every launch); Save can
  never overwrite a pickit file; two converts can't race each other; drag & drop no
  longer blocks normal text-dragging into inputs; a failed convert can't leave the
  previous file's numbers on screen under the new file's name.

## [v4.35.1] — 2026-07-16 — Create your filter: drag & drop + open folder

Two comforts for the new tab, same day:

- **Drag & drop.** Drop a `.ipd` anywhere on the app window — it jumps to the
  Create your filter tab and converts it on the spot. (If your system blocks
  path access on drop, the app says so and the Choose button still works.)
- **📂 Open folder.** After saving a filter, one click opens the folder it
  landed in — no hunting for where it went.

## [v4.35.0] — 2026-07-16 — Create your filter: any pickit becomes an in-game loot filter

New tab: **📥 Create your filter**. Bring *any* Exiled Bot pickit — hand-made, from a
friend, from another tool, months of manual tuning — pick the file, and the app writes
a loot filter the game understands. What your bot would grab is what you see highlighted
on the ground. The pickit is only read, never changed, and nothing leaves your PC.

- **An honest report, not magic.** After reading your file it tells you exactly what it
  understood: rules read, converted, "shown wider" (rules that check mods or tiers only
  the bot can see — those items still get a label, just without that check), and the
  rare rule a filter genuinely can't express, listed with its line number and why.
- **Hide means hide.** "Hide everything else" is ON by default — your screen shows only
  what your pickit wants (plus gold, which is never hidden: bots grab it regardless of
  any pickit). If a rule couldn't be translated, you get a loud warning instead of a
  silent surprise. Turn it OFF while botting — hidden labels can stall the bot's pickup.
- **Styled like it matters.** Named items get a gold border and a minimap dot; uniques
  show in their orange with a light beam and a minimap star; gear rules stay quiet.
- **It notices drift.** If your pickit changes after the filter was made, the tab warns
  you the next time you open it — one click reloads the file so you can re-save.
- Category rules translate properly (`Ring` → `Class == "Rings"`, flasks, waystones,
  every armour and weapon class) — each class name verified against NeverSink's live
  filter, because a wrong name would silently match nothing.

Also in this release:

- **The output folder no longer has two identical pickits.** `latest.ipd` was a
  leftover duplicate that nothing actually read — users couldn't tell which file their
  bot needed. It's gone (the app cleans up the old copy at launch); the folder is now
  just your pickit, the optional `.filter`, and `backups/`.

## [v4.34.0] — 2026-07-16 — Deep-scan release: 14 fixes from a full-code audit

A multi-angle audit of every file in the project, with every finding verified against
the code before fixing. Nothing about how rules are generated changed — this release is
about the app around them being solid.

Fixes you'll actually notice:

- **The window finally remembers its size and position.** A type mix-up wiped the saved
  geometry on every launch, so the app always opened at the default size. Resize it once
  — it stays.
- **"Reset to defaults" now truly resets.** Toggling items after a reset used to leak
  into the defaults themselves, so the next reset restored your old toggles instead of
  a clean slate.
- **🐛 Report a problem** (Debug tab): one click opens a GitHub issue with your
  diagnostics pre-filled — you review it, you send it. No hidden telemetry, ever.
- **Settings changes can no longer be silently dropped** when a save lands at the same
  instant as another action (the log had recorded 107 such losses in a single day).

Fixes for things that would have bitten later:

- The pickit copied into your bot folder is now written atomically — the generated
  `.ipd` can never be picked up half-written, and a copy error no longer fails the
  whole generate.
- A second config corruption can no longer overwrite the backup of the first — the one
  file that still held your settings.
- Updating the app from a folder with `!` in its path no longer breaks the update swap.
- A rare price-data glitch (NaN) could hang a tab forever; corrupt poe.ninja responses
  are now retried instead of abandoned.
- Release builds now run *every* safety gate (not just the test suite) before an exe
  can publish, and the daily game-data watch fails loudly if it ever breaks instead of
  looking green forever.

## [v4.33.0] — 2026-07-15 — The app tells you when something breaks

Until now, when the app hit an error it wrote it to a log file and said nothing. You'd
only know if you went digging — or if you happened to see a glitch and screenshotted it.

- **A red badge now appears on the Debug tab the moment something goes wrong** — a UI
  error mid-session, or anything the last hour recorded on launch. You see there's a
  problem from anywhere in the app, without hunting for it. Open Debug and it clears.
- **Fixed: the error summary was blind to UI errors.** It counted only Python-side
  failures, so a run of front-end crashes — the kind this app actually hits — showed up
  as "errors: clean." It now counts both, so the count is honest.

This is groundwork, not a feature you'll use daily — but it means a bug reaches *me*
faster, so it gets fixed faster.

## [v4.32.4] — 2026-07-15 — Full-app review: config no longer lost to a BOM

A top-to-bottom scan of every file. Two real fixes:

- **Your settings could be wiped by an invisible character.** If the config file ever
  picked up a UTF-8 BOM — from Notepad's "Save As", PowerShell, or some editors — the app
  failed to read it, quarantined it, and fell back to defaults: league, floors, profiles,
  history, all seemingly gone. (This actually happened once.) The app now reads straight
  past a BOM. Nothing is lost.
- Hardened an Economy edge case that could crash if poe.ninja ever returned an empty
  category list.

Everything else came back clean: the pickit never emits a rule that would match every
item, the headless CLI produces the same sections as the app, the price client backs off
and honours rate-limits correctly, the updater compares versions numerically (so 4.9 <
4.30), and the bundled game data still matches the current patch (0 drift).

## [v4.32.3] — 2026-07-15 — Fixed an Economy crash when switching leagues

A review pass turned up a real error in the logs: changing your league while the Economy
tab was mid-action could throw *"Cannot read properties of null"* and leave the category
list blank. The Economy data is cleared the instant you switch leagues, and three render
functions read it without checking. They now bail cleanly until the new league's data
lands. (The smooth floor dragging from the last build also quietly applies to the quality
and item-level sliders.)

## [v4.32.2] — 2026-07-15 — Smooth floor dragging

The floor slider had a 0.12s width animation, so while you dragged, the fill and handle
lagged behind your cursor — it felt heavy. The animation is now switched off *during* a
drag (the handle tracks the pointer instantly) and kept for click-to-set and presets, so
those still glide. The handle also lifts slightly while held.

## [v4.32.1] — 2026-07-15 — Back to the slider

The quick-pick chips didn't read as an editable control — nothing said "change me". The
drag-slider is back (it has an always-visible handle, so it obviously invites dragging).
It still spans 0 → 1 divine and follows the live divine price, and the reference line
under it keeps chaos + divine.

## [v4.32.0] — 2026-07-15 — Floor quick-pick chips (the slider is gone), div back on the reference

- **The floor drag-slider is replaced by quick-pick chips.** Once the slider spanned a
  whole divine, every common floor was crushed into a 1%-wide sliver on the left — you
  couldn't drag to a small number. Now you tap a chip: **Off · 1 · 5 · 10 · 25 · 50 · 100 ·
  1 div**. The number box still takes any exact value, and "1 div" follows the live divine
  price. The active value is highlighted.
- **The reference line shows divine again**, next to chaos: **≈ 7.28 chaos · 0.99 div**.
  (It only adds divine once the floor is big enough to read in it, ~40 ex+, so a small
  floor stays a clean single chaos figure.)

## [v4.31.3] — 2026-07-15 — The floor slider actually reaches a divine now

v4.31.2 made the slider span 0 → 1 divine, but it was stuck at its 100 ex fallback: the
divine rate only arrived after you opened Economy or generated, so a fresh Generate tab
never had it. The rate is now fetched on load (in the same call that already gets the
chaos rate for the reference line), so the slider spans a real divine — about 424 ex
today — from the moment the tab opens, and tracks the price live.

## [v4.31.2] — 2026-07-15 — Floor slider spans a full divine; reference is chaos-only

- **The floor slider now runs from 0 to one Divine**, and follows the live divine price —
  so its top moves with the market (about 424 ex today). Drag anywhere in that range;
  typing an exact number still works and isn't capped.
- **The reference line under each floor shows chaos only now.** Divine on a small floor
  was a tiny, hard-to-read fraction — one clean chaos number reads better.

## [v4.31.1] — 2026-07-15 — Show the reference (it was hidden), slider to 100 ex

Two quick follow-ups to v4.31.0.

- **The chaos/divine reference line never actually appeared.** It lived inside a
  container (`.dial-extra`) that was set to `display:none` when the under-floor sparkline
  was shelved — so the reference was invisible with it. Pulled it out; it now shows right
  under each floor: **17** ex · ≈ 0.29 chaos. (Its style selector was also dead — it
  targeted a `.floor` ancestor that doesn't exist — so even unhidden it would have been
  unstyled.)
- **The floor slider now runs to 100 ex** (was 50). You can still type any number; this
  is just how far the drag reaches.

## [v4.31.0] — 2026-07-15 — Floors are simply in exalt now

The Chaos/Divine dropdown next to each floor is gone. It was a bug factory — the 58x
preset explosion, the "60.57176 Exalt" display bug, and the convert-vs-reinterpret
confusion all came from it — and it was redundant: the little line under each slider
already shows your floor in every currency.

So the floor is just a number in **exalt** now (a plain "ex" label, like the quality and
item-level dials). No dropdown, no `0.16 chaos` in the box, and that whole family of bugs
is impossible.

You still see chaos and divine — as a **reference**, under the slider, where you read them
instead of typing them:

> **25** ex &nbsp; ≈ 0.43 chaos

Chaos always shows; **divine only appears once the floor is high enough to mean something**
(~40 ex+). A "0.01 div" reference on a 6 ex floor is noise, so it's hidden until it isn't.

## [v4.30.0] — 2026-07-15 — Switching a floor's currency keeps the floor

Change the **unit** next to a floor — Exalt → Chaos, say — and the app used to keep the
*number* and quietly change what it meant. A **9 EXALT** floor became **9 CHAOS**, which
is **~520 ex** — 58× stricter — while the box still innocently read "9". On Divine it was
424× stricter. Your bot would start walking past almost everything and nothing on screen
said why.

Now the unit picker does what a unit picker should: it **converts**. 9 ex shown in chaos
becomes **0.16 chaos** — same floor, written differently, exactly like switching km to
miles. Your bot picks up the identical items.

And it tells you, so there's no guessing:
- *"Same 9 ex floor — just written in chaos. Your bot picks up exactly the same items."*
- When a floor is too small to write in a unit (9 ex is 0.02 divine, which rounds to
  nothing): *"9 ex is too small to write in divine — it stays in exalt."* — instead of the
  dropdown silently snapping back with no explanation.

Two quieter fixes rode along: switching a unit no longer **clears your active preset** (the
floor it set didn't change, so the preset is still true), and no longer **re-saves the
floor**, which had let display rounding creep into the real number on every flick of the
dropdown.

## [v4.29.3] — 2026-07-15 — Two old UI bugs, and 19 KB of dead weight

Both of these were spotted during the UI polish pass that got reverted for being slow.
They cost nothing to fix, so they were worth doing on their own.

- **Your price floors were rendering at the wrong size.** The design asks for big brass
  24px numbers; an inline `font-size:16px` left on the two inputs quietly overruled the
  stylesheet, so they'd always been 16px. They're now the size they were meant to be
  (and the box is wider, so a long value can't clip).
- **19 KB of font was loading on every launch for nothing.** The app embedded the
  **Marcellus** typeface for a single CSS rule — and **no element in the app has that
  class**. It styled nothing, and had been dead weight for a while. Gone, along with
  the last embedded font: every face in the app now ships with Windows.

That also settles the old split where page headings used one serif and "hero" headings
another. There was only ever one heading font actually on screen.

## [v4.29.2] — 2026-07-15 — Presets were silently 58x too strict on a chaos floor

Found while re-checking the wizard, but this one was never about the wizard.

**If your floor unit was Chaos or Divine, applying any preset quietly wrecked it.** The
floor is stored in exalt, and applying a preset dropped that exalt number straight into
the box — while the unit dropdown still said **Chaos**. So "Balanced · uniques from 6 ex"
became **6 chaos ≈ 346 ex**, and on a divine floor **6 div ≈ 2,551 ex**. Your bot then
walked past nearly everything, while the app cheerfully displayed the preset's name.

The value shown is now converted into whatever unit is on screen.

**And a unit is only used if the number survives it.** Two decimals of divine cannot hold
a small exalt floor — 2 ex is 0.0047 div, which displays as **0.00**, i.e. no floor at
all, and the bot would have taken *everything*. Rather than trade one wrong number for
another, each floor is round-tripped: if the unit can't hold it, the box shows **exalt**
and says so.

## [v4.29.1] — 2026-07-15 — The wizard, made honest

Four fixes from walking the beginner's own path through yesterday's wizard.

### It was telling new users their bot was connected when it wasn't
Step 2 said **"✅ Found Exiled Bot — already connected. Nothing to do"** purely because a
folder path existed. Finding the folder is **not** being connected: if the bot's
`pickit.ini` points `active_profile` at another name, it **silently ignores every pickit
you make**. Settings has always worded that state bluntly — *"the bot is IGNORING
everything you generate"* — and the setup guide calls it *the one step everybody misses*.
So the wizard built for people who don't know any better was confidently telling them
the exact opposite. It now runs the real check and offers **✓ Fix it for me**.

### It walked beginners into a stash full of junk
A fresh install has **no floor at all** (0 ex) — the bot stops for anything with a price,
looser than Vacuum. So *Next → Next → Next → Generate* handed a newcomer precisely the
outcome the wizard exists to prevent. Step 3 now lands you on **Balanced** and says so;
any other card is one tap away.

### Also
- **The last step actually generates now.** "Close this and press Generate" was a cop-out;
  the button is **⚡ Generate now** and it does the job.
- **The preset cards overflowed the panel.** They reserve 148px each for the Generate-tab
  row — five of those forced 740px into a 600px box, so *Currency only* fell off the edge.
- Step 3 no longer says *"sets every floor"* to someone who has never heard the word
  **floor**.

## [v4.29.0] — 2026-07-15 — A setup wizard for first-timers

A new user opened the app to **13 tabs and two sliders**, with nothing saying which
three things actually matter. The pieces were all there — auto bot-detection, presets,
the setup guide — but you had to *notice* them.

Now a brand-new install gets walked through it in four steps:

1. **Welcome** — what the app does, in one line, and which league you're farming
2. **Your bot** — it's usually already found and connected, so this just shows you where.
   If not, Search again / Browse are right there (and skipping is fine — generating still
   works, the file just won't travel to the bot on its own)
3. **How much loot?** — pick a preset; it sets every floor and switch at once
4. **That's it** — press Generate. Plus the one thing to check if the bot ignores you.

It only ever appears for someone who has **never generated** — the honest test of a new
user, since your league is saved automatically the moment the app opens and the bot
folder is auto-detected. Skipping counts as done, so nobody gets nagged twice. The
backdrop deliberately doesn't dismiss it: a stray click shouldn't silently mark setup
complete.

**Been here for ages and want it anyway?** The Setup guide has a **▶ Walk me through it**
button. It's the same wizard, and it destroys nothing.

## [v4.28.0] — 2026-07-15 — One typeface, everywhere

Themes each had their **own** body face, heading face and tab style (v4.21.0). Side by
side, one of them was simply better: **Blight's** — plain **Segoe UI**, with uppercase,
bold, letter-spaced tabs. So that is now the whole app, on every theme.

Themes are **colour** again, which is what they were always best at. Two bonuses: the
subtly different `Segoe UI Variable Text` (the old default) is gone, and so are
Candara/Corbel/Constantia — the faces whose old-style figures made every number in the
app look wobbly until v4.24.0 had to force lining digits.

### Fixed — the in-game filter instructions were incomplete
Settings said: *pick "poe2_pickit" in Options → Game → Filters, and it's working.* That
reads like one-time setup. It isn't. **PoE2 only reads a filter at the moment you pick
it** — copying a fresh one over the old file changes nothing in a running game, so you
were playing with a filter from whenever you last selected it.

The setting now says so: after every Generate, re-select the filter in that dropdown
(switch away and back) before the game will use it.

## [v4.27.0] — 2026-07-15 — Price trends, patch tracking, and an honest age pill

### 📈 7-day trends in Economy
Every unique row now draws a **sparkline** of its last 7 days beside the % change, so
you can see at a glance whether something is climbing or bleeding out — not just where
it landed today. poe.ninja has been sending us this curve all along; we were reading
one number off it and throwing the shape away.

### 🧬 The health check now tells you what the *patch* changed
It only ever asked "are your rules still valid?". It now also answers the other half —
**"did the game move?"** — by diffing NeverSink's drop list (1,357 bases) against the
copy it saved last time:

> 🧬 **The game's drop list changed** · last change 2026-07-15
> **started dropping: 3** — Gloam Ring, Dusk Circlet, Penumbra Band

The finding is **kept** until the next real change, so it can't vanish before you look.
The first check just records a baseline — with nothing to compare against, claiming a
change would be a fabrication.

### Fixed
- **The freshness pill was lying.** It said *"prices fetched 35h ago"*, which was never
  true: the price cache lives in memory with a **15-minute** life and is empty at
  launch, so a Generate **always** fetches live prices. It was really showing when you
  last *generated*. It now says what it means — **"pickit built 35h ago"** — and turns
  amber past a day, because that's the thing that actually goes stale: the file on
  disk, while the market moves under it.

## [v4.26.1] — 2026-07-14 — Clear means clear

One bug from a fresh audit of the last two releases: pressing **Clear** in Item Check
didn't reset the auto-paste memory — so after clearing, re-entering the tab refused to
re-paste the very item still on your clipboard ("already handled that copy"). Clear now
forgets too, so the same item pastes again.

Also re-verified in the same pass: the What's-New GitHub fallback fetches real notes
for a hand-downloaded exe, the Fracture search survives toggling a class, and the full
suite (192 tests) is green.

## [v4.26.0] — 2026-07-14 — Search everywhere, copy one section, re-read the notes

### Every item tab has a search box now
**Chance, Exceptional and Fracture** get the same 🔎 filter Craft and Economy already
had — and **Ctrl+F** focuses it on every one of those tabs. The Fracture search goes
one further: it matches **target mod text**, not just class names — type *"skill
level"* and you see exactly which classes fracture for a +skill-level mod.

### Copy one section from Preview
Hover a section in Preview's side list and a small **⧉** appears — click it to copy
just that section's rules (say, only your Currency block) without selecting anything.

### Click the version number to re-read What's New
Closed the update notes too fast? They used to be gone forever. The **version label**
in the sidebar is now clickable and re-opens the notes for the version you're on,
any time.

## [v4.25.0] — 2026-07-14 — Item Check pastes itself, and the league finally saves

### Item Check: Ctrl+C in game, click the tab — done
If your clipboard already holds a PoE2 item when you open **Item Check**, the item
drops straight into the box and the check runs by itself. No Ctrl+V, no button.
It never overwrites something you typed yourself, never re-runs the same copy twice,
and if the clipboard holds anything that isn't an item it stays out of the way.

### Fixed
- **The league was never saved.** The dropdown auto-selects the top league without
  firing a change event, so unless you manually switched leagues at least once, the
  config carried `league=""` forever — and everything that reads it (Item Check, the
  headless CLI, the example builder) got nothing. The selected league is now persisted
  as soon as the list loads. A saved league that no longer exists falls back to the top
  one instead of leaving the box blank.
- **Copy buttons could silently fail — and wipe your clipboard doing it.** The
  clipboard writer let Windows hand it a 64-bit memory handle through a 32-bit
  doorway; whenever the allocation landed above 4 GB the handle got mangled and the
  copy crashed *after* the clipboard had already been emptied. Intermittent by nature —
  it depended on where in memory Windows happened to place the text. Every Copy button
  in the app went through this. Both clipboard directions now use properly-typed calls.

## [v4.24.0] — 2026-07-13 — The app tells you what changed

Updating used to be a black box. The app would show you what was in an update **before**
you installed it — and then, once you were actually running it, never mention it again.
After this week's update crashes, people ended up on a new version with no idea what had
happened to them.

Now the first launch after an update opens a **What's new** panel with that version's
release notes. It appears once, then never again. The notes are saved at download time,
so it works with **no network** — and a brand-new user isn't greeted with a changelog
they have no context for.

### Fixed
- **Numbers looked wobbly.** Candara, Corbel and Constantia — the faces behind Delirium,
  Venom, Twilight and Ossuary — default to **old-style figures**: digits of differing
  heights that dip below the baseline like lowercase letters. Every number in the app
  (floors, prices, item levels) came out uneven on those themes. Lining figures are now
  forced on every theme.
- The release-notes panel rendered markdown badly: raw `*asterisks*` instead of italics,
  and uneven gaps because the source newlines were being printed on top of the
  paragraphs. It now renders properly, on one consistent rhythm.

## [v4.23.0] — 2026-07-13 — Exceptional bases: item level 79 is reachable now

The **Minimum item level** was hard-clamped to **80–82**, so you simply could not ask
for 79 — the box refused it.

That was wrong. An **ilvl-79 base can still roll the extra rune socket**, and those are
the ones worth crafting: a **79 Sacred Focus with two sockets goes for ~34 div**. The
clamp was throwing them on the floor.

The floor now goes down to **79**. (82 is still the default and still the max.)

## [v4.22.1] — 2026-07-13 — The floor "reset itself" to a huge number

Set the unique floor to **Chaos 1**, restart, and it came back as **60.57176 EXALT**,
spilling out of the box.

**Your floor was never wrong.** Floors are stored in exalt, and 1 Chaos really is
~60.57 ex — the bot was picking up exactly what you asked for. What broke was the
*display*: the app saved the number but forgot the **unit**, so it re-showed your chaos
floor as raw, unrounded exalt. It looked like the setting had been thrown away.

The unit is now saved alongside the floor, and the value is rounded. Set **Chaos 1**,
and tomorrow it still says **Chaos 1**.

(This release also carries v4.22.0, whose build failed to publish.)

## [v4.22.0] — 2026-07-13 — Minimize to tray is gone

It broke self-update. With tray mode on, closing the window didn't quit the app — it
hid it, and the process stayed alive **holding the `.exe` open**, so the new version
could never be swapped in and you were quietly relaunched into the old one.

It was also earning nothing. The setting existed "so auto-regenerate keeps running in
the background" — but **there is no auto-regenerate feature**. It was off by default,
yet the tray thread started on every launch regardless.

Closing the window now simply exits.

**The exe got smaller too.** The tray was the only thing using **pystray** and
**Pillow**, and Pillow is a heavy library. Both are gone — fewer moving parts, a
lighter download, and one less thing for antivirus to squint at.

## [v4.21.3] — 2026-07-13 — Update: it kept relaunching the OLD version

The crash is gone, but the update quietly did nothing: it downloaded the new exe,
closed, and then started **the version you updated from**.

**Minimize to tray was eating the exit.** With that setting on, closing the window
doesn't quit the app — it hides it and *cancels* the close, so auto-regenerate can keep
running. That is exactly right for a normal close, and exactly wrong for an update: the
process stayed alive in the tray, still holding the `.exe` open, so the swap could never
land. The helper waited, gave up, and relaunched the only exe there was — the old one.

An update now performs a real exit, whatever the tray setting says.

## [v4.21.2] — 2026-07-13 — Update: wait for the old exe to actually let go

Hardening on top of v4.21.1. A one-file `.exe` is really **two** processes — the
bootloader that unpacks it, and the app itself. The updater only knew the *app's*
process id, but the **bootloader outlives it**, still holding the `.exe` open while it
cleans up its temp folder. The helper could therefore start overwriting the exe inside
that window.

Windows lets you rename a running exe but never overwrite one, so the swap itself is
the only lock test worth trusting: the helper now **retries the swap until it succeeds**
(up to two minutes), and restores your previous version if it never does. You are never
left without a working app.

## [v4.21.1] — 2026-07-13 — Fixed: "Update" crashed the new copy on launch

A user pressed **Install update** and the app came back with an unhandled exception
instead of starting:

> `FileNotFoundError: [Errno 2] No such file or directory:`
> `'C:\Users\...\Temp\_MEI599002\base_library.zip'`

**Our bug, not their machine.** The app ships as a one-file `.exe`, which unpacks
itself into `%TEMP%\_MEIxxxxxx` at launch and advertises that folder in an environment
variable. The update helper we spawned **inherited that variable** — so when it
relaunched the *new* exe, the new copy assumed it was a child of the old one, **skipped
unpacking itself**, and tried to read from a folder the dying old process had already
deleted.

The helper now clears those variables, so the new copy unpacks itself properly.

**If this hit you:** the swap itself worked — your exe is already the new version.
Just **double-click it again** and it will start normally. (A `.bak` of the previous
version sits next to it either way.)

## [v4.21.0] — 2026-07-13 — Every theme gets its own voice, and Item Check grows up

### Themes are no longer just a colour swap
Each of the nine themes now carries its **own body face, heading face and tab style** —
so switching theme changes the *character* of the app, not only its accent:

- **Ossuary** — bookish serif, Marcellus headings, sharp uppercase tabs. An archive.
- **Abyss** — monospace headings, tight uppercase tabs. A deep-sea instrument panel.
- **Void** — Palatino headings, wide-tracked uppercase tabs. Occult.
- **Delirium** — soft Candara throughout, rounded tabs. Dreamlike.
- **Umbral** — stark sans, brutal 2px tabs, hard tracking. Cold and minimal.
- **Blight** — heavy mono headings, hazard-tape tabs.
- **Venom** — friendly humanist face, pill tabs. **Twilight** — warm serif.
- **Relic** stays exactly as it was: the brass workbench.

**Every face is one Windows already ships.** Nothing is downloaded and nothing is
embedded — the lag in the reverted polish pass came from base64-embedding a *variable*
body font, which WebView2 re-interpolated on every glyph under `body{zoom:1.1}`. These
cost nothing.

### Item Check
- **Click the `.ipd` line in a verdict** to jump straight to that rule in Preview, with
  the line flashed. Every preview line now carries its id, not just the validation ones.
- Rules are matched by **identity, not the whole line** — the trailing `// ExValue = …`
  comment holds the price at generate time, so it drifts with the market; matching on it
  missed the rule on any pickit older than today's prices.
- **✨ Try an example** hands back a random **unique, rare or fractured** item, so a few
  presses show all three verdicts. Uniques and their live price come from poe.ninja,
  bases from the game's own base list, and mods are real mod text from our verified
  fracture targets, with the stated range collapsed to a single roll the way a real item
  reads. The rare and fractured examples need no league and no network.
- **Prices now read in exalt, divine and chaos.** A unit is dropped when it would round
  to noise, so a 0.12 ex unique doesn't claim "0.00 div" — and `2483040.00 ex` now
  prints as **2,483,040**.

## [v4.20.0] — 2026-07-13 — Item Check: "why did my bot walk past that?"

Nothing in the app could answer the two questions everybody actually asks — *why did
it leave that behind?* and *why is my stash full of junk?* Preview showed you the
file; History showed you counts. Neither told you what your pickit does to **one
specific item**.

**New 🔍 Item Check tab.** Hover an item in game, press **Ctrl+C**, paste it in. You
get a straight answer — **Picked up**, **Ignored**, or **Depends on the rolls** — the
rule that decided it, and *why*:

> ❌ **Ignored** — worth **6.20 ex**, but your item floor is **8 ex**; it misses by
> **1.80 ex**. 🔧 *Lower the item floor to 6.2 ex or less and it gets taken.*

- **The verdict is not a simulation.** For priced items it runs the *same* assembly
  that writes your `.ipd` and reports whether a rule for that item really comes out
  of it — then shows you **the actual line**. If this tab and the file ever
  disagreed, the file would be the thing that's wrong.
- It tells you *which* reason applies, and they are not the same: cleared your floor,
  **always-take list**, or **a whole category that ignores the floor**. (Currency is
  pick-all — that's why the bot grabs 0.05 ex Scrolls of Wisdom no matter what your
  floor says. Now you can see that instead of guessing.)
- **Rare gear** gives a definitive *no* when no recipe covers the base or the slot is
  off. When the base *is* covered and the slot is on, it says **"depends on the
  rolls"** and shows the scored stats and the threshold — because the bot does that
  maths in-game from the real mods, and inventing a number here would be a lie.
- **Fracture** only speaks up for an actually-fractured item, instead of on every wand.

### Fixed
- **Item level was never parsed.** The old simulator stopped reading at the first
  `--------`, but PoE2 puts `Item Level:` in a *later* block — so every ilvl check
  silently ran against `None`.
- The old **Test Item Simulator** (buried at the bottom of Preview, and unable to
  answer for uniques, currency or rares — the three things people ask about) is gone,
  replaced by this.

## [v4.19.1] — 2026-07-13 — The side panel, cleaned up

The rail was stacking a **fractal-noise SVG, vertical pinstripes, a gold gradient
and inset shadows** — all behind the text. The texture was fighting the labels and
made the whole panel read muddy. It's now one clean surface with a single hairline.

- Nav labels were **Marcellus serif at 14px with 1px letter-spacing and a
  drop-shadow**, which blurs at that size. Now a crisp sans. (Marcellus stays where
  it belongs — the big page headings.)
- A little more air between items.
- **Hover** nudges the item 2px right; the **active tab** gets a soft brass glow so
  the current page reads as *lit*, not just outlined. Both are single-element
  transforms — no repeat of the whole-app transition that made theme switching
  stutter.

## [v4.19.0] — 2026-07-13 — Nine themes, and a theme picker that tells you what they are

### Added — six new themes
The switcher used to be a row of emoji, which told you nothing — nobody can tell what
🌑 or 🌊 means. It's now a **named picker** at the bottom of the sidebar, under a
**THEME** label. It shows the name of the theme you're on plus a dot in its accent
colour, and opens into a list where every theme shows its **colour, name, a one-line
description, and a ✓ on the active one**.

| Theme | | |
|---|---|---|
| 🏺 **Relic** | gold & brass | the default |
| 🧪 **Venom** | emerald | matches the mascot |
| 🔮 **Void** | arcane violet | |
| 🦴 **Ossuary** | bone & ash | **no hue at all** — the warm monochrome |
| 🌸 **Delirium** | pale rose fog | an accent that whispers |
| 🌑 **Umbral** | silver on true black | the cold monochrome |
| 🌊 **Abyss** | bioluminescent teal | a glow, not a colour |
| 🌗 **Twilight** | peach on navy | the only warm accent on a cool ground |
| ☢ **Blight** | toxic chartreuse | the sickly green, vs Venom's clean one |

These aren't nine tints of the same idea — Ossuary and Umbral are the *same* colourless
concept done warm and cold, and Twilight is the only one that puts a warm accent on a
cool ground.

### Fixed — theme switching stuttered the whole app
Switching a theme applied a transition to **every element on the page** (`html.theming *`)
for 350ms. With nine themes you'll be flicking through them, and that rule made the whole
UI stutter each time. Removed — switches are now instant.

### Removed
**Ember**, **Sanguine** and **Vellum** (a light theme) were tried and cut. If you're
saved on any removed theme, the app puts you back on **Relic** rather than leaving you
on a theme with no colours.

## [v4.18.3] — 2026-07-13 — Ember theme dropped

The molten-orange **Ember** theme didn't look good next to the others and has been
removed. Three themes remain: 🏺 **Relic** (gold, default) · 🧪 **Venom** (emerald,
matches the mascot) · 🔮 **Void** (arcane violet).

If you were using Ember, the app puts you back on **Relic** rather than leaving you
on a theme that no longer has any colours.

## [v4.18.2] — 2026-07-13 — Chase loosened again (owner field feedback)

**Chase** still wanted 120 ex for a unique, which was more than it needed to be. It
now stops for **20 ex currency & items / 50 ex uniques** — strict enough to skip the
noise, loose enough to actually catch the money drops.

Final ladder:

| Preset | Currency & items | Uniques |
|---|---|---|
| 🧲 **Vacuum** | 1 ex | 1 ex |
| ⚖️ **Balanced** | 2 ex | 6 ex |
| 💎 **Strict** | 8 ex | 25 ex |
| 👑 **Chase** | 20 ex | 50 ex |
| 💰 **Currency only** | 1 ex | — |

## [v4.18.1] — 2026-07-13 — Preset floors loosened

The v4.18.0 presets were too stingy — **Chase** demanded a full Divine (500 ex) for a
unique, so it barely picked anything up. Every floor is now roughly **3–4× more
generous**, so each preset keeps what it claims to keep.

| Preset | Currency & items | Uniques | was |
|---|---|---|---|
| 🧲 **Vacuum** | 1 ex | 1 ex | unchanged |
| ⚖️ **Balanced** | **2 ex** | **6 ex** | 5 / 15 |
| 💎 **Strict** | **8 ex** | **25 ex** | 25 / 75 |
| 👑 **Chase** | **30 ex** | **120 ex** | 100 / 500 |
| 💰 **Currency only** | 1 ex | — | unchanged |

Balanced now only skips actual vendor trash, and Chase (~¼ Divine on uniques) still
catches the genuinely valuable drops instead of almost nothing.

The tests no longer hardcode these numbers — they read them from the preset
definitions — plus a new guard that a stricter preset can never end up with a
*lower* floor than a looser one, so the strictness meter can't start lying.

## [v4.18.0] — 2026-07-13 — Presets: pick how greedy the bot should be

### Added — ready-made presets
The Generate tab opens with a **Quick start** row. Five presets, each with a
strictness meter and a plain-language explanation of *what it picks up and what it
costs you*. Hover to read it, click to apply — it sets every floor and switch at once.

| Preset | Currency & items | Uniques | |
|---|---|---|---|
| 🧲 **Vacuum** | 1 ex | 1 ex | Anything with a price. League start. |
| ⚖️ **Balanced** | 5 ex | 15 ex | Skips junk, keeps what sells. |
| 💎 **Strict** | 25 ex | 75 ex | Only drops worth the walk. |
| 👑 **Chase** | 100 ex | 500 ex | Roughly a Divine and up. Bases off. |
| 💰 **Currency only** | 1 ex | — | No uniques, no rare gear, no bases. |

Floors are calibrated against a ~500 ex Divine, so "Chase" genuinely means *a divine
and up* — a real answer to the adaptive floor handing you `≥ 1 ex` at "keep top 80%".

Hand-edit any floor and the preset highlight clears itself: the app never claims a
preset is active once its numbers no longer match.

### Added — four themes
🏺 **Relic** (gold, default) · 🧪 **Venom** (emerald — matches the mascot) ·
🔮 **Void** (arcane violet) · 🔥 **Ember** (molten orange). The old Frost/Blood are
retired. Switching now **cross-fades** instead of hard-flipping, and buttons press
down when clicked.

### Changed
- **Top picks now lead with Divine**, then Chaos, then Exalt (was Exalt first).
- **Sidebar is clean** — the rule-count badges (`1,126`, `18`) are gone.
- **Settings → In-game filter** is expanded by default instead of collapsed.
- Generate tab reordered: league → preset → fine-tune → generate.

## [v4.17.3] — 2026-07-12 — The mascot is in the app itself

### Changed
- The sidebar now shows the **mascot logo** instead of a plain gold "E" tile. The
  transparent cutout is embedded straight into the single-file UI (so it still
  works offline), and the gold gradient box is gone — the character sits clean.

## [v4.17.2] — 2026-07-12 — Transparent logo, no black box

### Changed
- **The app logo no longer sits on a black background.** The mascot is now on a
  transparent background everywhere it appears — the website logo, the app icon
  `.png`, and the `.ico` used for the window and taskbar. Cut with an ML matting
  pass, so the character's own dark armour and cape are kept, not keyed out with
  the background.

## [v4.17.1] — 2026-07-12 — Item icons sit clean

### Fixed
- **Item icons no longer sit on a dark box.** The Economy list and the
  top-valued-items table painted a `--bg3` background + border behind every icon;
  the transparent art now sits directly on the page.
- **Website FAQ:** fixed a missing space in the *".ipd vs .filter"* question — mono
  chips inside a flex `<summary>` had collapsed the whitespace, so it read
  *".ipdvs"*.

## [v4.17.0] — 2026-07-12 — The app finds your bot folder for you

### Added — auto-detect the Exiled Bot pickit folder
New users had to browse to `...\ExiledBot2\Configuration\default\Pickit` by hand
before any loot reached the bot. Now the app looks for it.

- **On first launch** (no bot folder set yet), the app scans the usual install
  spots — Desktop, Downloads, Documents, your home folder, Program Files, and the
  drive roots — for an Exiled Bot install, and if it finds one it **sets the folder
  and turns Auto-copy on automatically.** The setup banner turns into
  *"Found your Exiled Bot and connected it."*
- **Settings → Auto-detect** button runs the same search any time.
- A folder only counts as a real bot install when a **`pickit.ini` sits beside the
  `Pickit` folder** — the signature of an actual Exiled Bot — so it won't latch
  onto a random lookalike directory.

It does **not** touch `active_profile` — connecting the file is automatic, but which
file the bot reads is still yours to confirm (Settings shows it and offers **Fix it**).

## [v4.16.0] — 2026-07-12 — Headless `--cli` generate now writes the full pickit

### Fixed — the `--cli` path was silently thinner than the app
A pre-ship audit found the headless `python -m exilebot_pickit --cli` generate
emitted rare-gear recipes but **none of the other endgame sections the GUI writes**:
Fracture bases, Craft bases, Exotic bases, and the Magic & Rare flask rules were
all missing. Anyone scripting a pickit off the CLI got a partial file with no
warning.

The CLI now emits the exact same sections, in the same order, a default GUI
generate does — everything on (the headless path has no per-item/per-slot config).
That's ~600 extra rules per run. Two regression tests now assert every section
builder stays wired into `main()` and that each produces content at its defaults,
so the headless path can't silently lose a section again.

The GUI generate was never affected.

## [v4.15.0] — 2026-07-12 — Per-slot rare-gear switches (and the master switch was invisible)

### Fixed — the rare-gear master switch never rendered
`class="sw"` was **not a CSS class**. It has no rules. Every working switch in the
app uses `.switch`. So the master *"Rare-gear rules in your pickit"* toggle was an
unstyled, zero-height div: **present in the DOM, invisible on screen, impossible
to click — in every release since v4.11.0.**

Nobody could turn rare gear off. Caught by the owner in a screenshot, not by any
of the automated gates, because those checked that the *code path* worked and
never checked that a human could *see* the control.

**New gate:** the pre-ship audit now flags any class used in the markup that has
no CSS rule — the exact signature of an invisible control.

### Added — per-slot on/off
Every rare-gear slot now has its own switch (*"Include Sceptre in your pickit"*),
so you can drop the slots you don't care about and keep the rest. The sidebar
shows `off` against a disabled slot, and the card greys out. Toggling is instant
and persists; regenerate to apply.

Magic & Rare was the **only** section with no per-item control — Economy has
per-item, Fracture per-class, Chance/Craft/Exceptional per-base. Now it has
per-slot, plus the master switch above it.

## [v4.14.0] — 2026-07-12 — Settings and Debug redesigned: the app checks, instead of implying

Both tabs used to *imply* things were fine. Now they go and look.

### Settings — verifies the bot connection instead of assuming it
- **The bot-connection card now reads the bot's own `pickit.ini`** and tells you
  the truth:
  - ✓ *"Connected — your bot reads poe2_pickit.ipd, and every Generate deploys
    it there."*
  - ⚠ *"The bot is IGNORING everything you generate — it's reading
    'poe-ninja-20260711-131901.ipd', but you generate 'poe2_pickit.ipd'."*

  The old card showed a folder and a toggle and let you believe you were done.
  It had no idea whether the bot would actually read your file. **It didn't for
  the owner — for a day.**
- **A "Fix it for me" button** rewrites the bot's `active_profile` (backing the
  file up first) when they don't match.
- **Renaming your output file re-checks immediately** — that's the same trap by
  another door, and the app now catches it the second you do it.
- **Redesigned around the app's own sidebar rail** (as used by Craft / Fracture /
  Magic & Rare): sections instead of a wall of cards, and **the rail carries live
  status** — a broken bot connection is visible the instant you open Settings,
  without clicking anything. Advanced settings (the in-game loot filter, which
  bot users are told to leave off) get their own group instead of prime position.

### Debug — health first, tools second
- **Four tiles populate on open**: errors logged, poe.ninja, cached payloads,
  game data. The errors tile is **coloured by recency** — red if any happened in
  the last hour (live), amber if they're historical, green if clean.
- **Errors are counted and grouped**, not dumped as raw text:
  `43 save_config (last 16:14) · 41 load_config (last 16:31)`, with a plain-words
  verdict on whether to worry.

  This is not academic: **318 config errors sat in that log for a day** and were
  only found by grepping the file, because nothing counted them. This tab would
  have opened with a red tile.
- All ten tools unchanged.

## [v4.13.0] — 2026-07-12 — In-app setup guide (and the trap it exists to prevent)

New **📖 Setup guide** tab. Four steps to go from a fresh download to a bot that's
actually reading your pickit — plus the one thing nobody guesses.

### The trap
Connecting the bot takes **three** actions, not two. Everybody does the first two:

1. Settings → point at the bot's Pickit folder
2. Settings → Auto-copy → ON
3. **Open the bot's `Configuration\default\pickit.ini` and set
   `active_profile=poe2_pickit`** ← this one

Skip step 3 and the bot only ever loads the single `.ipd` named by
`active_profile`. Auto-copy still reports success, the file really does land in
the folder — and **the bot carries on reading whatever old pickit it was already
on.** Nothing looks broken and nothing you generate is ever used. The owner's own
bot had been running a pickit from the previous day.

### Added
- **Setup guide tab** (System group): the four steps, with step 3 broken out and
  explained; what the two value floors actually gate (and that rare gear is
  *scored*, not priced, so no floor touches it); what every tab is for; and a
  "the bot seems to be ignoring good loot" checklist — regenerate → check
  `active_profile` → run the Game data health check → check your floors.
- **First-run nudge** on the Generate tab when no bot folder is set: *"Your bot
  isn't connected yet — generating writes a pickit, but nothing will reach Exiled
  Bot until you set it up."* It clears itself as soon as the folder is chosen.

## [v4.12.4] — 2026-07-12 — Concurrent saves were corrupting your settings file

The Debug log told on it: **318 `load_config` failures and 107 `save_config`
failures in a single day**, still happening minutes before this fix.

`save_config` wrote every save to one shared `config.json.tmp`. When two savers
ran at once — the UI thread and the generate worker, or a second copy of the app —
the second **truncated the first's half-written JSON**, and whichever finished
first atomically moved that garbage into place. `os.replace` being atomic never
helped: the file it moved was *already corrupt*.

**Every one of those 318 read failures silently dropped the app onto default
settings.** A save landing in that window would have wiped your league, profiles,
run history and every item toggle. Nothing was lost this time — that was luck.

### Fixed
- **Each save now writes its own temp file** (`tempfile.mkstemp`), so savers can
  no longer clobber each other. An in-process lock serialises the UI thread and
  the generate worker; the unique temp name is what protects against a second
  process. The write is `fsync`'d before the swap, and temp files are always
  cleaned up.
- **`load_config` retries once** before declaring the config corrupt, so a save
  landing at the same instant can never again cost you your settings.
- Regression test: 4 threads × 25 saves against 2 readers must produce **zero**
  corrupt reads. It catches the old code (20 corruptions) and passes the new.

## [v4.12.3] — 2026-07-12 — A stale cache was overriding shipped data fixes

**Shipping a game-data fix did nothing for up to 6 hours.** The remote-data disk
cache was keyed only on a timer, so on launch the app applied the *cached* game
data over its own newer bundled lists — and the cache won.

Caught the hard way: right after v4.12.1 removed Hallowed Sceptre and Dark Staff
(bases that don't drop), a freshly generated pickit **still contained 22 rules
for them**. The cache, written before the fix, put both straight back. The
validator flagged it only because it checks against the bundled data — that
mismatch is the one thing that made this visible at all.

### Fixed
- **The cache is now stamped with the app version, and a cache written by a
  different build is ignored** (forcing an immediate refetch). A new build always
  ships game data at least as new as an older build's cache, so on a version
  change the bundled data is the safe starting point. Offline launches on the
  *same* version still use the cache exactly as before.
- Regression test added.

If you updated and generated in the last few hours, **regenerate** — your pickit
may contain rules for the two dead bases.

## [v4.12.2] — 2026-07-12 — Settings audit: one dead knob removed

Audited every setting against the config, the API allowlist and the UI.
**Everything checks out** — all 28 config keys are accounted for, every
user-facing setting has a working control, and no label lies about what it does
(the "Gear floor" mislabel in v4.11.6 was the last of those).

### Removed
- **`confirm_overwrite_secs`** — a leftover from the deleted Tk UI. It sat in the
  config and was settable through the API, but **nothing read it**: a knob that
  did nothing. Gone from the defaults, the settable allowlist and the info
  payload.

## [v4.12.1] — 2026-07-12 — Two dead bases removed; the checker was too trusting

**Hallowed Sceptre** and **Dark Staff** don't drop. They sit in the game's item
table but no longer appear in the game — the owner searched in-game and found
neither. Every rule naming them was picking up nothing.

### Fixed
- **Removed both bases** from the rare-gear recipes, the base-type lists, and
  `game_data.json` (which the app pulls at launch — leaving it stale would have
  put them straight back). Replacements are the highest bases that actually drop:
  - *Sceptre* — Wrath (49), Shrine (26), **Omen (16)**
  - *Staff* — Permafrost (75), **Reflecting (70)**, Ravenous (65)
- **The health check was too trusting and said this was fine.** It treated "the
  name exists in the game's item table" as proof a base is real. It isn't: the
  table keeps legacy definitions and even `[DNT]` dev placeholders
  (`[DNT] Driftwood Oar`). A base must now pass **both** tests — the name exists
  **and** NeverSink lists it as dropping — and failing the second is a **critical**
  finding, not the shrug it used to be.

  This is exactly the check that would have caught these two, and it excused them
  instead.

## [v4.12.0] — 2026-07-12 — Game-data health check, in the app

PoE2 renames stats and removes bases every patch. When it does, your rules still
*look* correct but match **nothing** — the bot silently walks past loot, with no
error anywhere. Nine rules were dead exactly this way (the three Evasion fracture
rules had never worked, not once). It is the only failure in this app that is
completely invisible.

### Added
- **Game data health** (Settings). Compares every stat id, weight and base name
  your rules depend on against the game's own mod and item tables, and tells you
  in plain words:
  - *"✓ Your rules match the current patch"*, or
  - *"⚠ 3 rules may be picking up nothing"* — naming each one and what uses it.

  It **runs automatically at launch** (in the background, ~9 MB cached for 12
  hours) and puts a **warning banner on the Generate tab** if anything critical
  turns up. It only ever reports — it never edits your data. A failed fetch falls
  back to the cached copy and never blocks a launch.

  The engine moved into the app (`data/game_data_check`) so it ships in the
  `.exe`; `tools/check_game_data.py` is now a thin CLI over the same code.

- **Preview staleness banner.** Preview renders your *last generated* pickit, and
  quietly showing a 14-hour-old file from a previous version reads as a bug — it
  did to the owner, who wrote the spec. It now says so:
  - *"⚠ This preview was generated by v4.11.5 — you're now on v4.12.0. It does
    not include your current rules. Press ⚡ Generate to rebuild it."*
  - or, for an old-but-current-version run, *"Showing your last run from 3 hours
    ago — regenerate to apply any setting changes."*

## [v4.11.7] — 2026-07-12 — One Magic & Rare section, not two

### Fixed
- **The rare-gear rules now live inside the Magic & Rare section** instead of a
  separate one. Both are managed from the same Magic & Rare tab, so the Preview
  sidebar showing a 2-rule "MAGIC & RARE" next to a 51-rule
  "RARE GEAR — WEIGHTED…" looked broken. It's now one **MAGIC & RARE** section
  with all **53** rules (2 flasks + 51 rare-gear), which is what the code
  originally intended. The per-slot sub-headers inside are unchanged.
- The old section title was also long enough to be **truncated** in the sidebar.
- **Long section names now show in full on hover** (title tooltip), so anything
  clipped at 20 characters — e.g. "REGULAR TABLETS (ALL…" — is still readable.

## [v4.11.6] — 2026-07-12 — The "Gear floor" was actually the currency floor

### Fixed
- **Renamed "Gear floor" → "Currency & items floor".** The label was wrong and
  actively misleading. That slider does not gate rare gear at all — it gates
  **currency, essences, runes, fragments, omens, delirium, catalysts, abyss,
  soul cores, idols, uncut gems, support gems, expedition and waystones**
  (everything that is not a unique). Rare-gear rules are *scored* (WeightedSum),
  not priced, so no value floor has ever touched them.

  This wasn't cosmetic: with the slider at 30 Ex — a reasonable number if you
  believe it only affects gear — a real run silently commented out **96 runes,
  70 essences, 24 idols, 23 uncut gems and 21 delirium items**. Core currency
  (Divine/Exalted/Mirror) is always-pick and was never at risk.

  The generated `.ipd` header already described it correctly
  (`Threshold: N ex (currency/items) | N ex (unique gear)`) — the UI was the
  odd one out.
- The **Unique floor** description now names what it covers (unique weapons,
  armours, accessories, flasks, charms, jewels, relics).

## [v4.11.5] — 2026-07-12 — Whitelist the new ring bases (latent gap)

### Fixed
- The five ring bases added in v4.11.4 — **Biostatic**, **Tenebrous**,
  **Penumbra**, **Gloam** and **Dusk** — were missing from
  `VALID_EQUIPMENT_BASES`, the validator's base-name whitelist. Nothing broke
  today, because rare and fracture rules carry no quality/sockets gate and the
  validator skips the base check for those — but the gap would have surfaced the
  moment a gate was added. Now whitelisted.
- **New guard test** (`test_every_base_we_name_is_in_the_validator_whitelist`):
  every base named by a rare-gear recipe or a Fracture base override must be in
  the whitelist, so a typo or a new base can't slip through silently again.

## [v4.11.4] — 2026-07-12 — Rings get fracture targets

Rings were the last big empty slot in the Fracture tab. Researched the full ring
affix pool from the game's mod database — **34 stats can naturally roll on a
ring, and every one of them exists in the bot's ModsList**, so there was never a
technical blocker; nobody had built the targets.

### Added
- **Three ring fracture targets** (36 rules):
  - **Resistance** (S) — resistance is the *highest-level affix a ring can roll*
    (lvl 82), and rings are the game's main resistance slot. Chaos res (lvl 81)
    is the scarcest defence in the game.
  - **Added attack damage** (S) — rings roll a **full tier above gloves**
    (Lightning 60-71 vs the glove cap of 48-59), making ring the best flat
    added-damage slot in the game.
  - **Item Rarity** (A+) — the MF market; rarity is worn twice.
- **Six ring bases**, chosen by implicit rather than item level:
  **Biostatic** (+1% to all *maximum* resistances — the best ring implicit in the
  game), **Gold** (rarity), and the four **modifier-count rings** —
  **Tenebrous** (−2 prefix/+2 suffix), **Penumbra** (+2/−2), **Gloam** (−1/+1),
  **Dusk** (+1/−1). Those four bias which affix *type* the ring can carry, which
  is exactly what you want when fracturing for one specific mod: resistances are
  suffixes, added damage and rarity are prefixes.

### Changed
- **Rare Ring recipe: Amethyst → Biostatic.** Amethyst is an ilvl-20 base whose
  +7-13% chaos-res implicit is strictly worse than the chaos-res *suffix* the
  recipe already scores (24-27%). Biostatic is the highest ring base (ilvl 52)
  and grants max resistances.
- Attributes stay excluded from rings (owner rule); Life, accuracy, cast speed,
  leech and regen are filler in this slot and are not fracture targets.

## [v4.11.3] — 2026-07-12 — Jewels and Charms dropped from Fracture

### Changed
- **Jewels and Charms are gone from the Fracture tab.** They had no fracture
  targets and never will (owner call) — they only sat there as empty rows.
  The tab now lists 19 item classes instead of 21. A test bans them from
  creeping back in.
- Unaffected: **unique Jewels and Charms still price normally** in the Economy
  tab. This only removes them as fracture targets.

## [v4.11.2] — 2026-07-12 — Four dead fracture rules fixed (evasion, elemental)

A new game-data checker (`tools/check_game_data.py`) compares our stat ids,
weights and base names against the game's own mod and item tables. On its first
run it found four Fracture rules that could never match anything.

### Fixed
- **The three Evasion fracture rules** (body, helmet, boots) used the stat id
  `evasion_rating`, which **no craftable affix in the game grants**. Flat Evasion
  is `local_base_evasion_rating` — the mod that rolls the exact 262-300 those
  rules quote. Evasion was always in the game; our id for it was wrong, so the
  rules silently matched nothing. Same renamed-id family as the body-Spirit fix.
- **The elemental-damage fracture rule** used `elemental_damage_+%`; the only
  craftable elemental affix is `elemental_damage_with_attack_skills_+%` (which
  the rare-gear weapon recipes already scored correctly).

### Added
- **`tools/check_game_data.py`** — fetches the live GGPK mod dump and item table
  and flags renamed/removed stat ids, weights that disagree with their documented
  T1 max-roll, and base names that no longer exist. It reports for human review
  and never edits data.

### Verified
- All 67 engine stat ids now exist as craftable affixes; all 188 rare-gear
  weights match their documented rolls; all 53 base names still exist in the game.

## [v4.11.1] — 2026-07-12 — Copy buttons on the Magic & Rare tab

Quality-of-life: get the rare-gear rules out of the app and into your pickit
(or a chat) without hand-selecting text.

### Added
- **Copy stats** on each slot card — copies the scored-stat list (label,
  weight, bot stat id) as tab-separated rows, ready to paste into a sheet.
- **Copy rules** on each slot card — copies that slot's exact `.ipd` rule lines.
- **Copy all rules** in the tab header — grabs all 51 rare-gear rules at once,
  each slot under its own header, in the same order the pickit writes them.

## [v4.11.0] — 2026-07-12 — Rare gear goes LIVE: all 17 slots, in every pickit

The rare-gear WeightedSum recipes are done and **written into every generated
pickit**. All 17 gear slots — armour, jewellery, off-hand and every weapon —
now score rare drops by what actually sells, so the bot keeps the rares worth
picking up and leaves the vendor trash on the floor.

### Added
- **Rare gear in generated pickits.** The full 17-slot recipe set (Body Armour,
  Helmet, Gloves, Boots, Amulet, Ring, Belt, Focus, Quiver, Bow, Crossbow,
  Quarterstaff, Spear, Mace, Sceptre, Wand, Staff) is written into every `.ipd` —
  51 rules, three bases a slot. Each rule keeps a rare only if it clears a
  **WeightedSum** of the stats that matter for that slot (threshold 250 ≈ 2.5
  perfect rolls).
- **Master on/off switch** at the top of the Magic & Rare tab — turn the whole
  rare-gear set off and regenerate to get a pickit without it.
- **Headless `--cli` mode** now writes the rare-gear section too.
- **LIVE badges** on every slot card, replacing the draft marker.

### Recipes
- Every slot was built from its own poe.ninja ladder meta and the game's mod
  database (2026-07-12), not cloned from a template. Weapons score weapon-local
  **crit chance** (percent scale) alongside crit multiplier, added damage, skill
  levels and the "Surpassing" +1-projectile chase; the wand's **+4 to all spell
  skills** and the staff's **+5–6** are in. All 63 scored stat ids are verified
  present in the bot's ModsList.

### Fixed
- Five renamed fracture stat ids that silently never matched — projectile skill
  levels on bows/crossbows, +bolts, quiver bow-damage, and body flat-Spirit —
  now use the engine's real current ids.
- Amethyst Ring added to the base-type validator whitelist.

## [v4.10.0] — 2026-07-12 — Rare gear recipes: the armour set, in draft

The Magic & Rare tab starts showing its real content: per-slot **WeightedSum
recipes** for rare gear, built stat by stat and audited against the game's
own mod database and the live poe.ninja ladder meta.

### Added
- **Recipe cards in Magic & Rare.** Body Armour, Helmet, Gloves and Boots now
  show their full draft recipe: the WeightedSum threshold, minimum item tier,
  the exact bases (one rule per base), every scored stat with its weight and
  bot stat id, and the exact rule lines — ready to copy. Slots still being
  designed say so. Sidebar counts show which slots are drafted.
- **The four armour recipes themselves.** Each slot got its own recipe from
  what actually sells (poe.ninja Runes of Aldur ladder, 124k characters):
  - *Body Armour* — Life (the game's biggest roll, T1 214) + flat Spirit +
    4 resistances + the body-exclusive %ES tier.
  - *Helmet* — +2 Minion Skills (helmet-exclusive), Rarity, global crit,
    Life/res backbone.
  - *Gloves* — Attack Speed, +2 Melee Skills, Crit Damage Bonus, Rarity,
    Life/res backbone.
  - *Boots* — Movement Speed (30/35 dominate by design), Life, Rarity,
    full res + ES package.
  Every weight = 100 ÷ the stat's live T1 max-roll; every stat id verified in
  the bot's ModsList.

### Important
- **These recipes are DRAFT — they are NOT in generated pickits yet.** The
  jewellery, off-hand and weapon slots are still being built; the whole set
  ships into real pickit output together after a final review. Generated
  `.ipd` files are unchanged by this release.

## [v4.9.3] — 2026-07-12
### Fixed
- **Fracture "spirit body" rules could never match.** The "+57-61 to Spirit"
  body-armour target was mapped to `local_spirit_+%` — a SCEPTRE-only percent
  stat. Bodies roll FLAT Spirit (`base_spirit_from_equipment`, body/amulet
  only — confirmed in the game's mod database). The six emitted body-Spirit
  rules now use the right id and actually fire.

## [v4.9.2] — 2026-07-12 — Every Fracture target now emits real rules

### Fixed
- **The five remaining "unverified" Fracture targets are verified and wired.**
  PoE2 renamed the display text to "Critical Damage Bonus", but the engine
  kept the legacy stat ids — confirmed in the game's own mod database (GGPK
  dump, tier rolls match each target exactly) and re-checked against the
  bot's ModsList:
  - Staff *Critical Spell Damage Bonus* → `base_spell_critical_strike_multiplier_+` ≥ 53
  - Gloves *Critical Damage Bonus* → `base_critical_strike_multiplier_+` ≥ 30
  - Quiver *Critical Damage Bonus for Attack Damage* → `attack_critical_strike_multiplier_+` ≥ 30
  - Gloves *Adds Phys/Fire/Cold/Lightning to Attacks* → one rule with an
    OR-group of max-roll gates (≥ 18 / 33 / 25 / 48 — T2 minimums)
  - Belt *single-element Resistance* → one rule with an OR-group
    (elemental ≥ 36, chaos ≥ 20)
- The Fracture section now emits **441 rules, zero validation errors, zero
  placeholders** (was 411 rules plus 30 `UNVERIFIED_STAT_ID` example lines).

## [v4.9.1] — 2026-07-11
- **Floor sliders now drag up to 50** in every unit (Exalt / Chaos / Divine) —
  they were capped at 5, which made higher value floors impossible to reach by
  dragging. Typing a value still works exactly as before.

## [v4.9.0] — 2026-07-11 — History gets the Workbench treatment

The run-history page was rebuilt into a proper market-history view. Pure UI —
no engine changes, generated pickits are byte-identical.

### Redesigned
- **The run chart is a real chart now.** Gradient area fill, a dotted
  average line, the peak run marked with a diamond, and the latest value
  labeled right on the chart — no hover needed to know where you stand.
  Hovering snaps a crosshair to the nearest run with a richer tooltip:
  rules, ▲/▼ change vs the previous run, skipped, divine rate, top item.
- **Divine-rate sparkline** under the run chart — same timeline, its own
  scale. Watch "1 Div = X ex" drift across the league at a glance.
- **Tiles learned deltas.** "Last run rules" shows ▲ +58 / ▼ 12 vs the
  previous run in green/red; "peak rules" shows the date it happened.
- **The table tells you what moved.** New **Δ column** — a green `+335` /
  red `-5` pill per run vs the run before it — and friendly dates
  ("7 h ago"; the exact timestamp is on hover).

### Unchanged on purpose
- ↻ Re-run with these floors, Clear history, and the 50-run log all work
  exactly as before.

## [v4.8.0] — 2026-07-11 — Shortcuts, settings backup, one-click diagnostics

### Added
- **Keyboard shortcuts.** `Ctrl+1–9` switches tabs (Generate → Magic & Rare),
  `Ctrl+F` focuses the current tab's search box, `Ctrl+G` still generates.
- **Export / import settings (Settings).** Your whole setup — floors, toggles,
  profiles, exclusions — saved to one JSON file and restorable on any PC.
  Imports only accept known settings keys and apply instantly, no restart.
- **Copy diagnostics (Debug).** One click copies version, settings summary,
  cache state and the recent log — paste it when reporting a problem.

## [v4.7.0] — 2026-07-11 — Backup restore + new-league detection

### Added
- **Restore a backup (Settings).** The app already keeps rotating `.ipd`
  backups on every generate — now there's a list (date · size) with a
  one-click **Restore**. The pickit being replaced is itself backed up first,
  so a restore can never lose anything; `latest.ipd`, Preview, and (if
  auto-copy is on) your bot folder are all updated.
- **New-league banner (Generate).** When poe.ninja starts listing a league
  the app has never seen — league launch day — a banner offers a one-click
  **Switch**. Dismiss it and it stays dismissed.

---

## [v4.6.0] — 2026-07-11 — See what changed, redo what worked

Three quality-of-life features for the daily generate loop.

### Added
- **"🆕 Changed" filter in Preview.** After a generate, rules the run added are
  tinted green, a new filter chip shows only them, and items that dropped out
  of the pickit are listed struck-through — so you can see exactly how the
  market moved your pickit instead of reading a one-line summary.
- **"Re-run with these floors" in History.** Expand any past run and one click
  restores that run's exact value floors (switching Adaptive floors off so
  they stick) and generates again.
- **Auto-floor preview.** With Adaptive market floors OFF, changing "Keep top
  N%" now shows what the floors *would* be ("uniques ≥ 2.4 ex · everything
  else ≥ 0.8 ex") without applying anything — no more enabling it blind.

### Housekeeping
- Removed ~350 lines of dead code left from the frameless-window era (hidden
  title bar, resize handles, their JS and API endpoints) plus stale docs and
  an obsolete project skill. No behavior change.
- Website now shows the actual app (Generate-console screenshot) and the
  v4.5.0 ground-filtering feature.

---

## [v4.5.0] — 2026-07-11 — "Exile's Workbench" + smarter ground filtering

The look was rebuilt to the warmer **Workbench** design (aged brass & bone,
serif headings), and — more importantly — the pickit engine got real fixes
found by running the generated file in the actual bot.

### Pickit engine (the important part)
- **Item level now filters on the ground.** Base rules moved `[ItemLevel]`
  before the `#` — the bot reads game memory, so it knows a ground item's
  level before pickup (its own editor lists Item Level under BEFORE
  IDENTIFY). Low-level craft/exceptional bases are simply never picked up,
  instead of being hauled home, identified, and vendored.
  `[Type] == "Gold Ring" && [Rarity] == "Normal" && [ItemLevel] >= "75" # [StashItem] == "true"`
- **Fracture rules gate `[ItemTier] >= "4"`** before the `#`, so low-tier
  magic/rare bases stay on the ground too.
- **Fixed useless `>= "1"` thresholds** on ten fracture targets — the parser
  was reading the "1" out of tier tags like "T1 35–38%". Quiver crit is now
  ≥ 30, bow damage ≥ 43, sceptre spirit ≥ 56, and so on.
- **Added-lightning targets now gate on the maximum roll** (the minimum is 1
  on every tier, so it filtered nothing): quivers ≥ 48, one-hand weapons
  ≥ 157, two-hand ≥ 239 — verified live from Craft of Exile.
- **Duplicate rules deduped** (the sceptre skill-level pair emitted both
  ≥ 4 and ≥ 3 versions of the same rule).
- **"Aldur's Legacy" un-flagged** — it's a live Runes of Aldur league unique
  the pickit should (and does) grab; the old "deprecated" warning was bogus.
  Validation is now 100% clean.

### Redesigned — "Exile's Workbench"
- Aged **brass & bone palette** with Georgia serif headings (the approved
  Codex mockup), now the default and Relic theme; Frost/Blood retuned to
  match. Active nav tab is a thin brass left-border.
- **Generate is a "pickit recipe"**: each threshold is a labeled row with a
  plain-English description ("Exceptional base roll, 21–30%"), a big brass
  value, and a **drag-slider track** — the −/+ steppers are gone.
- **Last-run panel** with a status seal (◷ → ✓/✗ live), checklist and run
  stats; **market strip** (live league · divine rate · last-run moves ·
  refresh) under the console.
- **Top picks show real poe.ninja item art** instead of emoji, and each value
  reads in **exalt + divine + chaos**.
- Currency unit picker is a proper dark brass pill (no more white OS popup).

---

## [v4.4.0] — 2026-07-10 — "Exile's Ledger" UI overhaul

A complete visual redesign, built from an approved mockup. Every control and
element id was preserved — **no feature was removed**.

### Redesigned
- **Left rail navigation.** The old top tab-bar is now a 238px rail: brand
  sigil + version, three sections (Operate / Loot Rules / System) with all 11
  tabs always visible, live count badges (Preview / Economy / Fracture), a
  segmented theme switcher, and the Discord / Exiled Bot links pinned to the
  bottom.
- **Generate is now a console.** League + profile row, a "Build today's pickit"
  hero with a full-width Generate action, four **dial tiles** with −/+ steppers
  and fill tracks, and an output row.
- **Live "prices fetched X ago" indicator** in the top bar, so you can see at a
  glance how stale the economy data is.
- **LAST RUN checklist** (fetched → assembled → validated → written) with live
  values, plus KPI tiles (active / skipped / valid) that survive a restart by
  restoring from your newest history entry.
- **"Economy — top picks right now"** table under the console: the five most
  valuable items the run picked up, with their type.
- **New palette — obsidian ground, gold for value, steel for active state** —
  now the default theme. Frost and Blood were retuned to the same family; all
  three themes still work everywhere.
- The same design language was extended to **every remaining tab** — panels,
  section headers, and data tables (rounded item thumbs, monospace tabular
  values with a gold unit suffix, green `keep` / muted `skip` pills).

### Changed
- **Exceptional-base gates now state their real ranges.** Base quality is
  21–30% and base item level is 80–82 (that's what those bases actually roll).
  The dials clamp to those ranges, their fill tracks map across each dial's own
  range, and the Generate dials stay two-way synced with the Settings inputs.
  Configs holding an out-of-range legacy value are clamped on load.

### Fixed
- **History table columns never lined up with their headers.** A duplicate
  `.hrow` rule applied `display:flex` to a `<tr>`, breaking it out of table
  layout. (Pre-existing bug, not introduced by the redesign.)
- **The History chart used a hard-coded gold**, so its fill was the wrong colour
  under the Frost and Blood themes. It now follows the palette.
- Panels on Preview / Economy / Debug reclaim the ~65px of height the old top
  nav used to occupy.

---

## [v4.3.6] — 2026-07-10
- The window now **remembers its position** as well as its size, and reopens
  there — unless that spot is on a monitor you've since unplugged, in which
  case it re-centers.
- **Click any single rule line in Preview to copy just that rule** (text
  selection still works normally).
- New **"Bot folder"** button in Preview opens your configured Exiled Bot folder.

## [v4.3.5] — 2026-07-10
- Validation errors in Preview are now a **clickable list — click one to jump
  straight to that line** and flash it.
- New **"Open folder"** and **"Copy path"** buttons for the generated `.ipd`.

## [v4.3.4] — 2026-07-10
- **Fixed the multi-monitor freeze.** The window used a frameless custom title
  bar, which borderless WinForms windows mishandle — it would freeze or get
  stuck in the taskbar on secondary screens. It now uses a native OS window
  frame, so Windows owns minimize/restore/focus/multi-monitor behaviour.

## [v4.3.3] — 2026-07-10
- **Verified 33 Fracture stat ids** against the bot's own ModsList, taking the
  Fracture section from 94 to **417 emitted rules**. Five targets that have no
  clean single stat id remain honest placeholders rather than guesses.
- Set Per-Monitor-V2 DPI awareness (correct hygiene; it was not the cause of
  the freeze — see v4.3.4).

## [v4.3.2] — 2026-07-10
- Restructured `data/` so every module lives in its own folder (import paths
  unchanged).
- Added the `data/rare` package: the verified Rare stat menu as code, one file
  per section, every id validated against the bot's ModsList.

## [v4.3.1] — 2026-07-09
- Fracture examples now show the **real emitted rule** with its concrete
  threshold, instead of a `<value: …>` placeholder that the bot's validator
  rejected when pasted.

## [v4.3.0] — 2026-07-09
- **The loot filter now shows every item the bot acts on.** Items that were
  salvaged or stashed unidentified were previously hidden.

## [v4.2.9] — 2026-07-09
- Flasks moved from Fracture to the new **Magic & Rare** tab.

---

[v4.59.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.59.0
[v4.58.1]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.58.1
[v4.58.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.58.0
[v4.57.3]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.57.3
[v4.42.4]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.42.4
[v4.42.3]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.42.3
[v4.42.2]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.42.2
[v4.42.1]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.42.1
[v4.42.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.42.0
[v4.41.29]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.41.29
[v4.41.28]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.41.28
[v4.41.27]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.41.27
[v4.41.19]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.41.19
[v4.41.3]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.41.3
[v4.41.2]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.41.2
[v4.41.1]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.41.1
[v4.41.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.41.0
[v4.40.1]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.40.1
[v4.40.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.40.0
[v4.39.5]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.39.5
[v4.39.4]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.39.4
[v4.39.3]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.39.3
[v4.39.2]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.39.2
[v4.39.1]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.39.1
[v4.39.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.39.0
[v4.38.4]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.38.4
[v4.38.3]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.38.3
[v4.38.2]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.38.2
[v4.38.1]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.38.1
[v4.38.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.38.0
[v4.37.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.37.0
[v4.36.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.36.0
[v4.35.2]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.35.2
[v4.35.1]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.35.1
[v4.35.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.35.0
[v4.34.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.34.0
[v4.33.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.33.0
[v4.32.4]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.32.4
[v4.32.3]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.32.3
[v4.32.2]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.32.2
[v4.32.1]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.32.1
[v4.32.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.32.0
[v4.31.3]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.31.3
[v4.31.2]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.31.2
[v4.31.1]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.31.1
[v4.31.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.31.0
[v4.30.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.30.0
[v4.29.3]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.29.3
[v4.29.2]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.29.2
[v4.29.1]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.29.1
[v4.29.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.29.0
[v4.28.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.28.0
[v4.27.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.27.0
[v4.26.1]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.26.1
[v4.26.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.26.0
[v4.25.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.25.0
[v4.24.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.24.0
[v4.23.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.23.0
[v4.22.1]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.22.1
[v4.22.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.22.0
[v4.21.3]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.21.3
[v4.21.2]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.21.2
[v4.21.1]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.21.1
[v4.21.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.21.0
[v4.20.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.20.0
[v4.19.1]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.19.1
[v4.19.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.19.0
[v4.18.3]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.18.3
[v4.18.2]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.18.2
[v4.18.1]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.18.1
[v4.18.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.18.0
[v4.17.3]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.17.3
[v4.17.2]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.17.2
[v4.17.1]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.17.1
[v4.17.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.17.0
[v4.16.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.16.0
[v4.15.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.15.0
[v4.14.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.14.0
[v4.13.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.13.0
[v4.12.4]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.12.4
[v4.12.3]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.12.3
[v4.12.2]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.12.2
[v4.12.1]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.12.1
[v4.12.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.12.0
[v4.11.7]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.11.7
[v4.11.6]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.11.6
[v4.11.5]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.11.5
[v4.11.4]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.11.4
[v4.11.3]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.11.3
[v4.11.2]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.11.2
[v4.11.1]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.11.1
[v4.11.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.11.0
[v4.10.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.10.0
[v4.9.3]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.9.3
[v4.9.2]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.9.2
[v4.9.1]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.9.1
[v4.9.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.9.0
[v4.8.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.8.0
[v4.7.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.7.0
[v4.6.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.6.0
[v4.5.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.5.0
[v4.4.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.4.0
[v4.3.6]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.3.6
[v4.3.5]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.3.5
[v4.3.4]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.3.4
[v4.3.3]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.3.3
[v4.3.2]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.3.2
[v4.3.1]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.3.1
[v4.3.0]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.3.0
[v4.2.9]: https://github.com/c4Luffy/exiled-bot-pickit-generator/releases/tag/v4.2.9
