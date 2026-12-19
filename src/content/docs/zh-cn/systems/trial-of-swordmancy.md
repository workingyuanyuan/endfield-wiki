---
title: "选剑演武"
description: "选剑演武是武陵的战斗玩法：抽取数据铭牌、击败其上敌人，依战力点之和获得武陵调度券。"
appliesTo: "《明日方舟：终末地》国际版，1.7 版；游戏数据 1.7"
caveat: "战力点之和超过 10 点会触发数据溢出：战力点之和归 0，抽出的敌人等级提高 30 级。"
lastVerified: 2026-12-10
effectiveDate: 2026-11-25
aliases:
  - "Trial of Swordmancy"
  - "選劍演武"
  - "選剣演武"
  - "선검 연무"
sources:
  - title: "游戏内选剑演武的教学与规则文字，WikiTutorialPageTable（游戏数据 1.7）"
    url: https://github.com/rmxlinux/EndfieldData/blob/54b0ea00fc2f4b005b2017b95047385deb9a9755/TableCfg/WikiTutorialPageTable.json
  - title: "抽取张数、每日次数与牌库，SimulationTrainingConst（游戏数据 1.7）"
    url: https://github.com/rmxlinux/EndfieldData/blob/54b0ea00fc2f4b005b2017b95047385deb9a9755/TableCfg/SimulationTrainingConst.json
  - title: "演武平台等级，SimulationTrainingLevelTable（游戏数据 1.7）"
    url: https://github.com/rmxlinux/EndfieldData/blob/54b0ea00fc2f4b005b2017b95047385deb9a9755/TableCfg/SimulationTrainingLevelTable.json
  - title: "数据铭牌，SimulationTrainingCardTable（游戏数据 1.7）"
    url: https://github.com/rmxlinux/EndfieldData/blob/54b0ea00fc2f4b005b2017b95047385deb9a9755/TableCfg/SimulationTrainingCardTable.json
  - title: "牌库，SimulationTrainingCardPoolTable（游戏数据 1.7）"
    url: https://github.com/rmxlinux/EndfieldData/blob/54b0ea00fc2f4b005b2017b95047385deb9a9755/TableCfg/SimulationTrainingCardPoolTable.json
  - title: "rmxlinux/EndfieldData 游戏数据表（1.7，2026-12-16）"
    url: https://github.com/rmxlinux/EndfieldData/tree/54b0ea00fc2f4b005b2017b95047385deb9a9755/TableCfg
  - title: "Endfield Talos Wiki 的 Facility (Regional Development) 页"
    url: https://endfield.wiki.gg/wiki/Facility_%28Regional_Development%29
---

## 规则

- 在支线任务「选剑演武」中完成「启动演武平台」后开放；完成支线任务「藏剑于谷」后才会出现「选剑演武」。
- 每局最多抽 5 张数据铭牌，再与所有铭牌上的敌人同时作战；每张数据铭牌有 1 至 5 战力点，击败全部敌人后依战力点之和获得武陵调度券。
- 数据铭牌上的敌人都是 60 级。
- 每日 3 次奖励演算；用完后进入自由演算模式，次数不限、没有演算奖励。当日在自由演算模式演算超过一定次数后，敌人掉落大幅减少，次日重置。
- 奖励翻倍在演武平台等级 2 起可用，于抽出第 1 张后、抽第 3 张前开启；挑战成功即获得双倍奖励。
- 放弃抽取结果每日 3 次；之后再放弃会扣除 1 次奖励演算。
- 铭牌库每 3 天轮换一次，共 7 副，铭牌数量与敌人种类各不相同。
- 提升演武平台等级需要推进任务「选剑演武」并花费武陵调度券。

## 演武平台等级

| 等级 | 费用（武陵调度券） | 地区建设值 | 每日奖励翻倍次数 | 单局最高奖励 |
| --- | --- | --- | --- | --- |
| 1 | 10,000 | 800 | 0 | 30,000 |
| 2 | 150,000 | 1,000 | 1 | 60,000 |
| 3 | 600,000 | 1,500 | 2 | 100,000 |
| 4 | 1,600,000 | 2,400 | 2 | 160,000 |

英文玩家维基的设施列表把 1 级与 2 级的费用写成 30,000 与 60,000 武陵调度券[^1]。

## 演算奖励

奖励演算成功时的武陵调度券，依战力点之和与演武平台等级，未计奖励翻倍。

| 战力点之和 | 1 级 | 2 级 | 3 级 | 4 级 |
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

## 数据铭牌

| 敌人 | 战力点 | 牌库 1 | 牌库 2 | 牌库 3 | 牌库 4 | 牌库 5 | 牌库 6 | 牌库 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 大角天使 ×1 | 1 | 1 | – | 1 | – | 1 | 1 | 2 |
| 火雾源石虫 ×2 | 1 | 2 | 1 | 2 | 1 | 2 | 1 | 2 |
| 浊流天使 ×2 | 1 | 2 | 1 | 2 | 1 | 2 | 1 | 2 |
| 莫留财 ×1 | 1 | – | 2 | 2 | 1 | 1 | 1 | 2 |
| 穿林箭 ×2 | 2 | 2 | – | 1 | 3 | 1 | 1 | 2 |
| 碾骨渗透者 ×1 | 2 | – | 1 | 1 | 1 | 1 | 2 | 2 |
| 晶锥天使 ×2 | 2 | 2 | 2 | – | 3 | 2 | 2 | 1 |
| 水灯虫 ×2 | 2 | 1 | 2 | 1 | – | 2 | – | – |
| 表象 ×2 | 3 | – | – | 2 | 3 | 1 | 1 | 1 |
| 棱镜天使 ×2 | 3 | 2 | 2 | 2 | 3 | 3 | 2 | 1 |
| 刚角天使 ×1 | 3 | 1 | 2 | 2 | – | 2 | – | – |
| 碾骨先锋 ×2 | 3 | 2 | 2 | 1 | 1 | 3 | 1 | – |
| 碾骨焰术师 ×1 | 4 | 2 | – | – | 2 | – | – | 1 |
| 碾骨清道夫 ×1 | 4 | 2 | – | – | – | 1 | – | – |
| 球刺兽 ×1 | 4 | – | 1 | 1 | 2 | 1 | 2 | – |
| 割云翁 ×1 | 4 | – | 2 | 1 | – | 1 | 2 | – |
| 潮行天使 ×1 | 4 | – | 1 | – | – | 1 | 2 | – |
| 精锐行刑人 ×1 | 4 | 2 | – | – | – | – | – | 1 |
| 潜地虬兽 ×1 | 4 | 2 | – | – | 2 | – | – | 2 |
| 重刺天使α ×1 | 4 | – | – | – | 1 | – | 2 | 1 |
| 劫云客 ×1 | 4 | – | 2 | 1 | – | – | – | – |
| 碾骨破城者 ×1 | 5 | 1 | – | 1 | – | 1 | 2 | 2 |
| 碾骨射手 ×1 | 5 | 2 | – | 1 | 2 | – | 2 | 1 |
| 肖像天使 ×1 | 5 | 2 | – | – | 1 | – | – | 2 |
| 斧甲兽 ×1 | 5 | – | 2 | 1 | – | – | 2 | – |
| 摧山将 ×1 | 5 | – | 2 | 2 | 2 | 1 | – | – |
| 百眼彪兽 ×1 | 5 | – | 2 | 1 | – | 1 | – | 2 |
| 碾骨撕裂牙兽 ×2 | 5 | 1 | 1 | 1 | – | – | 1 | 1 |
| **合计** | | 29 | 28 | 27 | 29 | 28 | 28 | 28 |

[^1]: [Endfield Talos Wiki 的 Facility (Regional Development) 页](https://endfield.wiki.gg/wiki/Facility_%28Regional_Development%29)
