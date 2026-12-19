---
title: "選劍演武"
description: "選劍演武是武陵的戰鬥玩法：抽取資料銘牌、擊敗其上敵人，依戰力點之和獲得武陵調度券。"
appliesTo: "《明日方舟：終末地》國際版，1.7 版；遊戲資料 1.7"
caveat: "戰力點之和超過 10 點會觸發資料過載：戰力點之和歸 0，抽出的敵人等級提高 30 級。"
lastVerified: 2026-12-10
effectiveDate: 2026-11-25
aliases:
  - "Trial of Swordmancy"
  - "选剑演武"
  - "選剣演武"
  - "선검 연무"
sources:
  - title: "遊戲內選劍演武的教學與規則文字，WikiTutorialPageTable（遊戲資料 1.7）"
    url: https://github.com/rmxlinux/EndfieldData/blob/54b0ea00fc2f4b005b2017b95047385deb9a9755/TableCfg/WikiTutorialPageTable.json
  - title: "抽取張數、每日次數與牌庫，SimulationTrainingConst（遊戲資料 1.7）"
    url: https://github.com/rmxlinux/EndfieldData/blob/54b0ea00fc2f4b005b2017b95047385deb9a9755/TableCfg/SimulationTrainingConst.json
  - title: "演武平台等級，SimulationTrainingLevelTable（遊戲資料 1.7）"
    url: https://github.com/rmxlinux/EndfieldData/blob/54b0ea00fc2f4b005b2017b95047385deb9a9755/TableCfg/SimulationTrainingLevelTable.json
  - title: "資料銘牌，SimulationTrainingCardTable（遊戲資料 1.7）"
    url: https://github.com/rmxlinux/EndfieldData/blob/54b0ea00fc2f4b005b2017b95047385deb9a9755/TableCfg/SimulationTrainingCardTable.json
  - title: "牌庫，SimulationTrainingCardPoolTable（遊戲資料 1.7）"
    url: https://github.com/rmxlinux/EndfieldData/blob/54b0ea00fc2f4b005b2017b95047385deb9a9755/TableCfg/SimulationTrainingCardPoolTable.json
  - title: "rmxlinux/EndfieldData 遊戲資料表（1.7，2026-12-16）"
    url: https://github.com/rmxlinux/EndfieldData/tree/54b0ea00fc2f4b005b2017b95047385deb9a9755/TableCfg
  - title: "Endfield Talos Wiki 的 Facility (Regional Development) 頁"
    url: https://endfield.wiki.gg/wiki/Facility_%28Regional_Development%29
---

## 規則

- 在支線任務「選劍演武」中完成「啟動演武平台」後開放；完成支線任務「藏劍於谷」後才會出現「選劍演武」。
- 每局最多抽 5 張資料銘牌，再與所有銘牌上的敵人同時作戰；每張資料銘牌有 1 至 5 戰力點，擊敗全部敵人後依戰力點之和獲得武陵調度券。
- 資料銘牌上的敵人都是 60 級。
- 每日 3 次獎勵演算；用完後進入自由演算模式，次數不限、沒有演算獎勵。當日在自由演算模式演算超過一定次數後，敵人掉落大幅減少，次日重置。
- 獎勵翻倍在演武平台等級 2 起可用，於抽出第 1 張後、抽第 3 張前開啟；挑戰成功即獲得雙倍獎勵。
- 放棄抽取結果每日 3 次；之後再放棄會扣除 1 次獎勵演算。
- 銘牌庫每 3 天輪換一次，共 7 副，銘牌數量與敵人種類各不相同。
- 提升演武平台等級需要推進任務「選劍演武」並花費武陵調度券。

## 演武平台等級

| 等級 | 費用（武陵調度券） | 地區建設值 | 每日獎勵翻倍次數 | 單局最高獎勵 |
| --- | --- | --- | --- | --- |
| 1 | 10,000 | 800 | 0 | 30,000 |
| 2 | 150,000 | 1,000 | 1 | 60,000 |
| 3 | 600,000 | 1,500 | 2 | 100,000 |
| 4 | 1,600,000 | 2,400 | 2 | 160,000 |

英文玩家維基的設施列表把 1 級與 2 級的費用寫成 30,000 與 60,000 武陵調度券[^1]。

## 演算獎勵

獎勵演算成功時的武陵調度券，依戰力點之和與演武平台等級，未計獎勵翻倍。

| 戰力點之和 | 1 級 | 2 級 | 3 級 | 4 級 |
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

## 資料銘牌

| 敵人 | 戰力點 | 牌庫 1 | 牌庫 2 | 牌庫 3 | 牌庫 4 | 牌庫 5 | 牌庫 6 | 牌庫 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 大角天使 ×1 | 1 | 1 | – | 1 | – | 1 | 1 | 2 |
| 火霧源石蟲 ×2 | 1 | 2 | 1 | 2 | 1 | 2 | 1 | 2 |
| 濁流天使 ×2 | 1 | 2 | 1 | 2 | 1 | 2 | 1 | 2 |
| 莫留財 ×1 | 1 | – | 2 | 2 | 1 | 1 | 1 | 2 |
| 穿林箭 ×2 | 2 | 2 | – | 1 | 3 | 1 | 1 | 2 |
| 碾骨滲透者 ×1 | 2 | – | 1 | 1 | 1 | 1 | 2 | 2 |
| 晶錐天使 ×2 | 2 | 2 | 2 | – | 3 | 2 | 2 | 1 |
| 水燈蟲 ×2 | 2 | 1 | 2 | 1 | – | 2 | – | – |
| 表象 ×2 | 3 | – | – | 2 | 3 | 1 | 1 | 1 |
| 稜鏡天使 ×2 | 3 | 2 | 2 | 2 | 3 | 3 | 2 | 1 |
| 剛角天使 ×1 | 3 | 1 | 2 | 2 | – | 2 | – | – |
| 碾骨先鋒 ×2 | 3 | 2 | 2 | 1 | 1 | 3 | 1 | – |
| 碾骨焰術師 ×1 | 4 | 2 | – | – | 2 | – | – | 1 |
| 碾骨清道夫 ×1 | 4 | 2 | – | – | – | 1 | – | – |
| 球刺獸 ×1 | 4 | – | 1 | 1 | 2 | 1 | 2 | – |
| 割雲翁 ×1 | 4 | – | 2 | 1 | – | 1 | 2 | – |
| 潮行天使 ×1 | 4 | – | 1 | – | – | 1 | 2 | – |
| 精銳行刑人 ×1 | 4 | 2 | – | – | – | – | – | 1 |
| 潛地虯獸 ×1 | 4 | 2 | – | – | 2 | – | – | 2 |
| 重刺天使α ×1 | 4 | – | – | – | 1 | – | 2 | 1 |
| 劫雲客 ×1 | 4 | – | 2 | 1 | – | – | – | – |
| 碾骨破城者 ×1 | 5 | 1 | – | 1 | – | 1 | 2 | 2 |
| 碾骨射手 ×1 | 5 | 2 | – | 1 | 2 | – | 2 | 1 |
| 肖像天使 ×1 | 5 | 2 | – | – | 1 | – | – | 2 |
| 斧甲獸 ×1 | 5 | – | 2 | 1 | – | – | 2 | – |
| 摧山將 ×1 | 5 | – | 2 | 2 | 2 | 1 | – | – |
| 百眼彪獸 ×1 | 5 | – | 2 | 1 | – | 1 | – | 2 |
| 碾骨撕裂牙獸 ×2 | 5 | 1 | 1 | 1 | – | – | 1 | 1 |
| **合計** | | 29 | 28 | 27 | 29 | 28 | 28 | 28 |

[^1]: [Endfield Talos Wiki 的 Facility (Regional Development) 頁](https://endfield.wiki.gg/wiki/Facility_%28Regional_Development%29)
