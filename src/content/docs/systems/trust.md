---
title: "Trust and Gifts"
description: "Operator trust: 3 levels up to 1,500, raised by gifts and the Control Nexus. Each of 22 gifts suits 2 hobbies."
appliesTo: "Arknights: Endfield, global service, Version 1.7; numbers from game data 1.7"
caveat: "An operator accepts only gifts that match at least one of their two hobbies; such a gift gives 20 trust when its preference type is also theirs, and only 2 otherwise."
lastVerified: 2026-12-19
effectiveDate: 2026-12-16
aliases:
  - "信賴值與禮物"
  - "信赖度与礼物"
  - "信頼度とプレゼント"
  - "신뢰도와 선물"
sources:
  - title: "In-game tutorial on operator trust and gifts, WikiTutorialPageTable (game data 1.7)"
    url: https://github.com/rmxlinux/EndfieldData/blob/54b0ea00fc2f4b005b2017b95047385deb9a9755/TableCfg/WikiTutorialPageTable.json
  - title: "In-game text of the trust and gift screens, TextTable (game data 1.7)"
    url: https://github.com/rmxlinux/EndfieldData/blob/54b0ea00fc2f4b005b2017b95047385deb9a9755/TableCfg/TextTable.json
  - title: "rmxlinux/EndfieldData, game tables (1.7, 2026-12-16)"
    url: https://github.com/rmxlinux/EndfieldData/tree/54b0ea00fc2f4b005b2017b95047385deb9a9755/TableCfg
  - title: "Endfield Talos Wiki, Trust"
    url: https://endfield.wiki.gg/wiki/Trust
  - title: "Endfield Talos Wiki, Operator Gifts"
    url: https://endfield.wiki.gg/wiki/Item/Operator_Gifts
---

## Trust levels

| Level | Trust | Shown in the game |
| --- | --- | --- |
| Friendly | 0 | 0% |
| Close | 300 | 100% |
| Trusting | 1,500 | 200% |

Besides the Attribute Increase nodes below, some profile entries, voice lines and trust dialogs need 300 or 1,500 trust ([Operator files](/story/)), and operators with more trust interact differently with the Endministrator aboard Dijiang.

### Attribute Increase

The Ability Matrix of every operator but the Endministrator has 4 Attribute Increase nodes, one opening at each Elite stage from 1 to 4; each also needs the trust below ([Operator progression](/systems/operator-progression/)).

| Elite stage | Trust | Shown in the game |
| --- | --- | --- |
| 1 | 60 | 20% |
| 2 | 150 | 50% |
| 3 | 300 | 100% |
| 4 | 300 | 100% |

## Raising trust

Trust rises with gifts, given to operators aboard [Dijiang](/systems/dijiang/), and over time for operators assigned to the Control Nexus; that trust builds up while the Endministrator is away from Dijiang too, and is added on the next return. [Si](/operators/si/) also gains trust from each round of [Innkeeping](/systems/innkeeping/), by the stars of the round:

| Stars | Trust |
| --- | --- |
| 0 | 1 |
| 1 | 3 |
| 2 | 3 |
| 3 | 5 |
| 4 | 5 |
| 5 | 8 |

## Gift rules

Gifts are bought from each region's Stock Redistribution. An operator accepts only gifts that match at least one of their 2 hobbies. Such a gift gives 2 trust, or 20 when the gift's preference type is the operator's too. A gift in Popular status also gives more trust; that status lasts for a limited time, shown by a countdown. Popular gives 20 like a preferred gift, and a gift that is both gives no more[^1].

The trust an operator can gain from gifts in one day is capped at 105, and once the trust gained from gifts that day reaches a tier, later gifts give less:

| Trust gained from gifts that day | Each later gift gives | A preferred gift gives |
| --- | --- | --- |
| 0 to 59 | 100% | 20 |
| 60 to 89 | 50% | 10 |
| 90 to 104 | 25% | 5 |
| 105 | none | – |

With gifts alone, trust takes at least 3 days to reach 300 and 15 days to reach 1,500.

## Gifts

Each gift suits two hobbies and has one preference type.

| Gift | Hobbies | Preferences | 20 trust for |
| --- | --- | --- | --- |
| Surfing Festival Ticket | Sports, Fine Arts | Valley Protocol's Choice | [Ember](/operators/ember/), [Snowshine](/operators/snowshine/), [Akekuri](/operators/akekuri/), [Estella](/operators/estella/) |
| Breeze of Kjersch | Creative, Fashion | Valley Protocol's Choice | [Gilberta](/operators/gilberta/), [Laevatain](/operators/laevatain/), [Yvonne](/operators/yvonne/), [Wulfgard](/operators/wulfgard/), [Fluorite](/operators/fluorite/) |
| Tidestone Specimen | Nature, Culture | Valley Protocol's Choice | [Gilberta](/operators/gilberta/), [Wulfgard](/operators/wulfgard/), [Fluorite](/operators/fluorite/) |
| Frontiers Watch | Technology, Charity | Valley Protocol's Choice | [Ember](/operators/ember/), [Yvonne](/operators/yvonne/), [Snowshine](/operators/snowshine/), [Akekuri](/operators/akekuri/) |
| Aurylene Camera | Technology, Nature | Valley Industry's Choice | [Ardelia](/operators/ardelia/), [Arclight](/operators/arclight/), [Xaihi](/operators/xaihi/) |
| Cosmic Gate Puzzle | Mind Honing, Culture | Valley Industry's Choice | [Last Rite](/operators/last-rite/), [Alesh](/operators/alesh/), [Xaihi](/operators/xaihi/), [Antal](/operators/antal/) |
| Simonch Shawl | Fine Arts, Lifestyle | Valley Industry's Choice | [Ardelia](/operators/ardelia/), [Avywenna](/operators/avywenna/), [Perlica](/operators/perlica/), [Catcher](/operators/catcher/) |
| Eureka Teabox | Lifestyle, Culture | Wuling Runners' Choice | [Pogranichnik](/operators/pogranichnik/), [Chen Qianyu](/operators/chen-qianyu/), [Da Pan](/operators/da-pan/) |
| Yinglung Dumbbells | Sports, Nature | Wuling Runners' Choice | [Lifeng](/operators/lifeng/) |
| Woven Aggelos | Creative, Mind Honing | Wuling Merchants' Choice | [Tangtang](/operators/tangtang/) |
| Scrimshaw of the Pack | Sports, Lifestyle | Wuling Merchants' Choice | [Rossi](/operators/rossi/) |
| Chubby Lung: Fangxing Memorabilia | Culture, Charity | Wuling Tianshi Bureau's Choice | [Zhuang Fangyi](/operators/zhuang-fangyi/) |
| Fin-n-Chips | Lifestyle, Culture | Wuling Swordmancers' Choice | [Mi Fu](/operators/mi-fu/) |
| Bizarro Cupcake | Creative, Fashion | Wuling Swordmancers' Choice | [Camille](/operators/camille/) |
| Fowlbeast Paper Kite | Charity, Nature | Wuling Explorer's Choice | [Arcane](/operators/arcane/) |
| Der Schwingende Gentleman Classical Album | Fine Arts, Culture | Wuling Explorer's Choice | [Liino](/operators/liino/) |
| Myrkwood Berry Preserve | Lifestyle, Nature | Wuling Traveler's Choice | [Typhoeus](/operators/typhoeus/) |
| Miracle Cake | Charity, Fine Arts | Wuling Traveler's Choice | [Purrchena](/operators/purrchena/) |
| Yuanyuan Manor Jigsaw | Fashion, Mind Honing | Wuling Crafter's Choice | [Si](/operators/si/) |
| Wooden Sword | Lifestyle, Nature | Wuling Crafter's Choice | [Argent Flow](/operators/argent-flow/) |
| WOW-FFLE: Fusion Event | Creative, Lifestyle | Wuling Sightseeker's Choice | [Kay](/operators/kay/) |
| The Unicity | Sports, Technology | Wuling Sightseeker's Choice | [Mimino](/operators/mimino/) |

## Hobbies and preference of each operator

| Operator | Hobbies | Preferences | Gifts that give 20 |
| --- | --- | --- | --- |
| [Arcane](/operators/arcane/) | Nature, Charity | Wuling Explorer's Choice | Fowlbeast Paper Kite |
| [Ardelia](/operators/ardelia/) | Lifestyle, Nature | Valley Industry's Choice | Aurylene Camera, Simonch Shawl |
| [Argent Flow](/operators/argent-flow/) | Lifestyle, Nature | Wuling Crafter's Choice | Wooden Sword |
| [Camille](/operators/camille/) | Creative, Technology | Wuling Swordmancers' Choice | Bizarro Cupcake |
| [Ember](/operators/ember/) | Sports, Technology | Valley Protocol's Choice | Surfing Festival Ticket, Frontiers Watch |
| [Gilberta](/operators/gilberta/) | Fashion, Culture | Valley Protocol's Choice | Breeze of Kjersch, Tidestone Specimen |
| [Kay](/operators/kay/) | Nature, Lifestyle | Wuling Sightseeker's Choice | WOW-FFLE: Fusion Event |
| [Laevatain](/operators/laevatain/) | Creative, Lifestyle | Valley Protocol's Choice | Breeze of Kjersch |
| [Last Rite](/operators/last-rite/) | Mind Honing, Charity | Valley Industry's Choice | Cosmic Gate Puzzle |
| [Lifeng](/operators/lifeng/) | Sports, Nature | Wuling Runners' Choice | Yinglung Dumbbells |
| [Liino](/operators/liino/) | Creative, Fine Arts | Wuling Explorer's Choice | Der Schwingende Gentleman Classical Album |
| [Mi Fu](/operators/mi-fu/) | Lifestyle, Sports | Wuling Swordmancers' Choice | Fin-n-Chips |
| [Pogranichnik](/operators/pogranichnik/) | Culture, Mind Honing | Wuling Runners' Choice | Eureka Teabox |
| [Rossi](/operators/rossi/) | Nature, Sports | Wuling Merchants' Choice | Scrimshaw of the Pack |
| [Si](/operators/si/) | Technology, Fashion | Wuling Crafter's Choice | Yuanyuan Manor Jigsaw |
| [Tangtang](/operators/tangtang/) | Nature, Creative | Wuling Merchants' Choice | Woven Aggelos |
| [Typhoeus](/operators/typhoeus/) | Lifestyle, Nature | Wuling Traveler's Choice | Myrkwood Berry Preserve |
| [Yvonne](/operators/yvonne/) | Fashion, Technology | Valley Protocol's Choice | Breeze of Kjersch, Frontiers Watch |
| [Zhuang Fangyi](/operators/zhuang-fangyi/) | Charity, Culture | Wuling Tianshi Bureau's Choice | Chubby Lung: Fangxing Memorabilia |
| [Alesh](/operators/alesh/) | Culture, Sports | Valley Industry's Choice | Cosmic Gate Puzzle |
| [Arclight](/operators/arclight/) | Nature, Sports | Valley Industry's Choice | Aurylene Camera |
| [Avywenna](/operators/avywenna/) | Lifestyle, Fashion | Valley Industry's Choice | Simonch Shawl |
| [Chen Qianyu](/operators/chen-qianyu/) | Culture, Charity | Wuling Runners' Choice | Eureka Teabox |
| [Da Pan](/operators/da-pan/) | Lifestyle, Charity | Wuling Runners' Choice | Eureka Teabox |
| [Mimino](/operators/mimino/) | Sports, Technology | Wuling Sightseeker's Choice | The Unicity |
| [Perlica](/operators/perlica/) | Lifestyle, Creative | Valley Industry's Choice | Simonch Shawl |
| [Purrchena](/operators/purrchena/) | Fine Arts, Charity | Wuling Traveler's Choice | Miracle Cake |
| [Snowshine](/operators/snowshine/) | Sports, Charity | Valley Protocol's Choice | Surfing Festival Ticket, Frontiers Watch |
| [Wulfgard](/operators/wulfgard/) | Nature, Creative | Valley Protocol's Choice | Breeze of Kjersch, Tidestone Specimen |
| [Xaihi](/operators/xaihi/) | Technology, Mind Honing | Valley Industry's Choice | Aurylene Camera, Cosmic Gate Puzzle |
| [Akekuri](/operators/akekuri/) | Charity, Sports | Valley Protocol's Choice | Surfing Festival Ticket, Frontiers Watch |
| [Antal](/operators/antal/) | Mind Honing, Creative | Valley Industry's Choice | Cosmic Gate Puzzle |
| [Catcher](/operators/catcher/) | Lifestyle, Sports | Valley Industry's Choice | Simonch Shawl |
| [Estella](/operators/estella/) | Fine Arts, Mind Honing | Valley Protocol's Choice | Surfing Festival Ticket |
| [Fluorite](/operators/fluorite/) | Nature, Creative | Valley Protocol's Choice | Breeze of Kjersch, Tidestone Specimen |

[^1]: [Endfield Talos Wiki, Trust](https://endfield.wiki.gg/wiki/Trust)
