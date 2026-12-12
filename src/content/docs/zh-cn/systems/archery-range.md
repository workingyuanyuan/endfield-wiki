---
title: "提弗洛斯的靶场"
description: "提弗洛斯的靶场是武陵的射箭玩法，以箭矢晶片击破靶标，有模拟训练与日常训练两类关卡。"
appliesTo: "《明日方舟：终末地》国际版，1.7 版；游戏数据 1.7"
caveat: "提弗洛斯的靶场升到 2 级以上，除了武陵调度券，还要先通关前一个日常训练关卡。"
lastVerified: 2026-12-10
effectiveDate: 2026-11-25
aliases:
  - "Typhoeus's Archery Range"
  - "提弗洛斯的靶場"
  - "ティフォロスの射場"
  - "티프로스의 활터"
sources:
  - title: "游戏内提弗洛斯的靶场的教学，WikiTutorialPageTable（游戏数据 1.7）"
    url: https://github.com/rmxlinux/EndfieldData/blob/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg/WikiTutorialPageTable.json
  - title: "等级，TyphoeaArcheryLevelTable（游戏数据 1.7）"
    url: https://github.com/rmxlinux/EndfieldData/blob/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg/TyphoeaArcheryLevelTable.json
  - title: "箭矢晶片，TyphoeaArcheryChipTable（游戏数据 1.7）"
    url: https://github.com/rmxlinux/EndfieldData/blob/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg/TyphoeaArcheryChipTable.json
  - title: "模拟训练关卡，TyphoeaArcherySimulateTrainTable（游戏数据 1.7）"
    url: https://github.com/rmxlinux/EndfieldData/blob/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg/TyphoeaArcherySimulateTrainTable.json
  - title: "日常训练关卡，TyphoeaArcheryDailyTrainTable（游戏数据 1.7）"
    url: https://github.com/rmxlinux/EndfieldData/blob/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg/TyphoeaArcheryDailyTrainTable.json
  - title: "各关卡的靶标，DungeonTable（游戏数据 1.7）"
    url: https://github.com/rmxlinux/EndfieldData/blob/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg/DungeonTable.json
  - title: "首通奖励，RewardTable（游戏数据 1.7）"
    url: https://github.com/rmxlinux/EndfieldData/blob/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg/RewardTable.json
  - title: "rmxlinux/EndfieldData 游戏数据表（1.7，2026-11-25）"
    url: https://github.com/rmxlinux/EndfieldData/tree/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg
  - title: "Endfield Talos Wiki 的 Typhoeus's Archery Range 页"
    url: https://endfield.wiki.gg/wiki/Typhoeus%27s_Archery_Range
---

## 规则

- 花费武陵调度券提升靶场等级，等级越高开放的关卡越多。
- 每个基础教学关卡首次通关时给予一种箭矢芯片的配方，晶片在[简易制作](/zh-cn/systems/crafting/)中制作，作为随身装置使用。
- 基础教学关卡的晶片固定；进阶训练与日常训练关卡以配置芯片自选，最多同时配备 2 种。
- 日常训练的目标每日重置；日常训练04有排行榜。

## 靶场等级

| 等级 | 费用（武陵调度券） | 地区建设值 | 条件 |
| --- | --- | --- | --- |
| 1 | 0 | 300 | 完成提弗洛斯角色任务「雾隐冬梦深林中」以解锁 |
| 2 | 50,000 | 500 | 日常训练01通关后可升级 |
| 3 | 120,000 | 850 | 日常训练02通关后可升级 |
| 4 | 300,000 | 1,200 | 日常训练03通关后可升级 |

## 箭矢芯片

| 箭矢芯片 | 效果 | 解锁关卡 |
| --- | --- | --- |
| 游荡之声 | 可同时锁定7个靶标，对靶标造成1点伤害。 | 基础教学·游荡之声 |
| 蛮兽之怒 | 更快的锁定速度，对靶标可造成2点伤害，连续命中同一个靶标时伤害大幅度提高。 | 基础教学·蛮兽之怒 |
| 寒冰之簇 | 更快的锁定速度，可冻结靶标5秒，但无法对靶标造成伤害。 | 基础教学·寒冰之簇 |
| 燃松之脂 | 不会直接造成伤害，可在靶标上最多叠加3层燃松，燃松受到伤害会产生爆炸，每层燃松爆炸造成1点伤害。 | 基础教学·燃松之脂 |
| 破曙之光 | 可穿透靶标并造成1点伤害。 | 基础教学·破曙之光 |

## 模拟训练

### 基础教学

- **游荡之声**
  - 可同时锁定7个靶标，快速击破大量低耐久度靶标
  - 靶场等级：1
  - 晶片：游荡之声
  - 靶标：新手靶标
  - 首通奖励：嵌晶玉 ×20、游荡之声配方 ×1、折金票 ×5,000
- **蛮兽之怒**
  - 每次只能锁定1个靶标，但具有更快的锁定速度，箭矢可造成2点伤害，持续命中同个靶标时伤害会大幅提高，并且可快速击破能量护盾。
  - 靶场等级：1
  - 前置关卡：游荡之声
  - 晶片：游荡之声、蛮兽之怒
  - 靶标：新手靶标、标准靶标、屏障靶标、重型靶标、能量护盾
  - 首通奖励：嵌晶玉 ×20、蛮兽之怒配方 ×1、高级作战记录 ×3
- **寒冰之簇**
  - 可同时冻结多个靶标，具有更快的锁定速度。
  - 靶场等级：2
  - 前置关卡：蛮兽之怒
  - 晶片：游荡之声、寒冰之簇
  - 靶标：新手靶标
  - 首通奖励：嵌晶玉 ×20、寒冰之簇配方 ×1、折金票 ×5,000
- **燃松之脂**
  - 可对单个靶标附着燃松效果，当附着燃松效果的靶标受到伤害时会产生爆炸。每层燃松会造成1点爆炸伤害，每个靶标上最多可附着3层燃松效果。
  - 靶场等级：2
  - 前置关卡：寒冰之簇
  - 晶片：蛮兽之怒、燃松之脂
  - 靶标：新手靶标、标准靶标、重型靶标、能量护盾
  - 首通奖励：嵌晶玉 ×20、燃松之脂配方 ×1、高级作战记录 ×3
- **破曙之光**
  - 每次只能锁定1个靶标，但可以穿透靶标，对排布在同一直线上的所有靶标造成1点伤害。
  - 靶场等级：3
  - 前置关卡：燃松之脂
  - 晶片：游荡之声、破曙之光
  - 靶标：新手靶标、标准靶标
  - 首通奖励：嵌晶玉 ×20、破曙之光配方 ×1、折金票 ×5,000

### 进阶训练

- **角兽牧群**
  - 所有靶标持续保持移动，靶标耐久度更高。请灵活配置芯片，完成此次训练。
  - 靶场等级：4
  - 靶标：标准靶标、屏障靶标、重型靶标
  - 首通奖励：嵌晶玉 ×50、高级认知载体 ×3
- **飞羽集群**
  - 所有靶标持续保持移动，靶标数量更多，但耐久度更低。请灵活配置芯片，完成此次训练。
  - 靶场等级：4
  - 靶标：新手靶标、标准靶标
  - 首通奖励：嵌晶玉 ×50、折金票 ×15,000
- **洄鳞队列**
  - 高耐久度和低耐久度的靶标混合出现，靶标有时会聚集到一起。请灵活配置芯片，完成此次训练。
  - 靶场等级：4
  - 靶标：标准靶标、屏障靶标、重型靶标
  - 首通奖励：嵌晶玉 ×50、高级认知载体 ×3
- **巢蜂阵列**
  - 高耐久度和低耐久度的靶标混合出现，靶标会排成队列，重叠出现。请灵活配置芯片，完成此次训练。
  - 靶场等级：4
  - 靶标：新手靶标、标准靶标、重型靶标
  - 首通奖励：嵌晶玉 ×50、折金票 ×15,000

英文玩家维基的关卡列表把蛮兽之怒写成 2 级、燃松之脂写成 3 级开放，并在巢蜂阵列多列能量护盾[^1]。

## 日常训练

| 关卡 | 靶场等级 |
| --- | --- |
| 日常训练01 | 1 |
| 日常训练02 | 2 |
| 日常训练03 | 3 |
| 日常训练04 | 4 |

[^1]: [Endfield Talos Wiki 的 Typhoeus's Archery Range 页](https://endfield.wiki.gg/wiki/Typhoeus%27s_Archery_Range)
