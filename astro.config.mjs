// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import sitemap from '@astrojs/sitemap';
import starlightLinksValidator from 'starlight-links-validator';
import { sitemapOptions } from './src/lib/sitemap.mjs';
import { ORIGIN, BASE, TITLE, DESCRIPTION } from './src/lib/site.mjs';
import { satteri } from '@astrojs/markdown-satteri';
import { hastBase, hastFootnotes } from './src/lib/hast-base.mjs';
import { readdirSync, readFileSync } from 'node:fs';
import { anchorLabel } from './src/lib/anchor-label.mjs';

/** Page slugs in a folder of the English pages, without its index, in file-name order. */
const slugsIn = (dir) =>
	readdirSync(new URL(`./src/content/docs/${dir}/`, import.meta.url))
		.filter((f) => f.endsWith('.md') && f !== 'index.md')
		.map((f) => f.slice(0, -3))
		.sort();
const operatorSlugs = slugsIn('operators');
const storySlugs = new Set(slugsIn('story'));
// The operator guide pages of the community section, in the operator list's order (pipeline/build_community.py writes it).
const guideSlugs = JSON.parse(readFileSync(new URL('./src/community-guides.json', import.meta.url), 'utf-8'));
// The main missions have one index page per chapter (pipeline/build_missions.py); the sidebar
// lists those, not the 72 missions, which would push the start of every page past the first
// 5,000 characters of its text.
const missionChapters = ['prologue', 'chapter-1', 'chapter-2'];

export default defineConfig({
	site: ORIGIN,
	base: BASE || undefined,
	trailingSlash: 'always',
	// Content links are written without the sub-path; this adds it in the HTML.
	// No smart quotes: story pages show the game's text with its own quote marks.
	markdown: { smartypants: false, processor: satteri({ hastPlugins: [hastBase, hastFootnotes] }) },
	integrations: [
		// Added here so that it takes options; Starlight then leaves its own copy out.
		sitemap(sitemapOptions()),
		starlight({
			title: TITLE,
			description: DESCRIPTION,
			defaultLocale: 'root',
			locales: {
				root: { label: 'English', lang: 'en' },
				'zh-tw': { label: '繁體中文', lang: 'zh-TW' },
				'zh-cn': { label: '简体中文', lang: 'zh-CN' },
				// Partial for now: records/pending.json lists the pages they lack. Starlight builds an
				// English fallback at those addresses; src/routeData.ts marks it noindex and keeps it
				// out of the sidebar and the hreflang links.
				ja: { label: '日本語', lang: 'ja' },
				ko: { label: '한국어', lang: 'ko' },
			},
			sidebar: [
				{
					label: 'Versions',
					translations: { 'zh-TW': '版本', 'zh-CN': '版本', ja: 'バージョン', ko: '버전' },
					items: [{ autogenerate: { directory: 'versions' } }],
				},
				{
					label: 'Operators',
					translations: { 'zh-TW': '幹員', 'zh-CN': '干员', ja: 'オペレーター', ko: '오퍼레이터' },
					collapsed: true,
					// Each operator's file page follows the operator; the CSS shows it only on that
					// operator's pages, as a child of the operator.
					items: [
						{ slug: 'operators' },
						{ slug: 'story' },
						...operatorSlugs.flatMap((s) => [
							{ slug: `operators/${s}` },
							...(storySlugs.has(s) ? [{ slug: `story/${s}`, attrs: { class: 'operator-file' } }] : []),
						]),
					],
				},
				{
					label: 'Main missions',
					translations: { 'zh-TW': '主線任務', 'zh-CN': '主线任务', ja: 'メイン任務', ko: '메인 임무' },
					items: [{ slug: 'missions' }, ...missionChapters.map((s) => ({ slug: `missions/${s}` }))],
				},
				{
					label: 'Systems',
					translations: { 'zh-TW': '系統', 'zh-CN': '系统', ja: 'システム', ko: '시스템' },
					items: [{ slug: 'systems' }, { slug: 'systems/controls' }, { slug: 'systems/headhunting' }, { slug: 'systems/arsenal' }, { slug: 'systems/combat' }, { slug: 'systems/operator-progression' }, { slug: 'systems/sanity' }, { slug: 'systems/authority-level' }, { slug: 'systems/materials' }, { slug: 'systems/weapons' }, { slug: 'systems/gear' }, { slug: 'systems/enemies' }, { slug: 'systems/dijiang' }, { slug: 'systems/trust' }, { slug: 'systems/etchspace-salvage' }, { slug: 'systems/umbral-monument' }, { slug: 'systems/innkeeping' }, { slug: 'systems/path-of-glory' }, { slug: 'systems/crafting' }, { slug: 'systems/shops' }, { slug: 'systems/trial-of-swordmancy' }, { slug: 'systems/archery-range' }, { slug: 'systems/collectibles' }, { slug: 'systems/servers-and-time' }, { slug: 'systems/platforms' }, { slug: 'systems/names' }],
				},
				{
					label: 'AIC',
					translations: { 'zh-TW': '集成工業', 'zh-CN': '集成工业', ja: '集成工業', ko: '통합 공업' },
					items: [{ slug: 'aic' }, { slug: 'aic/power' }, { slug: 'aic/production' }, { slug: 'aic/recipes' }, { slug: 'aic/regional-development' }, { slug: 'aic/arrays' }],
				},
				{
					label: 'Community guides',
					translations: { 'zh-TW': '社群攻略', 'zh-CN': '社群攻略', ja: 'コミュニティ攻略', ko: '커뮤니티 공략' },
					items: [{ slug: 'community' }, ...guideSlugs.map((s) => ({ slug: `community/${s}` }))],
				},
			],
			customCss: ['@fontsource-variable/lexend', './src/styles/endfield.css'],
			components: {
				// Three overrides: the site name with its links, the answer above the body with the page notes after it, and the theme buttons.
				SiteTitle: './src/components/SiteTitle.astro',
				MarkdownContent: './src/components/MarkdownContent.astro',
				ThemeSelect: './src/components/ThemeSelect.astro',
			},
			routeMiddleware: './src/routeData.ts',
			credits: false,
			pagination: false,
			expressiveCode: {
				themes: ['night-owl', 'github-light'],
				// `patch` gets diff colours but keeps the literal +/- in the page text.
				// The `diff` language is not used: Expressive Code draws its +/- with CSS,
				// so an agent reading the HTML would not see which lines were added or removed.
				shiki: { langAlias: { patch: 'diff' } },
				styleOverrides: { borderRadius: '0', borderWidth: '1px', frames: { shadowColor: 'transparent' } },
			},
			plugins: [
				starlightLinksValidator({
					exclude: ['/**/*.md', '/*.md', '/llms.txt', '/**/llms.txt', '/index.json', '/**/index.json', '/**/art/**'],
				}),
			],
		}),
		// After Starlight: moves the heading anchor's hidden label to aria-label.
		anchorLabel(),
	],
});
