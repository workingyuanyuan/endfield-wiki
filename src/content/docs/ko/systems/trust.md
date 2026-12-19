---
title: "신뢰도와 선물"
description: "오퍼레이터 신뢰도는 3단계, 최대 1500이며 선물과 핵심 제어 중추 배치로 오른다. 선물 22종은 각각 취미 2개에 대응한다."
appliesTo: "《명일방주: 엔드필드》 글로벌 서비스, 1.7 버전. 수치는 게임 데이터 1.7 기준"
caveat: "오퍼레이터는 취미 중 하나 이상에 맞는 선물을 받는다. 선호 유형도 같으면 신뢰도가 20, 아니면 2만 오른다."
lastVerified: 2026-12-19
effectiveDate: 2026-12-16
aliases:
  - "Trust and Gifts"
  - "信賴值與禮物"
  - "信赖度与礼物"
  - "信頼度とプレゼント"
sources:
  - title: "게임 내 신뢰도·선물 튜토리얼, WikiTutorialPageTable(게임 데이터 1.7)"
    url: https://github.com/rmxlinux/EndfieldData/blob/54b0ea00fc2f4b005b2017b95047385deb9a9755/TableCfg/WikiTutorialPageTable.json
  - title: "게임 내 신뢰도·선물 화면 텍스트, TextTable(게임 데이터 1.7)"
    url: https://github.com/rmxlinux/EndfieldData/blob/54b0ea00fc2f4b005b2017b95047385deb9a9755/TableCfg/TextTable.json
  - title: "rmxlinux/EndfieldData, 게임 데이터 테이블(1.7, 2026-12-16)"
    url: https://github.com/rmxlinux/EndfieldData/tree/54b0ea00fc2f4b005b2017b95047385deb9a9755/TableCfg
  - title: "Endfield Talos Wiki, Trust"
    url: https://endfield.wiki.gg/wiki/Trust
  - title: "Endfield Talos Wiki, Operator Gifts"
    url: https://endfield.wiki.gg/wiki/Item/Operator_Gifts
---

## 신뢰도 단계

| 단계 | 신뢰도 | 게임 내 표시 |
| --- | --- | --- |
| 친밀함 | 0 | 0% |
| 친근함 | 300 | 100% |
| 신뢰함 | 1,500 | 200% |

아래 표의 능력치 증가 외에도 일부 기록·음성·신뢰 대화는 신뢰도가 300 또는 1500에 이르러야 열리며([오퍼레이터 파일](/ko/story/)), 신뢰도가 높은 오퍼레이터는 제강호에서 관리자와의 교류가 달라진다.

### 능력치 증가

관리자를 제외한 모든 오퍼레이터의 재능 배열에는 능력치 증가 노드가 4개 있으며, 정예화 1~4에서 하나씩 열린다. 활성화하려면 아래 표의 신뢰도도 필요하다([오퍼레이터 육성](/ko/systems/operator-progression/)).

| 정예화 | 신뢰도 | 게임 내 표시 |
| --- | --- | --- |
| 1 | 60 | 20% |
| 2 | 150 | 50% |
| 3 | 300 | 100% |
| 4 | 300 | 100% |

## 신뢰도 올리기

신뢰도는 [제강호](/ko/systems/dijiang/)에서 오퍼레이터에게 선물을 주거나 핵심 제어 중추에 배치해 시간이 지나면 오른다. 관리자가 제강호에 없을 때도 쌓이며 다음에 돌아오면 더해진다. [사](/ko/operators/si/)는 [객잔 운영](/ko/systems/innkeeping/) 1회마다 얻은 별 수에 따라 신뢰도가 더 오른다.

| 별 수 | 신뢰도 |
| --- | --- |
| 0 | 1 |
| 1 | 3 |
| 2 | 3 |
| 3 | 5 |
| 4 | 5 |
| 5 | 8 |

## 선물 규칙

선물은 각 지역의 물자 관리에서 산다. 오퍼레이터는 취미 중 하나 이상에 맞는 선물만 받으며, 1개에 신뢰도가 2 오른다. 선물의 선호 유형도 오퍼레이터와 같으면 20 오른다. 유행품 상태인 선물도 신뢰도를 더 많이 올리며, 유행품 상태는 기한이 있어 끝나기 전에 카운트다운이 표시된다. 유행품은 선호에 맞는 선물처럼 20이고, 둘 다 해당해도 더 늘지 않는다[^1].

오퍼레이터 1명이 하루에 선물로 올릴 수 있는 신뢰도는 최대 105이며, 그날 선물로 오른 신뢰도가 단계에 이를 때마다 이후 선물의 효과가 줄어든다.

| 그날 선물로 오른 신뢰도 | 이후 선물 효과 | 선호에 맞는 선물 |
| --- | --- | --- |
| 0~59 | 100% | 20 |
| 60~89 | 50% | 10 |
| 90~104 | 25% | 5 |
| 105 | 오르지 않음 | – |

선물만으로는 신뢰도 300까지 최소 3일, 1500까지 최소 15일이 걸린다.

## 선물 목록

선물은 각각 취미 2개와 선호 유형 1개에 대응한다.

| 선물 | 취미 | 선호 | 20 오르는 오퍼레이터 |
| --- | --- | --- | --- |
| 서핑대회 입장권 | 운동, 예술 | 협곡 · 프로토콜 엄선 | [엠버](/ko/operators/ember/), [스노우샤인](/ko/operators/snowshine/), [아케쿠리](/ko/operators/akekuri/), [에스텔라](/ko/operators/estella/) |
| 옐시의 산들바람 | 창의, 패션 | 협곡 · 프로토콜 엄선 | [질베르타](/ko/operators/gilberta/), [레바테인](/ko/operators/laevatain/), [이본](/ko/operators/yvonne/), [울프가드](/ko/operators/wulfgard/), [플루라이트](/ko/operators/fluorite/) |
| 물결석 | 자연, 문화 | 협곡 · 프로토콜 엄선 | [질베르타](/ko/operators/gilberta/), [울프가드](/ko/operators/wulfgard/), [플루라이트](/ko/operators/fluorite/) |
| <전선의 조망> | 과학기술, 공익 | 협곡 · 프로토콜 엄선 | [엠버](/ko/operators/ember/), [이본](/ko/operators/yvonne/), [스노우샤인](/ko/operators/snowshine/), [아케쿠리](/ko/operators/akekuri/) |
| 오리렌 카메라 | 과학기술, 자연 | 협곡 · 공업 엄선 | [아델리아](/ko/operators/ardelia/), [아크라이트](/ko/operators/arclight/), [자이히](/ko/operators/xaihi/) |
| 스타게이트 자물쇠 | 지능 훈련, 문화 | 협곡 · 공업 엄선 | [라스트 라이트](/ko/operators/last-rite/), [알레쉬](/ko/operators/alesh/), [자이히](/ko/operators/xaihi/), [안탈](/ko/operators/antal/) |
| 사이몬크 머플러 | 예술, 생활 | 협곡 · 공업 엄선 | [아델리아](/ko/operators/ardelia/), [아비웨나](/ko/operators/avywenna/), [펠리카](/ko/operators/perlica/), [카치르](/ko/operators/catcher/) |
| 악연 찻잎 세트 | 생활, 문화 | 무릉 · 러너 엄선 | [포그라니치니크](/ko/operators/pogranichnik/), [진천우](/ko/operators/chen-qianyu/), [판](/ko/operators/da-pan/) |
| 응룡의 아령 | 운동, 자연 | 무릉 · 러너 엄선 | [여풍](/ko/operators/lifeng/) |
| 짚으로 엮은 아겔로스 | 창의, 지능 훈련 | 무릉 · 유랑 상인 엄선 | [탕탕](/ko/operators/tangtang/) |
| 울프팀의 뼈 조각상 | 운동, 생활 | 무릉 · 유랑 상인 엄선 | [로시](/ko/operators/rossi/) |
| 드래곤 버블 · 방흥 에디션 | 문화, 공익 | 무릉 · 천사부 엄선 | [장방이](/ko/operators/zhuang-fangyi/) |
| 린수 앤 칩스 | 생활, 문화 | 무릉 · 선검국 엄선 | [미브](/ko/operators/mi-fu/) |
| 기묘한 컵케이크 | 창의, 패션 | 무릉 · 선검국 엄선 | [카뮤](/ko/operators/camille/) |
| 파울비스트 종이 연 | 공익, 자연 | 무릉 · 탐험가 엄선 | [결](/ko/operators/arcane/) |
| <스윙 젠틀맨 고전 특집> | 예술, 문화 | 무릉 · 탐험가 엄선 | [리노](/ko/operators/liino/) |
| 검은 숲의 베리잼 | 생활, 자연 | 무릉 · 출장 엄선 | [티프로스](/ko/operators/typhoeus/) |
| 기적의 케이크 | 공익, 예술 | 무릉 · 출장 엄선 | [푸치나](/ko/operators/purrchena/) |
| 인연 마을 퍼즐 | 패션, 지능 훈련 | 무릉 · 장인 엄선 | [사](/ko/operators/si/) |
| 장식용 목검 | 생활, 자연 | 무릉 · 장인 엄선 | [명하](/ko/operators/argent-flow/) |
| 벌꿀 와플 · 콜라보 한정판 | 창의, 생활 | 무릉 · 풍물 엄선 | [케르](/ko/operators/kay/) |
| <유니티> | 운동, 과학기술 | 무릉 · 풍물 엄선 | [미미노](/ko/operators/mimino/) |

## 오퍼레이터별 취미와 선호

| 오퍼레이터 | 취미 | 선호 | 20 오르는 선물 |
| --- | --- | --- | --- |
| [결](/ko/operators/arcane/) | 자연, 공익 | 무릉 · 탐험가 엄선 | 파울비스트 종이 연 |
| [아델리아](/ko/operators/ardelia/) | 생활, 자연 | 협곡 · 공업 엄선 | 오리렌 카메라, 사이몬크 머플러 |
| [명하](/ko/operators/argent-flow/) | 생활, 자연 | 무릉 · 장인 엄선 | 장식용 목검 |
| [카뮤](/ko/operators/camille/) | 창의, 과학기술 | 무릉 · 선검국 엄선 | 기묘한 컵케이크 |
| [엠버](/ko/operators/ember/) | 운동, 과학기술 | 협곡 · 프로토콜 엄선 | 서핑대회 입장권, <전선의 조망> |
| [질베르타](/ko/operators/gilberta/) | 패션, 문화 | 협곡 · 프로토콜 엄선 | 옐시의 산들바람, 물결석 |
| [케르](/ko/operators/kay/) | 자연, 생활 | 무릉 · 풍물 엄선 | 벌꿀 와플 · 콜라보 한정판 |
| [레바테인](/ko/operators/laevatain/) | 창의, 생활 | 협곡 · 프로토콜 엄선 | 옐시의 산들바람 |
| [라스트 라이트](/ko/operators/last-rite/) | 지능 훈련, 공익 | 협곡 · 공업 엄선 | 스타게이트 자물쇠 |
| [여풍](/ko/operators/lifeng/) | 운동, 자연 | 무릉 · 러너 엄선 | 응룡의 아령 |
| [리노](/ko/operators/liino/) | 창의, 예술 | 무릉 · 탐험가 엄선 | <스윙 젠틀맨 고전 특집> |
| [미브](/ko/operators/mi-fu/) | 생활, 운동 | 무릉 · 선검국 엄선 | 린수 앤 칩스 |
| [포그라니치니크](/ko/operators/pogranichnik/) | 문화, 지능 훈련 | 무릉 · 러너 엄선 | 악연 찻잎 세트 |
| [로시](/ko/operators/rossi/) | 자연, 운동 | 무릉 · 유랑 상인 엄선 | 울프팀의 뼈 조각상 |
| [사](/ko/operators/si/) | 과학기술, 패션 | 무릉 · 장인 엄선 | 인연 마을 퍼즐 |
| [탕탕](/ko/operators/tangtang/) | 자연, 창의 | 무릉 · 유랑 상인 엄선 | 짚으로 엮은 아겔로스 |
| [티프로스](/ko/operators/typhoeus/) | 생활, 자연 | 무릉 · 출장 엄선 | 검은 숲의 베리잼 |
| [이본](/ko/operators/yvonne/) | 패션, 과학기술 | 협곡 · 프로토콜 엄선 | 옐시의 산들바람, <전선의 조망> |
| [장방이](/ko/operators/zhuang-fangyi/) | 공익, 문화 | 무릉 · 천사부 엄선 | 드래곤 버블 · 방흥 에디션 |
| [알레쉬](/ko/operators/alesh/) | 문화, 운동 | 협곡 · 공업 엄선 | 스타게이트 자물쇠 |
| [아크라이트](/ko/operators/arclight/) | 자연, 운동 | 협곡 · 공업 엄선 | 오리렌 카메라 |
| [아비웨나](/ko/operators/avywenna/) | 생활, 패션 | 협곡 · 공업 엄선 | 사이몬크 머플러 |
| [진천우](/ko/operators/chen-qianyu/) | 문화, 공익 | 무릉 · 러너 엄선 | 악연 찻잎 세트 |
| [판](/ko/operators/da-pan/) | 생활, 공익 | 무릉 · 러너 엄선 | 악연 찻잎 세트 |
| [미미노](/ko/operators/mimino/) | 운동, 과학기술 | 무릉 · 풍물 엄선 | <유니티> |
| [펠리카](/ko/operators/perlica/) | 생활, 창의 | 협곡 · 공업 엄선 | 사이몬크 머플러 |
| [푸치나](/ko/operators/purrchena/) | 예술, 공익 | 무릉 · 출장 엄선 | 기적의 케이크 |
| [스노우샤인](/ko/operators/snowshine/) | 운동, 공익 | 협곡 · 프로토콜 엄선 | 서핑대회 입장권, <전선의 조망> |
| [울프가드](/ko/operators/wulfgard/) | 자연, 창의 | 협곡 · 프로토콜 엄선 | 옐시의 산들바람, 물결석 |
| [자이히](/ko/operators/xaihi/) | 과학기술, 지능 훈련 | 협곡 · 공업 엄선 | 오리렌 카메라, 스타게이트 자물쇠 |
| [아케쿠리](/ko/operators/akekuri/) | 공익, 운동 | 협곡 · 프로토콜 엄선 | 서핑대회 입장권, <전선의 조망> |
| [안탈](/ko/operators/antal/) | 지능 훈련, 창의 | 협곡 · 공업 엄선 | 스타게이트 자물쇠 |
| [카치르](/ko/operators/catcher/) | 생활, 운동 | 협곡 · 공업 엄선 | 사이몬크 머플러 |
| [에스텔라](/ko/operators/estella/) | 예술, 지능 훈련 | 협곡 · 프로토콜 엄선 | 서핑대회 입장권 |
| [플루라이트](/ko/operators/fluorite/) | 자연, 창의 | 협곡 · 프로토콜 엄선 | 옐시의 산들바람, 물결석 |

[^1]: [Endfield Talos Wiki, Trust](https://endfield.wiki.gg/wiki/Trust)
