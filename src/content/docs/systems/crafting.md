---
title: "Crafting"
description: "Crafting makes items from the backpack: 115 recipes for tacticals, consumables, plots and personal devices."
appliesTo: "Arknights: Endfield, global service, Version 1.7; recipes and effects from game data 1.7"
caveat: "Once a tactical's uses in a battle run out, only those marked \"Uses are restored after depletion\" get one use back, after 60 seconds."
lastVerified: 2026-12-10
effectiveDate: 2026-11-25
aliases:
  - "簡易製作"
  - "简易制作"
  - "道具製作"
  - "간편 제작"
sources:
  - title: "In-game tutorials on Crafting, the Crafting Manual, tacticals and personal devices, WikiTutorialPageTable (game data 1.7)"
    url: https://github.com/rmxlinux/EndfieldData/blob/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg/WikiTutorialPageTable.json
  - title: "Recipes, FactoryManualCraftTable (game data 1.7)"
    url: https://github.com/rmxlinux/EndfieldData/blob/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg/FactoryManualCraftTable.json
  - title: "Crafting Manual rewards, FactoryManualCraftFormulaUnlockTable (game data 1.7)"
    url: https://github.com/rmxlinux/EndfieldData/blob/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg/FactoryManualCraftFormulaUnlockTable.json
  - title: "Effects of usable items, UseItemTable (game data 1.7)"
    url: https://github.com/rmxlinux/EndfieldData/blob/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg/UseItemTable.json
  - title: "Tactical triggers and uses per battle, EquipItemTable (game data 1.7)"
    url: https://github.com/rmxlinux/EndfieldData/blob/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg/EquipItemTable.json
  - title: "Personal devices, ItemPortableDeviceTable (game data 1.7)"
    url: https://github.com/rmxlinux/EndfieldData/blob/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg/ItemPortableDeviceTable.json
  - title: "rmxlinux/EndfieldData, game tables (1.7, 2026-11-25)"
    url: https://github.com/rmxlinux/EndfieldData/tree/887923b9e56e132f2570a25e8c2cf5e971508736/TableCfg
  - title: "Endfield Talos Wiki, Crafting/Crafting Manual"
    url: https://endfield.wiki.gg/wiki/Crafting/Crafting_Manual
---

## Rules

- Crafting has 5 sections: EMS F&M, Fine F&M, Planting, Personal Device, Transmute.
- The Crafting Manual counts how many of each item have been gathered in total. Reaching a count gives a crafting formula, a product upgrade or Oroberyl: 5,610 Oroberyl over 53 items.
- Acquiring a plant unlocks the recipe for its plot.
- Each operator can be equipped with 1 tactical on the Gear screen. In battle it is used automatically when its Tactical Effect is met, up to its uses per battle.
- A product upgrade gives +1 use per battle to every copy of that tactical, made before or after. 14 tacticals have one.
- A Personal Device works only in a Personal Device slot of the backpack.

## Tacticals

- **Meaty Buckflower Stew**
  - Usage Effect: Use this to instantly restore 20% Max HP plus 436 HP.
  - Tactical Effect: Once equipped, item is automatically used on any operator in the team who falls below 50% HP. Max uses per battle: 3. - Can support the controlled operator (no limit) - Uses are restored after depletion
  - Obtained from: Crafting
- **Instant Bone Soup**
  - Usage Effect: Use this for the entire team to instantly restore 8% Max HP plus 188 HP.
  - Tactical Effect: Once equipped, item is automatically used by any operator in the team who takes DMG that exceeds 25% Max HP. Max uses per battle: 3. - Can support the controlled operator (no limit) - Uses are restored after depletion
  - Product upgrade: Gather 20 Cartilage Bit in total
  - Obtained from: Crafting
- **Stew Meeting**
  - Usage Effect: Use this to instantly gain 20% Ultimate Energy.
  - Tactical Effect: Once equipped, item is automatically used when the holder's Ultimate Energy drops below 50%. Max uses per battle: 3. Item will not be automatically used if the holder cannot gain Ultimate Energy with this method. - Uses are restored after depletion
  - Product upgrade: Gather 50 Fillet in total
  - Obtained from: Crafting
- **Mini Honey Slugpudding**
  - Usage Effect: Use this for the entire team to instantly gain 8% Ultimate Energy.
  - Tactical Effect: Once equipped, item is automatically used when the holder's Ultimate Energy drops below 50%. Max uses per battle: 3. Item will not be automatically used if the holder cannot gain Ultimate Energy with this method. - Uses are restored after depletion
  - Product upgrade: Gather 10 Slug Meat in total
  - Obtained from: Crafting
- **Buckflower Powder**
  - Usage Effect: Use this to instantly restore 352 HP.
  - Tactical Effect: Once equipped, item is automatically used when the holder falls below 60% HP. Max uses per battle: 3. - Can support the controlled operator (only once) - Uses are restored after depletion
  - Obtained from: Crafting, AIC: Shredding Unit
- **Citrome Powder**
  - Usage Effect: Use this to restore 88 HP per second for 6s.
  - Tactical Effect: Once equipped, item is automatically used on any operator in the team who falls below 50% HP. Max uses per battle: 3. - Can support the controlled operator (no limit) - Uses are restored after depletion
  - Obtained from: Crafting, AIC: Shredding Unit
- **Jincao Powder**
  - Usage Effect: Use this to instantly restore 874 HP.
  - Tactical Effect: Once equipped, item is automatically used when the holder falls below 60% HP. Max uses per battle: 3. - Can support the controlled operator (only once) - Uses are restored after depletion
  - Obtained from: Crafting, AIC: Shredding Unit
- **Yazhen Powder**
  - Usage Effect: Use this to restore 218 HP per second for 6s.
  - Tactical Effect: Once equipped, item is automatically used on any operator in the team who falls below 50% HP. Max uses per battle: 3. - Can support the controlled operator (no limit) - Uses are restored after depletion
  - Obtained from: Crafting, AIC: Shredding Unit
- **Canned Citrome \[C\]**
  - Usage Effect: Use this to restore 117 HP per second for 6s.
  - Tactical Effect: Once equipped, item is automatically used on any operator in the team who falls below 50% HP. Max uses per battle: 3. - Can support the controlled operator (no limit) - Uses are restored after depletion
  - Obtained from: Crafting, AIC: Filling Unit
- **Canned Citrome \[B\]**
  - Usage Effect: Use this to restore 164 HP per second for 6s.
  - Tactical Effect: Once equipped, item is automatically used on any operator in the team who falls below 50% HP. Max uses per battle: 3. - Can support the controlled operator (no limit) - Uses are restored after depletion
  - Obtained from: Crafting, AIC: Filling Unit
- **Jincao Drink**
  - Usage Effect: Use this to instantly restore 1278 HP.
  - Tactical Effect: Once equipped, item is automatically used when the holder falls below 60% HP. Max uses per battle: 3. - Can support the controlled operator (only once) - Uses are restored after depletion
  - Obtained from: AIC: Packaging Unit
- **Buck Capsule \[C\]**
  - Usage Effect: Use this to instantly restore 470 HP.
  - Tactical Effect: Once equipped, item is automatically used when the holder falls below 60% HP. Max uses per battle: 3. - Can support the controlled operator (only once) - Uses are restored after depletion
  - Obtained from: Crafting, AIC: Filling Unit
- **Buck Capsule \[B\]**
  - Usage Effect: Use this to instantly restore 655 HP.
  - Tactical Effect: Once equipped, item is automatically used when the holder falls below 60% HP. Max uses per battle: 3. - Can support the controlled operator (only once) - Uses are restored after depletion
  - Obtained from: Crafting, AIC: Filling Unit
- **Yazhen Syringe \[C\]**
  - Usage Effect: Use this to restore 320 HP per second for 6s.
  - Tactical Effect: Once equipped, item is automatically used on any operator in the team who falls below 50% HP. Max uses per battle: 3. - Can support the controlled operator (no limit) - Uses are restored after depletion
  - Obtained from: AIC: Packaging Unit
- **Arts Vial**
  - Usage Effect: Use this to instantly revive an unconscious team member to 10% Max HP.
  - Tactical Effect: Once equipped, item is automatically used on any operator when the said operator can no longer fight. Max uses per battle: 2.
  - Obtained from: Crafting
- **Cartilage Tack**
  - Usage Effect: Use this for the entire team to restore 2% Max HP per second plus 72 HP. Duration: 6s.
  - Tactical Effect: Once equipped, item is automatically used by any operator in the team who takes DMG that exceeds 25% Max HP. Max uses per battle: 3. - Can support the controlled operator (no limit) - Uses are restored after depletion
  - Product upgrade: Gather 20 Powdered Grass Seed in total
  - Obtained from: Crafting
- **Cosmo-Melto Jelly**
  - Usage Effect: Use this to restore 5% Max HP per second plus 202 HP. Duration: 6s.
  - Tactical Effect: Once equipped, item is automatically used on any operator in the team who falls below 60% HP. Max uses per battle: 3. - Can support the controlled operator (no limit) - Uses are restored after depletion
  - Product upgrade: Gather 10 Hollow Aggagrit in total
  - Obtained from: Crafting
- **Secret Stimulating Tisane**
  - Usage Effect: Use this to dispel Arts Inflictions and Arts Reactions, then instantly restore 10% Max HP plus 504 HP.
  - Tactical Effect: Once equipped, item is automatically used on any operator in the team who suffers an Arts Reaction. Max uses per battle: 2. - Can support the controlled operator (no limit) - Uses are restored after depletion
  - Obtained from: Crafting
- **Firebuckle Powder**
  - Usage Effect: Use this to instantly restore 20% Max HP plus 470 HP.
  - Tactical Effect: Once equipped, item is automatically used when the holder falls below 60% HP. Max uses per battle: 3. - Can support the controlled operator (only once) - Uses are restored after depletion
  - Obtained from: Crafting
- **Citromix**
  - Usage Effect: Use this to restore 5% Max HP per second plus 117 HP. Duration: 6s.
  - Tactical Effect: Once equipped, item is automatically used on any operator in the team who falls below 50% HP. Max uses per battle: 3. - Can support the controlled operator (no limit) - Uses are restored after depletion
  - Obtained from: Crafting
- **Fluffed Jincao Powder**
  - Usage Effect: Use this to instantly restore 20% Max HP plus 1278 HP.
  - Tactical Effect: Once equipped, item is automatically used when the holder falls below 60% HP. Max uses per battle: 3. - Can support the controlled operator (only once) - Uses are restored after depletion
  - Obtained from: Crafting
- **Thorny Yazhen Powder**
  - Usage Effect: Use this to restore 5% Max HP per second plus 320 HP. Duration: 6s.
  - Tactical Effect: Once equipped, item is automatically used on any operator in the team who falls below 50% HP. Max uses per battle: 3. - Can support the controlled operator (no limit) - Uses are restored after depletion
  - Obtained from: Crafting
- **Canned Citrome \[A\]**
  - Usage Effect: Use this to restore 223 HP per second for 6s.
  - Tactical Effect: Once equipped, item is automatically used on any operator in the team who falls below 50% HP. Max uses per battle: 3. - Can support the controlled operator (no limit) - Uses are restored after depletion
  - Obtained from: AIC: Filling Unit
- **Jincao Tea**
  - Usage Effect: Use this to instantly restore 1564 HP.
  - Tactical Effect: Once equipped, item is automatically used when the holder falls below 60% HP. Max uses per battle: 3. - Can support the controlled operator (only once) - Uses are restored after depletion
  - Obtained from: AIC: Packaging Unit
- **Buck Capsule \[A\]**
  - Usage Effect: Use this to instantly restore 891 HP.
  - Tactical Effect: Once equipped, item is automatically used when the holder falls below 60% HP. Max uses per battle: 3. - Can support the controlled operator (only once) - Uses are restored after depletion
  - Obtained from: AIC: Filling Unit
- **Yazhen Syringe \[A\]**
  - Usage Effect: Use this to restore 391 HP per second for 6s.
  - Tactical Effect: Once equipped, item is automatically used on any operator in the team who falls below 50% HP. Max uses per battle: 3. - Can support the controlled operator (no limit) - Uses are restored after depletion
  - Obtained from: AIC: Packaging Unit
- **Buckpill \[S\]**
  - Usage Effect: Use this to instantly restore 20% Max HP plus 655 HP.
  - Tactical Effect: Once equipped, item is automatically used when the holder falls below 60% HP. Max uses per battle: 3. - Can support the controlled operator (only once) - Uses are restored after depletion
  - Obtained from: Crafting
- **Buckpill \[L\]**
  - Usage Effect: Use this to instantly restore 20% Max HP plus 891 HP.
  - Tactical Effect: Once equipped, item is automatically used when the holder falls below 60% HP. Max uses per battle: 3. - Can support the controlled operator (only once) - Uses are restored after depletion
  - Obtained from: Crafting
- **Citromix \[S\]**
  - Usage Effect: Use this to restore 5% Max HP per second plus 164 HP. Duration: 6s.
  - Tactical Effect: Once equipped, item is automatically used on any operator in the team who falls below 50% HP. Max uses per battle: 3. - Can support the controlled operator (no limit) - Uses are restored after depletion
  - Obtained from: Crafting
- **Citromix \[L\]**
  - Usage Effect: Use this to restore 5% Max HP per second plus 223 HP. Duration: 6s.
  - Tactical Effect: Once equipped, item is automatically used on any operator in the team who falls below 50% HP. Max uses per battle: 3. - Can support the controlled operator (no limit) - Uses are restored after depletion
  - Obtained from: Crafting
- **Jincao Tisane**
  - Usage Effect: Use this to instantly restore 20% Max HP plus 1564 HP.
  - Tactical Effect: Once equipped, item is automatically used when the holder falls below 60% HP. Max uses per battle: 3. - Can support the controlled operator (only once) - Uses are restored after depletion
  - Obtained from: Crafting
- **Yazhen Spray \[S\]**
  - Usage Effect: Use this to restore 5% Max HP per second plus 391 HP. Duration: 6s.
  - Tactical Effect: Once equipped, item is automatically used on any operator in the team who falls below 50% HP. Max uses per battle: 3. - Can support the controlled operator (no limit) - Uses are restored after depletion
  - Obtained from: Crafting
- **Bizarro Chili**
  - Usage Effect: Use this to instantly restore 20% Max HP plus 891 HP.
  - Tactical Effect: Once equipped, item is automatically used when the holder falls below 35% HP. Max uses per battle: 3. - Can support the controlled operator (only once) - Uses are restored after depletion
  - Obtained from: Crafting
- **Arts Tube**
  - Usage Effect: Use this to instantly revive an unconscious team member to 30% Max HP.
  - Tactical Effect: Once equipped, item is automatically used on any operator when the said operator can no longer fight. Max uses per battle: 2.
  - Obtained from: Crafting
- **Hub Emergency Ration**
  - Usage Effect: Use this for the entire team to instantly restore 8% Max HP plus 289 HP.
  - Tactical Effect: Once equipped, item is automatically used on any operator in the team who falls below 60% HP. Max uses per battle: 3. - Can support the controlled operator (no limit) - Uses are restored after depletion
  - Product upgrade: Gather 30 Reed Rye in total
  - Obtained from: Crafting
- **Superhot Fruit Preserves**
  - Usage Effect: Use this for the entire team to restore 2% Max HP per second plus 72 HP. Duration: 6s.
  - Tactical Effect: Once equipped, item is automatically used on any operator in the team who falls below 60% HP. Max uses per battle: 3. - Can support the controlled operator (no limit) - Uses are restored after depletion
  - Product upgrade: Gather 30 Tartpepper in total
  - Obtained from: Crafting
- **Pulled Slug Meat**
  - Usage Effect: Use this to dispel Arts Inflictions and Arts Reactions, then restore 334 HP per second for 6s.
  - Tactical Effect: Once equipped, item is automatically used on any operator in the team who suffers an Arts Reaction. Max uses per battle: 2. - Can support the controlled operator (no limit) - Uses are restored after depletion
  - Product upgrade: Gather 30 Slug Meat in total
  - Obtained from: Crafting
- **Garden Fried Rice**
  - Usage Effect: Use this to instantly restore 20% Max HP plus 1312 HP.
  - Tactical Effect: Once equipped, item is automatically used on any operator in the team who falls below 40% HP. Max uses per battle: 3. - Can support the controlled operator (no limit) - Uses are restored after depletion
  - Product upgrade: Gather 30 Amber Rice in total
  - Obtained from: Crafting
- **Garden Stir-Fry**
  - Usage Effect: Use this to restore 5% Max HP per second plus 370 HP. Duration: 6s.
  - Tactical Effect: Once equipped, item is automatically used on any operator in the team who falls below 60% HP. Max uses per battle: 3. - Can support the controlled operator (no limit) - Uses are restored after depletion
  - Product upgrade: Gather 10 Young Bamboo Sprout in total
  - Obtained from: Crafting
- **Master Pan's Egg Pudding**
  - Usage Effect: Use this to instantly restore 20% Max HP plus 1480 HP.
  - Tactical Effect: Once equipped, item is automatically used on any operator in the team who falls below 40% HP. Max uses per battle: 3. - Can support the controlled operator (no limit) - Uses are restored after depletion
  - Product upgrade: Gather 20 Grovenymph Pupa in total
  - Obtained from: Crafting
- **Chubby Lung Jellied Greens**
  - Usage Effect: Use this to restore 5% Max HP per second plus 370 HP. Duration: 6s.
  - Tactical Effect: Once equipped, item is automatically used when the holder falls below 35% HP. Max uses per battle: 3. - Can support the controlled operator (only once) - Uses are restored after depletion
  - Product upgrade: Gather 30 Resilient Water in total
  - Obtained from: Crafting
- **Tian's Braised Meat Noodles**
  - Usage Effect: Use this for the entire team to instantly restore 8% Max HP plus 592 HP.
  - Tactical Effect: Once equipped, item is automatically used on any operator in the team who falls below 60% HP. Max uses per battle: 3. - Can support the controlled operator (no limit) - Uses are restored after depletion
  - Obtained from: Crafting
- **Sear-Toasted Liver**
  - Usage Effect: Use this to dispel Arts Inflictions and Arts Reactions, then instantly restore 10% Max HP plus 1480 HP.
  - Tactical Effect: Once equipped, item is automatically used on any operator in the team who suffers an Arts Reaction. Max uses per battle: 2 - Can support the controlled operator (no limit) - Uses are restored after depletion
  - Obtained from: Crafting
- **Fungal King's Blood**
  - Usage Effect: Use this to instantly revive an unconscious team member to 50% Max HP.
  - Tactical Effect: Once equipped, item is automatically used on any operator when the said operator can no longer fight. Max uses per battle: 2.
  - Obtained from: Crafting
- **Buckpill \[Rf.\]**
  - Usage Effect: Use this to instantly restore 20% Max HP plus 1076 HP.
  - Tactical Effect: Once equipped, item is automatically used when the holder falls below 60% HP. Max uses per battle: 3. - Can support the controlled operator (only once) - Uses are restored after depletion
  - Obtained from: Crafting
- **Citromix \[Rf.\]**
  - Usage Effect: Use this to restore 5% Max HP per second plus 269 HP. Duration: 6s.
  - Tactical Effect: Once equipped, item is automatically used on any operator in the team who falls below 50% HP. Max uses per battle: 3. - Can support the controlled operator (no limit) - Uses are restored after depletion
  - Obtained from: Crafting
- **Jincao Infusion**
  - Usage Effect: Use this to instantly restore 20% Max HP plus 1648 HP.
  - Tactical Effect: Once equipped, item is automatically used when the holder falls below 60% HP. Max uses per battle: 3. - Can support the controlled operator (only once) - Uses are restored after depletion
  - Obtained from: Crafting
- **Yazhen Spray \[L\]**
  - Usage Effect: Use this to restore 5% Max HP per second plus 412 HP. Duration: 6s.
  - Tactical Effect: Once equipped, item is automatically used on any operator in the team who falls below 50% HP. Max uses per battle: 3. - Can support the controlled operator (no limit) - Uses are restored after depletion
  - Obtained from: Crafting
- **Valley Pie**
  - Usage Effect: Use this to instantly restore 20% Max HP plus 975 HP.
  - Tactical Effect: Once equipped, item is automatically used on any operator in the team who falls below 40% HP. Max uses per battle: 3. - Can support the controlled operator (no limit) - Uses are restored after depletion
  - Product upgrade: Gather 150 Reed Rye in total
  - Obtained from: Crafting
- **Meat Stir-Fry**
  - Usage Effect: Use this to dispel Arts Inflictions and Arts Reactions, then instantly restore 10% Max HP plus 975 HP.
  - Tactical Effect: Once equipped, item is automatically used on any operator in the team who suffers an Arts Reaction. Max uses per battle: 2. - Can support the controlled operator (no limit) - Uses are restored after depletion
  - Product upgrade: Gather 150 Tartpepper in total
  - Obtained from: Crafting
- **Rhodes Island Special Ration**
  - Usage Effect: Use this to instantly gain 40% Ultimate Energy.
  - Tactical Effect: Once equipped, item is automatically used when the holder's Ultimate Energy drops below 50%. Max uses per battle: 3. Item will not be automatically used if the holder cannot gain Ultimate Energy with this method. - Uses are restored after depletion
  - Obtained from: Crafting
- **Herbal Tisane**
  - Usage Effect: Use this to instantly gain 40% Ultimate Energy.
  - Tactical Effect: Once equipped, item is automatically used when the holder's Ultimate Energy drops below 50%. Max uses per battle: 3. Item will not be automatically used if the holder cannot gain Ultimate Energy with this method. - Uses are restored after depletion
  - Obtained from: Crafting

## Consumable

- **Handmade Weirdrop**
  - Usage Effect: Use this to grant DEF +18%. Duration: 300s.
  - Obtained from: Crafting
- **Seš'qa Style Fillet**
  - Usage Effect: Use this to grant All Attributes +15. Duration: 300s.
  - Obtained from: Crafting
- **Bowl of Tea**
  - Usage Effect: Use this to grant All DMG Dealt +13%. Duration: 300s.
  - Obtained from: Shop: Pantry Keep "Job Rusher", Ingredients Crate
- **Bottled Milk**
  - Usage Effect: Use this to grant DEF +19%. Duration: 300s.
  - Obtained from: AIC: Filling Unit, Shop: Pantry Keep "Job Rusher", Ingredients Crate
- **Kunst Vial**
  - Usage Effect: Use this to grant DMG Dealt +18% for all forms of DMG. Duration: 300s.
  - Obtained from: Crafting
- **Sod-Turning Meat Soup**
  - Usage Effect: Use this to grant ATK +12%. Duration: 300s.
  - Obtained from: Crafting
- **Edible Denstack**
  - Usage Effect: Use this to grant ATK +7%, Critical Rate +3%, and All Damage +7%. Duration: 300s.
  - Obtained from: Crafting
- **Hazefyre Blossom**
  - Usage Effect: Use this to grant DMG Reduction +17% against all forms of DMG. Duration: 300s.
  - Obtained from: Crafting
- **Old Man John's Burger**
  - Usage Effect: Use this to grant Physical DMG Dealt +21%. Duration: 300s.
  - Obtained from: Crafting
- **Superhot Slug Gratin**
  - Usage Effect: Use this to grant DEF +30%. Duration: 300s.
  - Obtained from: Crafting
- **Simple Pain Relief Salve**
  - Usage Effect: Use this to grant DMG Reduction +12% against all forms of DMG. Duration: 300s.
  - Obtained from: Crafting
- **Bamboo Sprouts and Meat**
  - Usage Effect: Use this to grant Ultimate Gain Efficiency +21% and Treatment Received Bonus +35%. Duration: 300s.
  - Obtained from: Crafting
- **Mystery Soda**
  - Usage Effect: Use this to grant DEF +18%, DMG Reduction +11% against all forms of DMG, and Treatment Bonus +12%. Duration: 300s.
  - Obtained from: Crafting
- **Mini Sugar Painting**
  - Usage Effect: Use this to grant ATK +18% and Critical Rate +9%. Duration: 300s.
  - Obtained from: Crafting
- **Echoing Remedy**
  - Usage Effect: Use this to shorten Combo Skill CD by 26%. Duration: 300s.
  - Obtained from: Crafting
- **Industrial Explosive**
  - Usage Effect: A packaged explosive. Can be used to directly attack targets. The resulting explosion deals DMG to all nearby enemies.
  - Obtained from: AIC: Packaging Unit
- **Corn Juice**
  - Usage Effect: Use this to grant Critical Rate +9%. Duration: 300s.
  - Obtained from: Shop: Pantry Keep "Job Rusher", Ingredients Crate
- **Bottled Canejuice**
  - Usage Effect: Use this to grant Ultimate Gain Efficiency +21%. Duration: 300s.
  - Obtained from: AIC: Filling Unit, Shop: Pantry Keep "Job Rusher", Ingredients Crate
- **Perplexing Medication**
  - Usage Effect: Use this to grant Ultimate Gain Efficiency +24%. Duration: 300s.
  - Obtained from: Crafting
- **Kunst Tube**
  - Usage Effect: Use this to grant DMG Dealt +25% for all forms of DMG. Duration: 300s.
  - Obtained from: Crafting
- **Jakub's Legacy**
  - Usage Effect: Use this to grant ATK +27%. Duration: 300s.
  - Obtained from: Crafting
- **Fortifying Infusion**
  - Usage Effect: Use this to grant Critical Rate +9% and All Damage +18%. Duration: 300s.
  - Obtained from: Crafting
- **Pan-Fried Double Crisp**
  - Usage Effect: Use this to grant DMG Reduction +29% against all forms of DMG. Duration: 300s.
  - Obtained from: Crafting
- **Wuling Flame-Boyance**
  - Usage Effect: Use this to grant DEF +43 and DMG Reduction +17% against all forms of DMG. Duration: 300s.
  - Obtained from: Crafting
- **Simmered Xiranite Ball**
  - Usage Effect: Use this to grant Critical Rate +21%. Duration: 300s.
  - Obtained from: Crafting
- **Rind-Flavored Sprouts**
  - Usage Effect: Use this to grant Critical Rate +25%, but at the cost of DEF 5%. Duration: 300s.
  - Obtained from: Crafting
- **Stonehold Remedy**
  - Usage Effect: Use this to grant Ultimate Gain Efficiency +49%. Duration: 300s.
  - Obtained from: Crafting
- **Ruin-Purger Remedy**
  - Usage Effect: Use this to grant 31% DEF and 17% DMG Reduction against all forms of DMG. Duration: 300s.
  - Obtained from: Crafting
- **Numbing Crispy Pupae**
  - Usage Effect: Use this to grant ATK +12%, Critical Rate +6%, and All DMG Dealt +12%. Duration: 300s.
  - Obtained from: Crafting
- **Usurper's Waffle**
  - Usage Effect: Use this to acquire a random buff that lasts 60s. It shall redefine your eyes, your legs, and the entire world.
  - Obtained from: Crafting
- **Pear Blossom Tea**
  - Usage Effect: Use this to grant All Attributes +27. Duration: 300s.
  - Obtained from: Shop: Pantry Keep "Job Rusher", Ingredients Crate
- **Seeker's Kohl**
  - Usage Effect: Use this to grant Critical Rate +14%, but at the cost of DEF -3%. Duration: 300s.
  - Obtained from: Shop: Pantry Keep "Job Rusher", Ingredients Crate
- **Bottled Milk \[A\]**
  - Usage Effect: Use this to shorten Combo Skill CD by 18%. Duration: 300s.
  - Obtained from: AIC: Filling Unit, Shop: Pantry Keep "Job Rusher", Ingredients Crate
- **Ginseng Meat Stew**
  - Usage Effect: Use this to grant ATK +180 and Critical Rate +11%. Duration: 300s.
  - Obtained from: Crafting
- **Wuling Fried Rice**
  - Usage Effect: Use this to grant DEF +68%. Duration: 300s.
  - Obtained from: Crafting
- **Vintage Grapedew**
  - Usage Effect: Use this to grant Physical DMG Dealt +33%. Duration: 300s.
  - Obtained from: Shop: Pantry Keep "Job Rusher", Ingredients Crate
- **Pre-Tide Lungjing**
  - Usage Effect: Use this to grant DMG Reduction +23% against all forms of DMG. Duration: 300s.
  - Obtained from: Shop: Pantry Keep "Job Rusher", Ingredients Crate
- **Bottled Duskberry Juice**
  - Usage Effect: Use this to grant ATK +29%. Duration: 300s.
  - Obtained from: AIC: Filling Unit, Shop: Pantry Keep "Job Rusher", Ingredients Crate

## Personal Device

| Personal Device | Type | Effect |
| --- | --- | --- |
| Xiranite Nexus | Miasma Exploration Aid | Place it in the personal device slot of the Backpack to gain protection against the Blight Miasma of the North Wuling Exclusion Zone. |
| Blight Miasma Scanner Plugin | Miasma Exploration Aid | Place it in the personal device slot of the Backpack to expand Xiranite Nexus scanning range and speed up scanning actions. |
| Xiranite Nexus XC-Ⅰ | Miasma Exploration Aid | Place it in the personal device slot of the Backpack to gain protection against the Blight Miasma of the North Wuling Exclusion Zone. The device now has 450 Blight Miasma Tolerance. |
| Xiranite Nexus XC-Ⅱ | Miasma Exploration Aid | Place it in the personal device slot of the Backpack to gain protection against the Blight Miasma of the North Wuling Exclusion Zone. The device now has 600 Blight Miasma Tolerance. |
| Aero-Salvager Ⅰ | Key Aero-Salvage | Place it in the personal device slot of the Backpack to lift and salvage small items. |
| Aero-Salvager Ⅱ | Key Aero-Salvage | Place it in the personal device slot of the Backpack to lift and salvage small to medium-sized items. |
| Aero-Salvager Ⅲ | Key Aero-Salvage | Place it in the personal device slot of the Backpack to lift and salvage small, medium, and large-sized items. |
| Beastly Rage | Beastly Rage Arrow Chip | Place this device in the Backpack personal device slot to alter Typhoeus's archery and give her Beastly Rage arrows. |
| Dawnbreaker | Dawnbreaker Arrow Chip | Place this device in the Backpack personal device slot to alter Typhoeus's archery and give her Dawnbreaker arrows. |
| Flaming Resin | Flaming Resin Arrow Chip | Place this device in the Backpack personal device slot to alter Typhoeus's archery and give her Flaming Resin arrows. |
| Persistent Echo | Persistent Echo Arrow Chip | Place this device in the Backpack personal device slot to alter Typhoeus's archery and give her Persistent Echo arrows. |
| Rime Tip | Rime Tip Arrow Chip | Place this device in the Backpack personal device slot to alter Typhoeus's archery and give her Rime Tip arrows. |
| Speed Booster \[S\] | Wuling Speed Up Device | Place this device in the Backpack's personal device slot to give Stamina Regeneration +10%. This only works in Wuling. |
| Speed Booster \[M\] | Wuling Speed Up Device | Place this device in the Backpack's personal device slot to give Stamina Regeneration +15%. This only works in Wuling. |
| Speed Booster \[L\] | Wuling Speed Up Device | Place this device in the Backpack's personal device slot to give Stamina Regeneration +20%. This only works in Wuling. |
| 4FT Qi Cultivation Scroll | Wuling SP Support Device | Place this in the personal device slot of the Backpack to grant 5 SP/s regeneration after entering battle in the region of Wuling. Duration: 5s. |
| 5FT Qi Cultivation Scroll | Wuling SP Support Device | Place this in the personal device slot of the Backpack to grant 7 SP/s regeneration after entering battle in the region of Wuling. Duration: 5s. |
| 6FT Qi Cultivation Scroll | Wuling SP Support Device | Place this in the personal device slot of the Backpack to grant 10 SP/s regeneration after entering battle in the region of Wuling. Duration: 5s. |
| Brooding Mushroom | Wuling Explosive Support Device | Place this in the personal device slot of the Backpack to grant Industrial Explosive DMG +100% in the region of Wuling. |
| Angry Mushroom | Wuling Explosive Support Device | Place this in the personal device slot of the Backpack to grant Industrial Explosive DMG +300% in the region of Wuling. |
| Furious Mushroom | Wuling Explosive Support Device | Place this in the personal device slot of the Backpack to grant Industrial Explosive DMG +500% in the region of Wuling. |

## Crafting recipes

### EMS F&M

| Product | Materials | Unlocked by |
| --- | --- | --- |
| Thorny Yazhen Powder ×2 | Thorny Yazhen ×1 | Gather 1 Thorny Yazhen in total |
| Fluffed Jincao Powder ×2 | Fluffed Jincao ×1 | Gather 1 Fluffed Jincao in total |
| Buck Capsule \[C\] | Buckflower Powder ×5, Amethyst Bottle ×5 | Gather 15 Buckflower in total |
| Buck Capsule \[B\] | Buckflower Powder ×10, Ferrium Bottle ×10 | Gather 150 Buckflower in total |
| Canned Citrome \[C\] | Citrome Powder ×5, Amethyst Bottle ×5 | Gather 50 Citrome in total |
| Canned Citrome \[B\] | Citrome Powder ×10, Ferrium Bottle ×10 | Gather 150 Citrome in total |
| Firebuckle Powder ×2 | Firebuckle ×1 | Gather 1 Firebuckle in total |
| Citromix ×2 | Umbraline ×1 | Gather 1 Umbraline in total |
| Buckflower Powder ×2 | Buckflower ×1 | Obtain Buckflower |
| Citrome Powder ×2 | Citrome ×1 | Gather 1 Citrome in total |
| Jincao Powder ×2 | Jincao ×1 | Gather 1 Jincao in total |
| Yazhen Powder ×2 | Yazhen ×1 | Gather 1 Yazhen in total |

### Fine F&M

| Product | Materials | Unlocked by |
| --- | --- | --- |
| Wuling Fried Rice | Amber Rice ×8, Fillet ×4 | Gather 50 Amber Rice in total |
| Ginseng Meat Stew | Redjade Ginseng ×8, Fillet ×4 | Gather 50 Redjade Ginseng in total |
| Yazhen Spray \[L\] | Thorny Yazhen Powder ×5, Steel Bottle ×10 | Gather 100 Thorny Yazhen in total |
| Jincao Infusion | Fluffed Jincao Powder ×5, Steel Bottle ×10 | Gather 100 Fluffed Jincao in total |
| Meat Stir-Fry | Tartpepper ×8, Fillet ×4 | Gather 50 Tartpepper in total |
| Valley Pie | Reed Rye ×8, Fillet ×4 | Gather 50 Reed Rye in total |
| Citromix \[Rf.\] | Citromix ×10, Steel Bottle ×10 | Gather 100 Umbraline in total |
| Buckpill \[Rf.\] | Firebuckle Powder ×10, Steel Bottle ×10 | Gather 100 Firebuckle in total |
| Rhodes Island Special Ration | Resilient Water ×1, Amber Rice ×2, Fillet ×1 | Mission rewards |
| Herbal Tisane | Ink Droplet ×1, Black Treacle ×1 | Gather 1 Ink Droplet in total |
| Tian's Braised Meat Noodles | Fillet ×2, Young Bamboo Sprout ×2, Reed Rye ×2 | Mission rewards |
| Numbing Crispy Pupae | Calamity's Raindew ×1, Grovenymph Pupa ×2 | Gather 1 Calamity's Raindew in total |
| Simmered Xiranite Ball | Waterlamp Glowbulb ×1, Young Bamboo Sprout ×1, Slug Meat ×1 | Gather 1 Waterlamp Glowbulb in total |
| Wuling Flame-Boyance | Quillbeast Liver ×1, Young Bamboo Sprout ×1, Amber Rice ×1 | Gather 1 Quillbeast Liver in total |
| Pan-Fried Double Crisp | Natural Sparkling Water ×1, Quillbeast Liver ×1, Young Bamboo Sprout ×1 | Gather 1 Natural Sparkling Water in total |
| Chubby Lung Jellied Greens | Resilient Water ×1, Young Bamboo Sprout ×1, Yazhen Powder ×1 | Gather 20 Resilient Water in total |
| Master Pan's Egg Pudding | Grovenymph Pupa ×1, Young Bamboo Sprout ×1, Jincao Powder ×1 | Gather 1 Grovenymph Pupa in total |
| Garden Stir-Fry | Young Bamboo Sprout ×1, Yazhen Powder ×1, Redjade Ginseng ×1 | Gather 1 Young Bamboo Sprout in total |
| Garden Fried Rice | Amber Rice ×8, Yazhen Powder ×8 | Gather 1 Amber Rice in total |
| Fortifying Infusion | Redjade Ginseng ×8, Jincao Powder ×8 | Gather 1 Redjade Ginseng in total |
| Yazhen Spray \[S\] | Thorny Yazhen Powder ×5, Ferrium Bottle ×10 | Gather 30 Thorny Yazhen in total |
| Jincao Tisane | Fluffed Jincao Powder ×5, Ferrium Bottle ×10 | Gather 30 Fluffed Jincao in total |
| Buckpill \[S\] | Firebuckle Powder ×5, Amethyst Bottle ×5 | Gather 10 Firebuckle in total |
| Buckpill \[L\] | Firebuckle Powder ×10, Ferrium Bottle ×10 | Gather 30 Firebuckle in total |
| Citromix \[S\] | Citromix ×5, Amethyst Bottle ×5 | Gather 10 Umbraline in total |
| Citromix \[L\] | Citromix ×10, Ferrium Bottle ×10 | Gather 30 Umbraline in total |
| Perplexing Medication | Buckflower Powder ×2, Citromix ×2, Amethyst Bottle ×1 | Mission rewards |
| Bizarro Chili | Citrome Powder ×2, Fillet ×2, Amethyst Bottle ×1 | Mission rewards |
| Arts Tube | Ferrium Bottle ×1, Glowbug ×2 | Gather 30 Glowbug in total |
| Kunst Tube | Ferrium Bottle ×1, Scorchbug ×2 | Gather 30 Scorchbug in total |
| Hub Emergency Ration | Buckflower Powder ×1, Hard Aggagrit ×1, Reed Rye ×1 | Gather 1 Reed Rye in total |
| Superhot Fruit Preserves | Citrome Powder ×1, Energized Aggagrit ×1, Tartpepper ×1 | Gather 1 Tartpepper in total |
| Jakub's Legacy | Energized Aggagrit ×1, Pungent Jerky ×1, Reed Rye ×1 | Gather 10 Energized Aggagrit in total |
| Pulled Slug Meat | Slug Meat ×1, Pungent Jerky ×1, Hollow Aggagrit ×1 | Gather 20 Slug Meat in total |
| Rind-Flavored Sprouts | Century Rind ×1, Young Bamboo Sprout ×2 | Gather 1 Century Rind in total |
| Stonehold Remedy | Blightshade Bezoar ×1, Natural Sparkling Water ×1 | Gather 1 Blightshade Bezoar in total |
| Ruin-Purger Remedy | Shadow Dew ×1, Waterlamp Glowbulb ×1 | Gather 1 Shadow Dew in total |
| Sear-Toasted Liver | Slug Sprig ×2, Quillbeast Liver ×1 | Gather 1 Slug Sprig in total |
| Fungal King's Blood | Natural Sparkling Water ×1, Fungal King's Dust ×2, Loquacious Shroom ×1 | Gather 1 Fungal King's Dust in total |
| Usurper's Waffle | Century Rind ×1, Fungal King's Dust ×1, Loquacious Shroom ×2 | Gather 1 Loquacious Shroom in total |
| Echoing Remedy | Echoing Dust ×1, Resilient Water ×1, Natural Sparkling Water ×1 | Gather 1 Echoing Dust in total |
| Mini Sugar Painting | Black Treacle ×1, Jincao Powder ×1, Yazhen Powder ×1 | Gather 1 Black Treacle in total |
| Mystery Soda | Resilient Water ×1, Natural Sparkling Water ×1 | Gather 1 Resilient Water in total |
| Bamboo Sprouts and Meat | Young Bamboo Sprout ×1, Fillet ×1, Redjade Ginseng ×1 | Gather 20 Young Bamboo Sprout in total |
| Sod-Turning Meat Soup | Nidwyrm Whiskers ×1, Buckflower Powder ×1, Citrome Powder ×1 | Gather 1 Nidwyrm Whiskers in total |
| Cartilage Tack | Powdered Grass Seed ×1, Cartilage Bit ×1, Reed Rye ×1 | Gather 10 Powdered Grass Seed in total |
| Arts Vial | Amethyst Bottle ×1, Glowbug ×1 | Gather 1 Glowbug in total |
| Edible Denstack | Chromatic Lipids ×1, Energized Aggagrit ×1 | Gather 1 Chromatic Lipids in total |
| Kunst Vial | Amethyst Bottle ×1, Scorchbug ×1 | Gather 1 Scorchbug in total |
| Hazefyre Blossom | Pungent Jerky ×1, Hard Aggagrit ×1, Buckflower Powder ×1 | Gather 1 Pungent Jerky in total |
| Old Man John's Burger | Bitter Flour ×1, Slug Meat ×1, Fillet ×1 | Gather 1 Bitter Flour in total |
| Cosmo-Melto Jelly | Hollow Aggagrit ×1, Hard Aggagrit ×1, Citrome Powder ×1 | Gather 1 Hollow Aggagrit in total |
| Superhot Slug Gratin | Hard Aggagrit ×1, Slug Meat ×1, Tartpepper ×1 | Gather 20 Hard Aggagrit in total |
| Secret Stimulating Tisane | Powdered Grass Seed ×1, Citrome Powder ×1, Amethyst Bottle ×1 | Mission rewards |
| Simple Pain Relief Salve | Energized Aggagrit ×1, Cartilage Bit ×1, Amethyst Bottle ×1 | Mission rewards |
| Meaty Buckflower Stew | Hard Aggagrit ×1, Buckflower ×1, Powdered Grass Seed ×1 | Gather 1 Hard Aggagrit in total |
| Handmade Weirdrop | Energized Aggagrit ×1, Citrome Powder ×1, Powdered Grass Seed ×1 | Gather 1 Energized Aggagrit in total |
| Seš'qa Style Fillet | Powdered Grass Seed ×1, Fillet ×1, Buckflower Powder ×1 | Gather 1 Powdered Grass Seed in total |
| Instant Bone Soup | Cartilage Bit ×1, Hard Aggagrit ×1 | Gather 1 Cartilage Bit in total |
| Stew Meeting | Fillet ×1, Slug Meat ×1 | Gather 1 Fillet in total |
| Mini Honey Slugpudding | Slug Meat ×1, Energized Aggagrit ×1, Citrome Powder ×1 | Gather 1 Slug Meat in total |

The English fan wiki gives other gathered counts for 3 rewards: Formula: Jakub's Legacy at 20 Energized Aggagrit, Formula: Arts Tube at 50 Glowbug, Cosmo-Melto Jelly Upgrade at 20 Hollow Aggagrit[^1].

### Planting

| Product | Materials |
| --- | --- |
| Buckflower Plot | Buckflower Seed ×1, Carbon ×1 |
| Citrome Plot | Citrome Seed ×1, Carbon ×1 |
| Sandleaf Plot | Sandleaf Seed ×1, Carbon ×1 |
| Aketine Plot | Aketine Seed ×1, Carbon ×1 |
| Jincao Plot | Jincao Seed ×1, Carbon ×1 |
| Yazhen Plot | Yazhen Seeds ×1, Carbon ×1 |
| Reed Rye Plot | Reed Rye Seeds ×1, Carbon ×1 |
| Tartpepper Plot | Tartpepper Seeds ×1, Carbon ×1 |
| Redjade Ginseng Plot | Redjade Ginseng Seeds ×1, Carbon ×1 |
| Amber Rice Plot | Amber Rice Seeds ×1, Carbon ×1 |
| Pingtuber Plot | Pingtuber Cutting ×1, Carbon ×1 |
| Matoberry Plot | Matoberry Seeds ×1, Carbon ×1 |
| Cabbage Plot | Cabbage Seeds ×1, Carbon ×1 |
| Crunchcane Plot | Crunchcane Cutting ×1, Carbon ×1 |
| Ballpea Plot | Ballpea Seeds ×1, Carbon ×1 |
| Relishroom Plot | Relishroom Spores ×1, Carbon ×1 |
| Sourberry Plot | Sourberry Seeds ×1, Carbon ×1 |
| Whitemelon Plot | Whitemelon Seeds ×1, Carbon ×1 |
| Oilseed Bloom Plot | Oilseeds ×1, Carbon ×1 |

### Personal Device

| Product | Materials | Unlocked by |
| --- | --- | --- |
| Xiranite Nexus XC-Ⅰ | Xiranite Nexus ×1, Cuprium Canister (Inergen) ×20 | Mission rewards |
| Xiranite Nexus XC-Ⅱ | Xiranite Nexus XC-Ⅰ ×1, Cuprium Canister (Xiragen) ×50, Separator Core ×50 | Mission rewards |
| Blight Miasma Scanner Plugin | Cuprium Canister (Inergen) ×20 | Mission rewards |
| Aero-Salvager Ⅰ | Cuprium Canister (Inergen) ×10 | Mission rewards |
| Aero-Salvager Ⅱ | Aero-Salvager Ⅰ ×1, Separator Core ×50 | Mission rewards |
| Aero-Salvager Ⅲ | Aero-Salvager Ⅱ ×1, Pyrrolite Part ×10 | Mission rewards |
| Persistent Echo | Pyrrolite Part ×10 | Typhoeus's Archery Range |
| Beastly Rage | Pyrrolite Part ×10 | Typhoeus's Archery Range |
| Rime Tip | Pyrrolite Part ×10 | Typhoeus's Archery Range |
| Flaming Resin | Pyrrolite Part ×10 | Typhoeus's Archery Range |
| Dawnbreaker | Pyrrolite Part ×10 | Typhoeus's Archery Range |

### Transmute

| Product | Materials | Unlocked by |
| --- | --- | --- |
| Red Bolete ×2 | Ruby Bolete ×1 | Transmutation Tech Manual β |
| Red Bolete ×3 | Ruby Bolete ×1, Sanity ×10 | Transmutation Tech Manual β |
| Pink Bolete ×2 | Ruby Bolete ×1 | Transmutation Tech Manual α |
| Pink Bolete ×3 | Ruby Bolete ×1, Sanity ×10 | Transmutation Tech Manual α |
| Chrysodendra ×2 | Vitrodendra ×1 | Transmutation Tech Manual β |
| Chrysodendra ×3 | Vitrodendra ×1, Sanity ×10 | Transmutation Tech Manual β |
| Kalkodendra ×2 | Vitrodendra ×1 | Transmutation Tech Manual α |
| Kalkodendra ×3 | Vitrodendra ×1, Sanity ×10 | Transmutation Tech Manual α |
| Auronyx ×2 | Umbronyx ×1 | Transmutation Tech Manual β |
| Auronyx ×3 | Umbronyx ×1, Sanity ×10 | Transmutation Tech Manual β |
| Kalkonyx ×2 | Umbronyx ×1 | Transmutation Tech Manual α |
| Kalkonyx ×3 | Umbronyx ×1, Sanity ×10 | Transmutation Tech Manual α |

[^1]: [Endfield Talos Wiki, Crafting/Crafting Manual](https://endfield.wiki.gg/wiki/Crafting/Crafting_Manual)
