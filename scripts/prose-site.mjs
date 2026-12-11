// Site settings for scripts/prose-review.mjs (the prose ledger).
//
// - derived: locales a script writes from another (Simplified Chinese from Traditional);
//   their prose is the source locale's, converted, and is read there.
// - skip(path, lang): text the page shows as the game gives it (pipeline/gametext.py,
//   records/story/, records/missions/): descriptions, names, objectives and story lines are the
//   game's, not the site's prose.

import { readFileSync, readdirSync, existsSync } from 'node:fs';

// Each record is read once: skip() runs for every page of every language.
const records = new Map();
const json = (rel) => {
	if (!records.has(rel)) records.set(rel, JSON.parse(readFileSync(new URL(`../${rel}`, import.meta.url), 'utf8')));
	return records.get(rel);
};
const lines = (texts, lang) => texts.flatMap((t) => (t?.[lang] || '').split('\n')).filter(Boolean);

export default {
	derived: ['zh-cn'],
	skip(path, lang) {
		const bare = path.replace(/^(zh-tw|zh-cn|ja|ko)\//, '');
		const op = /^operators\/([a-z-]+)\/$/.exec(bare);
		if (op && existsSync(new URL(`../records/gametext/${op[1]}.json`, import.meta.url))) {
			const g = json(`records/gametext/${op[1]}.json`);
			const texts = [g.intro];
			for (const s of g.skills) texts.push(s.name, s.text, ...s.conditions.flatMap((c) => [c.name, c.text]));
			for (const t of g.talents) texts.push(t.name, ...t.levels.map((l) => l.text));
			for (const p of g.potentials) texts.push(p.name, p.text);
			for (const sk of json('records/base-skills.json').operators[op[1]] || []) texts.push(sk.name, ...sk.levels.map((l) => l.text));
			return lines(texts, lang);
		}
		if (bare === 'systems/gear/') return lines(json('records/gear-sets.json').flatMap((s) => [s.name, s.effect]), lang);
		if (bare === 'systems/crafting/') {
			const c = json('records/crafting.json');
			const texts = [...Object.values(c.names), ...c.tabs.map((t) => t.name)];
			for (const u of c.usables) texts.push(u.name, u.effect, u.equip, ...u.sources.map((s) => s.name));
			for (const d of c.devices) texts.push(d.name, d.type, d.effect);
			for (const r of c.recipes) texts.push(r.unlock.hint);
			return lines(texts, lang);
		}
		if (bare === 'systems/collectibles/') {
			const c = json('records/collectibles.json');
			const texts = [...c.regions.map((r) => r.name), ...c.regions.flatMap((r) => r.areas.map((a) => a.name))];
			texts.push(...c.kinds.map((k) => k.name), c.supply.name, ...c.medals.map((m) => m.name));
			return lines(texts, lang);
		}
		if (bare === 'systems/umbral-monument/') {
			const m = json('records/monument.json');
			const medals = json('records/glory.json').medals;
			const texts = [...Object.values(m.terms), m.unlock, ...Object.values(m.names)];
			for (const se of m.series) {
				texts.push(se.name, ...medals.filter((g) => g.levels.some((lv) => lv.conditions.some((c) => c.en.includes(`"${se.name.en}"`)))).map((g) => g.name));
				for (const st of se.stages) for (const md of st.modes) texts.push(...(md.kind === 'agony' ? [] : [md.name]), ...md.mechanics, ...(md.unlock ? [md.unlock.text] : []));
			}
			return lines(texts, lang);
		}
		if (bare === 'systems/enemies/') {
			// Enemy, area and drop names, and the Fine F&M recipes that use a drop: all the game's.
			const rec = json('records/enemies.json');
			const c = json('records/crafting.json');
			const names = [];
			const walk = (o) => {
				if (Array.isArray(o)) o.forEach(walk);
				else if (o && typeof o === 'object') {
					if ('en' in o && 'zh-TW' in o) names.push(o);
					else Object.values(o).forEach(walk);
				}
			};
			walk({ ...rec, areas: {}, terms: {} });
			names.push(rec.terms.map01, rec.terms.map02, rec.terms.deliver); // the resistances are shown without the word
			// An Energy Alluvium point is shown by the part of its name after the dot.
			for (const [k, v] of Object.entries(rec.areas)) {
				const point = (t) => (t.includes(': ') ? t.slice(t.indexOf(': ') + 2) : t).replace(/^[^·・]*?\s*[·・]\s*/, '');
				names.push(k.includes('energy_point') ? Object.fromEntries(Object.entries(v).map(([l, t]) => [l, point(t)])) : v);
			}
			for (const r of c.recipes) if (r.ingredients.some((g) => g.item in rec.drops)) names.push(c.names[r.item]);
			names.push(...c.tabs.filter((t) => t.id === 19).map((t) => t.name), c.terms.Crafting);
			return lines(names, lang);
		}
		if (bare === 'systems/shops/' || bare === 'systems/dijiang/') {
			// Every name in the record is the game's: shops, tabs, areas, terminals, goods, unlock texts;
			// cabins, items, terms and level texts of Dijiang.
			const names = [];
			const walk = (o) => {
				if (Array.isArray(o)) o.forEach(walk);
				else if (o && typeof o === 'object') {
					if ('en' in o && 'zh-TW' in o) names.push(o);
					else Object.values(o).forEach(walk);
				}
			};
			walk(json(bare === 'systems/shops/' ? 'records/shops.json' : 'records/dijiang.json'));
			return lines(names, lang);
		}
		if (bare === 'systems/trial-of-swordmancy/' || bare === 'systems/archery-range/') {
			const t = json('records/trials.json');
			const a = t.archery;
			const page = bare.slice('systems/'.length, -1);
			const texts = [...t.page_terms[page].map((k) => t.terms[k]), ...t.page_names[page].map((k) => t.names[k])];
			if (page === 'archery-range') texts.push(...a.levels.map((l) => l.how), ...Object.values(a.groups));
			if (page === 'archery-range') {
				for (const c of a.chips) texts.push(c.name, c.effect);
				for (const s of a.stages) texts.push(s.name, s.desc);
				for (const d of a.daily) texts.push(d.name);
			}
			return lines(texts, lang);
		}
		const story = /^story\/([a-z-]+)\/$/.exec(bare);
		if (story && existsSync(new URL(`../records/story/${story[1]}.json`, import.meta.url))) {
			const rec = json(`records/story/${story[1]}.json`);
			const texts = [];
			const walk = (items) => items.forEach((it) => (it.choice ? it.choice.forEach(walk) : texts.push(it.text)));
			for (const f of rec.files) texts.push(f.title, f.text);
			for (const v of rec.voice) texts.push(v.title, v.text);
			for (const c of rec.chats) {
				texts.push(c.topic);
				walk(c.lines);
			}
			return lines(texts, lang);
		}
		// The game's names of a chapter and a process, as the pages write them: number and name.
		const placeOf = (rec) => {
			const out = {};
			for (const l of Object.keys(rec.name)) {
				out[`c${l}`] = `${rec.chapter.num[l]} ${rec.chapter.name[l]}`;
				out[`p${l}`] = rec.process.num ? `${rec.process.num[l]} ${rec.process.name[l]}` : rec.process.name[l];
			}
			return [{ [lang]: out[`c${lang}`] }, { [lang]: out[`p${lang}`] }];
		};
		if (bare === 'missions/' || /^missions\/(prologue|chapter-\d+)\/$/.test(bare)) {
			const recs = readdirSync(new URL('../records/missions/', import.meta.url)).filter((f) => f.endsWith('.json')).map((f) => json(`records/missions/${f}`));
			return lines(recs.flatMap((r) => [r.name, r.chapter.name, r.process.name, ...placeOf(r)]), lang);
		}
		const mission = /^missions\/([a-z0-9]+)\/$/.exec(bare);
		if (mission && existsSync(new URL(`../records/missions/${mission[1]}.json`, import.meta.url))) {
			const rec = json(`records/missions/${mission[1]}.json`);
			const texts = [rec.name, rec.description, rec.chapter.name, rec.process.name, ...placeOf(rec), rec.prev?.name, rec.next?.name].filter(Boolean);
			const walk = (items) =>
				items.forEach((it) => {
					if (it.option) it.option.forEach((o) => (texts.push(o.text, o.male || {}), walk(o.lines)));
					else if (it.branch) it.branch.forEach(walk);
					else texts.push(it.speaker || {}, it.title || {}, it.text, it.male || {});
				});
			for (const st of rec.steps) {
				texts.push(...st.objectives);
				for (const g of st.dialogues) g.items.forEach((d) => walk(d.lines));
			}
			for (const g of rec.other) g.items.forEach((d) => walk(d.lines));
			return lines(texts, lang);
		}
		return [];
	},
};
