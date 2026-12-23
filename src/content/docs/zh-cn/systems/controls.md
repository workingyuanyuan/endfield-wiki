---
title: "操作方法"
description: "《明日方舟：终末地》PC 与控制器的默认按键：1 至 4 是战技，E 是连携技，长按 1 至 4 是终结技。"
aliases:
  - "Controls"
  - "조작법"
  - "Keybinds"
  - "Default keys"
  - "Key bindings"
  - "按鍵"
  - "按键"
  - "鍵位"
  - "键位"
  - "快捷鍵"
  - "快捷键"
  - "キー配置"
  - "ボタン配置"
  - "操作一覧"
  - "조작키"
  - "단축키"
appliesTo: "《明日方舟：终末地》国际版；按键设定与教学取自游戏数据 1.7，默认按键取自 2026-01-22 至 2026-10-08 的攻略"
caveat: "以上为默认按键，PC 的按键大多可以更改。在工业模式中，E 是放置传送带、Q 是放置管道，不是连携技与切换干员。"
lastVerified: 2026-12-23
sources:
  - title: "rmxlinux/EndfieldData，按键设定与游戏内教学（1.7，2026-12-16）"
    url: https://github.com/rmxlinux/EndfieldData/tree/54b0ea00fc2f4b005b2017b95047385deb9a9755/TableCfg
  - title: "Game8，按键列表（英文）"
    url: https://game8.co/games/Arknights-Endfield/archives/538343
  - title: "Destructoid，PC 与控制器按键（英文，2026-01-22）"
    url: https://www.destructoid.com/all-arknights-endfield-pc-and-controller-keybinds/
  - title: "Raison Detre，键盘与控制器设定（日文，2026-10-08 更新）"
    url: https://volx.jp/arknights-endfield-keyboard-controller-setting/
  - title: "游民星空，新手指南，操作与战斗（简体中文，2026-01-22）"
    url: https://www.gamersky.com/handbook/202601/2079685_3.shtml
  - title: "3DM，新手攻略（简体中文，2026-01-22）"
    url: https://www.3dmgame.com/gl/3976774.html
  - title: "Endfield Talos Wiki，User Interface（英文）"
    url: https://endfield.wiki.gg/wiki/User_Interface
  - title: "trivia-fortress，战斗操作基础（日文，2026-04-20 更新）"
    url: https://trivia-fortress.com/others/arknights-ef/combat-basics/
  - title: "Altema，控制器设定（日文）"
    url: https://altema.jp/akendfield/controller
  - title: "shibu-lab，控制器设定（日文，2026-12-02）"
    url: https://shibu-lab.com/5546/
  - title: "GameWith，控制器设定（英文，2026-02-13）"
    url: https://gamewith.net/akendfield/72601
  - title: "「春晓时」版本更新说明"
    url: https://endfield.gryphline.com/en-us/news/0751
---

## 战斗按键

| 动作 | PC 键盘鼠标 | PlayStation 控制器 | Xbox 控制器 | PC 按键能否更改 |
| --- | --- | --- | --- | --- |
| 普通攻击，最后一段是重击 | 按住或连点鼠标左键 | □ | X | 按键1 不能，按键2 能 |
| 1、2、3、4 号干员的战技 | 短按 1、2、3、4 | L1 + □、△、○、✕ | LB + X、Y、B、A | 能 |
| 连携技 | E | R1 | RB | 能 |
| 1、2、3、4 号干员的终结技（大招） | 长按 1、2、3、4，或 Alt + 1、2、3、4[^vo] | 按住 L1，再长按 □、△、○、✕ | 按住 LB，再长按 X、Y、B、A | 随战技的按键 |
| 闪避、冲刺 | 鼠标右键或左 Shift | ○ | B | 能 |
| 切换到 1、2、3、4 号干员 | F1、F2、F3、F4[^vo] | L1 + 方向键左、上、右、下 | LB + 方向键左、上、右、下 | 能 |
| 切换到下一位干员 | Q | 方向键左 | 方向键左 | 能 |
| 锁定、取消锁定 | 鼠标中键 | R3 | 按下右摇杆 | 按键1 不能，按键2 能 |
| 切换锁定目标 | 鼠标滚轮 | 右摇杆 | 右摇杆 | 不能 |
| 跳跃 | 空格键 | ✕ | A | 能 |
| 下落攻击 | 在空中按鼠标左键 | 在空中按 □ | 在空中按 X | 与普通攻击相同 |

- 1 至 4 是干员在编队中的位置。
- 用控制器切换到 1 至 4 号干员，Game8 与 Destructoid 写的是方向键上、左、下、右。
- Altema 写 PlayStation 控制器的默认跳跃键是 ○，在设置中更改后才是 ✕。[^al]

## 技能什么时候能按

| 技能 | 能按的条件 | 画面 | 按键（PC） |
| --- | --- | --- | --- |
| 战技 | 技力足够，没有冷却时间。几乎所有干员的第一次施放都消耗 100 技力（[战斗机制](/zh-cn/systems/combat/)） | 右下角四个按钮，一名干员一个。生命值上方的技力条分三段，每满一段可以施放一次；没有技力时图标变半透明[^tf] | 短按数字键 |
| 连携技 | 达成该干员自己的触发条件，且冷却结束；不消耗技力 | 该干员的头像在画面中央亮起 | E |
| 终结技 | 终结技能量已满，且冷却结束；不消耗技力 | 技能按钮的圆环合拢并填满颜色[^tf] | 长按数字键 |
| 处决 | 敌人处于失衡状态 | 敌人的白色失衡条已满，停止行动 | 鼠标左键 |

技力随时间回复；主控干员的重击、处决与极限闪避会额外回复。

## 什么时候切换干员

- 四名干员的战技、连携技与终结技都不必切换就能施放。其余三名非主控干员会自动普通攻击。
- 只有主控干员的重击会回复技力并造成失衡，所以要用谁的重击，就主控谁。
- [莱万汀](/zh-cn/operators/laevatain/)与[伊冯](/zh-cn/operators/yvonne/)施放终结技时，会自动成为主控干员。
- 部分关卡在战斗开始后禁止切换主控干员。

以下连携技取决于主控干员的动作或状态：

| 拥有该连携技的干员 | 主控干员发生什么后可以施放 |
| --- | --- |
| [佩丽卡](/zh-cn/operators/perlica/) | 重击命中任一敌人 |
| [艾尔黛拉](/zh-cn/operators/ardelia/) | 重击命中没有破防也没有法术附着的敌人 |
| [艾维文娜](/zh-cn/operators/avywenna/) | 重击命中有电磁附着或导电的敌人 |
| [黎风](/zh-cn/operators/lifeng/) | 重击命中有物理脆弱或碎甲的敌人 |
| [伊冯](/zh-cn/operators/yvonne/) | 重击命中冻结的敌人 |
| [庄方宜](/zh-cn/operators/zhuang-fangyi/) | 重击或处决命中有电磁附着的敌人 |
| [余烬](/zh-cn/operators/ember/)、[噗切娜](/zh-cn/operators/purrchena/) | 受到攻击 |
| [昼雪](/zh-cn/operators/snowshine/) | 受到攻击后生命值低于 60% |
| [卡契尔](/zh-cn/operators/catcher/) | 受到攻击后生命值低于 40%；敌人开始蓄力时也可以 |

## 闪避与打断的提示

| 画面提示 | 按键（PC） | 结果 |
| --- | --- | --- |
| 敌人身边出现向内收缩的红圈：正在蓄力 | 会造成伤害的技能：短按数字键，连携技可用时按 E，或长按数字键放终结技 | 打断敌人，并累积失衡值 |
| 圈是白色 | 等到变成红色 | 白圈期间无法打断 |
| 敌人的攻击即将命中 | 在那一瞬间按鼠标右键或左 Shift | 极限闪避：返还消耗体力的一半，并回复少量技力 |

每次闪避都消耗体力，体力随时间回复。闪避不会中断普通攻击连段：闪避后短时间内再攻击，会接续前一段。

## 短按、长按与再按一次

| 按法（PC） | 干员 | 效果 |
| --- | --- | --- |
| 按住或连点鼠标左键 | 全部 | 打完整套普通攻击，最后一段是重击 |
| 短按数字键 | 全部 | 战技 |
| 长按数字键 | 全部 | 终结技 |
| 再短按同一个数字键 | [弭弗](/zh-cn/operators/mi-fu/) | 最多三段：第一段消耗 100 技力并返还 50，第二、三段各 50。第二段从一名敌人身上消耗至少 3 层破防，才有第三段 |
| 再短按同一个数字键 | [米米诺](/zh-cn/operators/mimino/) | 第二段消耗 50 技力；第一段消耗 100 并返还 50 |
| 再短按同一个数字键 | [祀](/zh-cn/operators/si/) | 第二段消耗 15 技力，第三段不消耗 |
| 再短按同一个数字键 | [噗切娜](/zh-cn/operators/purrchena/) | 从架盾变成头槌 |
| 再短按同一个数字键 | [梨诺](/zh-cn/operators/liino/) | 提前结束姿态，不消耗技力 |
| 放完连携技后短按数字键 | [明河](/zh-cn/operators/argent-flow/) | 奔霆，取代原本的战技 |
| 放完终结技后短按数字键 | [卡缪](/zh-cn/operators/camille/) | 追猎，不消耗技力 |
| 短按数字键，再按鼠标左键 | [提弗洛斯](/zh-cn/operators/typhoeus/) | 在空中最多攻击五次 |
| 再长按数字键 | [诀](/zh-cn/operators/arcane/) | 终结技的第二形态，需先发动两次集束打击 |
| 再按 E | [洛茜](/zh-cn/operators/rossi/) | 连携技的第二段；时机精准时多施加 1 层破防 |

使用控制器时，按住 L1 或 LB 开启技能轮盘期间会自动继续普通攻击，可以在设置中关闭。使用触控屏时，点技能按钮是战技，长按或拖动是终结技，点头像是切换干员。

## 移动与探索

| 动作 | PC 键盘鼠标 | PlayStation 控制器 | Xbox 控制器 |
| --- | --- | --- | --- |
| 移动 | W、A、S、D | 左摇杆 | 左摇杆 |
| 转动视角 | 鼠标 | 右摇杆 | 右摇杆 |
| 交互、拾取、对话 | F | △ | Y |
| 拾取附近全部物品 | 长按 F | 长按 △ | 长按 Y |
| 使用便捷工具 | R | R2 | RT |
| 选择便捷工具 | 长按 R | 长按 R2 | 长按 RT |
| 搭乘滑索 | F | △ | Y |

在 PC 上，Ctrl 切换走与跑，鼠标右键离开滑索。[^dm]

便捷工具包括扫描、拍照、盛装、喷洒与工业爆炸物。部分首领战会把特殊动作（例如跃起）放在同一个键上。

## 菜单

| 菜单 | PC 键盘 | PlayStation 控制器 | Xbox 控制器 |
| --- | --- | --- | --- |
| 地图 | M | 触摸板 | 视图键 |
| 协议同步器 | Esc | OPTIONS | 菜单键 |
| 系统功能轮盘 | — | 按住 L2 | 按住 LT |
| 追踪任务 | V | L3 | 按下左摇杆 |

其余菜单只有键盘有专属按键：背包 B、贵重品库 N、编队 U、干员 C、任务 J、Baker H、邮箱 K、行动手册 F8、寻访 F9。

按住 Alt 会显示鼠标光标，可以点主界面的图标。Game8 与 Destructoid 把 Alt 列为背包的第二个按键；游戏中是按住 Alt 再点背包图标。

## 工业模式按键

| 动作 | PC 键盘 |
| --- | --- |
| 切换工业模式与探索模式 | Tab（控制器是方向键右） |
| 放置传送带 | E |
| 放置管道 | Q |
| 设备列表 | Z |
| 俯瞰模式 | Caps Lock |
| 收纳模式 | X |
| 地区建设 | Y |
| 蓝图 | F1 |
| 显示或隐藏设备上的产物图标 | F4 |
| 工业发展规划 | T，探索模式也能用 |

战斗中无法进入工业模式。在俯瞰模式中，W、A、S、D 移动镜头，鼠标滚轮缩放。

## 更改按键

- PC：按 Esc，选「设置」，再选「按键」。每个动作都有按键1 与按键2。
- 不能更改：移动、终结技的长按、展开便捷工具轮盘的长按、切换锁定目标的鼠标滚轮。
- 只能设定按键2：普通攻击、锁定、行走、协议同步器、切换工业模式与探索模式。
- 指定已被占用的按键时，确认后会改给新的动作，原本的动作就失去该按键。
- 控制器（1.2 版起）：在「设置」中开启「控制器」标签页，选探索模式或工业模式，指定按钮后按 △ 或 Y 保存。[^sh]
- 控制器设置「启用终结技施放操作方式2」默认关闭；开启后，终结技改为 L1 + R1 + □、△、○ 或 ✕，不用长按。[^al]

## 攻略用语

| 写法 | 意思 | 按键（PC） |
| --- | --- | --- |
| 普攻 | 普通攻击 | 鼠标左键 |
| 重击 | 普通攻击连段的最后一段，没有专属按键 | 按住鼠标左键，直到打出最后一段 |
| 战技 | 消耗技力的技能，没有冷却时间 | 该干员的数字键 |
| 一段战技、二段战技、三段战技 | 会变化的战技的第一、第二、第三段 | 每次都是该干员的数字键 |
| 连携 | 连携技 | E |
| 大招 | 终结技 | 长按该干员的数字键 |
| 主控 | 由玩家操控的干员 | F1 至 F4，或 Q |

[^vo]: [Raison Detre，键盘与控制器设定（日文，2026-10-08 更新）](https://volx.jp/arknights-endfield-keyboard-controller-setting/)
[^al]: [Altema，控制器设定（日文）](https://altema.jp/akendfield/controller)
[^tf]: [trivia-fortress，战斗操作基础（日文，2026-04-20 更新）](https://trivia-fortress.com/others/arknights-ef/combat-basics/)
[^dm]: [3DM，新手攻略（简体中文，2026-01-22）](https://www.3dmgame.com/gl/3976774.html)
[^sh]: [shibu-lab，控制器设定（日文，2026-12-02）](https://shibu-lab.com/5546/)
