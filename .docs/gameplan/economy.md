# Progression and Economy — Wobble Stack

Owner module: `modules/progression-and-economy.md` (**progression only; no economy**). Active status and no-currency rationale: `module-activation.md`, `DEC-007`. Unlock data is mirrored from `levels.md`; story entries from `narrative.md`; star rules from `mechanics.md` §3.2 (`DEC-017`).

## 1. Progression goals and player choices

- **Macro goal:** carry the caravan through 4 chapters and 24 levels to the Long Step, helping each Walker and discovering what is draining them.
- **Player choices with meaning:** which objects to move, where to stack, when to use rope/spring/platform, which Drowse to clear by valve vs chime, whether to chase Pins and a centered 3★ finish, and whether to use hints/Undo/Gentle Assist. There are **no purchase choices, no upgrade tree and no currency spends**.
- **Progression layers:** levels → chapters → Walker Bonds (relationship) → Hearth Pins (optional mastery collectibles) → Walker Log (story archive) → Bond-variant epilogue line.
- **No fail-based progress loss:** completed levels/Pins/Bonds are saved; unfinished attempts reset by design; Retry never removes persistent progress. Free player can finish 100% of the story and every collectible with no purchase, timer or luck element (`DEC-006`, `DEC-007`).

## 2. Currencies / resources

**Currencies: none.** `CUR-*` table is intentionally empty — no coins, gems, hearts, energy, lives, tickets, boosters, keys, premium currency or paid hints exist.

| Currency ID | Name | Purpose | Sources | Sinks | Starting balance | Cap | Psych rationale |
|---|---|---|---|---|---|---|---|
| `N/A` | No currency exists | — | — | — | — | — | `N/A — progression is completion/collection only (DEC-007); adding a currency would create grind/sink pressure without serving the fantasy` |

### Non-currency progression resources

| Track ID | Name | Unit | Sources (all free/skill) | Sinks | Starting | Cap | Visible feedback | Psych rationale |
|---|---|---|---|---|---|---|---|---|
| `PROG-01` | Level completion | 1 per level | Complete level (1★+) with 2.0 s still-hold | None | 0 | 24 | Node bloom, next level preview, chapter gate | Competence, autonomy (Heuristic) |
| `PROG-02` | Stars | 0–3 per level | 1★ complete; 2★ + all 3 Pins; 3★ centered finish + safe hold (`ASM-012`) | None; best result kept | 0 | 72 (24×3) | Star pop + count-up; Walker Trail pips | Mastery, no speed pressure (Heuristic) |
| `PROG-03` | Hearth Pins | 3 per level | Find & collect in level; count in completing run; saved best | None | 0 | 72 (24×3) | Pin trio in HUD/node; Pin chime; gold node trio | Ownership, exploration (Limited/Heuristic) |
| `PROG-04` | Bond bells | 0–3 per Walker | Complete authored milestone levels first time (see §3) | Never decreases; no spend | 0 | 15 (5 Walkers × 3) | New bell/leaf on Walker Log portrait; warmer reactions; Bond 2/3 small assist | Relatedness, care (Limited) |
| `PROG-05` | Story beats | 28 unique `STB` + 1 epilogue variant | Play or skip beats at mapped screens; replay from Log | None | 0 | 28 (+1 EPI shown) | Beat card saved in Walker Log | Curiosity, closure (Limited/Heuristic) |

All progression values are non-negative integers with hard caps. There is no exchange rate, no source/sink economy, no consumption and therefore no inflation, soft-lock or negative balance risk.

## 3. Unlock schedule

Levels unlock strictly by **completing** the previous level (any star count); chapters unlock when the previous chapter finale completes. Stars, Pins, hints, Bond, time and Gentle Assist never gate unlocks.

| Unlock ID | Feature / world / level | Unlock condition | Exact cost | What the player sees before unlock | Psych purpose |
|---|---|---|---|---|---|
| `UNL-001` | `LVL-01-01` One Wobbly Step | Fresh save (after optional opening beat STB-001) | Free | Continue card showing Grandpa + lantern; "Start walking" | Autonomy, immediate start |
| `UNL-002..006` | `LVL-01-02..01-06` (Ch1) | Complete previous level | Free | Next node preview with Walker name and one-line tease; no timer | Goal gradient, clarity |
| `UNL-007` | `LVL-02-01` Hay-Fever Hamlet (Ch2) | Complete `LVL-01-06` | Free | Ch2 card: Huff peeks over ridge with pollen puff; "The Wandering Giants" | Curiosity, chapter transition |
| `UNL-008..012` | `LVL-02-02..02-06` | Complete previous level | Free | Next node + new tool icon | Layered mastery |
| `UNL-013` | `LVL-03-01` The Grey Drift (Ch3) | Complete `LVL-02-06` | Free | Ch3 card: grey ridge + sleeping Walker silhouettes; "The Great Collapse" | Mystery, stakes |
| `UNL-014..018` | `LVL-03-02..03-06` | Complete previous level | Free | Next node + Drowse/chime icon | Insight, hope |
| `UNL-019` | `LVL-04-01` The Oldest Back (Ch4) | Complete `LVL-03-06` | Free | Ch4 card: mountain-shell orchard + First Hearth; "The Last Walker" | Reverence, climax anticipation |
| `UNL-020..024` | `LVL-04-02..04-06` | Complete previous level | Free | Next node + Elder/Twilight preview | Mastery, closure |
| `UNL-025` | Credits / canon ending + `EPI` variant | Complete `LVL-04-06` | Free | "The Long Step" chapter card; credits; Walker Log epilogue entry | Closure, Thank You Test |
| `UNL-026` | Walker Log replay | Available from save creation; grows as beats/bonds are earned | Free | Log tab with empty states ("Nothing yet — keep walking") | Archive/ownership |
| `UNL-027` | Replay for Pins/stars | Available for any completed level | Free | Node shows current stars + Pin trio; "Replay" not "retry penalty" | Mastery, autonomy |

### Bond milestone schedule (mirrors `levels.md`; each first completion is idempotent)

| Bond ID | Walker | Bond level | Unlock condition (first completion) | Visible / mechanical effect | Psych purpose |
|---|---|---|---|---|---|
| `BOND-01` | Grandpa | 1 | `LVL-01-02` | First bell leaf on Log portrait; Grandpa's porthole eyes smile | Relatedness |
| `BOND-02` | Grandpa | 2 | `LVL-01-04` | +0.5 s event warnings in Grandpa levels; warmer idle hum | Care is noticed |
| `BOND-03` | Grandpa | 3 | `LVL-01-06` | First event each attempt ×0.75 impulse; "Trusted" label on Log | Relationship maturity |
| `BOND-04` | Huff | 1 | `LVL-02-01` | First bell leaf; Huff stops hiding behind his forefeet as often | Relatedness |
| `BOND-05` | Huff | 2 | `LVL-02-02` | +0.5 s warnings in Huff levels | Trust |
| `BOND-06` | Huff | 3 | `LVL-03-01` | First event ×0.75 in Huff levels | Long-term care |
| `BOND-07` | Rumble | 1 | `LVL-02-03` | First bell leaf; one eye stays open longer in idle | Relatedness |
| `BOND-08` | Rumble | 2 | `LVL-02-04` | +0.5 s warnings in Rumble levels | Trust |
| `BOND-09` | Rumble | 3 | `LVL-03-02` | First event ×0.75 in Rumble levels | Relationship maturity |
| `BOND-10` | Skitter | 1 | `LVL-02-05` | First bell leaf; calmer foot-tap tempo | Relatedness |
| `BOND-11` | Skitter | 2 | `LVL-02-06` | +0.5 s warnings in Skitter levels | Trust |
| `BOND-12` | Skitter | 3 | `LVL-03-06` | First event ×0.75 in Skitter levels | Long-term care |
| `BOND-13` | Elder | 1 | `LVL-04-01` | First bell leaf; slow blink softens | Relatedness |
| `BOND-14` | Elder | 2 | `LVL-04-02` | +0.5 s warnings in Elder levels | Trust |
| `BOND-15` | Elder | 3 | `LVL-04-03` | First event ×0.75 in Elder levels | Relationship maturity |

Bond benefits are small, deterministic, telegraphed and never required to solve a level; no Bond decreases and no level requires a minimum Bond. Epilogue variant: total Bond 0–6 = `EPI-001`; 7–11 = `EPI-002`; 12–15 = `EPI-003` (all canon; no bad ending).

### Day 1 / Day 7 / Day 30 view (no daily gating or pressure)

The game has no daily reset or streak (`DEC-006`). These rows describe expected natural pacing for a player who returns when they wish; nothing expires and nothing is lost by waiting.

| Milestone | Expected play window (`ASM`) | What can be unlocked by then | Visible next goal | No-pressure rule |
|---|---|---|---|---|
| Day 1 (first session, 10–20 min) | Session 1 | `LVL-01-01..01-04` likely, 2–4 levels; first 2–3 Pins; STB-001..005 | Next node + Grandpa Bond teaser | No timers, notifications or daily reward popup. |
| Day 7 (returning player, ~40–70 min total) | Across first week | End of Ch2 / early Ch3; 12–30 Pins; 2–4 Bond bells; STB-001..014 | Ch3 card + first Drowse node preview | Missing days costs nothing; no streak. |
| Day 30 (finish or completionist, ~2–4 h total) | Whenever finished | All 24 levels, 28 beats, canon ending; 72 Pins and up to 15 Bond bells for completionists | Replay nodes for missing Pins/stars; Walker Log epilogue | No expiry, FOMO, limited offers or daily tasks; game is complete and saved. |

## 4. Upgrades, collection and restoration tree

**Upgrades/shop tree:** `N/A — no upgrades, purchases, boosters or currency exists (DEC-007)`. Tumble's abilities never change numerically; player mastery is the real progression.

**Collection / restoration track (no trade-off/cost):**

| Item | Tier / count | How earned | Prerequisite | Max | Time to earn for free player (`ASM`) | Visible world change |
|---|---|---|---|---|---|---|
| Hearth Pins | 3 per level / 72 total | Collect in a completing run; saved best per level | Level unlocked | 72 | 1–3 extra min per level; all by ~3–4 h with exploration | Gold pin-bells on map node; Walker Log trios; 2★ per level |
| Stars | 3 per level / 72 total | 1★ complete; 2★ + all Pins; 3★ centered finish + safe hold | Level completion | 72 | 3★ mastery can add 2–3 h; not required | Star pips on node; chapter summary; no gating |
| Bond bells | 3 per Walker / 15 total | First completion of authored levels (`BOND-01..15`) | Complete levels (any stars) | 15 | Automatic along the main story | Warmer reactions, Log bells, small telegraph/brace benefits, epilogue variant |
| Walker Log entries | 28 beats + 1 EPI | See/skip mapped beats; play epilogue | Beat's level/screen reached | 28 + 1 shown | Along the main story (~1.5–2 h) | Narrative archive with replay; no hidden required beat |

**Endowed progress:** the first Walker Log entry `STB-001` is shown before play, and a fresh save opens on `LVL-01-01` with a visible next-node preview — the map is never empty. Mid-point reward: completing Ch2 reveals the grey ridge and unlocks Ch3's Drowse mystery; no artificial chest or currency is added.

## 5. Anti-exploit and integrity

- **Device clock:** `N/A — no timers, streaks, daily rewards, events or offline earnings exist`. Timestamps in save are informational only and never grant/deny content; changing the clock changes nothing.
- **Double-claim prevention:** `CompleteLevel(levelId, stars, pins, centered, holdPeak)` is idempotent keyed by `levelId`: stars keep `max(old, new)`; Pins keep `max(old, new)`; `bond` milestone is granted only on first transition from `not completed` to `completed`; story beat `beats_seen` is a set. Retrying/Replaying cannot duplicate progress or Bond.
- **Interrupted save/claim:** save writes atomically (temp → replace, `.bak` kept); the save is written right after completion before the summary finishes; if the app dies mid-write, previous save or backup loads and the completed level can be replayed. No partial claim state exists. A kill between completion and save loses only that level's completion (never corrupts), and replay restores it.
- **Negative/overflow:** all counters are non-negative bounded ints (`stars ≤3/level`, `pins ≤3/level`, `bond ≤3/walker`, `beats ≤28`), validated on load; out-of-range values are clamped with a sanitized log, not trusted.
- **Save tamper:** offline single-player, no competitive/monetized value; a player editing their own save only affects their own copy. Integrity checksum detects accidental corruption; no anti-cheat or server trust is needed. No hidden paid advantage exists to exploit.
- **Dominant strategy/grind:** no currency or upgrade dominates; all levels have a validated canonical solution and all Pins are reachable without Gentle Assist or hints; 3★ requires higher skill but never unlocks content, so no grind loop exists. Hints are unlimited and free; no hint shortage can be monetised.
- **Economy simulator:** `N/A — no economy, currency, ads or IAP exists; routing simulators are required only when economy or ads exist`. Progression is fully deterministic and covered by `TC-PRG-001..005` and the package validator.

### Whole-game progression balance

| Chapter | Levels | New Pins available | Cumulative Pins | Max stars (chapter / cumulative) | Bond bells earned (cumulative) | Story beats unlocked (cumulative) | Est. play time (`ASM`) |
|---|---|---|---|---|---|---|---|
| Opening/Menu | — | 0 | 0 | 0 / 0 | 0 (0) | 1 (`STB-001`) (1) | 0.5 min |
| CH-01 Grandpa's Last Walk | `LVL-01-01..06` | 18 | 18 | 18 / 18 | 3 — Grandpa (3) | 6 (`STB-002..007`) (7) | 15–20 min |
| CH-02 The Wandering Giants | `LVL-02-01..06` | 18 | 36 | 18 / 36 | 6 — Huff 2, Rumble 2, Skitter 2 (9) | 7 (`STB-008..014`) (14) | 20–25 min |
| CH-03 The Great Collapse | `LVL-03-01..06` | 18 | 54 | 18 / 54 | 3 — Huff 1, Rumble 1, Skitter 1 (12) | 6 (`STB-015..020`) (20) | 22–28 min |
| CH-04 The Last Walker | `LVL-04-01..06` | 18 | 72 | 18 / 72 | 3 — Elder (15) | 8 (`STB-021..028`) (28) | 22–28 min |
| Credits / Epilogue | — | 0 | 72 | 0 / 72 | 0 (15) | +1 EPI variant shown | 1–2 min |
| **Total** | **24** | **72** | **72** | **72** | **15** | **28 (+1 EPI)** | **~80–105 min core; 95–120 with story; extra for 3★/Pins** |

No source/sink table of currency exists; the only "sinks" are caps and one-time claims. Pacing check: no forced grind, no negative or soft-locked state, every unlock reachable with 1★ completions and zero spending, free player can complete the whole story and all collectibles (`REQ-015`, `REQ-005` in `references/ethics.md` rule 5).

## 6. Psych rationale and acceptance criteria

- **Linear completion unlock** → autonomy and clear goals; the player always knows the next step and can stop anytime (Heuristic: goal gradient; Limited: closure).
- **Hearth Pins + 3★ centered finish** → optional mastery and ownership without time pressure or pay-to-win (Heuristic: self-determination; `DEC-017`).
- **Bond milestones** → relatedness and care; the Walker visibly responds to steady play; benefits are small and never required (Limited: narrative transportation).
- **No currency, streak or daily reward** → avoids grind, loss aversion exploitation and pay-to-win; keeps focus on the living-world fantasy (`ethics.md` rules 1–9).

Checklist:
- [x] Every currency/source/sink has an ID and test — no currency exists (`N/A`); progression resources `PROG-01..05` and Bond `BOND-01..15` each have tests (`TC-PRG-001..005`).
- [x] Whole-game balance table complete through launch end (§5).
- [x] Free-player completion verified by design: 100% of story/unlocks free, any star count unlocks next level, no purchases exist (§2–§5; build verification `TC-PRG-002` HOLD).
- [x] Negative balances, double claims, clock cheating and interrupted claims are handled (§5).
- [x] Unlock schedule shows Day 1, Day 7 and Day 30 (§3).
- [x] Simulator run counts/pass criteria: `N/A — no economy or ads exist`; deterministic progress tests instead.
- [x] Every progression mechanic has a Psych Rationale and evidence strength (§6, §3).
- [x] No progression rule violates ethics rules 1–5; no paid randomness, pay-to-win or paywalled completion.

**Compliance note:** Follows `modules/progression-and-economy.md` in its "progression without economy" form. No currency, shop, upgrade, booster, daily reward or notification is invented. Progression unlocks and Bond milestones are consistent with `levels.md`, `narrative.md` and `mechanics.md`.
