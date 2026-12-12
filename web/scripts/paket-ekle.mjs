// Paket manifestine kayıt ekler: dosyaları indirir, sha256 hesaplar.
// Kullanım:
//   node scripts/paket-ekle.mjs --ad ornek-paket --surum 1.0.0 \
//     --aciklama "Kısa açıklama" --lisans MIT \
//     --kaynak https://github.com/kullanici/proje \
//     --dosya https://github.com/.../ornek-1.0.0-py3-none-any.whl
import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';

const MANIFEST = 'src/data/paketler.json';
const AD_KURALI = /^[a-z0-9]([a-z0-9._-]*[a-z0-9])?$/;

function argumanlar(argv) {
	const sonuc = { dosya: [] };
	for (let i = 0; i < argv.length; i++) {
		const anahtar = argv[i];
		if (!anahtar.startsWith('--')) continue;
		const ad = anahtar.slice(2);
		const deger = argv[++i];
		if (ad === 'dosya') sonuc.dosya.push(deger);
		else sonuc[ad] = deger;
	}
	return sonuc;
}

const a = argumanlar(process.argv.slice(2));
const eksik = ['ad', 'surum'].filter((k) => !a[k]);
if (eksik.length || a.dosya.length === 0) {
	console.error('Eksik: --ad, --surum ve en az bir --dosya gerekli.');
	process.exit(1);
}
if (!AD_KURALI.test(a.ad)) {
	console.error(`Geçersiz paket adı: ${a.ad}`);
	process.exit(1);
}

const dosyalar = [];
for (const url of a.dosya) {
	if (!/^https:\/\//.test(url)) {
		console.error(`Yalnızca https desteklenir: ${url}`);
		process.exit(1);
	}
	if (!/\.(whl|tar\.gz)$/.test(url)) {
		console.error(`Desteklenmeyen dosya türü: ${url}`);
		process.exit(1);
	}
	const yanit = await fetch(url);
	if (!yanit.ok) {
		console.error(`İndirilemedi (${yanit.status}): ${url}`);
		process.exit(1);
	}
	const veri = Buffer.from(await yanit.arrayBuffer());
	const sha256 = createHash('sha256').update(veri).digest('hex');
	dosyalar.push({ dosya: url, sha256 });
	console.log(`sha256 ${sha256}  ${url.split('/').pop()}`);
}

const manifest = JSON.parse(readFileSync(MANIFEST, 'utf8'));
manifest.paketler ??= [];

const kayit = {
	ad: a.ad,
	surum: a.surum,
	aciklama: a.aciklama ?? '',
	lisans: a.lisans ?? '',
	kaynak: a.kaynak ?? '',
	dosyalar,
};

const mevcut = manifest.paketler.findIndex(
	(p) => p.ad === a.ad && p.surum === a.surum
);
if (mevcut >= 0) {
	manifest.paketler[mevcut] = kayit;
	console.log(`Güncellendi: ${a.ad} ${a.surum}`);
} else {
	manifest.paketler.push(kayit);
	console.log(`Eklendi: ${a.ad} ${a.surum}`);
}

writeFileSync(MANIFEST, JSON.stringify(manifest, null, 2) + '\n', 'utf8');
console.log(`Manifest yazıldı: ${MANIFEST}`);
