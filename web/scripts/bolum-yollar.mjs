// Her başlık (h2/h3) için gerçek bir yol sayfası üretir:
//   /baslangic/genel-bakis/özellikler/
// Sayfa, ana sayfanın kabuğunu ve yalnızca o bölümün içeriğini taşır; böylece
// adres çubuğunda # oluşmaz.
import {
	readdirSync,
	readFileSync,
	writeFileSync,
	mkdirSync,
	existsSync,
} from 'node:fs';
import { join, relative, dirname } from 'node:path';

const DIST = 'dist';
const ATLA = new Set(['_astro', 'pagefind', 'simple']);
const BASLIK = /<div class="sl-heading-wrapper level-h([23])"><h[23] id="([^"]+)"/g;

function* htmlDosyalari(dizin) {
	for (const g of readdirSync(dizin, { withFileTypes: true })) {
		const yol = join(dizin, g.name);
		if (g.isDirectory()) {
			if (ATLA.has(g.name)) continue;
			yield* htmlDosyalari(yol);
		} else if (g.name.endsWith('.html')) {
			yield yol;
		}
	}
}

function icerikSinirlari(html) {
	const m = html.match(/<div class="sl-markdown-content"[^>]*>/);
	if (!m) return null;
	const bas = m.index + m[0].length;
	const re = /<\/?div\b[^>]*>/g;
	re.lastIndex = bas;
	let derinlik = 1;
	let e;
	while ((e = re.exec(html))) {
		derinlik += e[0].startsWith('</') ? -1 : 1;
		if (derinlik === 0) return { bas, son: e.index };
	}
	return null;
}

function goreliBaglantilariDuzelt(html) {
	return html.replace(
		/(href|src)="([^"]+)"/g,
		(tam, nitelik, url) => {
			if (/^(\/|#|https?:|mailto:|data:|javascript:|\/\/)/.test(url)) {
				return tam;
			}
			return `${nitelik}="../${url}"`;
		}
	);
}

const sayfalar = [...htmlDosyalari(DIST)];
const uretilen = new Set();
let sayi = 0;

for (const dosya of sayfalar) {
	if (uretilen.has(dosya)) continue;
	const html = readFileSync(dosya, 'utf8');
	const sinir = icerikSinirlari(html);
	if (!sinir) continue;

	const icerik = html.slice(sinir.bas, sinir.son);
	const basliklar = [...icerik.matchAll(BASLIK)];
	if (basliklar.length === 0) continue;

	const sayfaBasligi =
		(html.match(/<h1[^>]*>([\s\S]*?)<\/h1>/) || [])[1]
			?.replace(/<[^>]+>/g, '')
			.trim() || 'PARS';
	const sayfaDizini = dirname(dosya);

	for (let i = 0; i < basliklar.length; i++) {
		const b = basliklar[i];
		const seviye = Number(b[1]);
		const kimlik = b[2];
		const baslangic = b.index;
		let bitis = sinir.son - sinir.bas;
		for (let j = i + 1; j < basliklar.length; j++) {
			if (Number(basliklar[j][1]) <= seviye) {
				bitis = basliklar[j].index;
				break;
			}
		}

		const hedefDizin = join(sayfaDizini, kimlik);
		if (existsSync(hedefDizin)) continue;

		const bolumHam = icerik.slice(baslangic, bitis);
		const bolumBasligi =
			(bolumHam.match(/<h[23][^>]*>([\s\S]*?)<\/h[23]>/) || [])[1]
				?.replace(/<[^>]+>/g, '')
				.trim() || kimlik;

		// Sayfa bir seviye derinde: kabuktaki tüm göreli bağlantıları düzelt.
		let yeni = goreliBaglantilariDuzelt(
			html.slice(0, sinir.bas) + bolumHam + html.slice(sinir.son)
		);
		// h1 içeriğini bölüm başlığıyla değiştir (yinelenen h1'leri önle).
		yeni = yeni.replace(/(<h1[^>]*>)[\s\S]*?(<\/h1>)/, `$1${bolumBasligi}$2`);
		yeni = yeni.replace(
			/<title>[^<]*<\/title>/,
			`<title>${bolumBasligi} | ${sayfaBasligi} | PARS</title>`
		);
		yeni = yeni
			.replace(/<link rel="canonical"[^>]*>/g, '')
			.replace(/<meta name="robots"[^>]*>/g, '')
			.replace(
				/<\/head>/,
				`<meta name="robots" content="noindex">\n` +
					`<link rel="canonical" href="../">\n</head>`
			);

		mkdirSync(hedefDizin, { recursive: true });
		const hedef = join(hedefDizin, 'index.html');
		writeFileSync(hedef, yeni, 'utf8');
		uretilen.add(hedef);
		sayi++;
	}
}

console.log(`Bölüm sayfaları üretildi: ${sayi} (${relative('.', DIST)}/…)`);
