# Narrative and World — Wobble Stack

Owner module: `modules/narrative-and-world.md`. Story beats are referenced by ID in `levels.md` and `screens-and-ui.md`; character animation/sound IDs live in `animation-audio.md`; world visuals live in `art-assets.md`. All text is stored under localization keys (`story.stb_NNN.l1/l2`), never baked into art.

## 1. Premise, tone and world rules

**Premise.** Wobbleton is not a place on a map. It is a caravan of colossal living Walkers — part animal, part machine, part village — walking a slow ring around the last green land. Tumble, a pocket-sized Tumblebug, lives on Grandpa, the ancient mechanical tortoise who has carried the lantern village for longer than anyone remembers. When Grandpa begins to tilt, Tumble discovers they can feel **weight-lines** and shift, stack and secure the things on a Walker's back to keep the whole deck steady. But Grandpa is not the only one wobbling: the Walkers are slowly falling asleep, and grey sleep-sand called **Drowse** is seeping in from the Unmade Land beyond the green.

**Tone.** Warm, playful, tactile, hopeful; gentle peril with no gore, death, cruelty or shame. Giants are kind and a little ridiculous; the smallest character is taken seriously. Humour comes from sneezes, naps, panics and oversized feet; tenderness comes from small acts of care.

**World rules (canon):**
1. **Walkers carry civilisation.** Every village, market, orchard and home in Wobbleton sits on a Walker's back. The Walkers are alive, have moods, and can be hurt only in the sense of becoming tired, worried or frightened — never killed on screen.
2. **Waker Hearts make motion.** A warm heart-gear turns each Walker's effort into steps. Motion keeps the Walker's back warm and "tamps" the green path.
3. **The Long Ring.** The Walkers walk a great ring around the First Hearth, the last place where ground holds its shape. Their footsteps and warm Waker Hearts hold back the **Unmade**, a grey outer land where nothing holds still. The Walkers have been carrying everyone to keep them away from it.
4. **Drowse is sleep-sand.** The Unmade leaks grey Drowse into the green. It clutters heart-latches, weighs down decks as **Drowse Nodes**, and slows Waker Hearts. Drowse is not a villain; it is sleep and forgetting that must be cleared away.
5. **Balance is shared.** Every Walker can be steadied by moving weight, stacking to reach things, roping loose objects, damping steps with springs and using counterweights. Tumble sees the weight-lines; the Walker feels the care.
6. **Waker Chimes wake motion.** Ringing a chime reached by stacking or a platform sends a warm pulse through the deck and dissolves nearby Drowse. Release Valves drain a Drowse Node carried to them.
7. **Nobody falls for good.** Homes and people are caught by safety cushions and by the Walker's own bulk; a Tip-Out is a wobble and a reset, never a tragedy.
8. **The Long Step.** Elder, the oldest Walker, carries the First Hearth. When he stops, the ring falters. The final act is not to make the Walkers walk forever, but to steady Elder and let the whole herd take the next step together.

**Player role.** Tumble — a tiny caretaker with a leaf-green satchel, oversized ears and sticky feet. Tumble's special sense makes weight visible as gentle lines and a Tilt Dial; Tumble's real gift is noticing what a giant needs before the giant asks.

## 2. Cast

| Character ID | Name | Role / function | Want / flaw / change | Personality | Visual description | Signature behaviour | Signature sound |
|---|---|---|---|---|---|---|---|
| `CH-01` | Tumble | Protagonist; tiny Tumblebug caretaker of Grandpa's lantern village. | **Wants** to keep Grandpa and everyone on him steady. **Flaw:** believes they are too small to matter and tries to fix everything alone. **Change:** learns that small steady acts matter and that the herd can share the balancing. | Earnest, curious, gentle, stubborn about helping; talks to objects and to giants alike. | Round russet-and-cream fuzzball, oversized cream ears with brass rings, leaf-green satchel, tiny sticky toe pads, expressive dark eyes; wears a little brass weight-line lens on a cord. | Pats an object twice before lifting it; taps the Tilt Dial with one toe when thinking. | Soft chirpy "tk-tk" and a small breathy hum when concentrating; satchel jingles. |
| `CH-02` | Grandpa | Ancient mechanical tortoise Walker; home of the lantern village; Tumble's guardian. | **Wants** to carry everyone safely like he always has. **Flaw:** hides how slow and tired he feels; carries every worry alone. **Change:** lets Tumble and the herd help carry the load. | Gentle, wry, patient, proud; tells terrible quiet jokes; hums old walking songs. | Colossal brass-and-oak tortoise, mossy shell with tiny lantern houses and a chimney heart-gear, porthole eyes, riveted leather neck, steam puff at each step; slow blink. | Double-blinks and lets out a kettle-soft hum before a step; taps a forefoot when encouraging Tumble. | Low warm steam-kettle purr, soft bell-like footfall, gentle brass rattle. |
| `CH-03` | Huff | Giant garden turtle Walker; hay-fever sufferer and keeper of rooftop herb stalls. | **Wants** to tend his garden in peace. **Flaw:** is embarrassed by his sneezes and holds them in until they burst. **Change:** lets friends brace loose things before a sneeze and stops apologizing for existing. | Shy, kind, flustered, secretly funny; loves mint and tidy rows of pots. | Sage-green mechanical turtle, shell covered in flowerpots and trailing mint, pollen-puff halo around a large snout, little brass gardening goggles over kind eyes, steam vents at shoulders. | Inhales with a rising "hhh—" and covers snout with both forefeet before a sneeze; blushes a warm peach. | Rising flustered breath, brass bell "choo!" sneeze, pots rattling; soft sniff. |
| `CH-04` | Rumble | Sleeping mechanical elephant Walker; carries a market district. | **Wants** one long uninterrupted nap. **Flaw:** ignores how tired he is and rolls over without checking who is on his back. **Change:** wakes enough to trust Tumble's counterweights and then rests easier. | Dozy, affectionate, slow-spoken, accidentally funny; dreams of warm coal and bread. | Slate-blue furnace elephant, brass fan ears, tiny lantern eyes, segmented trunk with gear joints, coal-warmed furnace belly with soft orange glow, market canopies on back. | One eye opens, then a slow sideways roll; taps trunk twice before a big yawn. | Deep furnace yawn, sleepy tuba-like snore, soft metal stretch and settling gear clunk. |
| `CH-05` | Skitter | Nervous clockwork crane/bird Walker; runner and flyer; carries Skitter's Nest village. | **Wants** to never make a mistake or wobble. **Flaw:** panic makes her run too fast or bank off course. **Change:** learns to pause, read the dial and let Tumble balance before she moves. | Anxious, quick, precise, brave when steady; counts steps under her breath. | Tall teal wind-up crane/bird, long folded legs with spring joints, brass compass-crest, ribbon-like tail feathers, a woven nest village with tiny lanterns, wing gears visible at shoulders. | Taps one foot three times, then opens wings or bolts; calms when a hand pats the deck. | Fast wind-up chitter like a toy clock, quick foot taps, airy wing whoosh, relieved whistle. |
| `CH-06` | Elder | Oldest living Walker; colossal mountain tortoise who carries the First Hearth. | **Wants** to finish the Long March without being a burden. **Flaw:** refuses to ask for help and stands still when tired. **Change:** accepts the herd's shared balance and takes the Long Step with them. | Quiet, dignified, dryly funny, deeply kind; speaks in short slow sentences. | Mountain-sized grey-gold tortoise, orchard and First Hearth cottage on shell, mossy ancient gears, ember-warm eyes behind heavy lids, stone-and-brass feet with ivy; vast gentle face. | Long slow blink; taps one giant foot before a long step; embers pulse warmer when a chime rings. | Low cello-like stone hum, warm bell chord when a chime rings, soft earthquake footfall with no menace. |

**Cast note:** 6 characters (Tumble + 5 Walkers) cover all user-brief behaviours: sneezy turtle (Huff), rolling mechanical elephant (Rumble), nervous runner and giant flying bird combined in Skitter (`DEC-011`), and the oldest giant (Elder). All have a want, flaw and change; none is a villain.

## 3. Story arc

| Story ID | Beat | Level range / chapter | What changes in the game world | Emotional purpose |
|---|---|---|---|---|
| `STB-001` | Opening / promise | Boot → Main Menu | Walking caravan silhouette; lantern village on Grandpa; Tumble's narration introduces why they care. | Warmth, curiosity, scale. |
| `STB-002` | Grandpa tilts | LVL-01-01 intro | First deck lean; loose bale; homes visibly shift; coach begins. | Gentle hook; "I can help." |
| `STB-003` | First steady step | LVL-01-01 exit | Tilt Dial returns to green; Grandpa's lantern brightens; first Pin bloom. | Competence, safety. |
| `STB-004` | High shelf | LVL-01-03 intro | Stacking is introduced as a way to reach what a giant cannot reach for itself. | Building ownership. |
| `STB-005` | Homes at risk | LVL-01-04 intro | First full hold; homes' cushions and little residents appear on deck. | Stakes are people, not points. |
| `STB-006` | Heart-latch | LVL-01-06 intro | Grandpa admits his heart-latch is stuck; a brass latch/chime structure appears. | Trust; vulnerability. |
| `STB-007` | Grey sand | LVL-01-06 exit | Grey Drowse in the latch; other Walkers visible on horizon tilting. | Cliffhanger; mystery. |
| `STB-008` | Huff's sneeze | LVL-02-01 intro | New Walker (Huff) with garden; sneeze event; rope anchor appears. | Humour + anticipation. |
| `STB-009` | Stayed for the sneeze | LVL-02-02 exit | Huff's garden steadies; mint sprig appears on Tumble's satchel; Huff's expression softens. | Relatedness; care is noticed. |
| `STB-010` | Rumble rolls | LVL-02-03 intro | Rumble's market deck; roll event; movable platform rail. | Surprise; new movement grammar. |
| `STB-011` | Easier rest | LVL-02-04 exit | Rumble sleeps calm after a steady roll; market lanterns glow. | Warmth; relationship deepens. |
| `STB-012` | Skitter's worry | LVL-02-05 intro | Skitter's nest village; fast foot-taps; wind/run schedule. | Empathy for a nervous giant. |
| `STB-013` | Banking | LVL-02-06 intro | Skitter takes off; floating village tilts; wind lines across deck. | Awe; midpoint approach. |
| `STB-014` | Same grey dust | LVL-02-06 exit | Grey dust on Skitter's feathers; camera reveals grey ridge beyond green. | Midpoint clue; mystery sharpens. |
| `STB-015` | Heavy grey clumps | LVL-03-01 intro | Drowse Nodes appear on deck; release valve with soft rain glow. | Curiosity; obstacle as weight. |
| `STB-016` | Chime wakes gears | LVL-03-02 exit | Chime ripple passes through Rumble's furnace; Drowse dissolves into petals/mint; Ember glow returns. | Insight; hope. |
| `STB-017` | Grandpa slows | LVL-03-03 intro | Grandpa's steps heavier; market homes at risk; Drowse creeping on his shell. | Stakes rise; tenderness. |
| `STB-018` | Bridge of backs | LVL-03-05 intro | Grandpa and Rumble walk side by side; a living rope bridge links their shells; village spans both. | Awe; shared burden. |
| `STB-019` | Storm and Elder's hill | LVL-03-06 intro | Sky greys; Drowse storm swirls around a distant hill-like shell with an orchard. | Unease, determination. |
| `STB-020` | The truth of the Long Ring | LVL-03-06 exit | Camera pulls back to show the green ring held by Walkers' steps; grey Unmade outside; First Hearth on Elder; Drowse is the Unmade's sleep seeping in. | Midpoint revelation; reframes all tilting as a protective march. |
| `STB-021` | Meet Elder | LVL-04-01 intro | Elder's mountain deck and orchard; First Hearth cottage; long slow steps. | Reverence, quiet. |
| `STB-022` | The orchard remembers | LVL-04-02 exit | Orchard trees bloom as weight centers; memory-lanterns in branches show earlier caravans. | Historical depth; curiosity answered. |
| `STB-023` | Everyone on Elder | LVL-04-03 intro | People and homes from earlier Walkers move onto Elder's back; more homes on deck. | Responsibility, community. |
| `STB-024` | Share the balancing | LVL-04-04 exit | Villagers and Walkers visibly lean/brace together; chimes glow on both sides of the deck. | Theme crystallizes; autonomy. |
| `STB-025` | Grandpa's last step? | LVL-04-05 intro | Grandpa walks beside Elder, slower but upright; no self-pity. | Emotional peak before finale. |
| `STB-026` | The Long Step | LVL-04-06 intro | Both chimes on Elder's deck; two Drowse clusters; herd silhouettes wait at the green edge. | Climax setup; mastery. |
| `STB-027` | The herd leans in | LVL-04-06 exit | Chimes ring across the caravan; all Walkers step in rhythm; green ring brightens; Unmade recedes. | Release, pride, awe. |
| `STB-028` | The city that never stood still | Credits / Epilogue | Caravan walks into a warm dawn; lanterns and chimes; Bond-variant closing line (`EPI-001..003`). | Closure, warmth, Thank You Test. |

### Mystery boxes per chapter

| World / chapter | Mystery question | Planted at | Recalled at | Answered at |
|---|---|---|---|---|
| CH-01 Grandpa's Last Walk | Why is Grandpa losing balance? | LVL-01-01 (loose gear, faint grey specks); STB-002, STB-005 | LVL-01-04 (homes slide even when weight looks fair); STB-005 | LVL-01-06 (grey Drowse clogs the heart-latch; other Walkers wobble too) — answer opens next question. |
| CH-02 The Wandering Giants | Are the other Walkers sick or frightened? | LVL-02-01 (Huff sneezes; grey dust at garden edge); STB-008 | LVL-02-03 (Rumble rolls in his sleep); STB-010 | LVL-02-06 (same grey dust on all Walkers; it comes from beyond the ridge) — directs to CH-03. |
| CH-03 The Great Collapse | What is draining the Walkers' energy? | LVL-03-01 (Drowse Nodes); STB-015 | LVL-03-04/03-05 (chimes dissolve Drowse; Elder appears in distance); STB-018 | LVL-03-06 (Unmade's sleep-sand seeping in; Walkers walk the Long Ring to keep the last green safe; Elder carries First Hearth) — reframes the journey. |
| CH-04 The Last Walker | Can the Walkers keep going — and what does the Long Step ask of Tumble? | LVL-04-01 (Elder standing still); STB-021 | LVL-04-03 (everyone moving onto Elder); STB-023 | LVL-04-06 (yes — by sharing the balancing; Elder steps, herd follows, city stays standing by moving together) — answered in STB-027/028. |

## 4. Story delivery table

Every beat is **skippable** (Skip button or back/skip; logged as seen) and **replayable** from `SCR-LOG-01` Walker Log. Two short lines maximum; exact copy below. `Difficulty pairing` links the beat to the level/relief role.

| Story beat ID | Level or screen | Character / line | Exact text (max 2 short lines) | Skippable? | Emotional purpose | Difficulty pairing |
|---|---|---|---|---|---|---|
| `STB-001` | `SCR-BOOT-01` → `SCR-MENU-01` | Tumble (narration) | "Gran'pa says the whole world rides on his back." / "I used to think I was too small to matter. Then he wobbled." | Yes | Warm hook, scale, curiosity | Before any play; no difficulty |
| `STB-002` | `LVL-01-01` intro | Grandpa | "Morning, little spark. Hold tight—my left side feels light today." / "Think you can nudge that bale for me?" | Yes | Gentle invitation | Tutorial start (safe) |
| `STB-003` | `LVL-01-01` exit | Tumble | "The needle's back in the green!" / "Maybe I'm not too small to help after all." | Yes | First competence, warmth | After tutorial win |
| `STB-004` | `LVL-01-03` intro | Grandpa | "That high shelf holds our spare lanterns." / "Stack a bale and a crate—steady now, I'll lean with you." | Yes | Building ownership | Easy stacking intro |
| `STB-005` | `LVL-01-04` intro | Tumble | "The homes are sliding when Gran'pa leans." / "If I keep the needle green for two breaths, they'll stay put." | Yes | Stakes are homes | Medium hold intro |
| `STB-006` | `LVL-01-06` intro | Grandpa | "My heart-latch is stuck, little spark. Don't tell the others." / "One more steady step and we'll fix it together." | Yes | Trust, vulnerability | Medium chapter finale |
| `STB-007` | `LVL-01-06` exit | Tumble | "Grey sand is caught in the latch—where did it come from?" / "Gran'pa... the other Walkers are wobbling too." | Yes | Cliffhanger, mystery | After Ch1 finale |
| `STB-008` | `LVL-02-01` intro | Huff | "Oh no. Oh dear. The pollen—hhh—" / "Tie that loose crate down before I sneeze, please!" | Yes | Humour + anticipation | Medium sneeze intro |
| `STB-009` | `LVL-02-02` exit | Huff | "You braced for my sneeze. Nobody ever stays for the sneeze." / "Here—take some mint for your satchel. You've earned it." | Yes | Relatedness, being seen | After spring tutorial |
| `STB-010` | `LVL-02-03` intro | Rumble | "Five more minutes... or five more naps..." / "Whoa—roll over! Balance the deck before I flop!" | Yes | Surprise, humour | Medium roll intro |
| `STB-011` | `LVL-02-04` exit | Rumble | "You kept the whole market calm while I rolled." / "Maybe I can rest easier with you around." | Yes | Warmth, trust | Relief level exit |
| `STB-012` | `LVL-02-05` intro | Skitter | "Too many steps! Too fast! What if I wobble?" / "If you keep the heavy bits near the middle, I'll try to slow down." | Yes | Empathy, nervousness | Hard run intro |
| `STB-013` | `LVL-02-06` intro | Skitter | "The wind is changing—I'm banking left!" / "Keep us steady and I'll carry you to the grey ridge." | Yes | Awe, adventure | Hard story intro |
| `STB-014` | `LVL-02-06` exit | Tumble | "Grey dust on Skitter's feathers... it's the same as Gran'pa's latch." / "It's coming from beyond the ridge. We have to follow it." | Yes | Midpoint clue, resolve | After Ch2 finale |
| `STB-015` | `LVL-03-01` intro | Tumble | "These grey clumps weigh more than they look." / "A release valve! We can drain them away before they drag us down." | Yes | Curiosity, problem-solving | Medium Drowse intro |
| `STB-016` | `LVL-03-02` exit | Rumble | "The chime woke my gears. That grey sleepy-sand hates it." / "Ring every chime we find—and tell the others." | Yes | Hope, insight | After chime tutorial |
| `STB-017` | `LVL-03-03` intro | Grandpa | "The market's tilting again. I can feel the sleep in my knees." / "Go on, little spark. I'll keep walking—I promise." | Yes | Tenderness, stakes | Relief level intro |
| `STB-018` | `LVL-03-05` intro | Rumble | "Your Grandpa and I are walking side by side!" / "One bridge, two backs. Whatever you balance, balance for both of us." | Yes | Awe, shared burden | Spectacle intro |
| `STB-019` | `LVL-03-06` intro | Skitter | "The grey storm is closing in. Elder's hill is just ahead!" / "I'll hold the sky steady. You keep the chimes ringing!" | Yes | Determination, tension | Hard story intro |
| `STB-020` | `LVL-03-06` exit | Tumble | "Elder isn't asleep by accident. He's carrying the First Hearth." / "They made a ring around the last green place to keep the Unmade out." | Yes | Revelation, reframe | After Ch3 finale |
| `STB-021` | `LVL-04-01` intro | Elder | "I am Elder. I carried this hearth before your village had a name." / "A long step is not hard. It is only heavy." | Yes | Reverence, calm | Tutorial of Elder rhythm |
| `STB-022` | `LVL-04-02` exit | Elder | "These trees remember every village that walked with me." / "The grey sleeps us one by one. When we stop, the green fades." | Yes | Depth, understanding | After medium orchard sample |
| `STB-023` | `LVL-04-03` intro | Elder | "The people are moving to my back for the last crossing." / "Carry them gently. They are lighter than the fear of losing them." | Yes | Community, care | Hard carrying intro |
| `STB-024` | `LVL-04-04` exit | Tumble | "We can't wake every Walker alone, Elder." / "But everyone is here. People, Walkers—all of us can share the balancing." | Yes | Theme crystallizes | Relief level exit |
| `STB-025` | `LVL-04-05` intro | Grandpa | "I'm slower than I was, little spark. But I'm still walking." / "Let's take the Long Step together." | Yes | Love, quiet courage | Expert pre-finale |
| `STB-026` | `LVL-04-06` intro | Elder | "The Unmade is at the edge of the green. Two chimes wait on my back." / "Wake them both, clear the sleep-sand, and I will take the step." | Yes | Climax setup, resolve | Expert finale intro |
| `STB-027` | `LVL-04-06` exit | Tumble | "The chimes are ringing! Everyone is awake!" / "Look, Elder—the whole herd is leaning in to help you stand!" | Yes | Release, pride, awe | After finale completion |
| `STB-028` | `SCR-CRED-01` / Epilogue | Narrator | "Wobbleton never stood still. It stood because small hands helped." / "And sometimes even giants need someone to hold them steady." | Yes | Closure, thank-you | Credits / post-game |

### Bond-variant epilogue lines (shown in credits / Walker Log after STB-028; not separate beats)

| ID | Condition (total Bond bells, max 15 = 5 Walkers × 3) | Variant name | Exact text (≤ 2 lines) |
|---|---|---|---|
| `EPI-001` | Total Bond 0–6 | New Friends | "The Walkers walk on. The villages wave. Tumble keeps a lantern lit." |
| `EPI-002` | Total Bond 7–11 | Trusted Hands | "Huff sneezes, Rumble rolls, Skitter banks—and every deck holds." / "Tumble's satchel is full of thank-yous." |
| `EPI-003` | Total Bond 12–15 | Kin of the Caravan | "Grandpa calls Tumble 'little spark' no more. 'Partner,' he says." / "Elder rumbles a warm chord, and the herd takes the next step." |

No ending is locked behind 3-star play, Pins, hints, Bond, payment or chance. The canon ending is always the Long Step; Bond only changes this warm closing note (`DEC-012`).

## 5. How the world visibly changes at milestones

| Milestone | Visible change in game world / map | Gameplay or presentation hook |
|---|---|---|
| Complete any level | Level node blooms on Walker Trail; Walker's posture on map relaxes; small lantern lights on its shell; save. | `ANM-MAP-002`, `ANM-MAP-004`; level summary count-up. |
| Collect all 3 Pins in a level | Three pin-bells on node turn gold; Walker Log shows pin trio. | Map node `ANM-MAP-005`; no gating. |
| Bond bell earned | New bell/leaf appears on Walker's Log portrait; smile/breath animation layer unlocks. | Bond 2/3 grant the small telegraph/brace benefits (`mechanics.md` §7). |
| Complete a chapter | Return to map shows next Walker approaching through background; previous Walker walks beside it, happier; chapter card stamps. | `STB-007`, `STB-014`, `STB-020`; `MUS` map layer adds that Walker's motif. |
| Elder's orchard restored (LVL-04-02 exit) | Map shows orchard blossoms on Elder; First Hearth glow warmer. | `STB-022`, `ANM-WORLD-004`. |
| Complete canonical ending | Map/caravan credits scene: herd silhouette walking a bright green ring at warm dawn; Unmade edge recedes; lanterns chorus. | `STB-027/028`, `EPI-001..003`; credits art and music. |

## 6. Dialogue/localization format and narrative state

- **Localization key format:** `story.<beat_id_lower>.l1` and `.l2`, e.g., `story.stb_001.l1`, `story.stb_001.l2`; epilogue `story.epi_001.l1`; speaker labels `story.speaker.tumble`, `story.speaker.grandpa`, and the other speakers. Keys are unique; English strings live in `Strings_en.json`; no text is baked into images (except the approved logo wordmark). Missing keys fall back to English in release and show the key in dev (`technical-plan.md` §2).
- **Text rules:** max 2 quoted lines per beat; each line ≤ 72 characters for English layout safety; 35% expansion reserve; no all-caps shouting, no shame/guilt/panic copy; no real-world brands, no slurs.
- **State variables (Saved):** `beats_seen[]` (STB IDs, in first-seen order), `epilogue_variant` (`EPI-001..003`), `epilogue_seen` bool, `bond[WALKER-*]` 0–3, `chapters_completed[]`, `levels_completed{ LVL-ID: {stars, pins, best_center_st, data_version} }`, `finale_complete` bool. Story has **no branching choices**; Bond is earned by completion milestones, not dialogue picks; no dialogue choice UI exists (`N/A — linear story by design`).
- **Unlock/continuity:** STB intro plays before its level (skippable); exit beats play after completion and before the summary or immediately after (see `screens-and-ui.md`); if skipped, the beat is still recorded in Walker Log as seen. Replay from Walker Log plays the same lines, marked "replay" without re-awarding Bond/Pins. Chapter-end beats (STB-007, 014, 020) play after finale summary and unlock the next chapter card; STB-028 plays on credits after finale.
- **Content validation:** the design validator checks 28 STB rows, 2 quoted lines each, line length ≤72, IDs sequential, mapping to existing levels/screens, and that every `levels.md` `story_beats` ID exists in the delivery table. QA tests check skip/replay, sound-off captions, 150% text, and absence of forbidden tonal phrases (`TC-STO-001..003`).

### Narrative acceptance criteria
- [x] Every character has a want, flaw and change (§2).
- [x] Every beat maps to a level/screen, is skippable, has at most two short lines (§4; validator checks).
- [x] Each chapter's mystery box is planted, recalled and answered (§3).
- [x] Story text is in localization keys, not baked into art (§6).
- [x] Characters appear in animation and sound tables (`animation-audio.md`: `CH-01..CH-06` idle, react, celebrate, hint and signature animations).
- [x] No guilt, shame, panic or scary content beyond the intended 12+ rating; gentle peril only.
- [x] One canon ending with Bond-variant epilogue lines; no ending gated behind stars, Pins, payment or chance (§4).
- [ ] In-engine beat playback, skip/replay, captions and >72-char overflow visual verification — **HOLD** (no build/playtest yet; `TC-STO-001..003`).

**Compliance note:** Follows `modules/narrative-and-world.md`. Story text is owned here; other files reference `STB-*` IDs and never duplicate the copy. The narrative serves the balance fantasy (small caretaker steadies giants) rather than interrupting it; beats are two short lines, skippable and replayable.
