# QGIS.GE Launcher — სწრაფი ბმულები / Quick Links

ბრაუზერის გაფართოება, რომელიც ერთი დაჭერით გხსნით თქვენს `qgis.ge` საიტებს, GitHub
ორგანიზაციებსა და რეპოებს. სია სრულად რედაქტირებადია, ინტერფეისი ორენოვანია
(ქართული / English), ღია და მუქი თემით.

A browser extension that opens your `qgis.ge` sites, GitHub organisations and repos
in one click. The list is fully editable, the UI is bilingual (Georgian / English),
and it follows your light/dark theme.

მუშაობს ყველა Chromium-ზე დაფუძნებულ ბრაუზერში — Chrome, Edge, Brave, Opera,
Vivaldi, Arc, Yandex. · Works in every Chromium-based browser.

---

## რას აკეთებს · What it does

| | |
|---|---|
| 🔎 | **ძებნა** — დაიწყეთ წერა და სია ფილტრდება სახელით, ბმულით ან საძიებო სიტყვით · type to filter by title, URL or keyword |
| ⌨️ | **კლავიატურა** — `Alt+Shift+G` გახსნის ფანჯარას, ისრები ნავიგაციისთვის, `Enter` გასახსნელად, `Alt+1…9` პირველი ცხრა ბმულისთვის |
| ⭐ | **რჩეულები** — ხშირად გამოყენებული ბმულები ზემოთ · pin what you use most |
| ✏️ | **რედაქტირება** — დაამატეთ, წაშალეთ, გადაალაგეთ ბმულები და ჯგუფები · add, remove and reorder links and groups |
| 🌓 | **თემა** — ღია / მუქი / სისტემის მიხედვით · light / dark / follow system |
| 🔁 | **სინქრონიზაცია** — `chrome.storage.sync`-ით სია მოგყვებათ პროფილზე შესვლისას |
| 🔒 | **პრივატულობა** — არანაირი ქსელური მოთხოვნა, ანალიტიკა ან ნებართვა `storage`-ის გარდა |

## დაყენება · Install

### დაყენების გვერდი · Install page

<https://ext.qgis.ge/> — ქართულად და ინგლისურად,
ნაბიჯ-ნაბიჯ, ყველა Chromium ბრაუზერისთვის.

| მაღაზია | სტატუსი |
|---|---|
| [Microsoft Edge Add-ons](https://microsoftedge.microsoft.com/addons/detail/mehgilbmgbbcgpmfcdgdmemnmnpkfaom) | **LIVE** — v1.0.0, 2026-09-22 |
| [Chrome Web Store](https://chromewebstore.google.com/detail/jgkiimlahompefhiafnopccehdbmcego) | **LIVE** |
| [Opera add-ons](https://addons.opera.com/developer/) | მოდერაციაზე გაგზავნილია, 2026-09-22 |
| [GitHub Releases](https://github.com/GIS-GEORGIA/qgis-ge-launcher/releases/latest) | ხელმისაწვდომია ახლავე |

### ხელით (დეველოპერის რეჟიმი) · Manually (developer mode)

```bash
python tools/build.py
```

ეს შექმნის `dist/qgis-ge-launcher-<version>.zip`-ს. შემდეგ:

1. გახსენით `chrome://extensions` (Edge-ზე `edge://extensions`).
2. ჩართეთ **Developer mode** / **დეველოპერის რეჟიმი**.
3. **Load unpacked** და აირჩიეთ რეპოს ძირეული საქაღალდე (არა `dist/`).

ZIP თავად საჭიროა მხოლოდ მაღაზიაში ასატვირთად.

## საწყისი ბმულები · Default links

| ჯგუფი · Group | ბმულები · Links |
|---|---|
| qgis.ge | [qgis.ge](https://qgis.ge/) · [plugins.qgis.ge](https://plugins.qgis.ge/) · [osdoc.qgis.ge](https://osdoc.qgis.ge/) · [spatial.qgis.ge](https://spatial.qgis.ge/) |
| პროექტები · Projects | [GIS OS DOC (Google Play)](https://play.google.com/store/apps/details?id=com.gisosdoc) · [GIS GEORGIA](https://gis-georgia.github.io/gis-georgia-site/) · [GIS Day](https://github.com/GIS-Edu-Georgia/gis-day) |
| GitHub | [GIS-GEORGIA](https://github.com/GIS-GEORGIA) · [GIS-Edu-Georgia](https://github.com/GIS-Edu-Georgia) · [kapo-Toolkits](https://github.com/kapo-Toolkits) · [Georgian-Cartographers-Association](https://github.com/Georgian-Cartographers-Association) |

ახალი საწყისი ბმულები ჩანს ახალ დაყენებაზე. ვისაც სია უკვე რედაქტირებული აქვს,
თავისი სია რჩება; ახლის მისაღებად options-გვერდზე **Restore defaults** (ეს საკუთარ
ცვლილებებს შლის, ამიტომ ჯერ **Export (JSON)**).

New defaults appear on a fresh install. An edited list is never overwritten; use
**Restore defaults** to get them (export your own list first).

## საჯარო და პირადი ბმულები · Public and private links

`src/defaults.js`-ში მხოლოდ საჯარო ბმულებია,
რადგან სწორედ ეს ჩანს მაღაზიიდან დამყენებელთან.

პირადი ბმულები ცალკე დევს, `private/` საქაღალდეში, რომელიც `.gitignore`-შია და
პაკეტშიც არ ხვდება:

| ფაილი | დანიშნულება |
|---|---|
| `private/links.json` | სრული სია options-გვერდის **Export (JSON)**-ის ფორმატში — დაყენების შემდეგ ერთხელ **Import (JSON)**-ით ჩაიტვირთება და `chrome.storage.sync` სხვა პროფილებზეც გადაიტანს |
| `private/never-publish.txt` | თითო ბმული ხაზზე; `tools/build.py` აგებას შეაჩერებს, თუ რომელიმე მათგანი `src/defaults.js`-ში აღმოჩნდება |

`private/` საქაღალდის გარეშეც (სუფთა clone, CI) შემოწმება უბრალოდ გამოტოვდება და
აგება ნორმალურად გაგრძელდება. დეტალები — `private/README.md`.

`src/defaults.js` deliberately ships only public links, because that
is what someone installing from the store sees. Personal links live in the
git-ignored, never-packaged `private/` folder and are imported once from the
options page; `tools/build.py` fails the build if one ever leaks back into the
defaults.

## პროექტის აგებულება · Layout

```
manifest.json          MV3 manifest — მხოლოდ "storage" ნებართვა
_locales/{en,ka}/      მაღაზიის სახელი და აღწერა
src/
  defaults.js          საწყისი ჯგუფები და ბმულები (მხოლოდ საჯარო)
  store.js             chrome.storage-ის გარსი + მიგრაცია + URL-ის ვალიდაცია
  i18n.js              KA/EN სტრიქონები ინტერფეისისთვის
  popup.html/css/js    ბმულების ფანჯარა
  options.html/css/js  რედაქტორი
  ui.css               საერთო თემა და კომპონენტები
icons/                 16/32/48/128 px
store/                 მაღაზიის ტექსტები და სურათები — არ იფუთება
docs/                  დაყენების გვერდი (GitHub Pages) + ENTERPRISE.md
dev/                   ბრაუზერში გასაშვები ასლები (chrome.* შიმით) — არ იფუთება
private/               პირადი ბმულები — gitignore, არ იფუთება, არ ქვეყნდება
tools/
  build.py             ვალიდაცია + ZIP
  make_icons.py        ხატულების გენერაცია (Pillow)
  make_dev_pages.py    dev/ გვერდების რეგენერაცია src/-იდან
  make_screenshots.py  სქრინშოტები — 1280×800 და Opera-ს 612×408
  publish.py           ატვირთვა Chrome / Edge მაღაზიებში
  make_crx.py          ხელმოწერილი .crx + updates.xml (ცენტრალიზებული დაყენება)
```

## შემუშავება · Development

```bash
python -m http.server 8123
```

შემდეგ გახსენით `http://localhost:8123/dev/popup.html` ან `dev/options.html`.
`dev/chrome-shim.js` ცვლის `chrome.storage`/`chrome.tabs`-ს `localStorage`-ით, ასე რომ
ორივე გვერდი ჩვეულებრივ ჩანართში მუშაობს, გაფართოების დაყენების გარეშე.

`src/*.html`-ის შეცვლის შემდეგ:

```bash
python tools/make_dev_pages.py
```

გამოშვებამდე შემოწმება · Validate before release:

```bash
python tools/build.py --check
```

## გამოშვება · Release

1. აწიეთ `version` `manifest.json`-ში.
2. `git tag v<version> && git push --tags` — GitHub Actions ააწყობს ZIP-ს და მიაბამს release-ს.
3. Chrome-სა და Edge-ზე ZIP ავტომატურად იტვირთება, თუ secret-ები შევსებულია
   (იხ. [`docs/PUBLISHING.md`](docs/PUBLISHING.md)). Opera-ზე, ან secret-ების
   გარეშე, ატვირთეთ ხელით:
   - [Microsoft Edge Add-ons](https://partner.microsoft.com/dashboard/microsoftedge) — უფასო, **მთავარი მაღაზია**
   - [Opera add-ons](https://addons.opera.com/developer/) — უფასო
   - [Chrome Web Store](https://chrome.google.com/webstore/devconsole) — ერთჯერადი $5

`store/LISTING.md`-ში გამზადებულია Partner Center-ის ყველა ველი.

მაღაზიის გარეშე ცენტრალიზებული დაყენებისთვის იხ. **`docs/ENTERPRISE.md`**:
ჯგუფური პოლიტიკა, ხელმოწერილი `.crx` და `updates.xml`, ავტომატური განახლებით.

## ლიცენზია · License

[MIT](LICENSE) © Giorgi Kapanadze / GIS GEORGIA
