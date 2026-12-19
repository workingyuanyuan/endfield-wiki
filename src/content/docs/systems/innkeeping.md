---
title: "Innkeeping"
description: "Innkeeping is a restaurant mode at Yuanyuan Manor Inn in Si's Painting, Wuling, stocked by a Ranch and farms."
appliesTo: "Arknights: Endfield, global service, Version 1.7; numbers from game data 1.7"
caveat: "Inn Rating 3 and 4 need, besides Innkeeping EXP, a total of 10 and 25 Inn Stars, which come from the stars of Themes."
lastVerified: 2026-12-19
effectiveDate: 2026-12-16
aliases:
  - "客棧經營"
  - "客栈经营"
  - "宿屋営業"
  - "객잔 운영"
sources:
  - title: "In-game tutorials on Innkeeping, the Ranch and planting, WikiTutorialPageTable (game data 1.7)"
    url: https://github.com/rmxlinux/EndfieldData/blob/54b0ea00fc2f4b005b2017b95047385deb9a9755/TableCfg/WikiTutorialPageTable.json
  - title: "In-game rule notes of Innkeeping and the Ranch, InstructionBook (game data 1.7)"
    url: https://github.com/rmxlinux/EndfieldData/blob/54b0ea00fc2f4b005b2017b95047385deb9a9755/TableCfg/InstructionBook.json
  - title: "Auto-Farmer storage per slot, FactorySoilConst (game data 1.7)"
    url: https://github.com/rmxlinux/EndfieldData/blob/54b0ea00fc2f4b005b2017b95047385deb9a9755/TableCfg/FactorySoilConst.json
  - title: "Auto-Farmer features, SoilMgrFeatureTable (game data 1.7)"
    url: https://github.com/rmxlinux/EndfieldData/blob/54b0ea00fc2f4b005b2017b95047385deb9a9755/TableCfg/SoilMgrFeatureTable.json
  - title: "rmxlinux/EndfieldData, game tables (1.7, 2026-12-16)"
    url: https://github.com/rmxlinux/EndfieldData/tree/54b0ea00fc2f4b005b2017b95047385deb9a9755/TableCfg
  - title: "Endfield Talos Wiki, Innkeeping"
    url: https://endfield.wiki.gg/wiki/Innkeeping
  - title: "Endfield Talos Wiki, Innkeeping/Theme"
    url: https://endfield.wiki.gg/wiki/Innkeeping/Theme
  - title: "Endfield Talos Wiki, Innkeeping/Recipe"
    url: https://endfield.wiki.gg/wiki/Innkeeping/Recipe
  - title: "Endfield Talos Wiki, Ranching"
    url: https://endfield.wiki.gg/wiki/Ranching
  - title: "NGA forum thread on what the Auto-Farmer loses at harvest (2026-10-17)"
    url: https://bbs.nga.cn/read.php?tid=47734242
---

## Rules

- Innkeeping opens with the side mission "A Painting Open for Business", which follows the main mission Chapter II Process VIII "Paint with Fresh Ink". Serving patrons earns Spirit Money, spent on renovations, the Ranch, the Auto-Farmer of Si's Painting and the shop of Job Rusher.
- A session lasts 5 minutes and uses 60 patrons; patrons come back at 10 an hour up to the limit, and each new Inn Rating refills some at once, past the limit.
- Each dish cooked may come out Choice, which earns a larger tip; dishes and drinks of a Theme's hot types and tags earn 10% more tips.
- From Inn Rating 2, Gourmands come: they describe what they want instead of ordering from the menu. From Inn Rating 3, serving orders in full fills the stove; a full stove starts Full Blaze, which lasts 1 minute and doubles tips. A streak of 5, 10 and 20 adds 3, 5 and 10 points per serve.
- Inn Rating rises with the game's "Rate Now" once Innkeeping EXP (from milestones) and, from Inn Rating 3, Inn Stars (from Themes) reach the table below.

## Inn Rating

| Inn Rating | Innkeeping EXP | Inn Stars | Tables | Patron limit | Dishes on the menu | Drinks on the menu | Tip bonus | Choice chance | [Si](/operators/si/)'s assist role |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0 | 0 | 2 | 200 | 2 | 1–2 | 10% | 2% | – |
| 2 | 100 | 0 | 4 | 400 (+100 at once) | 3–4 | 2–4 | 15% | 4% | Collect |
| 3 | 1,300 | 10 | 6 | 600 (+100 at once) | 4–6 | 3–6 | 20% | 6% | Serve Drinks |
| 4 | 3,500 | 25 | 6 | 1,000 (+500 at once) | 6–8 | 3–8 | 25% | 8% | Serve Dishes |

| Inn Rating | Opens |
| --- | --- |
| 1 | Dish types: Entree, Side |
| 2 | Dish types: Dessert; Unlocked: Themes, Gourmands, and Trends; Ranch: Pond for raising Rainbow Fins; "Job Rusher" Shop: Higher quality seeds and feed |
| 3 | Dish types: Soup; Unlocked: Full Blaze and Tags (for drinks and dishes); Auto-Farmer Lv.3: Adds \[Refine Crop\] & \[Green Touch\]; Ranch: Can use better feed to yield quality products |
| 4 | Auto-Farmer Lv.4: Expands storage capacity |

## Inn renovations

Renovations are bought with Spirit Money once the Inn Rating is reached; a second step needs the first.

| Renovation | Inn Rating | Spirit Money | Change |
| --- | --- | --- | --- |
| More Stoves I | 2 | 150 | Kitchens 1 → 2 |
| Larger Counter I | 2 | 300 | Counter Slots 4 → 6 |
| Bigger Trays I | 2 | 600 | Tray Size 1 → 2 |
| Kitchen Expansion | 3 | 1,000 | Max Chefs per Kitchen 1 → 2, Queue per Kitchen 2 → 3 |
| Bigger Trays II | 3 | 2,000 | Tray Size 2 → 5 |
| More Stoves II | 4 | 5,000 | Kitchens 2 → 3 |
| Larger Counter II | 4 | 5,000 | Counter Slots 6 → 8 |

## Theme

Each Theme has menu rules, hot types and tags, and an effect. Its score earns up to 5 stars; the 14 Themes below give at most 70 Inn Stars[^1]. Gourmand Feast has no star rewards.

| Theme | Inn Rating | Menu needs | Hot | Effect |
| --- | --- | --- | --- | --- |
| Cereal Galore | 2 | ≥ 2 \[Entree\] dishes | Entree | Preference: \[Entrees\]. Such dishes get more tips. |
| Sweet & Salty | 2 | ≥ 1 \[Dessert\] dish and ≥ 1 \[Side\] dish | Side, Dessert | Gourmands will appear. Refer to their requests and serve the correct dish. |
| Drinking Social | 2 | ≥ 2 drinks | Side, Drink | All patrons will order drinks. Patron preference: \[Sides\]. Such dishes get more tips. |
| Appetizing Start | 3 | ≥ 1 \[Sour\] or \[Spicy\] dish | Sour, Spicy | Stove Fire heats up faster. Full Blaze can be activated more quickly. |
| Cereal & Flour | 3 | ≥ 2 dishes made with Flour | Entree | Patrons dine more quickly, prefer \[Entrees\], and tip more for such dishes. |
| Warming Flow | 3 | ≥ 1 \[Soup\] dish | Soup, Drink | Preference: \[Soups\]. Such dishes get more tips. |
| Cozily Sweet | 3 | ≥ 2 \[Dessert\] dishes | Dessert, Sweet, Milky | Preference: \[Sweet\] dishes and \[Desserts\]. Such dishes get more tips. |
| Truly Wholesome | 4 | ≥ 2 \[Veggy\] or \[Rich\] dishes | Veggy, Rich | Stove Fire heats up faster. Full Blaze can be activated more quickly. Preference: \[Veggy\] and \[Rich\]. |
| Ocean & Land | 4 | ≥ 1 \[Meaty\] dish and ≥ 1 \[Finny\] dish | Meaty, Finny | Tip bonus from \[Choice\] dishes is increased. Serving \[Choice\] dishes earns higher revenue. |
| School of Fins | 4 | ≥ 3 dishes made with Fin Fillet or Fin Fillet \[A\] | Savory | Full Blaze gives stronger boosts. While active, the speed up effects for these actions are stronger: Dining and Ordering (by patrons), Cooking (by Kitchen Chefs), and Moving (by Si and the Endministrator). |
| Tea Break | 4 | ≥ 2 \[Soup\] dishes and ≥ 2 \[Dessert\] dishes | Soup, Dessert, Tea, Fruity | More gourmands will appear. Preference: \[Soups\] and \[Desserts\]. Patrons are more likely to order drinks. |
| Soup & Entree | 4 | ≥ 2 \[Entree\] dishes and ≥ 2 \[Soup\] dishes | Entree, Soup | Patrons order and dine more quickly. Preference: \[Entrees\] and \[Soups\]. |
| Luxurious Banquet | 4 | ≥ 2 \[Classy\] or \[Lovely\] dishes | Classy, Lovely | Preference: \[Classy\] and \[Lovely\]. Such dishes get more tips. |
| Fully Flavored | 4 | ≥ 1 dish of each of the following tags: \[Sour\], \[Sweet\], \[Spicy\], \[Salty\], and \[Savory\] | Savory, Salty, Spicy, Sweet, Sour | Preference: \[Sour\], \[Sweet\], \[Salty\], \[Spicy\], and \[Savory\] dishes. Such dishes get more tips. |
| Gourmand Feast | 4 | ≥ 8 dishes and ≥ 6 drinks ≥ 1 dish for each of these types: \[Entree\], \[Side\], \[Dessert\], and \[Soup\] | – | – |

Each star of a Theme needs the score shown. A Theme gives a recipe at 2 stars and another at 4, and other rewards that add up over the five stars:

| Theme | Scores | Recipes | Other rewards | Bonus goal |
| --- | --- | --- | --- | --- |
| Cereal Galore | 2,500 / 5,000 / 7,500 / 9,000 / 16,000 | Shroom Dumpling ★2, Tonic Congee & Greens ★4 | Spirit Money 340, Relishroom 50, Amber Rice 50 | Sell 8 \[Entree\] dishes |
| Sweet & Salty | 4,500 / 9,000 / 13,500 / 18,000 / 24,000 | Steamed Flan ★2, Salted Cheese Crackers ★4 | Spirit Money 340, Crunchcane 50, Milk 50 | Successfully serve 1 Gourmand |
| Drinking Social | 4,500 / 9,000 / 13,500 / 18,000 / 24,000 | Melon in Sauce ★2, Fin-Savory Shreds ★4 | Spirit Money 340, Cabbage 50, Whitemelon 50 | Sell 10 drinks |
| Appetizing Start | 12,000 / 24,000 / 36,000 / 48,000 / 60,000 | Fin & Pickled Greens ★2, Roasted Kebab ★4 | Spirit Money 550, Cabbage [A] 50, Relishroom 50, Fin Fillet 50, Meat [A] 50 | Activate 1 Full Blaze |
| Cereal & Flour | 12,000 / 24,000 / 36,000 / 48,000 / 60,000 | Fin Dumpling ★2, Pea-Topped Noodles ★4 | Spirit Money 550, Ballpea 50, Fin Fillet [A] 50 | Achieve a Streak of 12 patrons served |
| Warming Flow | 12,000 / 24,000 / 36,000 / 48,000 / 60,000 | Tuber Fries ★2, Berry-Sweet Sip ★4 | Spirit Money 550, Seed Oil 50, Sourberry [A] 50 | Sell 10 \[Soup\] dishes |
| Cozily Sweet | 12,000 / 24,000 / 36,000 / 48,000 / 60,000 | Sourberry Pudding ★2, Sweetbeans on Snow ★4 | Spirit Money 550, Seed Oil 50, Sourberry 50, Egg [A] 50, Milk [A] 50 | Sell 10 \[Sweet\] dishes |
| Truly Wholesome | 15,000 / 30,000 / 60,000 / 85,000 / 120,000 | Immortal Galore of Fortune ★2, Pearly Fruit Punch ★4 | Spirit Money 850, Relishroom [A] 30, Sourberry [A] 30, Fin Fillet [A] 30, Meat [A] 30, Milk [A] 30 | Activate 2 Full Blazes |
| Ocean & Land | 15,000 / 30,000 / 60,000 / 85,000 / 120,000 | Clay Jar Meat ★2, Boundary Lung Roll ★4 | Spirit Money 850, Spice Mix 130 10, Cabbage [A] 30, Meat [A] 60 | Sell 6 \[Choice\] dishes |
| School of Fins | 15,000 / 30,000 / 60,000 / 85,000 / 120,000 | Roll of Fin-Supreme ★2, Sweet & Sour Fingot ★4 | Spirit Money 850, Spice Mix 130 10, Cabbage [A] 30, Fin Fillet [A] 60 | Achieve a Streak of 18 patrons served |
| Tea Break | 15,000 / 30,000 / 60,000 / 85,000 / 120,000 | Redbloom Cheesecake ★2, "Snowshroom & Lotus" Soup ★4 | Spirit Money 850, Relishroom [A] 30, Sourberry [A] 30, Egg [A] 30, Milk [A] 30 | Perfectly serve Gourmand 4 times |
| Soup & Entree | 15,000 / 30,000 / 60,000 / 85,000 / 120,000 | Cream of Shroom ★2, White Fin Broth ★4 | Spirit Money 850, Relishroom [A] 30, Egg [A] 30, Fin Fillet [A] 30, Milk [A] 30 | Sell 20 \[Entree\] or \[Soup\] dishes |
| Luxurious Banquet | 15,000 / 30,000 / 60,000 / 85,000 / 120,000 | Snow-Veiled Mooncake ★2, Tofu Bouquet Soup ★4 | Spirit Money 850, Spice Mix 130 10, Cabbage [A] 30, Egg [A] 30 | Reach a Total Revenue of 3500 |
| Fully Flavored | 15,000 / 30,000 / 60,000 / 85,000 / 120,000 | Mala Xiang Guo ★2, Chaoshou & Numbing Sauce ★4 | Spirit Money 850, Relishroom [A] 30, Meat [A] 60 | Sell 25 dishes with any of these tags: \[Sour\], \[Sweet\], \[Salty\], \[Spicy\], and \[Savory\]. |

## Recipes

44 dishes are cooked in the Kitchens; the price is what a patron pays, the time is the cooking time.

| Dish | Type | Tags | Ingredients | Price | Seconds | Unlock |
| --- | --- | --- | --- | --- | --- | --- |
| Meat Baozi | Entree | – | Meat 2, Flour 2 | 12 | 15 | Inn Rating 1 |
| Hand-Kneaded Noodle | Entree | – | Egg 1, Flour 3 | 12 | 15 | Inn Rating 1 |
| Yuanyuan Veggy Rice | Entree | – | Amber Rice 3, Cabbage 1, Egg 2 | 28 | 15 | Inn Rating 2 |
| Shroom Dumpling | Entree | – | Relishroom 1, Flour 4, Meat 3 | 32 | 15 | Cereal Galore ★2 |
| Tonic Congee & Greens | Entree | – | Amber Rice 3, Cabbage 1, Relishroom 2 | 36 | 15 | Cereal Galore ★4 |
| Meaty Pilaf | Entree | Salty | Meat [A] 1, Amber Rice 2, Tartpepper 4 | 50 | 25 | Inn Rating 3 |
| Fin Dumpling | Entree | Savory | Fin Fillet [A] 1, Relishroom 2, Flour 6 | 55 | 25 | Cereal & Flour ★2 |
| Pea-Topped Noodles | Entree | Spicy | Ballpea 4, Ground Pepper 1, Flour 6 | 60 | 25 | Cereal & Flour ★4 |
| Eight Treasure Rice | Entree | Sweet, Lovely | Sourberry [A] 1, Amber Rice 3, Ballpea 3, Sugar 2 | 80 | 35 | Inn Rating 4 |
| Roll of Fin-Supreme | Entree | Sour, Savory | Fin Fillet [A] 1, Cabbage [A] 1, Flour 6, Matoberry 3 | 85 | 35 | School of Fins ★2 |
| Chaoshou & Numbing Sauce | Entree | Salty, Spicy | Meat [A] 3, Seed Oil 2, Flour 4, Ground Pepper 2 | 100 | 35 | Fully Flavored ★4 |
| Boundary Lung Roll | Entree | Meaty, Lovely | Cabbage [A] 1, Meat [A] 2, Spice Mix 130 1, Flour 3 | 125 | 35 | Ocean & Land ★4 |
| Mato & Egg | Side | – | Matoberry 1, Egg 2 | 12 | 15 | Inn Rating 1 |
| Shredded Tuber & Pepper | Side | – | Tartpepper 1, Pingtuber 2 | 12 | 15 | Inn Rating 1 |
| Skilleted Fin | Side | – | Fin Fillet 2, Starch 5 | 28 | 15 | Inn Rating 2 |
| Melon in Sauce | Side | – | Whitemelon 2, Matoberry 4 | 32 | 15 | Drinking Social ★2 |
| Fin-Savory Shreds | Side | Sweet | Cabbage 2, Starch 3, Meat 3 | 36 | 15 | Drinking Social ★4 |
| Tuber Fries | Side | Salty | Seed Oil 3, Pingtuber 5, Matoberry 2 | 55 | 25 | Warming Flow ★2 |
| Fin & Pickled Greens | Side | Sour | Cabbage [A] 1, Fin Fillet 2, Cabbage 2 | 55 | 25 | Appetizing Start ★2 |
| Roasted Kebab | Side | Spicy | Meat [A] 2, Relishroom 2, Ground Pepper 2 | 60 | 25 | Appetizing Start ★4 |
| Berry Fruity Toss | Side | Sour, Veggy | Cabbage [A] 1, Relishroom [A] 1, Sourberry 3, Matoberry 1 | 80 | 35 | Inn Rating 4 |
| Mala Xiang Guo | Side | Spicy, Salty | Meat [A] 1, Relishroom [A] 1, Whitemelon 3, Pingtuber 2 | 85 | 35 | Fully Flavored ★2 |
| Clay Jar Meat | Side | Sweet, Meaty | Meat [A] 2, Cabbage [A] 1, Seed Oil 2, Sugar 2 | 85 | 35 | Ocean & Land ★2 |
| "Spoon Swimmer" | Side | Savory, Sweet | Egg [A] 1, Relishroom [A] 1, Sugar 3, Ballpea 3 | 90 | 35 | Mission "A Day to Remember"[^2] |
| Immortal Galore of Fortune | Side | Savory, Rich | Meat [A] 2, Fin Fillet [A] 1, Relishroom [A] 1, Fin Fillet 3 | 110 | 35 | Truly Wholesome ★2 |
| Sweet & Sour Fingot | Side | Classy, Finny | Fin Fillet [A] 2, Spice Mix 130 1, Matoberry 4 | 115 | 35 | School of Fins ★4 |
| Sticky Rice Cake | Dessert | – | Amber Rice 3, Starch 3, Sugar 2 | 30 | 15 | Inn Rating 2 |
| Steamed Flan | Dessert | – | Crunchcane 2, Milk 1, Egg 3 | 32 | 15 | Sweet & Salty ★2 |
| Salted Cheese Crackers | Dessert | Salty | Flour 3, Egg 3, Milk 3 | 36 | 15 | Sweet & Salty ★4 |
| Beanpaste Tangyuan | Dessert | Sweet | Amber Rice 4, Sugar 2, Ballpea 2 | 50 | 25 | Inn Rating 3 |
| Sourberry Pudding | Dessert | Sour | Milk [A] 1, Sourberry 3, Starch 3 | 55 | 25 | Cozily Sweet ★2 |
| Sweetbeans on Snow | Dessert | Sweet | Egg [A] 1, Ballpea 3, Seed Oil 3 | 60 | 25 | Cozily Sweet ★4 |
| Goldfloss Chiffon | Dessert | Salty, Meaty | Meat [A] 2, Egg [A] 1, Sugar 2, Flour 2 | 80 | 35 | Inn Rating 4 |
| Snow-Veiled Mooncake | Dessert | Salty, Classy | Egg [A] 2, Whitemelon 2, Sugar 3, Flour 3 | 90 | 35 | Luxurious Banquet ★2 |
| Pearly Fruit Punch | Dessert | Sweet, Rich | Milk [A] 1, Sourberry [A] 2, Sugar 3, Pingtuber 3 | 100 | 35 | Truly Wholesome ★4 |
| Redbloom Cheesecake | Dessert | Sour, Lovely | Egg [A] 2, Milk [A] 1, Sourberry [A] 2, Starch 6 | 125 | 35 | Tea Break ★2 |
| Hot & Sour Soup | Soup | Spicy, Sour | Relishroom [A] 2, Starch 4, Tartpepper 2 | 60 | 40 | Inn Rating 3 |
| Berry-Sweet Sip | Soup | Sweet, Rich | Sourberry [A] 2, Ballpea 3, Sugar 2 | 70 | 40 | Warming Flow ★4 |
| Fin-Mato Soup | Soup | Sour, Finny | Fin Fillet [A] 2, Cabbage [A] 1, Seed Oil 2, Matoberry 3 | 90 | 40 | Inn Rating 4 |
| Melon & Meatball Soup | Soup | Savory, Rich | Cabbage [A] 2, Meat [A] 1, Whitemelon 3 | 90 | 40 | Inn Rating 4 |
| Cream of Shroom | Soup | Salty, Veggy | Relishroom [A] 1, Milk [A] 2, Ballpea 3, Flour 2 | 100 | 40 | Soup & Entree ★2 |
| White Fin Broth | Soup | Savory, Finny | Egg [A] 2, Fin Fillet [A] 2, Seed Oil 4 | 105 | 40 | Soup & Entree ★4 |
| "Snowshroom & Lotus" Soup | Soup | Veggy, Classy | Relishroom [A] 3, Ballpea 3, Sugar 3 | 110 | 40 | Tea Break ★4 |
| Tofu Bouquet Soup | Soup | Lovely, Classy | Spice Mix 130 1, Cabbage [A] 2, Ballpea 2, Starch 2 | 120 | 40 | Luxurious Banquet ★4 |

The English fan wiki gives a price of 90 for Cream of Shroom, and lists Flour in place of Matoberry for Roll of Fin-Supreme[^2].

Drinks are bought, not cooked. Potable Water never runs out.

| Drink | Tags | Price | Inn Rating |
| --- | --- | --- | --- |
| Potable Water | – | 1 | 1 |
| Bowl of Tea | – | 10 | 1 |
| Bottled Milk | – | 10 | 1 |
| Corn Juice | – | 20 | 2 |
| Bottled Canejuice | – | 20 | 2 |
| Pear Blossom Tea | Tea | 35 | 3 |
| Seeker's Kohl | Kohlic | 35 | 3 |
| Bottled Milk [A] | Milky | 35 | 3 |
| Bottled Duskberry Juice | Fruity | 60 | 4 |
| Vintage Grapedew | Kohlic | 60 | 4 |
| Pre-Tide Lungjing | Tea | 60 | 4 |

## Kitchen bonuses of operators

An operator assigned to a Kitchen speeds it up by their two [hobbies](/systems/trust/) and, from Inn Rating 3, by their element. Bonuses of the same kind add up. [Si](/operators/si/) assists in the hall and does not cook; the Endministrator has the element bonus only.

| From | Name | Bonus |
| --- | --- | --- |
| hobby | Sports | Entree cooking speed +10% |
| hobby | Charity | Entree cooking speed +10% |
| hobby | Lifestyle | Side cooking speed +10% |
| hobby | Fine Arts | Side cooking speed +10% |
| hobby | Nature | Soup cooking speed +10% |
| hobby | Culture | Soup cooking speed +10% |
| hobby | Fashion | Dessert cooking speed +10% |
| hobby | Technology | Dessert cooking speed +10% |
| hobby | Creative | Choice chance +5% |
| hobby | Mind Honing | Choice chance +5% |
| element | Physical | Salty dishes: cooking speed and Choice chance +5% |
| element | Nature | Sour dishes: cooking speed and Choice chance +5% |
| element | Heat | Spicy dishes: cooking speed and Choice chance +5% |
| element | Cryo | Savory dishes: cooking speed and Choice chance +5% |
| element | Electric | Sweet dishes: cooking speed and Choice chance +5% |

| Operator | Bonuses |
| --- | --- |
| [Arcane](/operators/arcane/) | Charity: Entree cooking speed +10%, Nature: Soup cooking speed +10%, Nature: Sour dishes: cooking speed and Choice chance +5% |
| [Ardelia](/operators/ardelia/) | Lifestyle: Side cooking speed +10%, Nature: Soup cooking speed +10%, Nature: Sour dishes: cooking speed and Choice chance +5% |
| [Argent Flow](/operators/argent-flow/) | Lifestyle: Side cooking speed +10%, Nature: Soup cooking speed +10%, Electric: Sweet dishes: cooking speed and Choice chance +5% |
| [Camille](/operators/camille/) | Technology: Dessert cooking speed +10%, Creative: Choice chance +5%, Heat: Spicy dishes: cooking speed and Choice chance +5% |
| [Ember](/operators/ember/) | Sports: Entree cooking speed +10%, Technology: Dessert cooking speed +10%, Heat: Spicy dishes: cooking speed and Choice chance +5% |
| [Endministrator](/operators/endministrator/) | Physical: Salty dishes: cooking speed and Choice chance +5% |
| [Gilberta](/operators/gilberta/) | Culture: Soup cooking speed +10%, Fashion: Dessert cooking speed +10%, Nature: Sour dishes: cooking speed and Choice chance +5% |
| [Kay](/operators/kay/) | Lifestyle: Side cooking speed +10%, Nature: Soup cooking speed +10%, Nature: Sour dishes: cooking speed and Choice chance +5% |
| [Laevatain](/operators/laevatain/) | Lifestyle: Side cooking speed +10%, Creative: Choice chance +5%, Heat: Spicy dishes: cooking speed and Choice chance +5% |
| [Last Rite](/operators/last-rite/) | Charity: Entree cooking speed +10%, Mind Honing: Choice chance +5%, Cryo: Savory dishes: cooking speed and Choice chance +5% |
| [Lifeng](/operators/lifeng/) | Sports: Entree cooking speed +10%, Nature: Soup cooking speed +10%, Physical: Salty dishes: cooking speed and Choice chance +5% |
| [Liino](/operators/liino/) | Fine Arts: Side cooking speed +10%, Creative: Choice chance +5%, Electric: Sweet dishes: cooking speed and Choice chance +5% |
| [Mi Fu](/operators/mi-fu/) | Sports: Entree cooking speed +10%, Lifestyle: Side cooking speed +10%, Physical: Salty dishes: cooking speed and Choice chance +5% |
| [Pogranichnik](/operators/pogranichnik/) | Culture: Soup cooking speed +10%, Mind Honing: Choice chance +5%, Physical: Salty dishes: cooking speed and Choice chance +5% |
| [Rossi](/operators/rossi/) | Sports: Entree cooking speed +10%, Nature: Soup cooking speed +10%, Physical: Salty dishes: cooking speed and Choice chance +5% |
| [Tangtang](/operators/tangtang/) | Nature: Soup cooking speed +10%, Creative: Choice chance +5%, Cryo: Savory dishes: cooking speed and Choice chance +5% |
| [Typhoeus](/operators/typhoeus/) | Lifestyle: Side cooking speed +10%, Nature: Soup cooking speed +10%, Nature: Sour dishes: cooking speed and Choice chance +5% |
| [Yvonne](/operators/yvonne/) | Fashion: Dessert cooking speed +10%, Technology: Dessert cooking speed +10%, Cryo: Savory dishes: cooking speed and Choice chance +5% |
| [Zhuang Fangyi](/operators/zhuang-fangyi/) | Charity: Entree cooking speed +10%, Culture: Soup cooking speed +10%, Electric: Sweet dishes: cooking speed and Choice chance +5% |
| [Alesh](/operators/alesh/) | Sports: Entree cooking speed +10%, Culture: Soup cooking speed +10%, Cryo: Savory dishes: cooking speed and Choice chance +5% |
| [Arclight](/operators/arclight/) | Sports: Entree cooking speed +10%, Nature: Soup cooking speed +10%, Electric: Sweet dishes: cooking speed and Choice chance +5% |
| [Avywenna](/operators/avywenna/) | Lifestyle: Side cooking speed +10%, Fashion: Dessert cooking speed +10%, Electric: Sweet dishes: cooking speed and Choice chance +5% |
| [Chen Qianyu](/operators/chen-qianyu/) | Charity: Entree cooking speed +10%, Culture: Soup cooking speed +10%, Physical: Salty dishes: cooking speed and Choice chance +5% |
| [Da Pan](/operators/da-pan/) | Charity: Entree cooking speed +10%, Lifestyle: Side cooking speed +10%, Physical: Salty dishes: cooking speed and Choice chance +5% |
| [Mimino](/operators/mimino/) | Sports: Entree cooking speed +10%, Technology: Dessert cooking speed +10%, Physical: Salty dishes: cooking speed and Choice chance +5% |
| [Perlica](/operators/perlica/) | Lifestyle: Side cooking speed +10%, Creative: Choice chance +5%, Electric: Sweet dishes: cooking speed and Choice chance +5% |
| [Purrchena](/operators/purrchena/) | Charity: Entree cooking speed +10%, Fine Arts: Side cooking speed +10%, Physical: Salty dishes: cooking speed and Choice chance +5% |
| [Snowshine](/operators/snowshine/) | Sports: Entree cooking speed +10%, Charity: Entree cooking speed +10%, Cryo: Savory dishes: cooking speed and Choice chance +5% |
| [Wulfgard](/operators/wulfgard/) | Nature: Soup cooking speed +10%, Creative: Choice chance +5%, Heat: Spicy dishes: cooking speed and Choice chance +5% |
| [Xaihi](/operators/xaihi/) | Technology: Dessert cooking speed +10%, Mind Honing: Choice chance +5%, Cryo: Savory dishes: cooking speed and Choice chance +5% |
| [Akekuri](/operators/akekuri/) | Sports: Entree cooking speed +10%, Charity: Entree cooking speed +10%, Heat: Spicy dishes: cooking speed and Choice chance +5% |
| [Antal](/operators/antal/) | Creative: Choice chance +5%, Mind Honing: Choice chance +5%, Electric: Sweet dishes: cooking speed and Choice chance +5% |
| [Catcher](/operators/catcher/) | Sports: Entree cooking speed +10%, Lifestyle: Side cooking speed +10%, Physical: Salty dishes: cooking speed and Choice chance +5% |
| [Estella](/operators/estella/) | Fine Arts: Side cooking speed +10%, Mind Honing: Choice chance +5%, Cryo: Savory dishes: cooking speed and Choice chance +5% |
| [Fluorite](/operators/fluorite/) | Nature: Soup cooking speed +10%, Creative: Choice chance +5%, Nature: Sour dishes: cooking speed and Choice chance +5% |

## Milestones

Each of the 45 milestone tasks gives 100 Innkeeping EXP, 4,500 in all. Innkeeping EXP raises the Inn Rating and fills the milestone phases:

| Phase | Innkeeping EXP | Rewards |
| --- | --- | --- |
| 1 | 300 | Oroberyl 25, Spirit Money 100, T-Creds 2,000 |
| 2 | 800 | Oroberyl 25, Spirit Money 200, T-Creds 4,000 |
| 3 | 1,500 | Oroberyl 25, Spirit Money 300, T-Creds 6,000 |
| 4 | 2,200 | Oroberyl 25, Spirit Money 400, T-Creds 8,000 |
| 5 | 3,000 | Oroberyl 25, Spirit Money 500, T-Creds 10,000 |
| 6 | 4,000 | Oroberyl 25, Spirit Money 600, T-Creds 12,000 |

| Milestone task |
| --- |
| Sell 5 different dishes (excludes Trial Runs) |
| In 1 session, reach a Highest Streak ≥ 5 (includes Trial Runs) |
| Sell 10 Entree dishes (excludes Trial Runs) |
| Sell 10 Side dishes (excludes Trial Runs) |
| Sell 5 drinks (excludes Trial Runs) |
| Successfully serve 10 patrons (excludes Trial Runs) |
| Sell 3 different drinks (excludes Trial Runs) |
| In 1 theme, achieve 5 Session Stars (excludes Trial Runs) |
| In 1 session, reach a revenue of ≥ 800 (includes Trial Runs) |
| In 1 theme, achieve 5★ (includes Trial Runs) |
| Cook 5 Choice dishes (excludes Trial Runs) |
| Sell 20 Dessert dishes (excludes Trial Runs) |
| Sell 20 drinks (excludes Trial Runs) |
| Successfully serve 50 patrons (excludes Trial Runs) |
| Acquire 8 recipes |
| Complete 2 renovations |
| Sell 15 different dishes (excludes Trial Runs) |
| In 3 different themes, achieve 5 Session Stars (excludes Trial Runs) |
| In 1 session, reach a Highest Streak ≥ 30 (includes Trial Runs) |
| Cook 25 Choice dishes (excludes Trial Runs) |
| Activate 3 Full Blazes (includes Trial Runs) |
| Sell 20 \[Savory\] dishes (excludes Trial Runs) |
| Sell 20 \[Salty\] dishes (excludes Trial Runs) |
| Sell 20 \[Spicy\] dishes (excludes Trial Runs) |
| Sell 20 \[Sweet\] dishes (excludes Trial Runs) |
| Sell 20 \[Sour\] dishes (excludes Trial Runs) |
| Sell 20 \[Tea\] drinks (excludes Trial Runs) |
| Sell 20 \[Kohlic\] drinks (excludes Trial Runs) |
| Sell 20 \[Milky\] drinks (excludes Trial Runs) |
| Successfully serve 20 Gourmands (includes Trial Runs) |
| Total Inn Stars ≥ 20 |
| Sell 8 different drinks (excludes Trial Runs) |
| In 1 session, reach a revenue of ≥ 4000 (includes Trial Runs) |
| Activate 10 Full Blazes (includes Trial Runs) |
| Sell 50 \[Classy\] dishes (excludes Trial Runs) |
| Sell 50 \[Veggy\] dishes (excludes Trial Runs) |
| Sell 50 \[Finny\] dishes (excludes Trial Runs) |
| Sell 50 \[Rich\] dishes (excludes Trial Runs) |
| Sell 50 \[Lovely\] dishes (excludes Trial Runs) |
| Sell 50 Soup dishes (excludes Trial Runs) |
| Sell 20 \[Fruity\] drinks (excludes Trial Runs) |
| Perfectly serve 30 Gourmands (includes Trial Runs) |
| Total Inn Stars ≥ 60 |
| Acquire 35 recipes |
| Complete 6 renovations |

## Ranch

Beasts in the Ranch yield ingredients while fed. Satiety gives normal products and Happiness quality products, from Inn Rating 3. Products wait in the Ranch up to a cap. Auto-Feed costs 2,000 Spirit Money once.

| Pen | Inn Rating | Spirit Money |
| --- | --- | --- |
| Pen 1 | 1 | 1 |
| Pen 2 | 1 | 100 |
| Pen 3 | 2 | 300 |
| Pen 4 | 2 | 500 |
| Pen 5 | 3 | 800 |
| Pen 6 | 3 | 1,500 |
| Pond 1 | 2 | 200 |
| Pond 2 | 3 | 1,000 |

| Beast | Pen | Normal product | Quality product |
| --- | --- | --- | --- |
| Meaty Slug | Pen | Meat: 10 an hour[^3], cap 480 | Meat [A]: 5 an hour[^3], cap 240 |
| Burdenbeast | Pen | Milk: 10 an hour[^3], cap 480 | Milk [A]: 5 an hour[^3], cap 240 |
| Sable-Chest | Pen | Egg: 10 an hour[^3], cap 480 | Egg [A]: 5 an hour[^3], cap 240 |
| Rainbow Fin | Pond | Fin Fillet: 10 an hour[^3], cap 480 | Fin Fillet [A]: 5 an hour[^3], cap 240 |

| Feed | Satiety | Happiness |
| --- | --- | --- |
| Yummy Feed | 24 hours | – |
| Double-Yummy Feed | 24 hours | 24 hours |

## Farming

A Plot goes through germination, watering, growth and harvest; some need several rounds of watering and growth, and each growth phase takes one fertilizer. The Auto-Farmer germinates and harvests the plots of its farm by itself and stores the crops; it stands at the Agricultural Test Site of Wuling City and in Si's Painting.

### Auto-Farmer: Agricultural Test Site

| Level | Wuling Stock Bill | Inn Rating | Storage | Features |
| --- | --- | --- | --- | --- |
| 1 | 500 | – | 6 | auto-germinate, auto-harvest |
| 2 | 2,000 | – | 12 | – |
| 3 | 10,000 | – | 18 | – |
| 4 | 50,000 | – | 24 | – |

### Auto-Farmer: Si's Painting

| Level | Spirit Money | Inn Rating | Storage | Features |
| --- | --- | --- | --- | --- |
| 1 | 10 | 1 | 6 | auto-germinate, auto-harvest |
| 2 | 50 | 2 | 12 | – |
| 3 | 800 | 3 | 18 | Refine Crop, Green Touch |
| 4 | 1,500 | 4 | 24 | – |

Each storage slot of an Auto-Farmer holds up to 50 of one crop, and with the storage full it does not auto-harvest. A Plot is harvested as long as part of its crop fits, and what does not fit is lost[^4]:

- A crop with one product: once its slots hold 50 each and no slot is empty, the excess is lost.
- Ballpea Plot and Pingtuber Plot also yield a byproduct: they are harvested if either product fits. With one empty slot left, the main product is stored and the byproduct lost; when the main product no longer fits but the byproduct does, all of the main product is lost.
- Refined Plots: the normal crop is stored first, and quality crops that do not fit are lost.

Refine Crop and Green Touch work in Si's Painting from Auto-Farmer level 3. A Plot of Cabbage, Relishroom or Sourberry kept wholly in a Xiranite environment, made with a Gas Dispersing Unit, becomes refined and yields quality crops as well. Refined Plots connected to Plots of the same crop build up Green Touch and yield extra crops when it is full.

| Plot | Growth | Waterings | Harvest | Refined harvest |
| --- | --- | --- | --- | --- |
| Reed Rye Plot | 12 h | 1 | Reed Rye 6 | – |
| Tartpepper Plot | 12 h | 1 | Tartpepper 6 | – |
| Redjade Ginseng Plot | 12 h | 3 | Redjade Ginseng 6 | – |
| Amber Rice Plot | 12 h | 3 | Amber Rice 6 | – |
| Ballpea Plot | 8 h | 1 | Ballpea 30, Ballpea Pod 3 | – |
| Cabbage Plot | 8 h | 1 | Cabbage 30 | Cabbage 30, Cabbage [A] 30 |
| Oilseed Bloom Plot | 8 h | 1 | Oilseed Bloom 30 | – |
| Relishroom Plot | 8 h | 1 | Relishroom 30 | Relishroom 30, Relishroom [A] 30 |
| Pingtuber Plot | 8 h | 1 | Pingtuber 30, Pingtuber Leaf 3 | – |
| Sourberry Plot | 8 h | 1 | Sourberry 30 | Sourberry 30, Sourberry [A] 30 |
| Crunchcane Plot | 8 h | 1 | Crunchcane 30 | – |
| Matoberry Plot | 8 h | 1 | Matoberry 30 | – |
| Whitemelon Plot | 8 h | 1 | Whitemelon 30 | – |
| Jincao Plot | 1 h | 2 | Jincao 20 | – |
| Yazhen Plot | 1 h | 2 | Yazhen 20 | – |
| Buckflower Plot | 1 h | 1 | Buckflower 20 | – |
| Citrome Plot | 1 h | 1 | Citrome 20 | – |
| Aketine Plot | 5 min | 1 | Aketine 20 | – |
| Sandleaf Plot | 5 min | 1 | Sandleaf 20 | – |

| Fertilizer | Growth shortened by | Raises the harvest |
| --- | --- | --- |
| Burdo-Muck | 1 hours | – |
| Bumper-Speed | 12 hours | – |
| Bumper-Rich | – | yes |
| Bumper-Supreme | 12 hours | yes |

[^1]: [Endfield Talos Wiki, Innkeeping/Theme](https://endfield.wiki.gg/wiki/Innkeeping/Theme)
[^2]: [Endfield Talos Wiki, Innkeeping/Recipe](https://endfield.wiki.gg/wiki/Innkeeping/Recipe)
[^3]: [Endfield Talos Wiki, Ranching](https://endfield.wiki.gg/wiki/Ranching)
[^4]: [NGA forum thread on what the Auto-Farmer loses at harvest (2026-10-17)](https://bbs.nga.cn/read.php?tid=47734242)
