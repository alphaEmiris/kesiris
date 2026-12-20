# Changelog

Toutes les évolutions notables du projet **Kesiris** sont documentées dans ce fichier.

## [v0.2] - 2026-12-20 — Routes catalogue + layout full-width

### Routes catalogue & fiches détail (correction des 404)
- **`products`** : ajout de `ProductListView` (`/produits/`), `ProductDetailView` (`/produits/<slug>/`), `products/urls.py` (`app_name = "products"`) et des templates `product_list.html` / `product_detail.html` (filtrage `is_active=True`, `select_related`, pagination 12 par page).
- **`services`** : ajout de `ServiceListView` (`/services/`), `ServiceDetailView` (`/services/<slug>/`), `services/urls.py` (`app_name = "services"`) et des templates `service_list.html` / `service_detail.html`.
- **`brands`** : ajout de `BrandListView` (`/ecosysteme/`), `BrandDetailView` (`/ecosysteme/<slug>/`), `brands/urls.py` (`app_name = "brands"`) et des templates `brand_list.html` / `brand_detail.html` (avec produits et services rattachés à la marque).
- **`kesiris/urls.py`** : branchement de `/produits/`, `/services/` et `/ecosysteme/`.
- **Navigation & Footer (`_header.html`, `_footer.html`, `home.html`)** : remplacement de toutes les URL en dur par les tags Django `{% url 'products:list' %}`, `{% url 'services:list' %}`, `{% url 'brands:list' %}` et leurs vues détail respectives.

### Layout Full-Width (100 % pleine largeur, mobile-first)
- **Conteneur `.container-full`** : largeur `100%` sans `max-width` avec gouttières fluides `padding-inline: clamp(1rem, 4vw, 3rem)`, remplaçant intégralement tous les `.container` Bootstrap dans `base.html`, `home.html`, `_header.html`, `_footer.html` et les templates catalogue.
- **Grilles fluides pleine largeur** : passage des grilles produits, services et marques sur `repeat(auto-fill, minmax(min(100%, 320px), 1fr))` (1 colonne mobile, 3–4 colonnes à 1280px, 5+ colonnes à 1920px+ / 4K), piliers confiance sur `repeat(auto-fit, minmax(min(100%, 260px), 1fr))` et footer 4 colonnes sur `repeat(auto-fit, minmax(min(100%, 220px), 1fr))`.
- **Hero, CTA et sections full-bleed** : suppression des `max-width` sur les conteneurs, grilles, cartes, `.hero-content`, `.section-header`, `.cta-inner` et `.footer-inner`, avec lisibilité conservée à `72ch` uniquement sur les paragraphes longs et espacements verticaux fluides `padding-block: clamp(3rem, 8vw, 6rem)`.

## [0.2.0] - 2026-12-20 — Refonte page d'accueil & Design System

### Refonte de la page d'accueil & Design System (Mobile-First)
- **Design System (`static/css/home.css`)** : création des variables CSS verrouillées dans `:root` (`--color-bg`, `--color-surface`, `--color-accent`, `--color-accent-hover`, `--color-text`, `--color-text-muted`, `--font-sans`, rayons, ombres, transitions) réutilisables sur `compte.kesiris.com` et les autres sous-domaines.
- **Mobile-first strict** : tous les breakpoints utilisent exclusivement `min-width`, avec prise en charge complète de `prefers-reduced-motion`, focus visibles (`:focus-visible`) et contraste WCAG AA.
- **Navbar sticky glassmorphism (`core/templates/core/partials/_header.html`)** : dropdown dynamique *Produits* (`nav_products`), drawer plein écran mobile slide-in et liens SSO vers `https://compte.kesiris.com/login`.
- **Hero cinématographique (`core/templates/core/home.html`)** : dégradé radial sombre, deux blobs lumineux animés en CSS, grille de points, titre `<h1>` animé mot par mot, mockup dashboard CSS pur + halo conic tournant et chevron de scroll.
- **JavaScript natif léger (`static/js/main.js`)** : `initHeaderScroll`, `initMobileMenu`, `initScrollAnimations` (`IntersectionObserver`) et `initParallax` (`requestAnimationFrame`), `< 3 KB` minifié et chargé en `defer`.

### Modèles, Migrations & Contexte
- **`products/models.py` & `products/admin.py`** : ajout de `ProductStatus` et du champ `status` (`available`, `beta`, `coming_soon`).
- **`products/migrations/0002_product_status.py`** : migration sans rupture ajoutant `Product.status` (défaut `available`).
- **`core/context_processors.py` & `core/views.py`** : injection globale de `whatsapp_phone`, `nav_products`, `footer_products`, `footer_services` et `footer_pages`.

### Corrections de bugs
1. **`core/templates/core/base.html`** : correction du chemin statique `static/js/main.js` → `js/main.js` (avec `defer`).
2. **`core/templates/core/partials/_footer.html`** : correction de l'icône LinkedIn (`bi-tiktok` → `bi-linkedin`).
3. **`core/templates/core/base.html`** : ajout de l'espace manquant avant `rel="stylesheet"` sur Google Fonts.
4. **`core/templates/core/home.html`** : formatage du numéro WhatsApp en chiffres uniquement (`whatsapp_phone`) et affichage conditionnel.
5. **`core/templates/core/base.html`** : favicon dynamique depuis `SiteSettings.favicon` avec fallback sur `static/image/favicon.png`.
6. **`static/css/home.css`** : ajout des règles `.site-logo` et `.header-scrolled`.
7. **Encodage UTF-8** : réencodage propre en UTF-8 de `kesiris/settings.py`, `base.html`, `home.html`, `_header.html` et `_footer.html`.
