// PEP 503 uyumlu statik paket indeksini üretir:
//   dist/simple/index.html
//   dist/simple/<normalleştirilmiş-ad>/index.html
// Manifest: src/data/paketler.json
import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';

const MANIFEST = 'src/data/paketler.json';
const CIKTI = join('dist', 'simple');
const AD_KURALI = /^[a-z0-9]([a-z0-9._-]*[a-z0-9])?$/;
const SHA256 = /^[a-f0-9]{64}$/;

const normal = (ad) => ad.toLowerCase().replace(/[-_.]+/g, '-');

function sayfa(baslik, icerik) {
	return `<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
<title>${baslik}</title>
<meta name="robots" content="noindex">
</head>
<body>
<h1>${baslik}</h1>
${icerik}
</body>
</html>
`;
}

const veri = JSON.parse(readFileSync(MANIFEST, 'utf8'));
const hatalar = [];
const paketler = new Map();

for (const p of veri.paketler ?? []) {
	if (!AD_KURALI.test(p.ad ?? '')) hatalar.push(`geçersiz paket adı: ${p.ad}`);
	if (!p.surum) hatalar.push(`${p.ad}: sürüm yok`);
	for (const d of p.dosyalar ?? []) {
		if (!/^https:\/\//.test(d.dosya ?? '')) hatalar.push(`${p.ad}: dosya https olmalı`);
		if (!SHA256.test(d.sha256 ?? '')) hatalar.push(`${p.ad}: geçersiz sha256 (${d.dosya})`);
	}
	const ad = normal(p.ad ?? '');
	if (!paketler.has(ad)) paketler.set(ad, []);
	paketler.get(ad).push(...(p.dosyalar ?? []));
}

if (hatalar.length) {
	console.error('Paket manifesti hatalı:\n - ' + hatalar.join('\n - '));
	process.exit(1);
}

mkdirSync(CIKTI, { recursive: true });

const kokSatirlari = [...paketler.keys()]
	.sort()
	.map((ad) => `<a href="${ad}/">${ad}</a><br>`)
	.join('\n');
writeFileSync(join(CIKTI, 'index.html'), sayfa('PARS Paket İndeksi', kokSatirlari), 'utf8');

for (const [ad, dosyalar] of paketler) {
	const dizin = join(CIKTI, ad);
	mkdirSync(dizin, { recursive: true });
	const satirlar = dosyalar
		.map((d) => {
			const dosyaAdi = d.dosya.split('/').pop();
			return `<a href="${d.dosya}#sha256=${d.sha256}">${dosyaAdi}</a><br>`;
		})
		.join('\n');
	writeFileSync(join(dizin, 'index.html'), sayfa(`Links for ${ad}`, satirlar), 'utf8');
}

console.log(`Statik indeks üretildi: ${paketler.size} paket -> ${CIKTI}`);
