// Her başlık (h2/h3) için yol tabanlı bir giriş noktası üretir:
//   /baslangic/genel-bakis/özellikler  ->  /baslangic/genel-bakis/#özellikler
// GitHub Pages statik olduğu için gerçek 301 yerine meta refresh kullanılır.
import { readdirSync, readFileSync, writeFileSync, mkdirSync, existsSync } from 'node:fs';
import { join, relative, dirname } from 'node:path';

const DIST = 'dist';
const ATLA = new Set(['404.html']);
const BASLIK = /<h[23][^>]*id="([^"]+)"/g;

function* htmlDosyalari(dizin) {
	for (const giris of readdirSync(dizin, { withFileTypes: true })) {
		const yol = join(dizin, giris.name);
		if (giris.isDirectory()) {
			if (giris.name === '_astro' || giris.name === 'pagefind') continue;
			yield* htmlDosyalari(yol);
		} else if (giris.name.endsWith('.html') && !ATLA.has(giris.name)) {
			yield yol;
		}
	}
}

function yonlendirme(id) {
	const hedef = `../#${id}`;
	return `<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
<title>Yönlendiriliyor…</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="${hedef}">
<meta http-equiv="refresh" content="0; url=${hedef}">
</head>
<body>
<p><a href="${hedef}">Devam etmek için tıklayın</a></p>
</body>
</html>
`;
}

let sayi = 0;
for (const dosya of htmlDosyalari(DIST)) {
	const sayfaDizini = dirname(dosya);
	const html = readFileSync(dosya, 'utf8');
	for (const eslesme of html.matchAll(BASLIK)) {
		const id = eslesme[1];
		if (id.startsWith('starlight__')) continue;
		const hedefDizin = join(sayfaDizini, id);
		if (existsSync(hedefDizin)) continue;
		mkdirSync(hedefDizin, { recursive: true });
		writeFileSync(join(hedefDizin, 'index.html'), yonlendirme(id), 'utf8');
		sayi++;
	}
}

console.log(`Bölüm yolları üretildi: ${sayi} yönlendirme (${relative('.', DIST)}/…)`);
