---
title: "Controls"
description: "Arknights: Endfield default keys: 1 to 4 battle skills, E combo skill, hold 1 to 4 ultimate, F1 to F4 switch."
aliases:
  - "操作方法"
  - "조작법"
  - "Keybinds"
  - "Default keys"
  - "Key bindings"
  - "按鍵"
  - "按键"
  - "鍵位"
  - "键位"
  - "快捷鍵"
  - "快捷键"
  - "キー配置"
  - "ボタン配置"
  - "操作一覧"
  - "조작키"
  - "단축키"
appliesTo: "Arknights: Endfield, global service; key settings and tutorials from game data 1.7; default keys from guides of 2026-01-22 to 2026-10-08"
caveat: "These are the default keys, and most PC keys can be changed. In AIC Mode, E places transport belts and Q pipelines instead of casting the combo skill and switching operators."
lastVerified: 2026-12-23
sources:
  - title: "rmxlinux/EndfieldData, key settings and in-game tutorials (1.7, 2026-12-16)"
    url: https://github.com/rmxlinux/EndfieldData/tree/54b0ea00fc2f4b005b2017b95047385deb9a9755/TableCfg
  - title: "Game8, List of Controls and Keybinds"
    url: https://game8.co/games/Arknights-Endfield/archives/538343
  - title: "Destructoid, All Arknights Endfield PC and controller keybinds (2026-01-22)"
    url: https://www.destructoid.com/all-arknights-endfield-pc-and-controller-keybinds/
  - title: "Raison Detre, keyboard and controller settings (in Japanese, updated 2026-10-08)"
    url: https://volx.jp/arknights-endfield-keyboard-controller-setting/
  - title: "GamerSky, beginner guide, controls and combat (in Simplified Chinese, 2026-01-22)"
    url: https://www.gamersky.com/handbook/202601/2079685_3.shtml
  - title: "3DM, beginner guide (in Simplified Chinese, 2026-01-22)"
    url: https://www.3dmgame.com/gl/3976774.html
  - title: "Endfield Talos Wiki, User Interface"
    url: https://endfield.wiki.gg/wiki/User_Interface
  - title: "trivia-fortress, basic controls in combat (in Japanese, updated 2026-04-20)"
    url: https://trivia-fortress.com/others/arknights-ef/combat-basics/
  - title: "Altema, controller settings (in Japanese)"
    url: https://altema.jp/akendfield/controller
  - title: "shibu-lab, controller settings (in Japanese, 2026-12-02)"
    url: https://shibu-lab.com/5546/
  - title: "GameWith, controller settings (2026-02-13)"
    url: https://gamewith.net/akendfield/72601
  - title: "At the Wake of Spring Version Update Notes"
    url: https://endfield.gryphline.com/en-us/news/0751
---

## Combat keys

| Action | PC keyboard and mouse | PlayStation controller | Xbox controller | Can the PC key be changed? |
| --- | --- | --- | --- | --- |
| Basic attack; its last hit is the Final Strike | Hold or keep clicking the left mouse button | □ | X | Button 1 no, Button 2 yes |
| Battle skill of operator 1, 2, 3, 4 | Tap 1, 2, 3, 4 | L1 + □, △, ○, ✕ | LB + X, Y, B, A | Yes |
| Combo skill | E | R1 | RB | Yes |
| Ultimate of operator 1, 2, 3, 4 | Hold 1, 2, 3, 4, or Alt + 1, 2, 3, 4[^vo] | Hold L1, then hold □, △, ○, ✕ | Hold LB, then hold X, Y, B, A | Follows the battle skill key |
| Dodge, dash | Right click or Left Shift | ○ | B | Yes |
| Switch to operator 1, 2, 3, 4 | F1, F2, F3, F4[^vo] | L1 + D-pad left, up, right, down | LB + D-pad left, up, right, down | Yes |
| Switch to the next operator | Q | D-pad left | D-pad left | Yes |
| Lock on, cancel the lock | Middle click | R3 | Press the right stick | Button 1 no, Button 2 yes |
| Lock on to another target | Mouse wheel | Right stick | Right stick | No |
| Jump | Space | ✕ | A | Yes |
| Dive attack | Left click in mid-air | □ in mid-air | X in mid-air | As for the basic attack |

- 1 to 4 are the operators' positions in the team.
- For switching to operators 1 to 4 on a controller, Game8 and Destructoid give D-pad up, left, down, right instead.
- For jump and dodge on a controller, Altema and trivia-fortress give the opposite default: ○ or B jumps, ✕ or A dodges. A setting swaps the two.[^al][^tf]

## When each skill can be used

| Skill | Condition | On screen | Key (PC) |
| --- | --- | --- | --- |
| Battle skill | Enough SP; no cooldown. The first cast costs 100 SP for almost every operator ([Combat mechanics](/systems/combat/)) | Four buttons at the lower right, one per operator. The SP bar above the HP bar has three segments, and each full one pays for one cast; without SP the icons turn translucent[^tf] | Tap the number |
| Combo skill | The operator's own trigger is met and the cooldown is over; no SP | The operator's portrait lights up in the middle of the screen | E |
| Ultimate | Ultimate Energy is full and the cooldown is over; no SP | The ring on the skill button closes and fills in[^tf] | Hold the number |
| Finisher | The enemy is Staggered | The enemy's white Stagger bar fills up, turns yellow and drains while the enemy cannot move[^gs] | Left click |

SP refills over time. The controlled operator's Final Strike, a Finisher and a Perfect Dodge restore more.

## When to switch operators

- All four operators' battle skills, combo skills and ultimates are cast without switching. The three who are not controlled attack on their own.
- A Final Strike restores SP and deals Stagger only when the controlled operator lands it, so keep the operator whose Final Strike is needed under control.
- The ultimates of [Laevatain](/operators/laevatain/) and [Yvonne](/operators/yvonne/) make them the controlled operator.
- Some stages forbid switching the controlled operator once the battle begins.

These combo skills depend on what happens to the controlled operator:

| Operator with the combo skill | It can be cast after the controlled operator |
| --- | --- |
| [Perlica](/operators/perlica/) | Lands a Final Strike on any enemy |
| [Ardelia](/operators/ardelia/) | Lands a Final Strike on an enemy with neither Vulnerability nor Arts Infliction |
| [Avywenna](/operators/avywenna/) | Lands a Final Strike on an enemy with Electric Infliction or Electrification |
| [Lifeng](/operators/lifeng/) | Lands a Final Strike on an enemy with Physical Susceptibility or Breach |
| [Yvonne](/operators/yvonne/) | Lands a Final Strike on an enemy with Solidification |
| [Zhuang Fangyi](/operators/zhuang-fangyi/) | Lands a Final Strike or Finisher on an enemy with Electric Infliction |
| [Ember](/operators/ember/), [Purrchena](/operators/purrchena/) | Is attacked |
| [Snowshine](/operators/snowshine/) | Is attacked and falls below 60% HP |
| [Catcher](/operators/catcher/) | Is attacked and falls below 40% HP; also when an enemy starts charging a skill |

## Dodge and interrupt cues

| Cue | Key (PC) | Result |
| --- | --- | --- |
| A red circle shrinks around an enemy: it is charging a skill | A skill that deals damage: tap a number, E when a combo skill is ready, or hold a number for an ultimate | The enemy is interrupted and takes Stagger |
| The circle is white | Wait until it turns red | An enemy cannot be interrupted while the circle is white |
| An enemy's attack is about to land | Right click or Left Shift at that moment | Perfect Dodge: half of the Stamina spent comes back, with some SP |

Every dodge costs Stamina, which refills over time. A dodge does not break the basic attack sequence: an attack made shortly after it goes on from the previous hit.

## Tap, hold and press again

| Input (PC) | Operator | Effect |
| --- | --- | --- |
| Hold or keep clicking the left mouse button | All | The whole basic attack sequence, ending in the Final Strike |
| Tap a number | All | Battle skill |
| Hold a number | All | Ultimate |
| Tap the same number again | [Mi Fu](/operators/mi-fu/) | Up to three moves: 100 SP with 50 returned, then 50 SP, then 50 SP. The third opens only when the second consumes at least 3 stacks of Vulnerability from one enemy |
| Tap the same number again | [Mimino](/operators/mimino/) | Second move for 50 SP; the first costs 100 SP and returns 50 |
| Tap the same number again | [Si](/operators/si/) | Second move for 15 SP, third for none |
| Tap the same number again | [Purrchena](/operators/purrchena/) | From raising the shield to a headbutt |
| Tap the same number again | [Liino](/operators/liino/) | Ends her stance early, for no SP |
| Tap the number after the combo skill | [Argent Flow](/operators/argent-flow/) | Bolt Rush in place of the usual battle skill |
| Tap the number after the ultimate | [Camille](/operators/camille/) | Hunter Pursuit, for no SP |
| Tap the number, then left click | [Typhoeus](/operators/typhoeus/) | Up to five attacks in mid-air, while she is the controlled operator |
| Hold the number again | [Arcane](/operators/arcane/) | Second form of the ultimate, after two Cluster Strikes |
| Press E again | [Rossi](/operators/rossi/) | Second part of the combo skill; with precise timing it adds one stack of Vulnerability |

With a controller, basic attacks go on by themselves while the skill wheel (L1 or LB) is open; a setting turns this off. On a touch screen, tap a skill button for the battle skill, hold or drag it for the ultimate, and tap a portrait to switch operators.

## Movement and exploration

| Action | PC keyboard and mouse | PlayStation controller | Xbox controller |
| --- | --- | --- | --- |
| Move | W, A, S, D | Left stick | Left stick |
| Turn the camera | Mouse | Right stick | Right stick |
| Interact, pick up, talk | F | △ | Y |
| Pick up everything nearby | Hold F | Hold △ | Hold Y |
| Use the Easy Tool | R | R2 | RT |
| Choose an Easy Tool | Hold R | Hold R2 | Hold RT |
| Ride a zipline | F | △ | Y |

On PC, Ctrl switches between walking and running. Right click leaves a zipline.[^dm]

Easy Tools include Scan, Camera, Fill, Spray and Industrial Explosives. Some boss fights put a special action, such as a high jump, on the same key.

## Menus

| Menu | PC keyboard | PlayStation controller | Xbox controller |
| --- | --- | --- | --- |
| Map | M | Touchpad | View button |
| Protosync Menu | Esc | OPTIONS | Menu button |
| System Feature Wheel | — | Hold L2 | Hold LT |
| Track the mission | V | L3 | Press the left stick |

Other menus have a key on the keyboard only: Backpack B, Valuables N, Team U, Operator Overview C, Mission J, Baker H, Mail K, Operational Manual F8, Headhunt F9.

Holding Alt frees the mouse pointer to click the icons of the main screen. Game8 and Destructoid list Alt as a second key for the Backpack; in the game it is Alt held plus a click on the Backpack icon.

## AIC Mode keys

| Action | PC keyboard |
| --- | --- |
| Switch between AIC Mode and Explore Mode | Tab (D-pad right on a controller) |
| Place Transport Belt | E |
| Place Pipeline | Q |
| Facility List | Z |
| Top View Mode | Caps Lock |
| Stash Mode | X |
| Regional Development | Y |
| Blueprints | F1 |
| Show or hide product icons on facilities | F4 |
| AIC Factory Plan | T, in Explore Mode too |

AIC Mode cannot be entered during combat. In Top View Mode, W, A, S and D move the camera and the mouse wheel zooms.

## Changing the keys

- PC: Esc, then Settings, then Key Binding. Each action has a Button 1 and a Button 2.
- Fixed: movement, the ultimates' hold, holding for the Easy Tools wheel and the mouse wheel for targets.
- Only Button 2 can be set: basic attack, lock-on, walk, the Protosync Menu and the switch between AIC Mode and Explore Mode.
- A key that another action already uses moves to the new action after a confirmation, and the other action loses it.
- Controller, since Version 1.2: in Settings, open the Controller tab, choose Explore Mode or AIC Mode, assign the buttons and save with △ or Y.[^sh]
- Activate Ultimate Casting Action 2, a controller setting that is off by default, makes the ultimate L1 + R1 + □, △, ○ or ✕ instead of a hold.[^al]

## Words in guides

| Word in Chinese guides | Meaning | Key (PC) |
| --- | --- | --- |
| 普攻 | Basic attack (BATK) | Left click |
| 重击 | Final Strike, the last hit of the sequence; it has no key of its own | Hold the left mouse button until it lands |
| 战技 | Battle skill | The operator's number |
| 一段战技, 二段战技, 三段战技 | First, second and third move of a battle skill that changes | The operator's number each time |
| 连携, 连携技 | Combo skill | E |
| 大招, 终结技 | Ultimate | Hold the operator's number |
| 主控 | The controlled operator | F1 to F4, or Q |

[^vo]: [Raison Detre, keyboard and controller settings (in Japanese, updated 2026-10-08)](https://volx.jp/arknights-endfield-keyboard-controller-setting/)
[^al]: [Altema, controller settings (in Japanese)](https://altema.jp/akendfield/controller)
[^tf]: [trivia-fortress, basic controls in combat (in Japanese, updated 2026-04-20)](https://trivia-fortress.com/others/arknights-ef/combat-basics/)
[^gs]: [GamerSky, beginner guide, controls and combat (in Simplified Chinese, 2026-01-22)](https://www.gamersky.com/handbook/202601/2079685_3.shtml)
[^dm]: [3DM, beginner guide (in Simplified Chinese, 2026-01-22)](https://www.3dmgame.com/gl/3976774.html)
[^sh]: [shibu-lab, controller settings (in Japanese, 2026-12-02)](https://shibu-lab.com/5546/)
