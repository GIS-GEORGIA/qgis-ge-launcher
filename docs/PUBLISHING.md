# ავტომატური ატვირთვა მაღაზიებში

`v*` თეგის დაფუშვისას GitHub Actions აწყობს ZIP-ს, ქმნის Release-ს, შემდეგ
ZIP-ს ტვირთავს Chrome Web Store-სა და Edge Add-ons-ზე და განხილვაზე აგზავნის.
რომელი მაღაზიის secret-ებიც არ არის შევსებული, ის გამოიტოვება.

**Opera-ს API არ აქვს**, იქ ZIP ხელით იტვირთება.

> გასაღებები ჩასვით მხოლოდ GitHub-ის secret-ებში. არ ჩაწეროთ ფაილში,
> ჩატში ან კომიტში.

Secret-ების გვერდი:
<https://github.com/GIS-GEORGIA/qgis-ge-launcher/settings/secrets/actions>
→ **New repository secret**.

## Chrome (4 secret)

საჭიროა: Google ანგარიშზე ჩართული 2-Step Verification (იგივე ანგარიში,
რომლითაც დანამატი ატვირთეთ).

1. <https://console.cloud.google.com/> → შექმენით ახალი პროექტი.
2. <https://console.cloud.google.com/apis/library/chromewebstore.googleapis.com>
   → **Enable**.
3. **OAuth consent screen** → External → შეავსეთ აპის სახელი და ელფოსტა →
   დაამატეთ თქვენი ანგარიში **Test users**-ში. შემდეგ **Publish app**
   (*In production*): *Testing* რეჟიმში refresh token დაახლოებით 7 დღეში
   უქმდება.
4. **Credentials** → **Create credentials** → **OAuth client ID** → ტიპი
   **Web application** → *Authorized redirect URIs*:
   `https://developers.google.com/oauthplayground`.
   → `CHROME_CLIENT_ID` და `CHROME_CLIENT_SECRET`.
5. <https://developers.google.com/oauthplayground> → ⚙️ →
   **Use your own OAuth credentials** → ჩასვით ორივე. მარცხნივ, ველში
   *Input your own scopes*:
   `https://www.googleapis.com/auth/chromewebstore`
   → **Authorize APIs** → შედით ანგარიშით →
   **Exchange authorization code for tokens** → `CHROME_REFRESH_TOKEN`.
6. [Developer Dashboard](https://chrome.google.com/webstore/devconsole) →
   **Settings** → Publisher ID → `CHROME_PUBLISHER_ID`.

## Edge (3 secret)

1. [Partner Center](https://partner.microsoft.com/dashboard/microsoftedge) →
   **Publish API** → ჩართეთ ახალი ვერსია (**Enable**) →
   **Create API credentials** → `EDGE_CLIENT_ID` და `EDGE_API_KEY`.
2. **Overview** → აირჩიეთ დანამატი → *Extension identity* → Product ID →
   `EDGE_PRODUCT_ID`.

API key-ს ვადა აქვს (თარიღი იმავე გვერდზე ჩანს). ვადის გასვლისას შექმენით
ახალი და განაახლეთ secret.

## გამოშვება

1. აწიეთ `version` `manifest.json`-ში და დააკომიტეთ.
2. ```bash
   git tag v1.2.0
   ```
3. ```bash
   git push origin main v1.2.0
   ```
4. შედეგი ნახეთ **Actions** ტაბში. თუ ერთი მაღაზია ჩავარდა, გასწორების შემდეგ
   **Re-run failed jobs**.

აღწერა და სქრინშოტები API-ით არ იცვლება, ისინი dashboard-ში ხელით
რედაქტირდება.

## Chrome-ის გასაღებების შემოწმება ატვირთვის გარეშე

ოთხივე ცვლადის გარემოში დაყენების შემდეგ:

```bash
python tools/publish.py chrome --check
```
