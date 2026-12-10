---
title: "提弗洛斯的靶場"
description: "提弗洛斯的靶場是武陵的射箭玩法，以箭矢晶片擊破標靶，有模擬訓練與日常訓練兩類關卡。"
appliesTo: "《明日方舟：終末地》國際版，1.7 版；遊戲資料 1.7"
caveat: "提弗洛斯的靶場升到 2 級以上，除了武陵調度券，還要先通關前一個日常訓練關卡。"
lastVerified: 2026-12-10
effectiveDate: 2026-11-25
aliases:
  - "Typhoeus's Archery Range"
  - "提弗洛斯的靶场"
  - "ティフォロスの射場"
  - "티프로스의 활터"
sources:
  - title: "遊戲內提弗洛斯的靶場的教學，WikiTutorialPageTable（遊戲資料 1.7）"
    url: https://github.com/rmxlinux/EndfieldData/blob/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg/WikiTutorialPageTable.json
  - title: "等級，TyphoeaArcheryLevelTable（遊戲資料 1.7）"
    url: https://github.com/rmxlinux/EndfieldData/blob/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg/TyphoeaArcheryLevelTable.json
  - title: "箭矢晶片，TyphoeaArcheryChipTable（遊戲資料 1.7）"
    url: https://github.com/rmxlinux/EndfieldData/blob/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg/TyphoeaArcheryChipTable.json
  - title: "模擬訓練關卡，TyphoeaArcherySimulateTrainTable（遊戲資料 1.7）"
    url: https://github.com/rmxlinux/EndfieldData/blob/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg/TyphoeaArcherySimulateTrainTable.json
  - title: "日常訓練關卡，TyphoeaArcheryDailyTrainTable（遊戲資料 1.7）"
    url: https://github.com/rmxlinux/EndfieldData/blob/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg/TyphoeaArcheryDailyTrainTable.json
  - title: "各關卡的標靶，DungeonTable（遊戲資料 1.7）"
    url: https://github.com/rmxlinux/EndfieldData/blob/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg/DungeonTable.json
  - title: "首通獎勵，RewardTable（遊戲資料 1.7）"
    url: https://github.com/rmxlinux/EndfieldData/blob/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg/RewardTable.json
  - title: "rmxlinux/EndfieldData 遊戲資料表（1.7，2026-11-25）"
    url: https://github.com/rmxlinux/EndfieldData/tree/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg
  - title: "Endfield Talos Wiki 的 Typhoeus's Archery Range 頁"
    url: https://endfield.wiki.gg/wiki/Typhoeus%27s_Archery_Range
---

## 規則

- 花費武陵調度券提升靶場等級，等級越高開放的關卡越多。
- 每個基礎教學關卡首次通關時給予一種箭矢晶片的配方，晶片在[簡易製作](/zh-tw/systems/crafting/)中製作，作為隨身裝置使用。
- 基礎教學關卡的晶片固定；進階訓練與日常訓練關卡以配置晶片自選，最多同時配備 2 種。
- 日常訓練的目標每日重置；日常訓練04有排行榜。

## 靶場等級

| 等級 | 費用（武陵調度券） | 地區建設值 | 條件 |
| --- | --- | --- | --- |
| 1 | 0 | 300 | 完成提弗洛斯角色任務「霧隱冬夢深林中」以解鎖 |
| 2 | 50,000 | 500 | 日常訓練01通關後可升級 |
| 3 | 120,000 | 850 | 日常訓練02通關後可升級 |
| 4 | 300,000 | 1,200 | 日常訓練03通關後可升級 |

## 箭矢晶片

| 箭矢晶片 | 效果 | 解鎖關卡 |
| --- | --- | --- |
| 遊蕩之聲 | 可同時鎖定7個標靶，對標靶造成1點傷害。 | 基礎教學·遊蕩之聲 |
| 蠻獸之怒 | 更快的鎖定速度，對標靶可造成2點傷害，連續命中同一個標靶時傷害大幅度提高。 | 基礎教學·蠻獸之怒 |
| 寒冰之簇 | 更快的鎖定速度，可凍結標靶5秒，但無法對標靶造成傷害。 | 基礎教學·寒冰之簇 |
| 燃松之脂 | 不會直接造成傷害，可在標靶上最多疊加3層燃松，燃松受到傷害會產生爆炸，每層燃松爆炸造成1點傷害。 | 基礎教學·燃松之脂 |
| 破曙之光 | 可穿透標靶並造成1點傷害。 | 基礎教學·破曙之光 |

## 模擬訓練

### 基礎教學

- **遊蕩之聲**
  - 可同時鎖定7個標靶，快速擊破大量低耐久度標靶
  - 靶場等級：1
  - 晶片：遊蕩之聲
  - 標靶：新手標靶
  - 首通獎勵：嵌晶玉 ×20、遊蕩之聲配方 ×1、折金票 ×5,000
- **蠻獸之怒**
  - 每次只能鎖定1個標靶，但具有更快的鎖定速度，箭矢可造成2點傷害，持續命中同個標靶時傷害會大幅提高，並且可快速擊破能量護盾。
  - 靶場等級：1
  - 前置關卡：遊蕩之聲
  - 晶片：遊蕩之聲、蠻獸之怒
  - 標靶：新手標靶、標準標靶、屏障標靶、重型標靶、能量護盾
  - 首通獎勵：嵌晶玉 ×20、蠻獸之怒配方 ×1、高級作戰紀錄 ×3
- **寒冰之簇**
  - 可同時凍結多個標靶，具有更快的鎖定速度。
  - 靶場等級：2
  - 前置關卡：蠻獸之怒
  - 晶片：遊蕩之聲、寒冰之簇
  - 標靶：新手標靶
  - 首通獎勵：嵌晶玉 ×20、寒冰之簇配方 ×1、折金票 ×5,000
- **燃松之脂**
  - 可對單個標靶附著燃松效果，當附著燃松效果的標靶受到傷害時會產生爆炸。每層燃松會造成1點爆炸傷害，每個標靶上最多可附著3層燃松效果。
  - 靶場等級：2
  - 前置關卡：寒冰之簇
  - 晶片：蠻獸之怒、燃松之脂
  - 標靶：新手標靶、標準標靶、重型標靶、能量護盾
  - 首通獎勵：嵌晶玉 ×20、燃松之脂配方 ×1、高級作戰紀錄 ×3
- **破曙之光**
  - 每次只能鎖定1個標靶，但可以穿透標靶，對排布在同一直線上的所有標靶造成1點傷害。
  - 靶場等級：3
  - 前置關卡：燃松之脂
  - 晶片：遊蕩之聲、破曙之光
  - 標靶：新手標靶、標準標靶
  - 首通獎勵：嵌晶玉 ×20、破曙之光配方 ×1、折金票 ×5,000

### 進階訓練

- **角獸牧群**
  - 所有標靶持續保持移動，標靶耐久度更高。請靈活配置晶片，完成此次訓練。
  - 靶場等級：4
  - 標靶：標準標靶、屏障標靶、重型標靶
  - 首通獎勵：嵌晶玉 ×50、高級認知載體 ×3
- **飛羽集群**
  - 所有標靶持續保持移動，標靶數量更多，但耐久度更低。請靈活配置晶片，完成此次訓練。
  - 靶場等級：4
  - 標靶：新手標靶、標準標靶
  - 首通獎勵：嵌晶玉 ×50、折金票 ×15,000
- **洄鱗隊列**
  - 高耐久度和低耐久度的標靶混合出現，標靶有時會聚集到一起。請靈活配置晶片，完成此次訓練。
  - 靶場等級：4
  - 標靶：標準標靶、屏障標靶、重型標靶
  - 首通獎勵：嵌晶玉 ×50、高級認知載體 ×3
- **巢蜂陣列**
  - 高耐久度和低耐久度的標靶混合出現，標靶會排成隊列，重疊出現。請靈活配置晶片，完成此次訓練。
  - 靶場等級：4
  - 標靶：新手標靶、標準標靶、重型標靶
  - 首通獎勵：嵌晶玉 ×50、折金票 ×15,000

英文玩家維基的關卡列表把蠻獸之怒寫成 2 級、燃松之脂寫成 3 級開放，並在巢蜂陣列多列能量護盾[^1]。

## 日常訓練

| 關卡 | 靶場等級 |
| --- | --- |
| 日常訓練01 | 1 |
| 日常訓練02 | 2 |
| 日常訓練03 | 3 |
| 日常訓練04 | 4 |

[^1]: [Endfield Talos Wiki 的 Typhoeus's Archery Range 頁](https://endfield.wiki.gg/wiki/Typhoeus%27s_Archery_Range)
