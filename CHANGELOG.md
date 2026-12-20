# Changelog

Toutes les évolutions notables du projet **Kesiris** sont documentées dans ce fichier.

## [0.2.0] - 2026-12-20

### Refonte de la page d'accueil & Design System (Mobile-First)
- **Design System (`static/css/home.css`)** : création des variables CSS verrouillées dans `:root` (`--color-bg`, `--color-surface`, `--color-accent`, `--color-accent-hover`, `--color-text`, `--color-text-muted`, `--font-sans`, rayons, ombres, transitions) réutilisables sur `compte.kesiris.com` et les autres sous-domaines.
- **Mobile-first strict** : tous les breakpoints utilisent exclusivement `min-width` (`640px`, `768px`, `992px`, `1200px`), avec prise en charge complète de `prefers-reduced-motion`, focus visibles (`:focus-visible`) et contraste WCAG AA.
- **Navbar sticky glassmorphism (`core/templates/core/partials/_header.html`)** :
  - Dropdown dynamique *Produits* alimenté par `nav_products` (`Product.objects.filter(is_active=True)[:5]`).
  - Drawer plein écran mobile avec animation slide-in, fermeture `Escape` et verrouillage du scroll.
  - Liens SSO vers `https://compte.kesiris.com/login` et CTA `/produits/`.
- **Hero cinématographique (`core/templates/core/home.html`)** :
  - Dégradé radial sombre, deux blobs lumineux animés en CSS (`@keyframes float`), grille de points, titre `<h1>` animé mot par mot (`@keyframes fadeUp`), mockup dashboard CSS pur entouré d'un halo conic tournant (`@keyframes spin`) et indicateur de scroll (`@keyframes bounce`).
- **Sections dynamiques** :
  - Grille *Nos Produits* (1/2/3 colonnes) avec badge de statut (*Disponible*, *Bêta*, *Bientôt*) et liens prioritaires vers `website_url` ou `products:detail`.
  - Section *Services & Accompagnement* en layout alterné gauche/droite sur desktop.
  - Section *L'Écosystème* (`featured_brands`).
  - Section *Pourquoi Kesiris* (4 piliers confiance en 1/2/4 colonnes avec entrée en cascade).
  - Bannière CTA finale full-width avec parallaxe légère (`requestAnimationFrame`), lien `https://compte.kesiris.com/signup` et bouton WhatsApp conditionnel.
- **Footer 4 colonnes (`core/templates/core/partials/_footer.html`)** : colonnes dynamiques *Produits*, *Services*, *Entreprise* et *Légal* (`CustomPage` publiées).
- **JavaScript natif léger (`static/js/main.js`)** : refactorisé autour de `initHeaderScroll`, `initMobileMenu`, `initScrollAnimations` (`IntersectionObserver`) et `initParallax` (`requestAnimationFrame`), `< 3 KB` minifié et chargé en `defer`.

### Modèles, Migrations & Contexte
- **`products/models.py` & `products/admin.py`** : ajout de l'énumération `ProductStatus` et du champ `status` (`available`, `beta`, `coming_soon`) exposé en administration.
- **`products/migrations/0002_product_status.py`** : nouvelle migration sans rupture ajoutant `Product.status` (valeur par défaut `available`).
- **`core/context_processors.py` & `core/views.py`** : injection globale de `whatsapp_phone` (chiffres uniquement), `nav_products`, `footer_products`, `footer_services` et `footer_pages` (avec réutilisation des querysets sur la page d'accueil).

### Corrections de bugs
1. **`core/templates/core/base.html`** : correction du chemin statique `static/js/main.js` → `js/main.js` (et ajout de `defer`).
2. **`core/templates/core/partials/_footer.html`** : correction de l'icône LinkedIn (`bi-tiktok` → `bi-linkedin`).
3. **`core/templates/core/base.html`** : ajout de l'espace manquant avant `rel="stylesheet"` sur Google Fonts.
4. **`core/templates/core/home.html`** : formatage du numéro WhatsApp en chiffres uniquement (`whatsapp_phone`) et affichage conditionnel `{% if site_settings and site_settings.phone and whatsapp_phone %}`.
5. **`core/templates/core/base.html`** : favicon dynamique depuis `SiteSettings.favicon` avec fallback sur `static/image/favicon.png`.
6. **`static/css/home.css`** : ajout des règles `.site-logo` (`height: 40px; width: auto; object-fit: contain`) et `.header-scrolled`.
7. **Encodage UTF-8** : réencodage propre en UTF-8 de `kesiris/settings.py`, `base.html`, `home.html`, `_header.html` et `_footer.html` (suppression de tous les `?` corrompus).
