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
			customCss: ['./src/styles/tema.css'],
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
				{ label: 'Hızlı Başlangıç ve Sözdizimi Özeti', slug: 'hizli-baslangic' },
				{
					label: 'Eğitimler',
					items: [
						{ label: 'Başlangıç', slug: 'baslangic' },
						{ label: 'Dile Genel Bakış', slug: 'baslangic/genel-bakis' },
						{ label: 'İlk Program', slug: 'baslangic/ilk-program' },
					],
				},
				{
					label: 'Nasıl Yapılır',
					items: [
						{ label: 'Kurulum', slug: 'baslangic/kurulum' },
						{ label: 'Etkileşimli Mod (REPL)', slug: 'baslangic/repl' },
						{ label: 'Komut Satırı', slug: 'baslangic/komut-satiri' },
					],
				},
				{
					label: 'Referans',
					items: [
						{ label: 'Dil Referansı', slug: 'referans' },
						{ label: 'Anahtar Kelimeler', slug: 'referans/anahtar-kelimeler' },
						{ label: 'Operatörler ve Değerler', slug: 'referans/operatorler' },
						{ label: 'Yerleşik Fonksiyonlar', slug: 'referans/yerlesik-fonksiyonlar' },
						{ label: 'Standart Kütüphane', slug: 'referans/standart-kutuphane' },
						{ label: 'Paketler', slug: 'paketler' },
						{ label: 'pars-turkce-dil', slug: 'paketler/pars-turkce-dil' },
					],
				},
				{
					label: 'Açıklama',
					items: [
						{ label: 'Topluluk', slug: 'topluluk' },
						{ label: 'Hakkında', slug: 'hakkinda' },
					],
				},
			],
		}),
	],
});
