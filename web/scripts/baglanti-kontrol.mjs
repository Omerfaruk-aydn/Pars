// dist/ içindeki dahili bağlantıları ve yinelenen sayfaları denetler.
// Kullanım: node scripts/baglanti-kontrol.mjs
import { readdirSync, readFileSync, existsSync, statSync } from 'node:fs';
import { join, relative } from 'node:path';

const DIST = 'dist';
const ATLA = new Set(['_astro', 'pagefind', 'simple']);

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

function hedefVar(yol) {
	if (existsSync(yol)) {
		if (statSync(yol).isDirectory()) return existsSync(join(yol, 'index.html'));
		return true;
	}
	return false;
}

const kirik = [];
const basliklar = new Map();
let sayfa = 0;

for (const dosya of htmlDosyalari(DIST)) {
	sayfa++;
	const html = readFileSync(dosya, 'utf8');
	const sayfaDizin = join(DIST, relative(DIST, dosya).replace(/index\.html$/, ''));

	const baslik = (html.match(/<title>([^<]*)<\/title>/) || [])[1];
	// Bölüm yönlendirme sayfaları yinelenen başlık sayılmaz.
	const yonlendirme = html.includes('http-equiv="refresh"');
	if (baslik && !yonlendirme) {
		if (!basliklar.has(baslik)) basliklar.set(baslik, []);
		basliklar.get(baslik).push(relative(DIST, dosya));
	}

	for (const e of html.matchAll(/(?:href|src)="([^"]+)"/g)) {
		const bag = e[1];
		if (/^(https?:|mailto:|#|data:|javascript:|\/\/)/.test(bag)) continue;
		let yol = bag.split(/[?#]/)[0];
		if (!yol) continue;
		if (yol.startsWith('/')) {
			// Site kökte yayınlanmadığı için /Pars önekini kaldır.
			yol = yol.replace(/^\/Pars\/?/, '');
			yol = join(DIST, yol);
		} else {
			yol = join(sayfaDizin, yol);
		}
		if (!hedefVar(yol)) kirik.push(relative(DIST, dosya) + ' -> ' + bag);
	}
}

console.log(`Denetlenen sayfa: ${sayfa}`);
if (kirik.length) {
	console.log(`\nKırık bağlantı (${kirik.length}):`);
	for (const k of kirik) console.log(' - ' + k);
} else {
	console.log('Kırık dahili bağlantı yok.');
}

const yinele = [...basliklar].filter(([, d]) => d.length > 1);
if (yinele.length) {
	console.log(`\nYinelenen başlık (${yinele.length}):`);
	for (const [b, d] of yinele) console.log(` - "${b}": ${d.join(', ')}`);
} else {
	console.log('Yinelenen sayfa başlığı yok.');
}

if (kirik.length || yinele.length) process.exitCode = 1;
