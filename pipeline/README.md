# The pipeline: scripts, records and their order

Read this before running a script in this folder or changing a record. `../AGENTS.md` holds the rules and the commands every change needs; `../SOURCES.md` the sources; `GAMETEXT.md` how the game's text is derived; each script's header says what it reads and writes.

## Commands

```
python3 -I pipeline/build_pages.py     # operator pages (en, zh-tw, ja, ko) from records/
python3 -I pipeline/build_lists.py     # names, weapons, dijiang, recipes, enemies, sanity, materials, authority-level, trust, etchspace-salvage, innkeeping, path-of-glory, crafting, trial-of-swordmancy, archery-range, collectibles, umbral-monument, shops from records/
python3 -I pipeline/build_story.py     # operator file pages from records/story/
python3 -I pipeline/mission_extract.py [mission ...]   # records/missions/ and missions-order.json from the game data and 555me's dialogue trees
python3 -I pipeline/build_missions.py  # missions/: the main mission pages, the index and one page per chapter, from records/missions/
python3 -I pipeline/build_community.py [--check <claims.json>]   # community/ (en, zh-tw, ja, ko) from records/community/; --check validates one claims file, writes nothing
pnpm scout watch   # new guides in the places of records/community/watch.json, not yet a source or declined (../COMMUNITY.md, Unattended runs)
pnpm scout seen <id> --published <date> --reason "<why>"   # record a declined candidate in records/community/seen.json
pnpm scout hold <id> --published <date> --reason "<what it waits on>"   # one waiting on a decision or a script change; `release <id>` lists it again
pnpm scout search 终末地 弭弗 攻略 --since 2026-11-25   # newest guide videos on Bilibili; * = already a source
pnpm scout read <BV id> [--out DIR]   # a guide's description, tags, pinned comment with its pictures, the creator's replies (BILIBILI_COOKIES = cookie file); nothing it writes is committed
python3 -I pipeline/gametext.py        # the game's descriptions and official introductions -> records/gametext/, gear-sets.json effects
python3 -I pipeline/names_jako.py      # records/names-jako.json: ja/ko names and terms from the text tables and notices
python3 -I pipeline/check_jako_names.py [page.md ...]       # ja/ko pages: every game name in its ja/ko form
python3 -I pipeline/jako_pages.py sheet|check|aliases ...    # hand-written ja/ko pages: writer's sheet, check against the English page, one set of titles
uv run --with opencc-python-reimplemented pipeline/names_voc.py     # names whose Simplified form is not a plain conversion
python3 -I pipeline/build_records.py   # facts part of records/operators/ from the cached game data
python3 -I pipeline/wf_extract.py cache/third/wf/<lang>-<slug>.html [...]   # a cached game-data page to JSON
python3 -I pipeline/wf_misc.py         # terms, tutorials, facilities, weapons, gear sets from the cache
python3 -I pipeline/ed_extract.py      # recommended weapons, base skills, Essence stats, recipes, enemies and their drops from cache/third/ed/<commit>/
python3 -I pipeline/ed_sanity.py       # records/sanity.json: Sanity, Protocol Spaces, Exploration Levels, Severe Energy Alluvium sites
python3 -I pipeline/ed_materials.py    # records/materials.json: progression and rare materials, their sources and uses, Mastery and Tuning costs
python3 -I pipeline/ed_authority.py    # records/authority.json: Authority Levels and their rewards, the Operational Manual, Exploration Level rules
python3 -I pipeline/ed_trust.py        # records/trust.json: trust levels, gift rules, gifts, every operator's hobbies and gift preference
python3 -I pipeline/ed_etchspace.py    # records/etchspace.json: Etchspace Salvage zones, Exploration Support Tech, commissions, Operation Metrics rewards
python3 -I pipeline/ed_inn.py          # records/inn.json: Innkeeping ratings, themes, recipes, kitchen bonuses, milestones, Ranch, Auto-Farmers, plots
python3 -I pipeline/ed_glory.py        # records/glory.json: Path of Glory medal categories, each medal's levels, conditions and Trim
python3 -I pipeline/ed_craft.py        # records/crafting.json: Crafting recipes and unlocks, Crafting Manual, tacticals, consumables, personal devices
python3 -I pipeline/ed_trials.py       # records/trials.json: Trial of Swordmancy (levels, rewards, Dataplate decks) and Typhoeus's Archery Range (levels, chips, stages)
python3 -I pipeline/ed_collectibles.py # records/collectibles.json: collectibles of each area from the map marks and level data (cache/third/ed-lsd/), checked against the medals
python3 -I pipeline/ed_monument.py    # records/monument.json: Umbral Monument series, stages, enemies, mechanics, unlocks, first-clear rewards; Triaggelos values from named buff files (cache/third/ed-boss/)
python3 -I pipeline/ed_shops.py       # records/shops.json: vendors, Stock Redistribution terminals and goods, Credit Store, Talosite Exchange, Pantry Shop, Quota Exchange goods always on sale
python3 -I pipeline/ed_dijiang.py     # records/dijiang.json: Dijiang's Control Nexus and cabin levels, upgrade costs, MFG Plans, Growth Plans
python3 -I pipeline/ed_weapon_levels.py  # records/weapon-levels.json: weapon EXP and T-Creds to levels 20 to 90, each weapon's base ATK at levels 1 and 90
python3 -I pipeline/notice_text.py cache/official/art/en-us-<cid>.json   # an official notice from the cache as text
```

After a change to a record: `names_jako.py` (when names changed), `build_pages.py`, `build_lists.py`, `build_community.py`, `to-zh-cn.py`, `check_jako_names.py`, `pnpm build`, `node scripts/prose-review.mjs run`, then `pnpm verify`. After new game data: fetch the pages again into `cache/third/wf/` (the fetch scripts are kept there), then `wf_extract.py`, `build_records.py`, `names_voc.py`, `ed_extract.py`, `ed_sanity.py`, `ed_materials.py`, `ed_authority.py`, `ed_trust.py`, `ed_etchspace.py`, `ed_inn.py`, `ed_glory.py`, `ed_craft.py`, `ed_trials.py`, `ed_collectibles.py`, `ed_monument.py`, `ed_shops.py`, `ed_dijiang.py`, `ed_weapon_levels.py` and `gametext.py`.

## Records and folders

- Records: `records/operators/<slug>.json` (names and numbers, rebuilt by `build_records.py`); `records/gametext/` and `records/story/` (the game's text, written by `gametext.py` and `story_extract.py`); `recommend.json`, `base-skills.json`, `weapon-essence.json`, `recipes.json`, `enemies.json`, `gear-pieces.json` (written by `ed_extract.py`); `sanity.json` (written by `ed_sanity.py`); `materials.json` (written by `ed_materials.py`); `authority.json` (written by `ed_authority.py`); `trust.json` (written by `ed_trust.py`); `etchspace.json` (written by `ed_etchspace.py`); `inn.json` (written by `ed_inn.py`); `glory.json` (written by `ed_glory.py`); `crafting.json` (written by `ed_craft.py`); `trials.json` (written by `ed_trials.py`); `collectibles.json` (written by `ed_collectibles.py`); `monument.json` (written by `ed_monument.py`); `shops.json` (written by `ed_shops.py`); `dijiang.json` (written by `ed_dijiang.py`); `weapon-levels.json` (written by `ed_weapon_levels.py`); `banners.json`, `versions.json`, `obtain.json`, `changes.json`, `weapons.json` are kept by hand from the notices and the game data, with ja and ko prose where they carry prose.
- `records/community/`: `sources.json` (one record per guide: a video, or one operator's card of a forum post) and `claims.json` (one record per piece of advice, with the second of the video or the floor of the post it rests on); the `_about` of each gives the fields, and `build_community.py` resolves every name in a claim against the records or stops. Claims carry en, zh-tw, ja and ko; `to-zh-cn.py` writes the zh-cn pages. A source's `subject` is an operator or a topic page of `TOPIC_PAGES` in the builder (`beginner`, `aic`, `bosses`; a part of `bosses` per Umbral Monument stage, `stage:<id>`). The builder sets the Korean particle after a placeholder to fit the Korean name. Gear is named by set (`{gear:X}`) or by piece (`{piece:X}`, `records/gear-pieces.json`, written by `ed_extract.py`); bosses and stages by `{enemy:X}` and `{stage:<id>}` (`records/monument.json`). A page with a rotation opens with the default keys, and each rotation is a table with a row per step: the creator's action, the default PC key for it, and the creator's note. A step's `press` gives the keys where they are not those of `do`. The keys are `KEYS` and `press` in the builder and repeat `systems/controls`: change both together. Transcripts, frames and pictures of a guide stay out of the repository (`../COMMUNITY.md`).
- The game's text: `gametext.py` fills each description template with the values of warfarin.wiki's English text and writes every language; operator pages quote the introduction, skills and talents as block quotes and put potentials and base skills in table cells. Checks 12 and 13 of `check-dist.mjs` fail when a line of a record is not on its page unchanged; `check_prose.py`, `check_jako_names.py` and the prose ledger skip this text. No line on a page says the text is the game's. Details: `SOURCES.md`.

| Path | Role |
| --- | --- |
| `pipeline/` | Scripts that read the cached sources, build the records and write the generated pages |
| `records/` | The site's own data, committed; also `names-voc.json` (name pairs for the Simplified pages) and `pages.txt` (every page, for the link check of `lint_page.py`) |
| `cache/` | Copies of sources, not committed: `official/` (notices, operator list), `third/wf/` (warfarin.wiki), `third/wg/` (Endfield Talos Wiki), `third/ed/<commit>/` (game tables) |

## What the page scripts write

- Operator pages follow one structure: portrait, Profile, How to obtain, Recommended weapons, Skills (with each skill's own SP cost, Ultimate Energy cost and combo cooldown, from the record), Skill values (level 1 and 12), Talents, Potentials, Base skills, Base stats, Promotion materials, Changes since release. Portraits are the card images of the official operator list, as WebP in `public/art/operators/<slug>.webp`.
- Main mission pages (`missions/<mission id>`): the sidebar group Main missions lists the index and the three chapter pages, not the 72 missions; its sources and how the steps, dialogues and branches are laid out are in `GAMETEXT.md`.
- Operator file pages (`story/<slug>`) have no sidebar section: each follows its operator in the Operators group and shows only on that operator's pages; the index `story/` follows the operator list, and the operator page links its file page in a Profile row named by the game's term.

## Japanese and Korean

- Japanese is written in だ・である, Korean in -다; numbers, dates, times and links are those of the English page. Game names and terms come from the game's own text (`records/names-jako.json`); a term the tables have is never translated by hand. Players' words (天井, 천장) go beside the game's terms in descriptions and headings. Template sentences are whole sentences per language in the page scripts; Korean particles after a variable go through `josa()`.
- A page that Japanese or Korean lacks is listed in `records/pending.json`, named as plain text in that language and never linked; index and home pages list only pages that exist in that language. Remove the id in the commit that adds the page. `src/routeData.ts` marks Starlight's English fallback at such an address `noindex` and keeps it out of sidebars, hreflang, the sitemap and search.
