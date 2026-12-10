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

## Lab slides (all show Coming soon, their questions are not in the Hub yet)

| Lesson | Slide ids | Simulation |
|---|---|---|
| L1 | c1-lab-current, c1-lab-voltage, c1-lab-resist | Multimeter Bench |
| L2 | c2-lab-lights, c2-lab-lights2 | Lights On |
| L3 | c3-lab-cur, c3-lab-volt | Two Paths Lab |
| L4 | c4-lab-eff | Two Paths Lab |
| L4 | c4-lab-flat | Wire the Flat |
| L5 | c5-lab-ratings, c5-lab-bench | Plug Meter Lab |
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
