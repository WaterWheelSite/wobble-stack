"""SFX, music and haptic specifications for Wobble Stack."""

SFX = []
MUSIC = []
HAPTICS = []


def S(sid, category, target, action, desc, variants, length_ms, pitch_range, priority, mix_group,
      detail, sound_off):
    SFX.append({
        "id": sid, "category": category, "target": target, "action": action, "desc": desc,
        "variants": variants, "length_ms": length_ms, "pitch_range": pitch_range,
        "priority": priority, "mix_group": mix_group, "detail": detail, "sound_off": sound_off,
    })


def M(mid, track, when, mood, bpm, key, length, loop, fade, layers, used_in):
    MUSIC.append({
        "id": mid, "track": track, "when": when, "mood": mood, "bpm": bpm, "key": key,
        "length": length, "loop": loop, "fade": fade, "layers": layers, "used_in": used_in,
    })


# ------------------------------------------------------------------ Tumble character SFX
S("SFX-CH-001", "Tumble", "Tumble", "Footstep/walk tick", "Tiny soft pattering steps on wood with a faint satchel jingle.",
  ["v1", "v2", "v3", "v4"], 140, "800–1300 Hz", "P2", "Characters",
  "soft felt thump + tiny brass jingle, rounded 5 ms attack, no click", "Visual footstep dust puff + walk animation and caption 'Tumble moves'.")
S("SFX-CH-002", "Tumble", "Tumble hop", "Hop push-off and landing", "Quick springy 'boip' on jump and a lighter landing tap in the same clip.",
  ["v1", "v2", "v3"], 300, "600–1100 Hz", "P1", "Characters",
  "plucked rubber-band + felt tap, cartoon-soft, no squeak harshness", "Squash/stretch hop animation + dust puff; caption 'Hop'.")
S("SFX-CH-003", "Tumble", "Tumble pickup effort", "Tiny effort while lifting weight", "Short breathy 'hmph' chirp with a little strain, cute not pained.",
  ["v1", "v2", "v3"], 260, "500–900 Hz", "P2", "Characters",
  "soft breathy vocal-like synth chirp, non-verbal, rounded envelope", "Tumble brace/pickup animation + weight glyph; caption 'Lift'.")
S("SFX-CH-004", "Tumble", "Tumble happy/thank-you", "Happy chirp and paw pat", "Bright two-note chirp 'tk-tk!' with a warm rising tail.",
  ["v1", "v2"], 420, "900–1500 Hz", "P1", "Characters",
  "playful marimba-like chirp + tiny bell harmonic, major pentatonic C6/E6", "Tumble celebrate/thank-you pose + star sparkle; caption 'Thank you!'.")
S("SFX-CH-005", "Tumble", "Tumble worried", "Soft worried chirp", "Quiet downward two-note chirp, concerned but gentle, never whiny or sad-pet.",
  ["v1", "v2"], 380, "700–1000 Hz", "P2", "Characters",
  "muted wooden flute-like chirp, soft breath, minor third drop", "Tumble worried pose + amber concern icon; caption 'Uh-oh, let's steady it'.")
S("SFX-CH-006", "Tumble", "Tumble hint/point", "Little 'over here!' chirp", "Friendly up-gliding chirp with a tiny pointing 'ting'.",
  ["v1", "v2"], 360, "800–1400 Hz", "P2", "Characters",
  "rounded glockenspiel tick + breathy chirp, no voice", "Hint ghost pointer + highlighted target; caption 'Try here'.")

# ------------------------------------------------------------------ Walker character SFX (5 Walkers x 5)
WALKER_SOUNDS = [
    ("Grandpa", "SFX-CH-007", "warm steam-kettle hum", "low brass kettle purr 90–160 Hz with soft bell footfall", "gentle double-blink + kettle hum", "contented slow steam purr and lantern chime", "low concerned steam sigh", "warm steam-kettle celebration with three lantern bell notes"),
    ("Huff", "SFX-CH-012", "flustered breath and bell sneeze", "soft rising breathy inhale + muted brass bell 'choo'", "rising 'hhh—' inhale with tiny pot rattle", "relieved sniff and small garden bell", "embarrassed squeaky breath, no harshness", "happy small sneeze into soft hanky with mint-leaf shimmer"),
    ("Rumble", "SFX-CH-017", "deep furnace yawn", "low tuba-like hum with warm coal crackle and soft metal stretch", "sleepy tuba sigh and slow gear roll", "contented furnace purr with low bell", "worried low whimper-hum, gentle", "big cozy furnace stretch and warm chord hum"),
    ("Skitter", "SFX-CH-022", "toy wind-up chitter and wing whoosh", "fast springy clockwork chitter 700–1100 Hz with airy wing whoosh", "quick spring foot-taps and compass ping", "relieved bright whistle and ribbon flutter", "nervous stuttering clockwork flutter, gentle", "happy whistle run with fluttering ribbon feathers"),
    ("Elder", "SFX-CH-027", "low cello-like stone hum and warm bell", "deep cello/stone hum 60–130 Hz with warm bell and soft foot thump", "long slow stone hum with ember pulse", "warm low bell chord and orchard leaf shimmer", "slow quiet stone sigh, never ominous", "deep warm bell chord with orchard blossom shimmer"),
]
for wname, base, idle_desc, detail_idle, tell_desc, happy_desc, sad_desc, cele_desc in [
    (w[0], w[1], w[2], w[3], w[4], w[5], w[6], w[7]) for w in WALKER_SOUNDS
]:
    b = int(base.split("-")[-1])
    S(f"SFX-CH-{b:03d}", wname, wname, "Idle/breath loop cue", f"{wname}'s warm presence: {tell_desc}.",
      ["v1", "v2"], 1600, "wide gentle range", "P3", "Characters", detail_idle, f"{wname} idle animation + caption '{wname} rests'.")
    S(f"SFX-CH-{b+1:03d}", wname, wname, "Event telegraph / signature tell", f"{wname}'s unmistakable pre-event tell: {tell_desc}. This is the audio half of the event warning.",
      ["v1", "v2", "v3"], 1400, "±3% variation", "P1", "Characters", detail_idle + "; clear 15 ms onset, no sudden loud spike", f"Telegraph icon + label + countdown card (e.g. '{wname}: {tell_desc}'); caption stays for full warning.")
    S(f"SFX-CH-{b+2:03d}", wname, wname, "Happy reaction", f"{wname} reacts with quiet pleasure: {happy_desc}.",
      ["v1", "v2"], 900, "±2% variation", "P2", "Characters",
      "warm round motif note + character timbre, D5/G5", f"{wname} happy animation + heart/leaf badge; caption '{wname} is pleased'.")
    S(f"SFX-CH-{b+3:03d}", wname, wname, "Worried/soft sad reaction", f"{wname} reacts with gentle worry: {sad_desc}. Never shaming or alarming.",
      ["v1", "v2"], 1000, "±2% variation", "P2", "Characters",
      "soft fall of a minor third, muted timbre, slow attack", f"{wname} worried animation + amber 'Worried' label; caption 'Let's steady the deck together'.")
    S(f"SFX-CH-{b+4:03d}", wname, wname, "Celebrate", f"{wname} celebrates a level win: {cele_desc}.",
      ["v1", "v2"], 1800, "±2% variation", "P1", "Characters",
      "warm chord (C major add9) in character timbre, rounded tail, no cymbal crash", f"{wname} celebrate animation + petals; caption '{wname} gives a happy {('hum' if wname in ('Grandpa','Elder') else 'sigh' if wname == 'Rumble' else 'chirp' if wname == 'Huff' else 'whistle')}'.")

# ------------------------------------------------------------------ Gameplay SFX (SFX-GP-001..037)
S("SFX-GP-001", "Gameplay", "Objects", "Pickup light object", "Crisp small wooden lift with a soft cream ring.", ["v1", "v2", "v3"], 160, "C5, ±3%", "P1", "SFX", "short wooden tick + tiny paper rustle, 5 ms attack", "Object lifts with gold outline + 'Picked up' icon/chip.")
S("SFX-GP-002", "Gameplay", "Objects", "Pickup medium object", "Warmer, slightly lower wooden lift.", ["v1", "v2", "v3"], 180, "B4, ±3%", "P1", "SFX", "hollow wood knock + satchel tick, rounded", "Object lifts with gold outline + weight glyph.")
S("SFX-GP-003", "Gameplay", "Objects", "Pickup heavy counterweight", "Low effort-laden grunt-free thump and metal ring.", ["v1", "v2", "v3"], 280, "G4, ±3%", "P1", "SFX", "low iron-and-brass clunk, soft cloth scrape, no vocal", "Heavy carry pose + 'Heavy' chip + slow-step indicator.")
S("SFX-GP-004", "Gameplay", "Objects", "Place light/medium object", "Satisfying wooden set-down with a tiny bounce.", ["v1", "v2", "v3"], 200, "C5, ±3%", "P1", "SFX", "wooden tock + soft felt landing, no click", "Object placement squash + ring + 'Placed' icon.")
S("SFX-GP-005", "Gameplay", "Objects", "Place heavy object", "Deep soft thud with slight deck creak.", ["v1", "v2", "v3"], 320, "G4, ±3%", "P1", "SFX", "low wooden thud + short deck creak tail", "Dust puff at heavy object base + 'Heavy placed' chip.")
S("SFX-GP-006", "Gameplay", "Rope", "Rope tie or taut twang", "Rope cinches with a friendly twine creak; taut twang when holding an event.", ["v1", "v2", "v3"], 300, "D5, ±3%", "P1", "SFX", "braided rope friction + plucked hemp string, rounded", "Rope line becomes dashed/taut + 'Secured' check badge.")
S("SFX-GP-007", "Gameplay", "Spring", "Spring pad armed", "Bright spring click with a tiny coil boing.", ["v1", "v2", "v3"], 240, "D5, ±3%", "P1", "SFX", "metal coil tick + toy spring wobble", "Spring shows check pennant + 'Armed' chip.")
S("SFX-GP-008", "Gameplay", "Drowse", "Drowse node pickup/set down", "Soft sleepy sand squish, gentle and cute.", ["v1", "v2"], 260, "B4, ±3%", "P2", "SFX", "muffled sand puff + tiny snore-like blip, non-vocal", "Drowse squishes + sleepy icon; caption 'Grey Drowse is heavy'.")
S("SFX-GP-009", "Gameplay", "Valve", "Release valve opens", "Flower-valve wheel chirps and a gentle water swirl drains.", ["v1", "v2", "v3"], 420, "D5→E5, ±2%", "P1", "SFX", "brass wheel squeak + soft bubbling swirl, no gurgle menace", "Valve turns + teal swirl + check glyph 'Drained'.")
S("SFX-GP-010", "Gameplay", "Chime", "Waker Chime rings", "Clear warm brass chime with a rising bright harmonic.", ["v1", "v2", "v3", "v4"], 620, "E5→G5, ±2%", "P1", "SFX", "brass handbell + soft choir-like chime overtone, no bell toll doom", "Chime wave ring + check badge 'Chime awake'.")
S("SFX-GP-011", "Gameplay", "Drowse", "Drowse dissolves", "Grey clump sighs and scatters into soft petal sparkles.", ["v1", "v2", "v3"], 460, "G5, ±2%", "P1", "SFX", "airy sand release + mint-bell shimmer, rising tail", "Mint petals + 'Cleared' icon; weight drops on dial.")
S("SFX-GP-012", "Gameplay", "Chime", "Chime afterglow shimmer", "Warm shimmer tail after chime ring, signalling nearby Drowse is waking.", ["v1", "v2"], 700, "G5/C6, ±2%", "P2", "SFX", "soft glass/bell harmonic cluster, quiet -6 dB under chime", "Second ring cue + 'Nearby Drowse cleared' chip.")
S("SFX-GP-013", "Gameplay", "Beacon", "Beacon Bell rings/arms", "Cheerful arch bell rung by a tiny pull; brighter when level completes.", ["v1", "v2"], 700, "E5→A5, ±2%", "P1", "SFX", "small brass bell + warm wood squeak, celebratory not alarm", "Beacon flag + ring; caption 'Hold steady 2.0 s' or 'Level complete!'")
S("SFX-GP-014", "Gameplay", "Stack", "Stack snap", "Crisp wooden snap with small springy settle.", ["v1", "v2", "v3"], 200, "E5, ±3%", "P1", "SFX", "two wood taps + tiny spring settle, very short", "Stack bounce + height chip 'Stack 2/3'.")
S("SFX-GP-015", "Gameplay", "Hold", "Still-hold 0.5 s tick", "Soft rising tick for hold progress; higher pitch on centered ticks.", ["v1", "v2", "v3", "v4"], 150, "C5/D5/E5/G5", "P1", "SFX", "soft woodblock tick + tiny bell, quiet", "Ring segment fills + numeric 'x/2.0 s' + tick mark; caption 'Hold steady'.")
S("SFX-GP-016", "Gameplay", "Hold", "Still-hold reset", "Gentle inward chime when hold resets because the dial left the safe band.", ["v1", "v2"], 280, "G4→E4", "P2", "SFX", "soft two-note sigh, never buzzer", "Ring collapses + text 'Hold reset — back to green!'")
S("SFX-GP-017", "Gameplay", "Events", "Step telegraph", "Soft foot lift and deck creak warning before a step.", ["v1", "v2"], 1200, "150–400 Hz", "P1", "SFX", "wooden deck creak + gentle drum pulse, no alarm", "Forecast icon (foot) + label 'Grandpa's step' + countdown.")
S("SFX-GP-018", "Gameplay", "Events", "Sneeze telegraph", "Rising playful inhale with a tiny nose whistle before Huff's sneeze.", ["v1", "v2"], 1500, "300–700 Hz", "P1", "SFX", "breathy rising filtered noise + tiny snort, cartoon-soft", "Forecast icon (pollen swirl) + label 'Huff's sneeze' + countdown.")
S("SFX-GP-019", "Gameplay", "Events", "Roll telegraph", "Low gear roll wind-up with soft market pots rattling.", ["v1", "v2"], 1600, "120–320 Hz", "P1", "SFX", "slow metal gear turn + soft pot rattle, no rumble panic", "Forecast icon (rolling circle) + label 'Rumble rolls' + countdown.")
S("SFX-GP-020", "Gameplay", "Platform", "Platform detent", "Rail wheel click with a small cheerful bell tick.", ["v1", "v2", "v3"], 180, "F4, ±3%", "P2", "SFX", "wooden rail roll tick + tiny brass wheel, short", "Platform dips at detent + rail tick glow.")
S("SFX-GP-021", "Gameplay", "Events", "Run/bank/gust telegraph", "Quick rhythmic wind-up ticks and a soft airy sweep before Skitter's run or bank.", ["v1", "v2"], 1200, "400–900 Hz", "P1", "SFX", "fast clockwork ticks + airy wind sweep, no siren", "Forecast icon (wing/wind) + label 'Skitter runs/banks' + countdown.")
S("SFX-GP-022", "Gameplay", "Pin", "Hearth Pin collected", "Bright two-note pin chime with tiny bell cap jingle.", ["v1", "v2", "v3", "v4"], 360, "D5/E5/G5, ±2%", "P1", "SFX", "small brass pin bell + soft sparkle, third pin rises to E5/G5", "Pin flies to HUD + counter bumps + 'Pin n/3' caption.")
S("SFX-GP-023", "Gameplay", "Events", "Step fires", "Soft heavy foot-thump with deck creak; no impact harshness.", ["v1", "v2", "v3"], 420, "80–160 Hz", "P1", "SFX", "felt bass thump + wood creak, controlled low end", "Deck leans with step + 2 px dust puff + forecast countdown completes.")
S("SFX-GP-024", "Gameplay", "Events", "Sneeze fires", "Playful brass-bell 'choo!' with airy puff and tiny pot rattle.", ["v1", "v2", "v3"], 520, "200–500 Hz", "P1", "SFX", "soft bell sneeze + air puff, no harsh blast", "Deck impulse + pollen burst + 'Sneeze!' label + dust puffs.")
S("SFX-GP-025", "Gameplay", "Events", "Roll fires", "Low rolling brass-groan thump and settling pots.", ["v1", "v2", "v3"], 650, "100–260 Hz", "P1", "SFX", "slow gear roll + soft thump + pots settle, no roar", "Deck rolls/tilts visually + 'Roll!' label + dust line.")
S("SFX-GP-026", "Gameplay", "Spring", "Spring damps event", "Toy spring 'boing-dum' with a soft mint shimmer, clearly softer than the event hit.", ["v1", "v2", "v3"], 380, "G4→D5, ±3%", "P1", "SFX", "coiled spring boing + muffled thump, cartoon-soft", "Spring compresses + 'Event softened 35%' chip.")
S("SFX-GP-027", "Gameplay", "Mood", "Mood becomes Worried", "Gentle low two-note cue with a soft breath, not an alarm.", ["v1", "v2"], 520, "D4→B3", "P2", "SFX", "muted woodwind + tiny breath, soft attack", "Mood icon (worry face + 'Worried'), Walker animation, text 'Walker is worried — return to green'.")
S("SFX-GP-028", "Gameplay", "Mood", "Mood returns to Calm", "Warm rising two-note breath and a soft bell.", ["v1", "v2", "v3"], 560, "D4→G4, ±2%", "P1", "SFX", "warm rounded bell + breathy pad, gentle release", "Mood icon (leaf + 'Calm'), Walker relax animation, 'Walker is calm again' caption.")
S("SFX-GP-029", "Gameplay", "Mood", "Mood becomes Frightened", "Quick soft wobble-tremolo cue with a worried brass flicker, bounded and not scary.", ["v1", "v2"], 560, "C4→A3", "P2", "SFX", "gentle woodwind flutter + tiny brass shake, no harsh alarm", "Mood icon (wide eyes + 'Frightened'), Walker animation, text 'Stay in green for 3 s to calm'.")
S("SFX-GP-030", "Gameplay", "Homes", "Home creak/wobble", "Tiny storybook house creak with a soft window rattle.", ["v1", "v2"], 320, "300–500 Hz", "P2", "SFX", "short wood creak + window jingle, gentle", "Home lean animation + lantern wobble; caption 'Hold steady for the homes'.")
S("SFX-GP-031", "Gameplay", "Fail", "Tip-Out soft cushion catch", "Soft cushion 'whump', gentle exhale and a warm low note; no crash, no buzzer, no breaking wood.", ["v1", "v2"], 800, "G3/B3", "P1", "SFX", "padded pillow thump + soft breathy release, warm", "Cushions inflate + static 'Cushioned — everyone is safe' card; Retry focused.")
S("SFX-GP-032", "Gameplay", "Retry", "Retry whoosh", "Quick friendly page-turn whoosh and tiny bell as the level resets.", ["v1", "v2"], 420, "D5→G5", "P1", "SFX", "paper page whoosh + small upward bell, fast", "Fade-to-entry transition with 'Let's try again' card; playable within 1 s.")
S("SFX-GP-033", "Gameplay", "Complete", "Still-hold completes", "Warm three-note rising chime after the hold ring closes.", ["v1", "v2"], 600, "C5→E5→G5", "P1", "SFX", "bell/marimba three-note rise, rounded, bright but not loud", "Hold ring closes with check + star reveal begins + 'Steady!' caption.")
S("SFX-GP-034", "Gameplay", "Pin", "All three Pins bloom", "Three tiny pin bells ring in quick ascending order and settle together.", ["v1", "v2"], 520, "D5→E5→G5", "P2", "SFX", "three small brass pin bells, short and neat", "Pin trio bloom + '3/3 Pins' HUD text.")
S("SFX-GP-035", "Gameplay", "Events", "Bridge sway creak", "Long, gentle wooden bridge creak with two-toned rope tension, signalling two Walkers sharing the deck.", ["v1", "v2"], 1000, "100–280 Hz", "P1", "SFX", "slow timber creak + rope hum, warm, no groan menace", "Bridge sway forecast icon + label 'The bridge sways' + countdown.")
S("SFX-GP-036", "Gameplay", "Events", "Elder long-step telegraph", "Deep slow stone-brass foot lift with low cello hum; long warning for Elder's long_step.", ["v1", "v2"], 1900, "70–180 Hz", "P1", "SFX", "slow stone grind + cello-like hum + tiny ember pop", "Forecast icon (stone foot) + label 'Elder's long step' + countdown.")
S("SFX-GP-037", "Gameplay", "Dial", "Dial enters safe band", "Soft rising two-note chime when the needle first returns to the green safe arc.", ["v1", "v2", "v3"], 260, "D5→E5, ±2%", "P1", "SFX", "soft marimba/bell two-note, quiet, rounded", "Dial band overlay changes to solid green with check icon + label 'Safe'; no colour-only cue.")

# ------------------------------------------------------------------ UI SFX (SFX-UI-001..015)
def U(sid, action, desc, variants, length_ms, priority, detail, sound_off):
    S(sid, "UI", "UI", action, desc, variants, length_ms, "±2%", priority, "UI", detail, sound_off)

U("SFX-UI-001", "Button tap / confirm", "Warm wooden click with a tiny rising note.", ["v1", "v2", "v3"], 140, "P1", "soft wood tap + plucked note C5, 3 ms attack, no harsh click", "Button press animation + focus ring + label action.")
U("SFX-UI-002", "Back / secondary / pause", "Soft low wooden tock, gentle and inviting.", ["v1", "v2"], 150, "P1", "lower woodblock tock, warm, short", "Back/pause slide animation + focus returns to parent control.")
U("SFX-UI-003", "Navigation / hover / focus", "Feather-light tick for focus move.", ["v1", "v2", "v3"], 80, "P2", "very soft paper/wood tick, quiet", "Visible focus ring moves to control; screen reader announcement.")
U("SFX-UI-004", "Invalid / disabled / soft nudge", "Soft muted double-tick, never a buzzer.", ["v1", "v2"], 220, "P2", "felt muted 'tok-tok' at low level, no dissonance", "Cross badge + text caption 'Not quite — try the glowing slot'.")
U("SFX-UI-005", "Popup / dialog close", "Gentle paper-fold swish.", ["v1", "v2"], 180, "P2", "airy paper fold, no click", "Popup close animation + focus indicator.")
U("SFX-UI-006", "Hint panel open", "Soft page unfurl with tiny sparkle.", ["v1", "v2"], 280, "P2", "paper unfurl + one tiny glockenspiel note", "Hint panel opens with visible tab labels and icons.")
U("SFX-UI-007", "Undo", "Quick backward leaf-swish with tiny wooden pop.", ["v1", "v2"], 200, "P2", "wooden pop + reverse paper swish", "Undo ring animation + object snaps back + 'Undone' caption.")
U("SFX-UI-008", "Reset long-press complete", "Soft low bell and gentle whoosh, confirming level reset.", ["v1", "v2"], 360, "P2", "small bell + soft whoosh, no punishment tone", "Reset ring fills + 'Level reset' toast.")
U("SFX-UI-009", "Toggle on/off", "Two-part switch: low/high pluck for off/on.", ["v1", "v2"], 140, "P2", "small wooden lever pluck, pitch differs by state", "Knob slides + check/cross glyph and on/off text.")
U("SFX-UI-010", "Slider tick / setting change", "Tiny pitched tick with soft confirmation.", ["v1", "v2", "v3"], 90, "P3", "small woodblock tick, quiet", "Slider detent highlight + numeric value text.")
U("SFX-UI-011", "Story card in / page turn", "Soft parchment page turn with warm chime.", ["v1", "v2"], 360, "P2", "paper page + warm two-note bell, gentle", "Story card appears with full readable text + captions toggle; Skip visible.")
U("SFX-UI-012", "Star / result count-up tick", "Small rising chime per star, soft count-up ticks.", ["v1", "v2", "v3"], 220, "P2", "tiny bell/marimba notes C5–G5, rounded", "Stars fill + numeric count-up text reads final totals.")
U("SFX-UI-013", "Success / unlock / saved stamp", "Bright two-note check chime.", ["v1", "v2"], 320, "P2", "small bell + leaf rustle, happy and brief", "Check stamp + 'Done/Unlocked/Saved' caption.")
U("SFX-UI-014", "Gentle comfort / fail prompt", "Soft warm chord with no judgement, used on fail card.", ["v1", "v2"], 600, "P2", "low warm pad + soft bell, no sad trombone", "Fail card text 'Everyone is safe. Let's steady it together'; Retry focused.")
U("SFX-UI-015", "Toast / scroll / soft info", "Feather-soft pop and tiny paper slide.", ["v1", "v2"], 160, "P3", "soft puff + paper slide, very quiet", "Toast text + icon; accessible announcement.")

# ------------------------------------------------------------------ Win / milestone / story stingers
S("SFX-WIN-001", "Stinger", "Level complete 1★", "Level complete 1 star", "Warm rising four-note chord with soft bells and a gentle exhale; proud but calm.",
  ["main"], 1800, "G5 chord", "P1", "SFX", "marimba + felt piano + soft brass pad in G major, 200 ms pre-dip handled by mixer", "Result card shows 1 filled star + 'Steady!' text; Walker celebrate animation; captions on.")
S("SFX-WIN-002", "Stinger", "Level complete 2★", "Level complete 2 stars", "Slightly fuller version of WIN-001 adding a high bell answer and a second warm pulse.",
  ["main"], 2200, "G5→C6", "P1", "SFX", "same palette + celesta answer + soft tambourine-free shake", "Result card shows 2 filled stars + Pin trio check + captions.")
S("SFX-WIN-003", "Stinger", "Level complete 3★", "Level complete 3 stars (centered finish)", "Fullest level payoff: warm chord, bell flourish, little whistle-like breath and Walker hum layer; reserved for 3★/mastery.",
  ["main"], 2600, "G5→C6", "P1", "SFX", "marimba + felt piano + brass pad + celesta + soft breath pad, -16 LUFS programme", "Result card shows 3 filled stars + centered gold badge + 'Centered finish!' caption; Walker signature celebration.")
S("SFX-MILE-001", "Stinger", "Chapter milestone", "Chapter milestone / new Walker", "Grander 5-note motif with warm brass swells and a single bell; opens door to next Walker's music motif.",
  ["main"], 3600, "A5→C6", "P1", "SFX", "warm brass + marimba + soft choir-like pad (non-vocal), 250 ms pre-dip", "Chapter card with emblem, title, next Walker silhouette; captions and readable text.")
S("SFX-MILE-002", "Stinger", "Canon ending", "The Long Step ending", "Full emotional theme statement: gentle brass, celesta, warm strings-like pad, bell chorus and final held C6; never bombastic, 6 s tail.",
  ["main"], 6000, "C major, A5→C6", "P1", "SFX", "full storybook ensemble, warm rounded, -16 LUFS, no cymbal wash", "Herd dawn illustration + epilogue line + credits; full captions.")
S("SFX-MILE-003", "Stinger", "Bond bell", "Bond bell earned", "Small bright brass bell with leaf-rustle tail, intimate and personal.",
  ["main"], 700, "D5→G5", "P2", "SFX", "single handbell + soft leaf shake, quiet", "Bell icon flies to Log portrait + 'Bond n/3' caption.")
S("SFX-MILE-004", "Stinger", "All Pins collected", "All 72 Hearth Pins collected", "Warm bell-and-strings chime cascade resolving to a soft sunrise chord.",
  ["main"], 3200, "A5→C6", "P2", "SFX", "small bells arpeggio + warm pad, -16 LUFS", "'72/72 Pins' card with emblem + gold pin trio; no auto-advance.")
S("SFX-STORY-001", "Stinger", "Story reveal", "Quiet story reveal pad", "Soft three-second rising pad with a single distant bell, no jump or sting; supports reading.",
  ["main"], 3000, "E minor→G major", "P2", "SFX", "airy pad + soft harp-like pluck, -20 LUFS under dialogue silence", "Story card text + illustration; captions and replay in Walker Log.")

# ------------------------------------------------------------------ Music cues and adaptive stems
M("MUS-001", "Wobbleton Morning", "Main menu, map idle, boot after first load", "Warm, curious, welcoming; morning light on a living world", 92, "G major", "1:36 loop", "bar 1 beat 1, bar 33 beat 1", "800 ms in / 600 ms out",
  [("base", "felt piano + warm pad + soft walking bass; steady gentle heartbeat"),
   ("melody", "marimba/glockenspiel melody with playful rising fifths, enters on menu idle after 6 s"),
   ("chimes", "tiny lantern bell + soft steam-kettle texture accents every 8 bars, adds at chapter progress")],
  "SCR-MENU-01, SCR-MAP-01, SCR-BOOT-01")
M("MUS-002", "Lantern Steps", "Grandpa levels, CH-01, and CH-03-03/03-05", "Gentle, steady, affectionate; a giant's slow confident walk", 84, "C major", "1:28 loop", "bar 1 beat 1, bar 29 beat 1", "700 ms in / 500 ms out",
  [("base", "warm felt piano + soft cello-like low pad + gentle footfall pulse"),
   ("melody", "wooden flute-like reed melody, kind and slightly wry, enters at level start + 4 s"),
   ("steam", "soft steam-kettle purr and lantern chimes every 4 bars, rises when T is steady")],
  "LVL-01-*, LVL-03-03, LVL-03-05, STB-001..007")
M("MUS-003", "Pollen Waltz", "Huff levels, CH-02 opening", "Light, shy, playful waltz with a sneeze waiting in the wings", 96, "F major", "1:20 loop", "bar 1 beat 1, bar 33 beat 1", "700 ms in / 500 ms out",
  [("base", "plucked harp-like pattern + soft bassoon-like pad + 3/4 foot taps"),
   ("melody", "rounded clarinet-like toy melody, tip-toes and little trills"),
   ("pollen", "tiny glockenspiel/pollen puffs and a gentle brass-bell sneeze echo on event windows")],
  "LVL-02-01, LVL-02-02, LVL-03-01")
M("MUS-004", "Coal-Light Lullaby", "Rumble levels, CH-02 middle, CH-03-02", "Cozy dusk, sleepy and warm, furnace glow", 76, "D major", "1:32 loop", "bar 1 beat 1, bar 25 beat 1", "800 ms in / 600 ms out",
  [("base", "soft electric-piano-like felt keys + warm sub pad + slow rocking 6/8"),
   ("melody", "sleepy muted-trumpet/tuba-like pulse and music-box motif"),
   ("furnace", "coal crackle, soft warm gear hum and distant market chimes")],
  "LVL-02-03, LVL-02-04, LVL-03-02")
M("MUS-005", "Compass Feathers", "Skitter levels, CH-02-05/06, CH-03-04/06, calm sky", "Airy, bright, a little nervous then brave; wind and wings", 104, "A minor → C major", "1:24 loop", "bar 1 beat 1, bar 29 beat 1", "600 ms in / 500 ms out",
  [("base", "light pizzicato-like plucks + airy pad + quick clockwork tick"),
   ("melody", "bright reed/whistle-like motif with rising 4ths, steadier when safe"),
   ("wind", "brushed wind, feather flutter and tiny wing-gear ticks; grows during run/bank")],
  "LVL-02-05, LVL-02-06, LVL-03-04, LVL-03-06")
M("MUS-006", "Grey Drift", "CH-03 story levels, Drowse mystery, Walker Log reveal", "Quiet mystery, tender unease, never horror", 80, "E minor", "1:30 loop", "bar 1 beat 1, bar 25 beat 1", "800 ms in / 600 ms out",
  [("base", "low felt piano + glassy pad + distant soft pulse"),
   ("tension", "cello-like low ostinato and soft airy tremolo when |T| is warning/danger"),
   ("chime", "distant Waker Chime harmonic and warm bell glints when goals complete")],
  "LVL-03-01..03-06, STB-015..020")
M("MUS-007", "First Hearth", "Elder levels CH-04 and pre-finale", "Reverent, warm, ancient, hopeful; a giant remembering why he walks", 72, "Bb major", "1:40 loop", "bar 1 beat 1, bar 25 beat 1", "900 ms in / 700 ms out",
  [("base", "deep warm strings-like pad + felt piano + slow stone-brass pulse"),
   ("melody", "cello-like theme with simple rising 5ths and orchard bell answers"),
   ("hearth", "ember crackle, soft low bell and distant herd footfalls every 8 bars")],
  "LVL-04-01..04-06, STB-021..027")
M("MUS-008", "The Long Step", "Canon ending, credits, finale victory", "Full-hearted release, gratitude, dawn after a long walk", 88, "C major", "2:00 loop for credits; one-shot 30 s swell for ending", "bar 1 beat 1, bar 33 beat 1 for loop", "1000 ms in / 1200 ms out",
  [("base", "felt piano + warm strings-like pad + gentle walking bass"),
   ("swell", "full warm brass + celesta + soft non-vocal choir-like pad, enters at STB-027"),
   ("finale", "bell chorus, marimba arpeggio and hero melody in C major, plays through credits")],
  "STB-027, STB-028, SCR-CRED-01, DM-020")

# ------------------------------------------------------------------ Haptics
HAPTICS += [
    {"id": "HAP-001", "event": "Tick / hop / pickup / hold tick", "pattern": "Single 8 ms light tap", "strength": "Light (0.25)", "support": "Android/iOS haptic engine; gamepad rumble low", "off": "Settings haptics toggle; visual tick + SFX always present"},
    {"id": "HAP-002", "event": "Dial safe / valve / arrow tool ready", "pattern": "Two 8 ms taps, 60 ms apart", "strength": "Light (0.3)", "support": "Mobile; gamepad low", "off": "Settings toggle; visual check + SFX"},
    {"id": "HAP-003", "event": "Pin / Drowse cleared / Bond bell / light double", "pattern": "Two 12 ms pulses, 70 ms apart", "strength": "Light-medium (0.4)", "support": "Mobile; gamepad low", "off": "Settings toggle; visual sparkle + SFX"},
    {"id": "HAP-004", "event": "Burst / chime / spring damp / story reveal", "pattern": "Three 10 ms pulses ramping 0.3→0.5, 90 ms apart", "strength": "Medium (0.5)", "support": "Mobile; gamepad medium", "off": "Settings toggle; visual ring + SFX"},
    {"id": "HAP-005", "event": "Level payoff / star fill", "pattern": "Single 24 ms strong pulse followed by 12 ms soft echo", "strength": "Strong (0.75)", "support": "Mobile; gamepad medium-strong", "off": "Settings toggle; visual star fill + SFX"},
    {"id": "HAP-006", "event": "Milestone / ending / all Pins", "pattern": "Slow warm 45 ms pulse, 30 ms pause, 45 ms fade-out", "strength": "Medium (0.55), long", "support": "Mobile; gamepad medium", "off": "Settings toggle; visual card + SFX"},
    {"id": "HAP-007", "event": "Fail comfort / retry", "pattern": "Two soft 15 ms pulses, gentle", "strength": "Light (0.25)", "support": "Mobile; gamepad low", "off": "Settings toggle; visual cushion + SFX; never required"},
]
