---
title: "Typhoeus's Archery Range"
description: "Typhoeus's Archery Range is a Wuling archery mode with Simulation and Daily Exercise stages."
appliesTo: "Arknights: Endfield, global service, Version 1.7; game data 1.7"
caveat: "Each Typhoeus's Archery Range level above 1 needs the previous Daily Exercise stage cleared as well as Wuling Stock Bills."
lastVerified: 2026-12-10
effectiveDate: 2026-11-25
aliases:
  - "提弗洛斯的靶場"
  - "提弗洛斯的靶场"
  - "ティフォロスの射場"
  - "티프로스의 활터"
sources:
  - title: "In-game tutorials of Typhoeus's Archery Range, WikiTutorialPageTable (game data 1.7)"
    url: https://github.com/rmxlinux/EndfieldData/blob/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg/WikiTutorialPageTable.json
  - title: "Levels, TyphoeaArcheryLevelTable (game data 1.7)"
    url: https://github.com/rmxlinux/EndfieldData/blob/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg/TyphoeaArcheryLevelTable.json
  - title: "Arrow Chips, TyphoeaArcheryChipTable (game data 1.7)"
    url: https://github.com/rmxlinux/EndfieldData/blob/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg/TyphoeaArcheryChipTable.json
  - title: "Simulation stages, TyphoeaArcherySimulateTrainTable (game data 1.7)"
    url: https://github.com/rmxlinux/EndfieldData/blob/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg/TyphoeaArcherySimulateTrainTable.json
  - title: "Daily Exercise stages, TyphoeaArcheryDailyTrainTable (game data 1.7)"
    url: https://github.com/rmxlinux/EndfieldData/blob/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg/TyphoeaArcheryDailyTrainTable.json
  - title: "Targets of each stage, DungeonTable (game data 1.7)"
    url: https://github.com/rmxlinux/EndfieldData/blob/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg/DungeonTable.json
  - title: "1st Clear Rewards, RewardTable (game data 1.7)"
    url: https://github.com/rmxlinux/EndfieldData/blob/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg/RewardTable.json
  - title: "rmxlinux/EndfieldData, game tables (1.7, 2026-11-25)"
    url: https://github.com/rmxlinux/EndfieldData/tree/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg
  - title: "Endfield Talos Wiki, Typhoeus's Archery Range"
    url: https://endfield.wiki.gg/wiki/Typhoeus%27s_Archery_Range
---

## Rules

- Wuling Stock Bills raise the level of Typhoeus's Archery Range; each level opens more stages.
- Each Basic Training stage gives the formula of an Arrow Chip on its first clear; the chip is made in [Crafting](/systems/crafting/) and works as a personal device.
- Basic Training stages fix their chips; in Advanced Training and Daily Exercise stages, Set Chip picks up to 2 chips.
- Daily Exercise goals reset every day. Daily Exercise 04 has a leaderboard.

## Levels

| Level | Cost (Wuling Stock Bill) | Regional Development Metric | Condition |
| --- | --- | --- | --- |
| 1 | 0 | 300 | Complete Typhoeus's character mission \[A Winter Dream Fogged Deep in the Woods\] to unlock |
| 2 | 50,000 | 500 | Complete "Daily Exercise 01" to upgrade |
| 3 | 120,000 | 850 | Complete "Daily Exercise 02" to upgrade |
| 4 | 300,000 | 1,200 | Complete "Daily Exercise 03" to upgrade |

## Arrow Chip

| Arrow Chip | Effect | Unlocked by |
| --- | --- | --- |
| Persistent Echo | Lock On: Up to 7 targets. DMG: 1 | Basic Training: Persistent Echo |
| Beastly Rage | Lock On: Faster. DMG: 2. Repeated shots deal more DMG. | Basic Training: Beastly Rage |
| Rime Tip | Lock On: Faster. DMG: 0. Freezes target for 5s. | Basic Training: Rime Tip |
| Flaming Resin | Applies Resin (Max: 3 stacks/target). Deal DMG to Resin to detonate. DMG: 1 per Resin stack. | Basic Training: Flaming Resin |
| Dawnbreaker | Pierces target. DMG: 1 (to all targets hit) | Basic Training: Dawnbreaker |

## Simulation

### Basic Training

- **Persistent Echo**
  - Lock on: Up to 7 targets. Shatters multiple low HP targets quickly.
  - Range level: 1
  - Chips: Persistent Echo
  - Targets: Basic Target
  - 1st Clear Rewards: Oroberyl ×20, Formula: Persistent Echo ×1, T-Creds ×5,000
- **Beastly Rage**
  - Lock on: Fast, 1 target. DMG: 2. Repeated shots on same target deal more DMG. Destroy shields quickly.
  - Range level: 1
  - After: Persistent Echo
  - Chips: Persistent Echo, Beastly Rage
  - Targets: Basic Target, Standard Target, Barrier Target, Heavy Target, Energy Shield
  - 1st Clear Rewards: Oroberyl ×20, Formula: Beastly Rage ×1, Advanced Combat Record ×3
- **Rime Tip**
  - Lock on: Fast. Freezes multiple targets.
  - Range level: 2
  - After: Beastly Rage
  - Chips: Persistent Echo, Rime Tip
  - Targets: Basic Target
  - 1st Clear Rewards: Oroberyl ×20, Formula: Rime Tip ×1, T-Creds ×5,000
- **Flaming Resin**
  - Applies up to 3 Resin stacks on a target. Dealing DMG to a target with Resin detonates it. Explosion DMG: 1 per Resin stack.
  - Range level: 2
  - After: Rime Tip
  - Chips: Beastly Rage, Flaming Resin
  - Targets: Basic Target, Standard Target, Heavy Target, Energy Shield
  - 1st Clear Rewards: Oroberyl ×20, Formula: Flaming Resin ×1, Advanced Combat Record ×3
- **Dawnbreaker**
  - Lock on: 1 target. Can pierce targets and deal 1 DMG to all targets in a straight path.
  - Range level: 3
  - After: Flaming Resin
  - Chips: Persistent Echo, Dawnbreaker
  - Targets: Basic Target, Standard Target
  - 1st Clear Rewards: Oroberyl ×20, Formula: Dawnbreaker ×1, T-Creds ×5,000

### Advanced Training

- **Herd of Hornbeasts**
  - All targets are constantly moving and have higher HP. Use the Set Chip feature to complete this stage.
  - Range level: 4
  - Targets: Standard Target, Barrier Target, Heavy Target
  - 1st Clear Rewards: Oroberyl ×50, Advanced Cognitive Carrier ×3
- **Flock of Fowlbeasts**
  - More targets. All targets are constantly moving but have lower HP. Use the Set Chip feature to complete this stage.
  - Range level: 4
  - Targets: Basic Target, Standard Target
  - 1st Clear Rewards: Oroberyl ×50, T-Creds ×15,000
- **School of Fins**
  - Mix of high HP and low HP targets that sometimes move close together. Use the Set Chip feature to complete this stage.
  - Range level: 4
  - Targets: Standard Target, Barrier Target, Heavy Target
  - 1st Clear Rewards: Oroberyl ×50, Advanced Cognitive Carrier ×3
- **Hive of Bees**
  - High HP and low HP targets will appear in overlapping formations. Use the Set Chip feature to complete this stage.
  - Range level: 4
  - Targets: Basic Target, Standard Target, Heavy Target
  - 1st Clear Rewards: Oroberyl ×50, T-Creds ×15,000

The English fan wiki's stage list opens Beastly Rage at level 2 and Flaming Resin at level 3, and adds Energy Shield to Hive of Bees[^1].

## Daily Exercise

| Stage | Range level |
| --- | --- |
| Daily Exercise 01 | 1 |
| Daily Exercise 02 | 2 |
| Daily Exercise 03 | 3 |
| Daily Exercise 04 | 4 |

[^1]: [Endfield Talos Wiki, Typhoeus's Archery Range](https://endfield.wiki.gg/wiki/Typhoeus%27s_Archery_Range)
