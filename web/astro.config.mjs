// @ts-check
import { readFileSync } from 'node:fs';
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

// PARS sözdizimi vurgulama için VSCode dil bilgisini kullan.
const parsDilbilgisi = JSON.parse(
	readFileSync(
		new URL('../vscode-uzantisi/syntaxes/pars.tmLanguage.json', import.meta.url),
		'utf8'
	)
);
parsDilbilgisi.name = 'pars';

// https://astro.build/config
export default defineConfig({
	site: 'https://mrcbrbn5361.github.io',
	base: '/Pars',
	integrations: [
		starlight({
			title: 'PARS',
			description: 'PARS — Türkçe Programlama Dili. Pars gibi hızlı, Türkçe gibi güzel.',
			defaultLocale: 'root',
			locales: {
				root: { label: 'Türkçe', lang: 'tr' },
			},
			logo: {
				src: './src/assets/pars.svg',
				alt: 'PARS',
			},
			customCss: ['./src/styles/ozel.css', './src/styles/tema.css'],
			components: {
				TableOfContents: './src/components/TableOfContents.astro',
				MobileTableOfContents: './src/components/MobileTableOfContents.astro',
			},
			expressiveCode: {
				shiki: { langs: [parsDilbilgisi] },
			},
			head: [
				{
					tag: 'link',
					attrs: { rel: 'icon', type: 'image/svg+xml', href: '/Pars/favicon.svg' },
				},
			],
			social: [
				{
					icon: 'github',
					label: 'GitHub',
					href: 'https://github.com/mrcbrbn5361/Pars',
				},
			],
			sidebar: [
				{
					label: 'Başlangıç',
					items: [{ autogenerate: { directory: 'baslangic' } }],
				},
				{
					label: 'Dil Referansı',
					items: [{ autogenerate: { directory: 'referans' } }],
				},
				{
					label: 'Paketler',
					items: [{ autogenerate: { directory: 'paketler' } }],
				},
				{ label: 'Topluluk', slug: 'topluluk' },
				{ label: 'Hakkında', slug: 'hakkinda' },
			],
		}),
	],
});
