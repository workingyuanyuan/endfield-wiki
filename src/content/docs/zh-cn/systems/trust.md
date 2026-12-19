---
title: "信赖度与礼物"
description: "干员信赖度共 3 个等级、最高 1500，靠送礼与进驻总控中枢提升；22 种礼物各对应两种爱好。"
appliesTo: "《明日方舟：终末地》国际版，1.7 版；数值出自游戏数据 1.7"
caveat: "干员只接受至少符合其一项爱好的礼物；偏好类型也相同时给 20 点信赖度，否则只给 2 点。"
lastVerified: 2026-12-19
effectiveDate: 2026-12-16
aliases:
  - "Trust and Gifts"
  - "信賴值與禮物"
  - "信頼度とプレゼント"
  - "신뢰도와 선물"
sources:
  - title: "游戏内干员信赖度与送礼的教学，WikiTutorialPageTable（游戏数据 1.7）"
    url: https://github.com/rmxlinux/EndfieldData/blob/54b0ea00fc2f4b005b2017b95047385deb9a9755/TableCfg/WikiTutorialPageTable.json
  - title: "游戏内信赖度与送礼画面的文字，TextTable（游戏数据 1.7）"
    url: https://github.com/rmxlinux/EndfieldData/blob/54b0ea00fc2f4b005b2017b95047385deb9a9755/TableCfg/TextTable.json
  - title: "rmxlinux/EndfieldData 游戏数据表（1.7，2026-12-16）"
    url: https://github.com/rmxlinux/EndfieldData/tree/54b0ea00fc2f4b005b2017b95047385deb9a9755/TableCfg
  - title: "Endfield Talos Wiki 的 Trust 页"
    url: https://endfield.wiki.gg/wiki/Trust
  - title: "Endfield Talos Wiki 的 Operator Gifts 页"
    url: https://endfield.wiki.gg/wiki/Item/Operator_Gifts
---

## 信赖度等级

| 等级 | 信赖度 | 游戏显示 |
| --- | --- | --- |
| 友好 | 0 | 0% |
| 亲近 | 300 | 100% |
| 信任 | 1,500 | 200% |

除了下表的能力值提升节点，部分档案、语音与信赖对话要信赖度达到 300 或 1500 才解锁（[干员档案](/zh-cn/story/)），信赖度较高的干员在帝江号上与管理员的互动也不同。

### 能力值提升

除管理员外，每名干员的天赋阵列有 4 个能力值提升节点，各在精英化 1 到 4 开放，启用时另需下表的信赖度（[干员养成](/zh-cn/systems/operator-progression/)）。

| 精英化 | 信赖度 | 游戏显示 |
| --- | --- | --- |
| 1 | 60 | 20% |
| 2 | 150 | 50% |
| 3 | 300 | 100% |
| 4 | 300 | 100% |

## 提升信赖度

信赖度靠在[帝江号](/zh-cn/systems/dijiang/)上送礼物给干员，以及进驻总控中枢的干员随时间累积；管理员不在帝江号时也会累积，在下次返回时取得。[祀](/zh-cn/operators/si/)另外每局[客栈经营](/zh-cn/systems/innkeeping/)依得到的星数增加信赖度：

| 星数 | 信赖度 |
| --- | --- |
| 0 | 1 |
| 1 | 3 |
| 2 | 3 |
| 3 | 5 |
| 4 | 5 |
| 5 | 8 |

## 送礼规则

礼物在各地区的物资调度购买。干员只接受至少符合其一项爱好的礼物，每份给 2 点信赖度；礼物的偏好类型也与干员相同时给 20 点。处于流行品状态的礼物也给较多信赖度，流行品状态有时限，结束前会显示倒数。流行品与符合偏好一样给 20 点，两者都符合也不会更多[^1]。

每名干员每天靠送礼最多提升 105 点信赖度；当天送礼已提升的信赖度每达到一档，之后的礼物收益就降低：

| 当天送礼已提升的信赖度 | 之后每份礼物的收益 | 符合偏好的礼物 |
| --- | --- | --- |
| 0 到 59 | 100% | 20 |
| 60 到 89 | 50% | 10 |
| 90 到 104 | 25% | 5 |
| 105 | 不再提升 | – |

只靠送礼，信赖度升到 300 至少要 3 天，升到 1500 至少要 15 天。

## 礼物列表

每种礼物对应两种爱好和一种偏好类型。

| 礼物 | 爱好 | 偏好 | 得到 20 点的干员 |
| --- | --- | --- | --- |
| 冲浪大赛门票 | 运动、艺术 | 谷地·协议严选 | [余烬](/zh-cn/operators/ember/)、[昼雪](/zh-cn/operators/snowshine/)、[秋栗](/zh-cn/operators/akekuri/)、[埃特拉](/zh-cn/operators/estella/) |
| 耶尔什微风 | 创意、时尚 | 谷地·协议严选 | [洁尔佩塔](/zh-cn/operators/gilberta/)、[莱万汀](/zh-cn/operators/laevatain/)、[伊冯](/zh-cn/operators/yvonne/)、[狼卫](/zh-cn/operators/wulfgard/)、[萤石](/zh-cn/operators/fluorite/) |
| 浪潮海石 | 自然、文化 | 谷地·协议严选 | [洁尔佩塔](/zh-cn/operators/gilberta/)、[狼卫](/zh-cn/operators/wulfgard/)、[萤石](/zh-cn/operators/fluorite/) |
| 《前沿瞭望》 | 科技、公益 | 谷地·协议严选 | [余烬](/zh-cn/operators/ember/)、[伊冯](/zh-cn/operators/yvonne/)、[昼雪](/zh-cn/operators/snowshine/)、[秋栗](/zh-cn/operators/akekuri/) |
| 醚质相机 | 科技、自然 | 谷地·工业严选 | [艾尔黛拉](/zh-cn/operators/ardelia/)、[弧光](/zh-cn/operators/arclight/)、[赛希](/zh-cn/operators/xaihi/) |
| 星门锁 | 益智、文化 | 谷地·工业严选 | [别礼](/zh-cn/operators/last-rite/)、[阿列什](/zh-cn/operators/alesh/)、[赛希](/zh-cn/operators/xaihi/)、[安塔尔](/zh-cn/operators/antal/) |
| 塞梦珂披巾 | 艺术、生活 | 谷地·工业严选 | [艾尔黛拉](/zh-cn/operators/ardelia/)、[艾维文娜](/zh-cn/operators/avywenna/)、[佩丽卡](/zh-cn/operators/perlica/)、[卡契尔](/zh-cn/operators/catcher/) |
| 岳研茶盒 | 生活、文化 | 武陵·跑者严选 | [骏卫](/zh-cn/operators/pogranichnik/)、[陈千语](/zh-cn/operators/chen-qianyu/)、[大潘](/zh-cn/operators/da-pan/) |
| 应龙哑铃 | 运动、自然 | 武陵·跑者严选 | [黎风](/zh-cn/operators/lifeng/) |
| 草编天使 | 创意、益智 | 武陵·游商严选 | [汤汤](/zh-cn/operators/tangtang/) |
| 狼群骨雕 | 运动、生活 | 武陵·游商严选 | [洛茜](/zh-cn/operators/rossi/) |
| 龙泡泡·方兴纪念 | 文化、公益 | 武陵·天师府严选 | [庄方宜](/zh-cn/operators/zhuang-fangyi/) |
| 炸鳞薯条 | 生活、文化 | 武陵·选剑局严选 | [弭弗](/zh-cn/operators/mi-fu/) |
| 怪味纸杯蛋糕 | 创意、时尚 | 武陵·选剑局严选 | [卡缪](/zh-cn/operators/camille/) |
| 羽兽剪纸风筝 | 公益、自然 | 武陵·探索者严选 | [诀](/zh-cn/operators/arcane/) |
| 《摇摆绅士古典特辑》 | 艺术、文化 | 武陵·探索者严选 | [梨诺](/zh-cn/operators/liino/) |
| 黑森林浆果酱 | 生活、自然 | 武陵·差旅严选 | [提弗洛斯](/zh-cn/operators/typhoeus/) |
| 奇迹蛋糕 | 公益、艺术 | 武陵·差旅严选 | [噗切娜](/zh-cn/operators/purrchena/) |
| 缘缘庄拼图 | 时尚、益智 | 武陵·匠造严选 | [祀](/zh-cn/operators/si/) |
| 木雕剑 | 生活、自然 | 武陵·匠造严选 | [明河](/zh-cn/operators/argent-flow/) |
| 风味蜜饼·联名款 | 创意、生活 | 武陵·风物严选 | [小刻](/zh-cn/operators/kay/) |
| 《团结号》 | 运动、科技 | 武陵·风物严选 | [米米诺](/zh-cn/operators/mimino/) |

## 各干员的爱好与偏好

| 干员 | 爱好 | 偏好 | 给 20 点的礼物 |
| --- | --- | --- | --- |
| [诀](/zh-cn/operators/arcane/) | 自然、公益 | 武陵·探索者严选 | 羽兽剪纸风筝 |
| [艾尔黛拉](/zh-cn/operators/ardelia/) | 生活、自然 | 谷地·工业严选 | 醚质相机、塞梦珂披巾 |
| [明河](/zh-cn/operators/argent-flow/) | 生活、自然 | 武陵·匠造严选 | 木雕剑 |
| [卡缪](/zh-cn/operators/camille/) | 创意、科技 | 武陵·选剑局严选 | 怪味纸杯蛋糕 |
| [余烬](/zh-cn/operators/ember/) | 运动、科技 | 谷地·协议严选 | 冲浪大赛门票、《前沿瞭望》 |
| [洁尔佩塔](/zh-cn/operators/gilberta/) | 时尚、文化 | 谷地·协议严选 | 耶尔什微风、浪潮海石 |
| [小刻](/zh-cn/operators/kay/) | 自然、生活 | 武陵·风物严选 | 风味蜜饼·联名款 |
| [莱万汀](/zh-cn/operators/laevatain/) | 创意、生活 | 谷地·协议严选 | 耶尔什微风 |
| [别礼](/zh-cn/operators/last-rite/) | 益智、公益 | 谷地·工业严选 | 星门锁 |
| [黎风](/zh-cn/operators/lifeng/) | 运动、自然 | 武陵·跑者严选 | 应龙哑铃 |
| [梨诺](/zh-cn/operators/liino/) | 创意、艺术 | 武陵·探索者严选 | 《摇摆绅士古典特辑》 |
| [弭弗](/zh-cn/operators/mi-fu/) | 生活、运动 | 武陵·选剑局严选 | 炸鳞薯条 |
| [骏卫](/zh-cn/operators/pogranichnik/) | 文化、益智 | 武陵·跑者严选 | 岳研茶盒 |
| [洛茜](/zh-cn/operators/rossi/) | 自然、运动 | 武陵·游商严选 | 狼群骨雕 |
| [祀](/zh-cn/operators/si/) | 科技、时尚 | 武陵·匠造严选 | 缘缘庄拼图 |
| [汤汤](/zh-cn/operators/tangtang/) | 自然、创意 | 武陵·游商严选 | 草编天使 |
| [提弗洛斯](/zh-cn/operators/typhoeus/) | 生活、自然 | 武陵·差旅严选 | 黑森林浆果酱 |
| [伊冯](/zh-cn/operators/yvonne/) | 时尚、科技 | 谷地·协议严选 | 耶尔什微风、《前沿瞭望》 |
| [庄方宜](/zh-cn/operators/zhuang-fangyi/) | 公益、文化 | 武陵·天师府严选 | 龙泡泡·方兴纪念 |
| [阿列什](/zh-cn/operators/alesh/) | 文化、运动 | 谷地·工业严选 | 星门锁 |
| [弧光](/zh-cn/operators/arclight/) | 自然、运动 | 谷地·工业严选 | 醚质相机 |
| [艾维文娜](/zh-cn/operators/avywenna/) | 生活、时尚 | 谷地·工业严选 | 塞梦珂披巾 |
| [陈千语](/zh-cn/operators/chen-qianyu/) | 文化、公益 | 武陵·跑者严选 | 岳研茶盒 |
| [大潘](/zh-cn/operators/da-pan/) | 生活、公益 | 武陵·跑者严选 | 岳研茶盒 |
| [米米诺](/zh-cn/operators/mimino/) | 运动、科技 | 武陵·风物严选 | 《团结号》 |
| [佩丽卡](/zh-cn/operators/perlica/) | 生活、创意 | 谷地·工业严选 | 塞梦珂披巾 |
| [噗切娜](/zh-cn/operators/purrchena/) | 艺术、公益 | 武陵·差旅严选 | 奇迹蛋糕 |
| [昼雪](/zh-cn/operators/snowshine/) | 运动、公益 | 谷地·协议严选 | 冲浪大赛门票、《前沿瞭望》 |
| [狼卫](/zh-cn/operators/wulfgard/) | 自然、创意 | 谷地·协议严选 | 耶尔什微风、浪潮海石 |
| [赛希](/zh-cn/operators/xaihi/) | 科技、益智 | 谷地·工业严选 | 醚质相机、星门锁 |
| [秋栗](/zh-cn/operators/akekuri/) | 公益、运动 | 谷地·协议严选 | 冲浪大赛门票、《前沿瞭望》 |
| [安塔尔](/zh-cn/operators/antal/) | 益智、创意 | 谷地·工业严选 | 星门锁 |
| [卡契尔](/zh-cn/operators/catcher/) | 生活、运动 | 谷地·工业严选 | 塞梦珂披巾 |
| [埃特拉](/zh-cn/operators/estella/) | 艺术、益智 | 谷地·协议严选 | 冲浪大赛门票 |
| [萤石](/zh-cn/operators/fluorite/) | 自然、创意 | 谷地·协议严选 | 耶尔什微风、浪潮海石 |

[^1]: [Endfield Talos Wiki 的 Trust 页](https://endfield.wiki.gg/wiki/Trust)
