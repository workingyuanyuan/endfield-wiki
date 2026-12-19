---
title: "信賴值與禮物"
description: "幹員信賴值共 3 個等級、最高 1500，靠送禮與進駐總控中樞提升；22 種禮物各對應兩種愛好。"
appliesTo: "《明日方舟：終末地》國際版，1.7 版；數值出自遊戲資料 1.7"
caveat: "幹員只接受至少符合其一項愛好的禮物；偏好類型也相同時給 20 點信賴值，否則只給 2 點。"
lastVerified: 2026-12-19
effectiveDate: 2026-12-16
aliases:
  - "Trust and Gifts"
  - "信赖度与礼物"
  - "信頼度とプレゼント"
  - "신뢰도와 선물"
sources:
  - title: "遊戲內幹員信賴值與送禮的教學，WikiTutorialPageTable（遊戲資料 1.7）"
    url: https://github.com/rmxlinux/EndfieldData/blob/54b0ea00fc2f4b005b2017b95047385deb9a9755/TableCfg/WikiTutorialPageTable.json
  - title: "遊戲內信賴值與送禮畫面的文字，TextTable（遊戲資料 1.7）"
    url: https://github.com/rmxlinux/EndfieldData/blob/54b0ea00fc2f4b005b2017b95047385deb9a9755/TableCfg/TextTable.json
  - title: "rmxlinux/EndfieldData 遊戲資料表（1.7，2026-12-16）"
    url: https://github.com/rmxlinux/EndfieldData/tree/54b0ea00fc2f4b005b2017b95047385deb9a9755/TableCfg
  - title: "Endfield Talos Wiki 的 Trust 頁"
    url: https://endfield.wiki.gg/wiki/Trust
  - title: "Endfield Talos Wiki 的 Operator Gifts 頁"
    url: https://endfield.wiki.gg/wiki/Item/Operator_Gifts
---

## 信賴值等級

| 等級 | 信賴值 | 遊戲顯示 |
| --- | --- | --- |
| 友好 | 0 | 0% |
| 親近 | 300 | 100% |
| 信任 | 1,500 | 200% |

除了下表的能力值提升節點，部分檔案、語音與信賴對話要信賴值達到 300 或 1500 才解鎖（[幹員檔案](/zh-tw/story/)），信賴值較高的幹員在帝江號上與管理員的互動也不同。

### 能力值提升

除管理員外，每名幹員的天賦陣列有 4 個能力值提升節點，各在精英化 1 到 4 開放，啟用時另需下表的信賴值（[幹員養成](/zh-tw/systems/operator-progression/)）。

| 精英化 | 信賴值 | 遊戲顯示 |
| --- | --- | --- |
| 1 | 60 | 20% |
| 2 | 150 | 50% |
| 3 | 300 | 100% |
| 4 | 300 | 100% |

## 提升信賴值

信賴值靠在[帝江號](/zh-tw/systems/dijiang/)上送禮物給幹員，以及進駐總控中樞的幹員隨時間累積；管理員不在帝江號時也會累積，在下次返回時取得。[祀](/zh-tw/operators/si/)另外每局[客棧經營](/zh-tw/systems/innkeeping/)依得到的星數增加信賴值：

| 星數 | 信賴值 |
| --- | --- |
| 0 | 1 |
| 1 | 3 |
| 2 | 3 |
| 3 | 5 |
| 4 | 5 |
| 5 | 8 |

## 送禮規則

禮物在各地區的物資調度購買。幹員只接受至少符合其一項愛好的禮物，每份給 2 點信賴值；禮物的偏好類型也與幹員相同時給 20 點。處於流行品狀態的禮物也給較多信賴值，流行品狀態有時限，結束前會顯示倒數。流行品與符合偏好一樣給 20 點，兩者都符合也不會更多[^1]。

每名幹員每天靠送禮最多提升 105 點信賴值；當天送禮已提升的信賴值每達到一檔，之後的禮物收益就降低：

| 當天送禮已提升的信賴值 | 之後每份禮物的收益 | 符合偏好的禮物 |
| --- | --- | --- |
| 0 到 59 | 100% | 20 |
| 60 到 89 | 50% | 10 |
| 90 到 104 | 25% | 5 |
| 105 | 不再提升 | – |

只靠送禮，信賴值升到 300 至少要 3 天，升到 1500 至少要 15 天。

## 禮物列表

每種禮物對應兩種愛好和一種偏好類型。

| 禮物 | 愛好 | 偏好 | 得到 20 點的幹員 |
| --- | --- | --- | --- |
| 衝浪大賽門票 | 運動、藝術 | 谷地·協議嚴選 | [餘燼](/zh-tw/operators/ember/)、[晝雪](/zh-tw/operators/snowshine/)、[秋栗](/zh-tw/operators/akekuri/)、[埃特拉](/zh-tw/operators/estella/) |
| 耶爾什微風 | 創意、時尚 | 谷地·協議嚴選 | [潔爾佩塔](/zh-tw/operators/gilberta/)、[萊萬汀](/zh-tw/operators/laevatain/)、[伊馮](/zh-tw/operators/yvonne/)、[狼衛](/zh-tw/operators/wulfgard/)、[螢石](/zh-tw/operators/fluorite/) |
| 浪潮海石 | 自然、文化 | 谷地·協議嚴選 | [潔爾佩塔](/zh-tw/operators/gilberta/)、[狼衛](/zh-tw/operators/wulfgard/)、[螢石](/zh-tw/operators/fluorite/) |
| 《前沿瞭望》 | 科技、公益 | 谷地·協議嚴選 | [餘燼](/zh-tw/operators/ember/)、[伊馮](/zh-tw/operators/yvonne/)、[晝雪](/zh-tw/operators/snowshine/)、[秋栗](/zh-tw/operators/akekuri/) |
| 醚質相機 | 科技、自然 | 谷地·工業嚴選 | [艾爾黛拉](/zh-tw/operators/ardelia/)、[弧光](/zh-tw/operators/arclight/)、[賽希](/zh-tw/operators/xaihi/) |
| 星門鎖 | 益智、文化 | 谷地·工業嚴選 | [別禮](/zh-tw/operators/last-rite/)、[阿列什](/zh-tw/operators/alesh/)、[賽希](/zh-tw/operators/xaihi/)、[安塔爾](/zh-tw/operators/antal/) |
| 塞夢珂披巾 | 藝術、生活 | 谷地·工業嚴選 | [艾爾黛拉](/zh-tw/operators/ardelia/)、[艾維文娜](/zh-tw/operators/avywenna/)、[佩麗卡](/zh-tw/operators/perlica/)、[卡契爾](/zh-tw/operators/catcher/) |
| 岳研茶盒 | 生活、文化 | 武陵·跑者嚴選 | [駿衛](/zh-tw/operators/pogranichnik/)、[陳千語](/zh-tw/operators/chen-qianyu/)、[大潘](/zh-tw/operators/da-pan/) |
| 應龍啞鈴 | 運動、自然 | 武陵·跑者嚴選 | [黎風](/zh-tw/operators/lifeng/) |
| 草編天使 | 創意、益智 | 武陵·遊商嚴選 | [湯湯](/zh-tw/operators/tangtang/) |
| 狼群骨雕 | 運動、生活 | 武陵·遊商嚴選 | [洛西](/zh-tw/operators/rossi/) |
| 龍泡泡·方興紀念 | 文化、公益 | 武陵·天師府嚴選 | [莊方宜](/zh-tw/operators/zhuang-fangyi/) |
| 炸鱗薯條 | 生活、文化 | 武陵·選劍局嚴選 | [弭弗](/zh-tw/operators/mi-fu/) |
| 怪味杯子蛋糕 | 創意、時尚 | 武陵·選劍局嚴選 | [卡繆](/zh-tw/operators/camille/) |
| 羽獸剪紙風箏 | 公益、自然 | 武陵·探索者嚴選 | [訣](/zh-tw/operators/arcane/) |
| 《搖擺紳士古典特輯》 | 藝術、文化 | 武陵·探索者嚴選 | [梨諾](/zh-tw/operators/liino/) |
| 黑森林漿果醬 | 生活、自然 | 武陵·差旅嚴選 | [提弗洛斯](/zh-tw/operators/typhoeus/) |
| 奇蹟蛋糕 | 公益、藝術 | 武陵·差旅嚴選 | [噗切娜](/zh-tw/operators/purrchena/) |
| 緣緣莊拼圖 | 時尚、益智 | 武陵·匠造嚴選 | [祀](/zh-tw/operators/si/) |
| 木雕劍 | 生活、自然 | 武陵·匠造嚴選 | [明河](/zh-tw/operators/argent-flow/) |
| 風味蜜餅·聯名款 | 創意、生活 | 武陵·風物嚴選 | [小刻](/zh-tw/operators/kay/) |
| 《團結號》 | 運動、科技 | 武陵·風物嚴選 | [米米諾](/zh-tw/operators/mimino/) |

## 各幹員的愛好與偏好

| 幹員 | 愛好 | 偏好 | 給 20 點的禮物 |
| --- | --- | --- | --- |
| [訣](/zh-tw/operators/arcane/) | 自然、公益 | 武陵·探索者嚴選 | 羽獸剪紙風箏 |
| [艾爾黛拉](/zh-tw/operators/ardelia/) | 生活、自然 | 谷地·工業嚴選 | 醚質相機、塞夢珂披巾 |
| [明河](/zh-tw/operators/argent-flow/) | 生活、自然 | 武陵·匠造嚴選 | 木雕劍 |
| [卡繆](/zh-tw/operators/camille/) | 創意、科技 | 武陵·選劍局嚴選 | 怪味杯子蛋糕 |
| [餘燼](/zh-tw/operators/ember/) | 運動、科技 | 谷地·協議嚴選 | 衝浪大賽門票、《前沿瞭望》 |
| [潔爾佩塔](/zh-tw/operators/gilberta/) | 時尚、文化 | 谷地·協議嚴選 | 耶爾什微風、浪潮海石 |
| [小刻](/zh-tw/operators/kay/) | 自然、生活 | 武陵·風物嚴選 | 風味蜜餅·聯名款 |
| [萊萬汀](/zh-tw/operators/laevatain/) | 創意、生活 | 谷地·協議嚴選 | 耶爾什微風 |
| [別禮](/zh-tw/operators/last-rite/) | 益智、公益 | 谷地·工業嚴選 | 星門鎖 |
| [黎風](/zh-tw/operators/lifeng/) | 運動、自然 | 武陵·跑者嚴選 | 應龍啞鈴 |
| [梨諾](/zh-tw/operators/liino/) | 創意、藝術 | 武陵·探索者嚴選 | 《搖擺紳士古典特輯》 |
| [弭弗](/zh-tw/operators/mi-fu/) | 生活、運動 | 武陵·選劍局嚴選 | 炸鱗薯條 |
| [駿衛](/zh-tw/operators/pogranichnik/) | 文化、益智 | 武陵·跑者嚴選 | 岳研茶盒 |
| [洛西](/zh-tw/operators/rossi/) | 自然、運動 | 武陵·遊商嚴選 | 狼群骨雕 |
| [祀](/zh-tw/operators/si/) | 科技、時尚 | 武陵·匠造嚴選 | 緣緣莊拼圖 |
| [湯湯](/zh-tw/operators/tangtang/) | 自然、創意 | 武陵·遊商嚴選 | 草編天使 |
| [提弗洛斯](/zh-tw/operators/typhoeus/) | 生活、自然 | 武陵·差旅嚴選 | 黑森林漿果醬 |
| [伊馮](/zh-tw/operators/yvonne/) | 時尚、科技 | 谷地·協議嚴選 | 耶爾什微風、《前沿瞭望》 |
| [莊方宜](/zh-tw/operators/zhuang-fangyi/) | 公益、文化 | 武陵·天師府嚴選 | 龍泡泡·方興紀念 |
| [阿列什](/zh-tw/operators/alesh/) | 文化、運動 | 谷地·工業嚴選 | 星門鎖 |
| [弧光](/zh-tw/operators/arclight/) | 自然、運動 | 谷地·工業嚴選 | 醚質相機 |
| [艾維文娜](/zh-tw/operators/avywenna/) | 生活、時尚 | 谷地·工業嚴選 | 塞夢珂披巾 |
| [陳千語](/zh-tw/operators/chen-qianyu/) | 文化、公益 | 武陵·跑者嚴選 | 岳研茶盒 |
| [大潘](/zh-tw/operators/da-pan/) | 生活、公益 | 武陵·跑者嚴選 | 岳研茶盒 |
| [米米諾](/zh-tw/operators/mimino/) | 運動、科技 | 武陵·風物嚴選 | 《團結號》 |
| [佩麗卡](/zh-tw/operators/perlica/) | 生活、創意 | 谷地·工業嚴選 | 塞夢珂披巾 |
| [噗切娜](/zh-tw/operators/purrchena/) | 藝術、公益 | 武陵·差旅嚴選 | 奇蹟蛋糕 |
| [晝雪](/zh-tw/operators/snowshine/) | 運動、公益 | 谷地·協議嚴選 | 衝浪大賽門票、《前沿瞭望》 |
| [狼衛](/zh-tw/operators/wulfgard/) | 自然、創意 | 谷地·協議嚴選 | 耶爾什微風、浪潮海石 |
| [賽希](/zh-tw/operators/xaihi/) | 科技、益智 | 谷地·工業嚴選 | 醚質相機、星門鎖 |
| [秋栗](/zh-tw/operators/akekuri/) | 公益、運動 | 谷地·協議嚴選 | 衝浪大賽門票、《前沿瞭望》 |
| [安塔爾](/zh-tw/operators/antal/) | 益智、創意 | 谷地·工業嚴選 | 星門鎖 |
| [卡契爾](/zh-tw/operators/catcher/) | 生活、運動 | 谷地·工業嚴選 | 塞夢珂披巾 |
| [埃特拉](/zh-tw/operators/estella/) | 藝術、益智 | 谷地·協議嚴選 | 衝浪大賽門票 |
| [螢石](/zh-tw/operators/fluorite/) | 自然、創意 | 谷地·協議嚴選 | 耶爾什微風、浪潮海石 |

[^1]: [Endfield Talos Wiki 的 Trust 頁](https://endfield.wiki.gg/wiki/Trust)
