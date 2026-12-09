---
title: "帝江號"
description: "《明日方舟：終末地》的基地飛船帝江號：艙室、幹員進駐、心情，以及各艙室的後勤技能。"
appliesTo: "《明日方舟：終末地》國際版，1.7 版；教學與後勤技能出自遊戲資料 1.7"
caveat: "進駐的幹員會隨時間消耗心情；心情耗盡時會前往中央環廳休息，在心情恢復滿之前不提供進駐效果。後勤技能隨精英化解鎖，未精英化的幹員沒有後勤技能。"
lastVerified: 2026-11-26
effectiveDate: 2026-11-26
aliases:
  - "Dijiang"
  - "帝江号"
  - "제강호"
sources:
  - title: "遊戲內教學「帝江號」，WikiTutorialPageTable（遊戲資料 1.7）"
    url: https://github.com/rmxlinux/EndfieldData/blob/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg/WikiTutorialPageTable.json
  - title: "rmxlinux/EndfieldData 遊戲資料表（1.7，2026-11-25）"
    url: https://github.com/rmxlinux/EndfieldData/tree/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg
---

## 艙室

進駐帝江號艙室的幹員會在玩家不在時製造培養材料、培養晶植、菌類與礦物、收集線索並累積信賴值。功能艙室至少要進駐 1 名幹員才能運轉，每多進駐一名幹員，艙室的生產效能就提升。35 名幹員中有 34 名擁有加成某個艙室的後勤技能；管理員沒有。

| 艙室 | 用途 | 在此生效的後勤技能 |
| --- | --- | --- |
| 總控中樞 | 管理整艘飛船與所有艙室的進駐。它的等級決定能建造多少艙室、艙室能升到幾級。進駐這裡的幹員會隨時間累積[信賴值](/zh-tw/systems/trust/)，玩家不在帝江號時也會累積。 | 所有幹員心情恢復 |
| 製造艙 | 依選定的製造方案，隨時間製造幹員與武器的培養材料。每個物品占用艙室的一部分製造載荷，載荷決定一次能排多少。 | 艙室內幹員心情消耗降低；武器經驗材料生產效率；幹員經驗材料生產效率 |
| 培養艙 | 培養幹員突破、技能提升與武器進階用的材料。培養需要基核，基核從原有材料中提取，提取會消耗原有材料。 | 艙室內幹員心情消耗降低；礦物材料培養速度；晶植材料培養速度；菌類材料培養速度 |
| 會客室 | 進駐的幹員隨時間收集線索並獲得信用。集齊所有類型的線索可開展情報交流；線索可以贈予好友，也可以接收。 | 艙室內幹員心情消耗降低；特定線索的機率；線索收集效率 |

## 心情、輪班與升級

- 進駐功能艙室的幹員會隨時間消耗心情。心情耗盡時幹員前往中央環廳休息，期間不提供進駐效果；心情恢復滿後會自動回到艙室。
- 每個艙室可以設定 A、B 兩個小組，可手動換班，也可依設定的時段自動輪換。
- 提升總控中樞等級會開放更多空間建造艙室，並提高部分艙室的等級上限。升級後的艙室可進駐更多幹員，並解鎖更多生產內容。建造與升級需要航太建材，可定期從各地的資源回收站收取。
- 信用來自線索收集、情報交流、對好友艙室的生產助力，以及幫好友完成運送委託。

## 各艙室的後勤技能

每個後勤技能有兩級，隨精英化解鎖；第二級取代第一級。提升線索機率的技能，同類不疊加。

### 總控中樞

| 效果 | 幹員 | 技能 | 第一級 | 第二級 |
| --- | --- | --- | --- | --- |
| 所有幹員心情恢復 | [大潘](/zh-tw/operators/da-pan/) | 人情練達 | +12%，精英化II | +16%，精英化IV |
| 所有幹員心情恢復 | [螢石](/zh-tw/operators/fluorite/) | 知人所想 | +12%，精英化II | +16%，精英化IV |
| 所有幹員心情恢復 | [黎風](/zh-tw/operators/lifeng/) | 少年意氣 | +12%，精英化I | +16%，精英化III |
| 所有幹員心情恢復 | [梨諾](/zh-tw/operators/liino/) | 演出餘韻 | +12%，精英化II | +16%，精英化IV |
| 所有幹員心情恢復 | [晝雪](/zh-tw/operators/snowshine/) | 樂天派 | +12%，精英化II | +16%，精英化IV |
| 所有幹員心情恢復 | [阿列什](/zh-tw/operators/alesh/) | 悠閒垂釣 | +8%，精英化I | +12%，精英化III |
| 所有幹員心情恢復 | [艾維文娜](/zh-tw/operators/avywenna/) | 居家顧問 | +8%，精英化I | +12%，精英化III |
| 所有幹員心情恢復 | [卡契爾](/zh-tw/operators/catcher/) | 緘默關懷 | +8%，精英化I | +12%，精英化III |
| 所有幹員心情恢復 | [埃特拉](/zh-tw/operators/estella/) | 碎片化休息 | +8%，精英化I | +12%，精英化III |
| 所有幹員心情恢復 | [佩麗卡](/zh-tw/operators/perlica/) | 監督 | +8%，精英化I | +12%，精英化III |

### 製造艙

| 效果 | 幹員 | 技能 | 第一級 | 第二級 |
| --- | --- | --- | --- | --- |
| 幹員經驗材料生產效率 | [明河](/zh-tw/operators/argent-flow/) | 百兵一理 | +20%，精英化I | +30%，精英化III |
| 幹員經驗材料生產效率 | [卡繆](/zh-tw/operators/camille/) | 看護人手冊 | +20%，精英化II | +30%，精英化IV |
| 幹員經驗材料生產效率 | [餘燼](/zh-tw/operators/ember/) | 北地特訓 | +20%，精英化I | +30%，精英化III |
| 幹員經驗材料生產效率 | [萊萬汀](/zh-tw/operators/laevatain/) | 記憶熔爐 | +20%，精英化I | +30%，精英化III |
| 幹員經驗材料生產效率 | [噗切娜](/zh-tw/operators/purrchena/) | 任務後的點心 | +20%，精英化II | +30%，精英化IV |
| 幹員經驗材料生產效率 | [莊方宜](/zh-tw/operators/zhuang-fangyi/) | 天師養氣法 | +20%，精英化II | +30%，精英化IV |
| 幹員經驗材料生產效率 | [狼衛](/zh-tw/operators/wulfgard/) | 狼群的技巧 | +10%，精英化I | +20%，精英化III |
| 幹員經驗材料生產效率 | [賽希](/zh-tw/operators/xaihi/) | 標準化編譯 | +10%，精英化I | +20%，精英化III |
| 武器經驗材料生產效率 | [潔爾佩塔](/zh-tw/operators/gilberta/) | 信使的武器知識 | +20%，精英化II | +30%，精英化IV |
| 武器經驗材料生產效率 | [小刻](/zh-tw/operators/kay/) | 野路子鐵匠 | +20%，精英化I | +30%，精英化III |
| 武器經驗材料生產效率 | [佩麗卡](/zh-tw/operators/perlica/) | 協議調度 | +20%，精英化II | +30%，精英化IV |
| 武器經驗材料生產效率 | [駿衛](/zh-tw/operators/pogranichnik/) | 先利其器 | +20%，精英化I | +30%，精英化III |
| 武器經驗材料生產效率 | [安塔爾](/zh-tw/operators/antal/) | 實驗性施術單元 | +10%，精英化I | +20%，精英化III |
| 武器經驗材料生產效率 | [弧光](/zh-tw/operators/arclight/) | 荒野鋒刃 | +10%，精英化I | +20%，精英化III |
| 武器經驗材料生產效率 | [陳千語](/zh-tw/operators/chen-qianyu/) | 名劍選評 | +10%，精英化I | +20%，精英化III |
| 艙室內幹員心情消耗降低 | [明河](/zh-tw/operators/argent-flow/) | 因勢應物 | −14%，精英化II | −18%，精英化IV |
| 艙室內幹員心情消耗降低 | [潔爾佩塔](/zh-tw/operators/gilberta/) | 信使的加工藝術 | −14%，精英化I | −18%，精英化III |
| 艙室內幹員心情消耗降低 | [小刻](/zh-tw/operators/kay/) | 蜜餅小歇 | −14%，精英化II | −18%，精英化IV |
| 艙室內幹員心情消耗降低 | [萊萬汀](/zh-tw/operators/laevatain/) | 不熄炎火 | −14%，精英化II | −18%，精英化IV |
| 艙室內幹員心情消耗降低 | [駿衛](/zh-tw/operators/pogranichnik/) | 鼓舞士氣 | −14%，精英化II | −18%，精英化IV |
| 艙室內幹員心情消耗降低 | [莊方宜](/zh-tw/operators/zhuang-fangyi/) | 管代經驗 | −14%，精英化I | −18%，精英化III |
| 艙室內幹員心情消耗降低 | [秋栗](/zh-tw/operators/akekuri/) | 咖啡或茶 | −10%，精英化I | −14%，精英化III |
| 艙室內幹員心情消耗降低 | [晝雪](/zh-tw/operators/snowshine/) | 救援者的恆心 | −10%，精英化I | −14%，精英化III |

### 培養艙

| 效果 | 幹員 | 技能 | 第一級 | 第二級 |
| --- | --- | --- | --- | --- |
| 菌類材料培養速度 | [弭弗](/zh-tw/operators/mi-fu/) | 草藥偏方 | +20%，精英化II | +30%，精英化IV |
| 菌類材料培養速度 | [提弗洛斯](/zh-tw/operators/typhoeus/) | 孢子生靈 | +20%，精英化II | +30%，精英化IV |
| 菌類材料培養速度 | [伊馮](/zh-tw/operators/yvonne/) | 菌類顏料提取 | +20%，精英化I | +30%，精英化III |
| 菌類材料培養速度 | [大潘](/zh-tw/operators/da-pan/) | 擅烹山珍 | +10%，精英化I | +20%，精英化III |
| 礦物材料培養速度 | [訣](/zh-tw/operators/arcane/) | 摘山煮海 | +20%，精英化I | +30%，精英化III |
| 礦物材料培養速度 | [陳千語](/zh-tw/operators/chen-qianyu/) | 琢玉 | +20%，精英化II | +30%，精英化IV |
| 礦物材料培養速度 | [提弗洛斯](/zh-tw/operators/typhoeus/) | 晶石低語 | +20%，精英化I | +30%，精英化III |
| 礦物材料培養速度 | [狼衛](/zh-tw/operators/wulfgard/) | 荒野卓識 | +20%，精英化II | +30%，精英化IV |
| 礦物材料培養速度 | [螢石](/zh-tw/operators/fluorite/) | 荒蕪行者 | +10%，精英化I | +20%，精英化III |
| 晶植材料培養速度 | [訣](/zh-tw/operators/arcane/) | 多識草木 | +20%，精英化II | +30%，精英化IV |
| 晶植材料培養速度 | [卡繆](/zh-tw/operators/camille/) | 血晶層析 | +20%，精英化I | +30%，精英化III |
| 晶植材料培養速度 | [別禮](/zh-tw/operators/last-rite/) | 墓地園藝 | +20%，精英化I | +30%，精英化III |
| 晶植材料培養速度 | [湯湯](/zh-tw/operators/tangtang/) | 河流的女兒 | +20%，精英化II | +30%，精英化IV |
| 艙室內幹員心情消耗降低 | [安塔爾](/zh-tw/operators/antal/) | 冷笑話學習 | −14%，精英化II | −18%，精英化IV |
| 艙室內幹員心情消耗降低 | [卡契爾](/zh-tw/operators/catcher/) | 務實心態 | −14%，精英化II | −18%，精英化IV |
| 艙室內幹員心情消耗降低 | [湯湯](/zh-tw/operators/tangtang/) | 大當家 | −14%，精英化I | −18%，精英化III |
| 艙室內幹員心情消耗降低 | [伊馮](/zh-tw/operators/yvonne/) | 時尚達人 | −14%，精英化II | −18%，精英化IV |

### 會客室

| 效果 | 幹員 | 技能 | 第一級 | 第二級 |
| --- | --- | --- | --- | --- |
| 線索1，聯盟工團 | [阿列什](/zh-tw/operators/alesh/) | 釣友情報網 | 小幅提升，精英化II | 提升，精英化IV |
| 線索2，環塔商會 | [艾維文娜](/zh-tw/operators/avywenna/) | 信使的秘密 | 小幅提升，精英化II | 提升，精英化IV |
| 線索2，環塔商會 | [噗切娜](/zh-tw/operators/purrchena/) | 形象代言人 | 小幅提升，精英化I | 提升，精英化III |
| 線索3，宏山科學院 | [黎風](/zh-tw/operators/lifeng/) | 小大人 | 小幅提升，精英化II | 提升，精英化IV |
| 線索3，宏山科學院 | [弭弗](/zh-tw/operators/mi-fu/) | 暗樁眼線 | 小幅提升，精英化I | 提升，精英化III |
| 線索4，鐵誓軍 | [餘燼](/zh-tw/operators/ember/) | 同袍相繫 | 小幅提升，精英化II | 提升，精英化IV |
| 線索5，寂語修會 | [賽希](/zh-tw/operators/xaihi/) | 會話與細語 | 小幅提升，精英化II | 提升，精英化IV |
| 線索6，眾生長地 | [弧光](/zh-tw/operators/arclight/) | 歌謠傳唱 | 小幅提升，精英化II | 提升，精英化IV |
| 線索7，塞什卡 | [別禮](/zh-tw/operators/last-rite/) | 王庭盛名 | 小幅提升，精英化II | 提升，精英化IV |
| 線索收集效率 | [艾爾黛拉](/zh-tw/operators/ardelia/) | 大地的故事 | +20%，精英化I | +30%，精英化III |
| 線索收集效率 | [埃特拉](/zh-tw/operators/estella/) | 監聽頻段 | +20%，精英化II | +30%，精英化IV |
| 線索收集效率 | [洛西](/zh-tw/operators/rossi/) | 狩獵嗅覺 | +20%，精英化II | +30%，精英化IV |
| 線索收集效率 | [祀](/zh-tw/operators/si/) | 點器為倀 | +20%，精英化I | +30%，精英化III |
| 艙室內幹員心情消耗降低 | [秋栗](/zh-tw/operators/akekuri/) | 破冰遊戲 | −14%，精英化II | −18%，精英化IV |
| 艙室內幹員心情消耗降低 | [艾爾黛拉](/zh-tw/operators/ardelia/) | 多利先生的遊戲 | −14%，精英化II | −18%，精英化IV |
| 艙室內幹員心情消耗降低 | [梨諾](/zh-tw/operators/liino/) | 偶像的熱忱 | −14%，精英化I | −18%，精英化III |
| 艙室內幹員心情消耗降低 | [洛西](/zh-tw/operators/rossi/) | 氏族的禮儀 | −14%，精英化I | −18%，精英化III |
| 艙室內幹員心情消耗降低 | [祀](/zh-tw/operators/si/) | 墨魎代勞 | −14%，精英化II | −18%，精英化IV |
