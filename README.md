# Phone Fix Vukovar - Službena Web Stranica

![Phone Fix Vukovar](logo.jpg)

Moderan website za Phone Fix Vukovar servis - servis, prodaja i otkup mobitela, laptopa, računala, igraćih konzola i električnih romobila.

## Live URL

Website je dostupan na: **https://perla236.github.io/phone-fix-vukovar/**



### Problem
Njuskalo.hr nema javni API za vanjske developere. Zato koristimo **web scraping** tehniku.

### Rješenje: Playwright + GitHub Actions

1. **GitHub Actions** pokreće Python skriptu svaki dan u 8:00 UTC
2. **Playwright** se prijavljuje na Njuskalo kao pravi korisnik
3. Skripta skida popis svih oglasa iz Phone Fix trgovine
4. Automatski se generira novi `products.js` fajl
5. GitHub Commit + Push ažurira website

### Tok Podataka

```
GitHub Actions (8:00 UTC)
    ↓
scrape_products.py (Playwright)
    ↓
Dohvati oglase sa Njuskala
    ↓
Generiraj products.js
    ↓
Git Commit + Push
    ↓
GitHub Pages → Website uživo
```

## Kako Postaviti Vlastiti Website

### 1. Fork ili Clone Repozitorija

```bash
# Kloniraj na svoje računalo
git clone https://github.com/perla236/phone-fix-vukovar.git
cd phone-fix-vukovar
```

### 2. Kreiraj GitHub Repository

1. Idi na [GitHub](https://github.com/new)
2. Kreiraj novi repository (npr. `phone-fix-vukovar`)
3. Pushuj kod:

```bash
cd phone-fix-vukovar
git remote set-url origin https://github.com/TVOJE_USERNAME/phone-fix-vukovar.git
git push -u origin main
```

### 3. Omogući GitHub Pages

1. U repozitoriju idi na **Settings**
2. Klikni **Pages** u lijevom meniju
3. Pod **Source** odaberi:
   - Branch: `main`
   - Folder: `/ (root)`
4. Klikni **Save**
5. Pričekaj 1-2 minute da se aktivira

### 4. Gotovo! 

Website je sada dostupan na:
```
https://TUJE_USERNAME.github.io/phone-fix-vukovar/
```

## ⚙️ Prilagodba

### Promijeni Perla Link

U `index.html`, linija ~1500:
```html
<a href="https://github.com/perla236" id="perlaLink" target="_blank">Perla</a>
```

### Promijeni Kontakt Informacije

U `index.html`, sekcija `<section class="contact-section">`:
- Adresa
- Telefon
- Radno vrijeme
- Instagram/Facebook linkovi

### Dodaj Slike Proizvoda

1. Stavi slike u folder `/images/`
2. U `products.js` dodaj putanju:
```javascript
{
    name: "APPLE IPHONE 14...",
    image: "images/iphone14.jpg",  // Dodaj ovu liniju
    link: "https://..."
}
```

### Promijeni Boje

U `index.html`, sekcija `<style>` na vrhu:
```css
:root {
    --primary: #3b82f6;        /* Glavna boja */
    --accent: #10b981;         /* Akcent boja */
    --gradient-primary: linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%);
}
```

## 🔧 Održavanje

### Ručno Pokretanje Ažuriranja

1. Idi na GitHub repozitorij
2. Klikni karticu **Actions**
3. Odaberi **Update Products**
4. Klikni **Run workflow**

### Promijeni Raspored Ažuriranja

U `.github/workflows/update-products.yml`:
```yaml
on:
  schedule:
    # Svaki dan u 8:00 UTC
    - cron: '0 8 * * *'
```

Za tjedno ažuriranje:
```yaml
- cron: '0 8 * * 1'  # Svaki ponedjeljak u 8:00 UTC
```

### Promijeni Njuskalo URL

Ako se promijeni URL trgovine, ažuriraj `scrape_products.py`:
```python
STORE_URL = "https://www.njuskalo.hr/trgovina/Phone_Fix_Vukovar"
```

## Deploy na Drugi Hosting

### Netlify (Preporučeno)

1. Idi na [Netlify](https://netlify.com)
2. Registriraj se (možeš koristiti GitHub)
3. Klikni **Add new site** → **Import an existing project**
4. Odaberi GitHub repozitorij
5. Build settings ostavi prazne (samo HTML/CSS/JS)
6. Klikni **Deploy**

Website će biti na: `https://NEKI-NAME.netlify.app`

### Vercel

1. Idi na [Vercel](https://vercel.com)
2. Registriraj se s GitHubom
3. Importiraj repozitorij
4. Framework Preset: **Other**
5. Deploy!

### Napomena za Druge Hosting Providere

Za statičke website-e (HTML/CSS/JS bez backend-a):
1. Sve fajlove (osim `.github/` i `scrape_products.py`) stavi u folder
2. Uploadaj na hosting
3. Website je spreman!


### Website se ne prikazuje

1. Provjeri da je GitHub Pages uključen (Settings → Pages)
2. Provjeri da je branch `main` odabran
3. Pričekaj 2-5 minuta nakon uključivanja

### Akcija ne radi

1. Idi na **Actions** tab
2. Klikni na neuspjeli workflow
3. Pročitaj error log
4. Najčešći problem: treba ponovno instalirati Playwright

### Playwright Greške

Ako skripta ne radi, možda je Njuskalo promijenio strukturu stranice. Treba ažurirati selektore u `scrape_products.py`.

## 📧 Podrška

Za pitanja oko website-a ili GitHub-a, slobodno se javi!

## 📄 Licenca

Ova stranica je napravljena za Phone Fix Vukovar.
Sadržaj i dizajn su vlasništvo Phone Fix Vukovar.

---

**Perla**
