---
title: "Trial of Swordmancy"
description: "Trial of Swordmancy is a Wuling combat mode that pays Wuling Stock Bills by the Battle Points drawn."
appliesTo: "Arknights: Endfield, global service, Version 1.7; game data 1.7"
caveat: "Over 10 Battle Points triggers Data Overflow: the Battle Points total resets to 0 and the enemies drawn gain 30 levels."
lastVerified: 2026-12-10
effectiveDate: 2026-11-25
aliases:
  - "選劍演武"
  - "选剑演武"
  - "選剣演武"
  - "선검 연무"
sources:
  - title: "In-game tutorials and rule texts of Trial of Swordmancy, WikiTutorialPageTable (game data 1.7)"
    url: https://github.com/rmxlinux/EndfieldData/blob/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg/WikiTutorialPageTable.json
  - title: "Draws, trials per day, decks, SimulationTrainingConst (game data 1.7)"
    url: https://github.com/rmxlinux/EndfieldData/blob/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg/SimulationTrainingConst.json
  - title: "Trial Arena levels, SimulationTrainingLevelTable (game data 1.7)"
    url: https://github.com/rmxlinux/EndfieldData/blob/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg/SimulationTrainingLevelTable.json
  - title: "Dataplates, SimulationTrainingCardTable (game data 1.7)"
    url: https://github.com/rmxlinux/EndfieldData/blob/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg/SimulationTrainingCardTable.json
  - title: "Decks, SimulationTrainingCardPoolTable (game data 1.7)"
    url: https://github.com/rmxlinux/EndfieldData/blob/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg/SimulationTrainingCardPoolTable.json
  - title: "rmxlinux/EndfieldData, game tables (1.7, 2026-11-25)"
    url: https://github.com/rmxlinux/EndfieldData/tree/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg
  - title: "Endfield Talos Wiki, Facility (Regional Development)"
    url: https://endfield.wiki.gg/wiki/Facility_%28Regional_Development%29
---

## Rules

- Trial of Swordmancy opens when the side mission [Trial of Swordmancy] reaches [Activate Trial Arena]. Complete the side mission [Deep Vaulted Steel] to unlock [Trial of Swordmancy].
- A trial draws up to 5 Dataplates, then all their enemies attack at once. A Dataplate carries 1 to 5 Battle Points; defeating every enemy pays Wuling Stock Bills by the Battle Points total.
- Every enemy on a Dataplate is level 60.
- 3 rewarded trials a day. After them, Free Trial Mode has no limit and no trial rewards; after a number of free trials in a day, enemy drops fall sharply until the next day.
- Rewards Doubling opens at Trial Arena level 2. It is set after the first draw and before the third; a won trial then pays double.
- Abandon: 3 times a day; each Abandon after that costs one rewarded trial.
- The deck changes every 3 days among 7 decks, which differ in size and enemies.
- Raising the Trial Arena level takes progress in the mission [Trial of Swordmancy] and Wuling Stock Bills.

## Trial Arena levels

| Level | Cost (Wuling Stock Bill) | Regional Development Metric | Rewards Doubling per day | Most per trial |
| --- | --- | --- | --- | --- |
| 1 | 10,000 | 800 | 0 | 30,000 |
| 2 | 150,000 | 1,000 | 1 | 60,000 |
| 3 | 600,000 | 1,500 | 2 | 100,000 |
| 4 | 1,600,000 | 2,400 | 2 | 160,000 |

The English fan wiki's facility list gives the level 1 and 2 costs as 30,000 and 60,000 Wuling Stock Bills[^1].

## Trial Rewards

Wuling Stock Bills for a won rewarded trial, by Battle Points total and Trial Arena level, before Rewards Doubling.

| Battle Points total | Level 1 | Level 2 | Level 3 | Level 4 |
| --- | --- | --- | --- | --- |
| 1 | 500 | 750 | 1,000 | 1,000 |
| 2 | 800 | 1,500 | 2,000 | 2,000 |
| 3 | 1,200 | 2,400 | 4,000 | 4,000 |
| 4 | 2,000 | 3,600 | 6,000 | 7,500 |
| 5 | 3,000 | 6,000 | 10,000 | 12,000 |
| 6 | 5,000 | 10,000 | 15,000 | 20,000 |
| 7 | 8,000 | 16,000 | 25,000 | 36,000 |
| 8 | 12,000 | 24,000 | 40,000 | 60,000 |
| 9 | 20,000 | 40,000 | 60,000 | 100,000 |
| 10 | 30,000 | 60,000 | 100,000 | 160,000 |

## Dataplates

| Enemy | Battle Points | Deck 1 | Deck 2 | Deck 3 | Deck 4 | Deck 5 | Deck 6 | Deck 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Ram ×1 | 1 | 1 | – | 1 | – | 1 | 1 | 2 |
| Firemist Originium Slug ×2 | 1 | 2 | 1 | 2 | 1 | 2 | 1 | 2 |
| Mudflow ×2 | 1 | 2 | 1 | 2 | 1 | 2 | 1 | 2 |
| Road Plunderer ×1 | 1 | – | 2 | 2 | 1 | 1 | 1 | 2 |
| Grove Archer ×2 | 2 | 2 | – | 1 | 3 | 1 | 1 | 2 |
| Bonekrusher Infiltrator ×1 | 2 | – | 1 | 1 | 1 | 1 | 2 | 2 |
| Hedron ×2 | 2 | 2 | 2 | – | 3 | 2 | 2 | 1 |
| Waterlamp ×2 | 2 | 1 | 2 | 1 | – | 2 | – | – |
| Æthillu ×2 | 3 | – | – | 2 | 3 | 1 | 1 | 1 |
| Prism ×2 | 3 | 2 | 2 | 2 | 3 | 3 | 2 | 1 |
| Heavy Ram ×1 | 3 | 1 | 2 | 2 | – | 2 | – | – |
| Bonekrusher Vanguard ×2 | 3 | 2 | 2 | 1 | 1 | 3 | 1 | – |
| Bonekrusher Pyromancer ×1 | 4 | 2 | – | – | 2 | – | – | 1 |
| Bonekrusher Arsonist ×1 | 4 | 2 | – | – | – | 1 | – | – |
| Quillbeast ×1 | 4 | – | 1 | 1 | 2 | 1 | 2 | – |
| Nimbus Razor ×1 | 4 | – | 2 | 1 | – | 1 | 2 | – |
| Tidewalker ×1 | 4 | – | 1 | – | – | 1 | 2 | – |
| Elite Executioner ×1 | 4 | 2 | – | – | – | – | – | 1 |
| Tunneling Nidwyrm ×1 | 4 | 2 | – | – | 2 | – | – | 2 |
| Heavy Sting α ×1 | 4 | – | – | – | 1 | – | 2 | 1 |
| Cloud Stalker ×1 | 4 | – | 2 | 1 | – | – | – | – |
| Bonekrusher Siegeknuckles ×1 | 5 | 1 | – | 1 | – | 1 | 2 | 2 |
| Bonekrusher Ballista ×1 | 5 | 2 | – | 1 | 2 | – | 2 | 1 |
| Effigy ×1 | 5 | 2 | – | – | 1 | – | – | 2 |
| Axe Armorbeast ×1 | 5 | – | 2 | 1 | – | – | 2 | – |
| Hill Smasher ×1 | 5 | – | 2 | 2 | 2 | 1 | – | – |
| Spotted Rakerbeast ×1 | 5 | – | 2 | 1 | – | 1 | – | 2 |
| Bonekrusher Ripptusk ×2 | 5 | 1 | 1 | 1 | – | – | 1 | 1 |
| **Total** | | 29 | 28 | 27 | 29 | 28 | 28 | 28 |

[^1]: [Endfield Talos Wiki, Facility (Regional Development)](https://endfield.wiki.gg/wiki/Facility_%28Regional_Development%29)
