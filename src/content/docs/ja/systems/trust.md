---
title: "信頼度とプレゼント"
description: "オペレーターの信頼度は3段階・最大1500で、プレゼントと指揮中枢への配属で上がる。プレゼント22種はそれぞれ趣味2つに対応する。"
appliesTo: "『アークナイツ：エンドフィールド』グローバル版、バージョン1.7。数値はゲームデータ 1.7 による"
caveat: "オペレーターは趣味の少なくとも1つに合うプレゼントしか受け取らない。好きなものの種類も同じなら信頼度が20、そうでなければ2しか上がらない。"
lastVerified: 2026-12-19
effectiveDate: 2026-12-16
aliases:
  - "Trust and Gifts"
  - "信賴值與禮物"
  - "信赖度与礼物"
  - "신뢰도와 선물"
sources:
  - title: "ゲーム内の信頼度とプレゼントのチュートリアル、WikiTutorialPageTable（ゲームデータ 1.7）"
    url: https://github.com/rmxlinux/EndfieldData/blob/54b0ea00fc2f4b005b2017b95047385deb9a9755/TableCfg/WikiTutorialPageTable.json
  - title: "ゲーム内の信頼度・プレゼント画面のテキスト、TextTable（ゲームデータ 1.7）"
    url: https://github.com/rmxlinux/EndfieldData/blob/54b0ea00fc2f4b005b2017b95047385deb9a9755/TableCfg/TextTable.json
  - title: "rmxlinux/EndfieldData、ゲームデータテーブル（1.7、2026-12-16）"
    url: https://github.com/rmxlinux/EndfieldData/tree/54b0ea00fc2f4b005b2017b95047385deb9a9755/TableCfg
  - title: "Endfield Talos Wiki、Trust"
    url: https://endfield.wiki.gg/wiki/Trust
  - title: "Endfield Talos Wiki、Operator Gifts"
    url: https://endfield.wiki.gg/wiki/Item/Operator_Gifts
---

## 信頼度の段階

| 段階 | 信頼度 | ゲーム内の表示 |
| --- | --- | --- |
| 友好 | 0 | 0% |
| 親密 | 300 | 100% |
| 信頼 | 1,500 | 200% |

下の表のステータス強化のほか、一部の記録・ボイス・信頼会話は信頼度300または1500で解放され（[プロファイル](/ja/story/)）、信頼度が高いオペレーターは帝江号で管理人との交流が変わる。

### ステータス強化

管理人以外の各オペレーターの素質・配属スキルにはステータス強化のノードが4つあり、昇進1〜4でひとつずつ開く。有効化には下の表の信頼度も必要である（[オペレーター育成](/ja/systems/operator-progression/)）。

| 昇進 | 信頼度 | ゲーム内の表示 |
| --- | --- | --- |
| 1 | 60 | 20% |
| 2 | 150 | 50% |
| 3 | 300 | 100% |
| 4 | 300 | 100% |

## 信頼度の上げ方

信頼度は[帝江号](/ja/systems/dijiang/)でオペレーターにプレゼントを贈るか、指揮中枢に配属して時間とともに上がる。管理人が帝江号にいない間も蓄積され、次に戻ったときに加算される。[スー](/ja/operators/si/)は[宿屋営業](/ja/systems/innkeeping/)の1回ごとに、獲得した星の数に応じて信頼度も上がる。

| 星の数 | 信頼度 |
| --- | --- |
| 0 | 1 |
| 1 | 3 |
| 2 | 3 |
| 3 | 5 |
| 4 | 5 |
| 5 | 8 |

## プレゼントのルール

プレゼントは各地域の商品取引で買う。オペレーターは趣味の少なくとも1つに合うプレゼントしか受け取らず、1つで信頼度が2上がる。プレゼントの好きなものの種類もオペレーターと同じなら20上がる。トレンド状態のプレゼントも信頼度が多く上がり、トレンドの状態には期限があって終了前にカウントダウンが表示される。トレンドは好きなものに合うプレゼントと同じく20で、両方に当てはまっても増えない[^1]。

1人のオペレーターが1日にプレゼントで上げられる信頼度は105までで、その日にプレゼントで上がった信頼度が段階に達するたびに、その後のプレゼントの効果が下がる。

| その日にプレゼントで上がった信頼度 | その後のプレゼントの効果 | 好きなものに合うプレゼント |
| --- | --- | --- |
| 0〜59 | 100% | 20 |
| 60〜89 | 50% | 10 |
| 90〜104 | 25% | 5 |
| 105 | 上がらない | – |

プレゼントだけで上げると、信頼度300まで最低3日、1500まで最低15日かかる。

## プレゼント一覧

プレゼントはそれぞれ趣味2つと好きなもの1種類に対応する。

| プレゼント | 趣味 | 好きなもの | 20上がるオペレーター |
| --- | --- | --- | --- |
| サーフィン大会のチケット | 運動、芸術 | 谷地・協約厳選 | [エンバー](/ja/operators/ember/)、[スノーシャイン](/ja/operators/snowshine/)、[アケクリ](/ja/operators/akekuri/)、[エステーラ](/ja/operators/estella/) |
| イェルシェのそよ風 | 創造性、ファッション | 谷地・協約厳選 | [ギルベルタ](/ja/operators/gilberta/)、[レーヴァテイン](/ja/operators/laevatain/)、[イヴォンヌ](/ja/operators/yvonne/)、[ウルフガード](/ja/operators/wulfgard/)、[フローライト](/ja/operators/fluorite/) |
| 潮汐晶石 | 自然、文化 | 谷地・協約厳選 | [ギルベルタ](/ja/operators/gilberta/)、[ウルフガード](/ja/operators/wulfgard/)、[フローライト](/ja/operators/fluorite/) |
| 『Frontiers』 | 科学技術、社会貢献 | 谷地・協約厳選 | [エンバー](/ja/operators/ember/)、[イヴォンヌ](/ja/operators/yvonne/)、[スノーシャイン](/ja/operators/snowshine/)、[アケクリ](/ja/operators/akekuri/) |
| オーリレンカメラ | 科学技術、自然 | 谷地・工業厳選 | [アルデリア](/ja/operators/ardelia/)、[アークライト](/ja/operators/arclight/)、[ザイヒ](/ja/operators/xaihi/) |
| 星門パズル | 頭脳、文化 | 谷地・工業厳選 | [ラストライト](/ja/operators/last-rite/)、[アレッシュ](/ja/operators/alesh/)、[ザイヒ](/ja/operators/xaihi/)、[アンタル](/ja/operators/antal/) |
| シモンクのショール | 芸術、生活 | 谷地・工業厳選 | [アルデリア](/ja/operators/ardelia/)、[アイビーエナ](/ja/operators/avywenna/)、[ペリカ](/ja/operators/perlica/)、[キャッチャー](/ja/operators/catcher/) |
| 岳研茶詰合せ | 生活、文化 | 武陵・ランナー厳選 | [ポグラニチニク](/ja/operators/pogranichnik/)、[チェン・センユー](/ja/operators/chen-qianyu/)、[ダパン](/ja/operators/da-pan/) |
| 応龍ダンベル | 運動、自然 | 武陵・ランナー厳選 | [リーフォン](/ja/operators/lifeng/) |
| 草で編んだアンゲロス | 創造性、頭脳 | 武陵・行商人厳選 | [タンタン](/ja/operators/tangtang/) |
| 骨の彫刻 | 運動、生活 | 武陵・行商人厳選 | [ロッシ](/ja/operators/rossi/) |
| 龍泡泡・方興記念 | 文化、社会貢献 | 武陵・天師府厳選 | [ゾアン・ファンイ](/ja/operators/zhuang-fangyi/) |
| 鱗獣アンドチップス | 生活、文化 | 武陵・選剣局厳選 | [ミ・フ](/ja/operators/mi-fu/) |
| 複雑な味のカップケーキ | 創造性、ファッション | 武陵・選剣局厳選 | [カミーユ](/ja/operators/camille/) |
| 羽獣の切り紙凧 | 社会貢献、自然 | 武陵・探索者厳選 | [オクギ](/ja/operators/arcane/) |
| 『スウィングジェントルのクラシックアルバム』 | 芸術、文化 | 武陵・探索者厳選 | [リーノ](/ja/operators/liino/) |
| 「黒き森」のベリージャム | 生活、自然 | 武陵・出張旅行厳選 | [ティフォロス](/ja/operators/typhoeus/) |
| ミラクルケーキ | 社会貢献、芸術 | 武陵・出張旅行厳選 | [プチエナ](/ja/operators/purrchena/) |
| 縁縁荘のパズル | ファッション、頭脳 | 武陵・職人厳選 | [スー](/ja/operators/si/) |
| 木彫りの剣 | 生活、自然 | 武陵・職人厳選 | [ミンホ](/ja/operators/argent-flow/) |
| はちみつワッフル・コラボ限定味 | 創造性、生活 | 武陵・風物厳選 | [ケーちゃん](/ja/operators/kay/) |
| 『ユニシティ号』 | 運動、科学技術 | 武陵・風物厳選 | [ミミノ](/ja/operators/mimino/) |

## オペレーターごとの趣味と好きなもの

| オペレーター | 趣味 | 好きなもの | 20上がるプレゼント |
| --- | --- | --- | --- |
| [オクギ](/ja/operators/arcane/) | 自然、社会貢献 | 武陵・探索者厳選 | 羽獣の切り紙凧 |
| [アルデリア](/ja/operators/ardelia/) | 生活、自然 | 谷地・工業厳選 | オーリレンカメラ、シモンクのショール |
| [ミンホ](/ja/operators/argent-flow/) | 生活、自然 | 武陵・職人厳選 | 木彫りの剣 |
| [カミーユ](/ja/operators/camille/) | 創造性、科学技術 | 武陵・選剣局厳選 | 複雑な味のカップケーキ |
| [エンバー](/ja/operators/ember/) | 運動、科学技術 | 谷地・協約厳選 | サーフィン大会のチケット、『Frontiers』 |
| [ギルベルタ](/ja/operators/gilberta/) | ファッション、文化 | 谷地・協約厳選 | イェルシェのそよ風、潮汐晶石 |
| [ケーちゃん](/ja/operators/kay/) | 自然、生活 | 武陵・風物厳選 | はちみつワッフル・コラボ限定味 |
| [レーヴァテイン](/ja/operators/laevatain/) | 創造性、生活 | 谷地・協約厳選 | イェルシェのそよ風 |
| [ラストライト](/ja/operators/last-rite/) | 頭脳、社会貢献 | 谷地・工業厳選 | 星門パズル |
| [リーフォン](/ja/operators/lifeng/) | 運動、自然 | 武陵・ランナー厳選 | 応龍ダンベル |
| [リーノ](/ja/operators/liino/) | 創造性、芸術 | 武陵・探索者厳選 | 『スウィングジェントルのクラシックアルバム』 |
| [ミ・フ](/ja/operators/mi-fu/) | 生活、運動 | 武陵・選剣局厳選 | 鱗獣アンドチップス |
| [ポグラニチニク](/ja/operators/pogranichnik/) | 文化、頭脳 | 武陵・ランナー厳選 | 岳研茶詰合せ |
| [ロッシ](/ja/operators/rossi/) | 自然、運動 | 武陵・行商人厳選 | 骨の彫刻 |
| [スー](/ja/operators/si/) | 科学技術、ファッション | 武陵・職人厳選 | 縁縁荘のパズル |
| [タンタン](/ja/operators/tangtang/) | 自然、創造性 | 武陵・行商人厳選 | 草で編んだアンゲロス |
| [ティフォロス](/ja/operators/typhoeus/) | 生活、自然 | 武陵・出張旅行厳選 | 「黒き森」のベリージャム |
| [イヴォンヌ](/ja/operators/yvonne/) | ファッション、科学技術 | 谷地・協約厳選 | イェルシェのそよ風、『Frontiers』 |
| [ゾアン・ファンイ](/ja/operators/zhuang-fangyi/) | 社会貢献、文化 | 武陵・天師府厳選 | 龍泡泡・方興記念 |
| [アレッシュ](/ja/operators/alesh/) | 文化、運動 | 谷地・工業厳選 | 星門パズル |
| [アークライト](/ja/operators/arclight/) | 自然、運動 | 谷地・工業厳選 | オーリレンカメラ |
| [アイビーエナ](/ja/operators/avywenna/) | 生活、ファッション | 谷地・工業厳選 | シモンクのショール |
| [チェン・センユー](/ja/operators/chen-qianyu/) | 文化、社会貢献 | 武陵・ランナー厳選 | 岳研茶詰合せ |
| [ダパン](/ja/operators/da-pan/) | 生活、社会貢献 | 武陵・ランナー厳選 | 岳研茶詰合せ |
| [ミミノ](/ja/operators/mimino/) | 運動、科学技術 | 武陵・風物厳選 | 『ユニシティ号』 |
| [ペリカ](/ja/operators/perlica/) | 生活、創造性 | 谷地・工業厳選 | シモンクのショール |
| [プチエナ](/ja/operators/purrchena/) | 芸術、社会貢献 | 武陵・出張旅行厳選 | ミラクルケーキ |
| [スノーシャイン](/ja/operators/snowshine/) | 運動、社会貢献 | 谷地・協約厳選 | サーフィン大会のチケット、『Frontiers』 |
| [ウルフガード](/ja/operators/wulfgard/) | 自然、創造性 | 谷地・協約厳選 | イェルシェのそよ風、潮汐晶石 |
| [ザイヒ](/ja/operators/xaihi/) | 科学技術、頭脳 | 谷地・工業厳選 | オーリレンカメラ、星門パズル |
| [アケクリ](/ja/operators/akekuri/) | 社会貢献、運動 | 谷地・協約厳選 | サーフィン大会のチケット、『Frontiers』 |
| [アンタル](/ja/operators/antal/) | 頭脳、創造性 | 谷地・工業厳選 | 星門パズル |
| [キャッチャー](/ja/operators/catcher/) | 生活、運動 | 谷地・工業厳選 | シモンクのショール |
| [エステーラ](/ja/operators/estella/) | 芸術、頭脳 | 谷地・協約厳選 | サーフィン大会のチケット |
| [フローライト](/ja/operators/fluorite/) | 自然、創造性 | 谷地・協約厳選 | イェルシェのそよ風、潮汐晶石 |

[^1]: [Endfield Talos Wiki、Trust](https://endfield.wiki.gg/wiki/Trust)
