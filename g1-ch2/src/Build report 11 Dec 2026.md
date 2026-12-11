# G1 Chapter 2 Electricity: build report

Built 10 to 11 December 2026 with the lesson-gold-standard skill, matched to the LSS Chapter 10 Heat deck. Built from the science-decks GitHub repo and artifacts only, because the main PC was out.

## Links

| Deck | Lesson | Studio twin |
|---|---|---|
| Landing page | https://claude.ai/artifact/1gwDeVmxZaW5YmktnZ25oU | |
| L1 How are current, voltage and resistance measured? | https://claude.ai/artifact/UpZgesQFfEeeehjb7y6cgh | https://claude.ai/artifact/9YKqCxQgpkJwdabUE9c1n5 |
| L2 How do we draw and read circuit diagrams? | https://claude.ai/artifact/UWNi4wmxt7Q5qFC9jo9s2g | https://claude.ai/artifact/GciZq3Mdju2SbaZkm2mDuN |
| L3 Current and voltage in series and parallel | https://claude.ai/artifact/G6GLVQ832Vv97enL39oBt5 | https://claude.ai/artifact/Loc3vkcHmwGEMLQ5EsaEdc |
| L4 Why homes are wired in parallel | https://claude.ai/artifact/Nm6r1kzmY6tfCK3Z6ishSt | https://claude.ai/artifact/PrNJh11HTnSxwAzXitgYia |
| L5 Ratings and power | https://claude.ai/artifact/PdGRMVP9LQ8LEPhn3ez29y | https://claude.ai/artifact/GvEonwHwxTJChie2a4YzBp |
| L6 Cost of electricity and saving energy | https://claude.ai/artifact/UBqJQFpx2afPRzhDsevVoh | https://claude.ai/artifact/TMmkbius5g71jrXoqhDJon |
| Revision guide | https://claude.ai/artifact/97YBasXKUraGbSwFuvB3Se | |
| Revision sheet (fill in the blanks) | https://claude.ai/artifact/EGsUHXkabnvE5yTH1kJast | |

All six decks are on the K123 row of the Decks 2027 launcher. The sources are on the `g1-ch2-build` branch of the science-decks repo, folder `g1-ch2`.

## Lab slides

Multimeter Bench and Wire the Flat (round 2), Lights On and Two Paths Lab (round 3) and Plug Meter Lab (round 4) are in the decks. Only Bill Buster still shows Coming soon, and its questions are not in the Hub yet.

| Lesson | Slide ids | Simulation |
|---|---|---|
| L1 | c1-lab-current, c1-lab-voltage, c1-lab-resist | Multimeter Bench, in the deck since 11 Dec (round 2) |
| L2 | c2-lab-lights, c2-lab-lights2 | Lights On, in the deck since 11 Dec (round 3) |
| L3 | c3-lab-cur, c3-lab-volt | Two Paths Lab, in the deck since 11 Dec (round 3) |
| L4 | c4-lab-eff | Two Paths Lab, in the deck since 11 Dec (round 3) |
| L4 | c4-lab-flat | Wire the Flat, in the deck since 11 Dec (round 2) |
| L5 | c5-lab-ratings, c5-lab-bench | Plug Meter Lab, in the deck since 11 Dec (round 4) |
| L6 | c6-lab-bill, c6-lab-bill2 | Bill Buster |

## Checks run on the final builds

| Check | L1 | L2 | L3 | L4 | L5 | L6 |
|---|---|---|---|---|---|---|
| checks.js at 1024x768, 1366x768, 1440x900, 1277x633 | AT STANDARD | AT STANDARD | AT STANDARD | AT STANDARD | AT STANDARD | AT STANDARD |
| voicecheck | VOICE OK | VOICE OK | VOICE OK | VOICE OK | VOICE OK | VOICE OK |
| storyfit (1280x720 to 1920x1080) | OK | OK | OK | OK | OK | OK |
| photofit | FIT | FIT | FIT | FIT | FIT | FIT |
| framefit | FIT | FIT | FIT | FIT | FIT | FIT |
| flicker | FREE | FREE | FREE | FREE | FREE | FREE |
| present (Teacher Hub presenter view) | OK | OK | OK | OK | OK | OK |
| opens | OK | OK | OK | OK | OK | OK |
| comics lettering | OK | OK | OK | OK | OK | OK |
| warp | shown | shown | shown | shown | shown | shown |
| Play-through, every wrong option tried, Chrome 1024x768 | PLAY OK, 112 states | PLAY OK, 123 | PLAY OK, 88 | PLAY OK, 72 | PLAY OK, 109 | PLAY OK, 102 |
| Play-through, Chrome 1277x633 | PLAY OK | PLAY OK | PLAY OK | PLAY OK | PLAY OK | PLAY OK |
| Play-through, WebKit with touch, 1024x768 | PLAY OK | PLAY OK | PLAY OK | PLAY OK | PLAY OK | PLAY OK |
| Studio test (edit a heading, hide a slide, save both copies, reopen) | OK | OK | OK | OK | OK | OK |

Revision guide: every option gives feedback (48), every model answer opens (8 of 8), every calculation step works (5 of 5), smallest text 12.5 px, tested at 1024x768, 820x1180 and 1280x720. Revision sheet: 59 blanks, every part check reads all correct.

## Photos

12 of 49 photos are real (Wikimedia Commons and NASA). The other 37 show a grey "Photo to come" card that says what the photo must show. Wikimedia only let the build sandbox download about one file every 10 to 15 minutes, and its API was blocked. No question depends on a photo for its values, so no Canva images were made. The list, with a Commons file to try for many of them, is in `Photo to-do.md`.

## Changes from the outline

- One L4 video candidate (W6ewBficMIo) was replaced because YouTube refused to show it outside YouTube (oEmbed 403).
- Cards, options and feedback on c1-ammeter, c1-voltage, c1-resist, c2-series, c3-volt and c6-waste were shortened so they fit at 1024x768. No question changed what it asks.
- In c6-calc1 the tariff (28.59 cents per kW h before GST) was moved into the question so the readings table fits.

## Not checked

- The videos themselves. Claude cannot watch them, so please preview each one.
- A real iPad (Safari gestures and full screen).
- Teacher Hub sign-in with real student accounts.
- Saving from the Studio inside the artifact viewer. The viewer does not allow pages to download files, so open the Studio twin from a downloaded copy to save edits.
- The comic art. All comics show placeholder stick figures until the ChatGPT art is made from the comic art prompt files.

## Round 2, 11 December 2026: two labs in, more photos

### Multimeter Bench and Wire the Flat are in the decks

| Simulation | Artifact and version | Slides | Opens with | Task ids |
|---|---|---|---|---|
| Multimeter Bench | "G1 Ch2 Sim Multimeter Bench", 6f5d6841-ed54-4fcf-9228-6d086905833e, v1796936960-7191, 302 118 bytes, sha256 cda50157… | c1-lab-current, c1-lab-voltage, c1-lab-resist | `?scene=current`, `?scene=voltage`, `?scene=resistance` (from its build record) | g1c2l1-mb-1 to 3, 4 to 5, 6 to 7 |
| Wire the Flat | "G1 Ch2 Game Wire the Flat", d67038c8-09b0-4dba-ab06-703138f5a63a, v1796932395-2c37, 313 783 bytes, sha256 9a8b758f… | c4-lab-flat | no parameter (the game starts at Level 1) | g1c2l4-wf-1 to 5 |

- **Copied whole.** Each file was read from its artifact, checked against list_files (size and sha256), and is kept as base64 in the deck. The copy in each deck and in both Studio saves decodes to the same sha256.
- **The G1 Ch1 way.** The lab style, the two simulation blocks and the bridge are put into the deck before the new look and the Studio are applied, so the twin's stored source registers each of them (data-sk). Save editable copy and Save student copy both keep the simulations byte for byte.
- **The Heat lab look** with each simulation's opening screen (screenshot at 1280x800, one per Multimeter Bench scene), "Open the lab" or "Play the game", the answered count, one dot per question and the answers list in the Teacher Hub presenter view. The descriptions on the cards are the ones from the approved outline.
- **Back pauses and unloads.** Back (or Escape) posts {type:'pause'} to the simulation and removes its frame 150 ms later. Opening the lab again loads it fresh. Answers already sent stay in the Hub record and the dots stay green.
- **Task ids kept.** The 12 simulation questions are now in the Hub task list under the simulations' own ids, with their stems and answers from each simulation's QUESTIONS list. "questions as built.md" now lists 173 tasks.
- **Polish still to come.** Both simulations pass every rule in your simcheck audit and pause on hide, pagehide and the deck's pause and resume messages. Their polish scores are 5 to 7 (Multimeter Bench, final critic: A, B and C at 5 to 7, D at 5) and wait for your sprites (prompt files "G1 Ch2 Multimeter Bench Graphic Prompts.md" and "G1 Ch2 Wire the Flat Graphic Prompts.md") and a design call. When a new version is ready, replace `sims/final/mb.html` or `wf.html`, update its sha256 in `sims/embed_g1c2.py`, and rebuild.
- Lights On and Two Paths Lab (getting last fixes), Plug Meter Lab and Bill Buster (not built yet) still show Coming soon.

### Photos

Four more real photos from Wikimedia Commons, downloaded one at a time with pauses: rheostat (Stephanie cheks, CC BY-SA 4.0), battery holder (Limor, Flickr, CC BY 2.0), lamp holder (Jnestorius, CC BY-SA) and fuses (Medvedev, CC BY-SA 3.0). 15 of 49 are real now, 34 are still placeholders. Commons answered almost every other request with "too many requests". Photo to-do.md is updated.

### Checks on the round 2 builds

| Check | L1 | L2 | L3 | L4 | L5 |
|---|---|---|---|---|---|
| checks.js at four sizes, voicecheck, storyfit, photofit, framefit, flicker, present, opens, comics, warp | all pass | all pass | all pass | all pass | all pass |
| Lab play-through, Chrome 1280x720 and 1277x633, every wrong option | PLAY OK, 115 states, 3 labs | PLAY OK at 1277x633 (no lab) | | PLAY OK, 73 states, 1 lab | |
| Lab play-through, WebKit with touch, 1024x768 | PLAY OK | | | PLAY OK | |
| WebKit walk with each lab opened and left | 3 of 3 | | | 1 of 1 | |
| Studio test (both saves keep the simulations byte for byte, a lab opens and closes in each saved file) | STUDIO OK | STUDIO OK | STUDIO OK | STUDIO OK | STUDIO OK |

Each lab walk: the lab opens full screen with the right scene, every task id sent the way the simulation sends it reaches the Hub record, Back sends {type:'pause'} (the simulation confirms it), the frame is gone, every dot is green and the count is right, the lab reopens fresh and Escape closes it. No script errors anywhere. L6 did not change in this round.

The simulations' own questions were not played inside the deck. Your simcheck audit and the build records cover them.

## Round 3, 11 December 2026: Lights On and Two Paths Lab in

| Simulation | Artifact and version | Slides | Opens with | Task ids |
|---|---|---|---|---|
| Lights On | "G1 Ch2 Sim Lights On", 6f388920-d664-48fa-8753-c26a9c04819e, v1796939956-3540 (latest published), 618 528 bytes, sha256 a19e5cf5… | c2-lab-lights | `?level=1` (Levels 1 to 3, from its build record) | g1c2l2-lo-1, 2, 3 and 6 |
| | | c2-lab-lights2 | `?level=4` | g1c2l2-lo-4 and 5 |
| Two Paths Lab | "G1 Ch2 Sim Two Paths Lab", 1208c1a5-f24c-48b9-b11f-e9afc320f9b7, v1796942783-c1ee, 300 352 bytes, sha256 8f205b3b… | c3-lab-cur | `?scene=current` | g1c2l3-tp-1 and 2 |
| | | c3-lab-volt | `?scene=voltage` | g1c2l3-tp-3 to 6 |
| | | c4-lab-eff | `?scene=resistance` | g1c2l4-tp-7 to 10 |

- Put in the same way as round 2: copied byte for byte (each copy decodes to the artifact's sha256), registered in the twin's stored source, the Heat lab look with each opening screen, Back pauses and unloads, task ids kept. "questions as built.md" now lists 189 tasks, 28 of them answered inside the simulations.
- **Scene 4 of Two Paths Lab (faulty component).** Its build record places it in Lesson 4 after c4-lab-eff, but no slide opens it with `?scene=faulty`. Students reach it inside the lab from c4-lab-eff (the scene buttons and "Next scene"), so its two questions (tp-9 and tp-10) are listed on c4-lab-eff with the effective resistance questions. Tell me if you would rather give it its own lab slide.
- **Lights On reads its level differently.** It reads the page address directly instead of through URLSearchParams, so the bridge now passes the slide's parameter to every `location.search` read in a simulation. Multimeter Bench and Wire the Flat behave exactly as before.
- **Lights On keeps progress on the device.** Inside the deck it still saves its progress in the browser, so a student who opens c2-lab-lights2 after c2-lab-lights finds their earlier levels lit. The level in the slide's address always wins.
- Polish: both pass your simcheck audit. Lights On's critic scores are 4 to 7 and its six blockers to 8 (side panel width, questions in the panel, two amber items, feedback in two places, type sizes, sprites) are in its build record for your design call. Two Paths Lab scores 4 to 7 and waits for its photo and sprites.
- Plug Meter Lab (being built) and Bill Buster (to follow) still show Coming soon.

### The Escape key (for Mr Cedric)

Escape closes a lab only when the deck has the keyboard. Once a student taps or clicks inside a simulation, the keyboard belongs to the simulation, so Escape does nothing there and **Back to the slides** is the way out. On an iPad there is no Escape key, so this only matters on your laptop. The Ch1 and Heat decks work the same way. The tests now press Escape after putting the focus back on the deck, and use Back everywhere else. If you want Escape to work from inside a simulation too, each simulation would need to pass the key to the deck (for example `{type:'close'}` on Escape), which is a change for its builder.

### Checks on the round 3 builds (L2, L3, L4)

| Check | L2 | L3 | L4 |
|---|---|---|---|
| checks.js at four sizes, voicecheck, storyfit, photofit, framefit, flicker, present, opens, comics, warp | all pass | all pass | all pass |
| Lab play-through, Chrome 1280x720 and 1277x633, every wrong option | PLAY OK, 125 states, 2 labs | PLAY OK, 90 states, 2 labs | PLAY OK, 74 states, 2 labs |
| Lab play-through and walk, WebKit with touch, 1024x768 | PLAY OK, 2 of 2 labs | PLAY OK, 2 of 2 labs | PLAY OK, 2 of 2 labs |
| Studio test (both saves keep the simulations byte for byte, a lab opens and closes in each saved file) | STUDIO OK | STUDIO OK | STUDIO OK |

Every lab walk passed (16 of 16 across the runs): the right level or scene opens, every task id reaches the Hub record, Back sends {type:'pause'} and the simulation confirms it, the frame is gone, the dots and count are right, the lab reopens fresh and Escape (with the deck focused) closes it. No script errors. L1, L5 and L6 did not change in this round.

## Round 4, 11 December 2026: Plug Meter Lab in, Bill Buster not published yet

| Simulation | Artifact and version | Slides | Opens with | Task ids |
|---|---|---|---|---|
| Plug Meter Lab | "G1 Ch2 Sim Plug Meter Lab", 53cd9359-f4c9-4fbd-bc1a-25c6012c07fc, v1796953573-b7d7 (latest published), 313 907 bytes, sha256 e54314cc… | c5-lab-ratings | `?part=ratings` (from its build record) | g1c2l5-pm-1 to 4 |
| | | c5-lab-bench | `?part=bench` | g1c2l5-pm-5 and 6 |

- **Quick simcheck audit before embedding** (simaudit.py at all five sizes): every source check passes and there are no FAIL lines at any size.
- **Pause on hide**, checked through the simulation's own test hook in Chromium and WebKit: running at load, halted on the deck's {type:'pause'}, running on {type:'resume'}, halted when the page is hidden, running when it is visible again, halted on pagehide, running on pageshow. No script errors.
- Put in the same way as rounds 2 and 3: byte for byte (the copy decodes to the artifact's sha256), registered in the twin's stored source, the Heat lab look with each part's opening screen, Back pauses and unloads, task ids kept. "questions as built.md" now lists 195 tasks, 34 of them answered inside the simulations.
- Polish: the build record's final critic scores are 4 to 7, with five blockers to 8 for your design call (the model is not the focal point, the cramped 1277x633 layout, P = IV typed in two places, the panel swinging between crowded and empty, and the sprites). The three photo licences inside the simulation still need reading from their Commons pages.
- **Bill Buster** ("G1 Ch2 Game Bill Buster") is not published yet: no artifact of that name was found. c6-lab-bill and c6-lab-bill2 still show Coming soon.

### Checks on the round 4 build (L5)

| Check | L5 |
|---|---|
| checks.js at four sizes, voicecheck, storyfit, photofit, framefit, flicker, present, opens, comics, warp | all pass |
| Lab play-through, Chrome 1280x720 and 1277x633, every wrong option | PLAY OK, 111 states, 2 labs |
| Lab play-through and walk, WebKit with touch, 1024x768 | PLAY OK, 2 of 2 labs |
| Studio test (both saves keep Plug Meter Lab byte for byte, a lab opens and closes in each saved file) | STUDIO OK |

Each lab walk opened the right part, every task id reached the Hub record, Back sent {type:'pause'} and the simulation confirmed it, the frame was gone, the dots and count were right, and the lab reopened fresh. No script errors. L1 to L4 and L6 did not change in this round.

**A small thing the 1280x720 run found.** The first L5 run at 1280x720 stopped on c5-rate: the mouse, left where the previous slide's button had been, rested on the bottom edge of the next Check button. The engine lifts every button by 1 px on hover (`button:not(:disabled):hover{translate:-1px -1px}`), so the button moved off the pointer, dropped back under it and lifted again, every frame. It only happens with a mouse resting exactly on a button's edge, it is in every deck built on this engine (not new in this round), and a click still works. The play-through now moves the mouse away between slides, and the rerun passed. If you ever see a button shiver on your laptop, that is the cause, and removing that hover line from the engine would stop it.
