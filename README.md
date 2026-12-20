# Kesiris

Site vitrine et portail web de l'écosystème entrepreneurial **Kesiris**, conçu avec **Django** pour présenter les marques/activités, les services, les produits (SaaS, numériques, physiques, formations) et des pages personnalisées gérées depuis l'administration Django.

---

## Table des matières

- [Aperçu](#aperçu)
- [Stack technique](#stack-technique)
- [Architecture du projet](#architecture-du-projet)
- [Modèles de données](#modèles-de-données)
- [Routes disponibles](#routes-disponibles)
- [Installation en local](#installation-en-local)
- [Variables d'environnement](#variables-denvironnement)
- [Administration et gestion du contenu](#administration-et-gestion-du-contenu)
- [Déploiement (Docker / Coolify)](#déploiement-docker--coolify)
- [État d'avancement et roadmap](#état-davancement-et-roadmap)

---

## Aperçu

L'application repose sur une architecture modulaire Django découpée par domaine métier :

- **Configuration globale du site** (`SiteSettings`) injectée dans tous les templates via un *context processor* (nom, slogan, logo, favicon, coordonnées, réseaux sociaux).
- **Page d'accueil dynamique** présentant la vision de Kesiris ainsi que les **marques/activités**, **services** et **produits** mis en avant (`is_active=True` et `is_featured=True`).
- **Interface d'administration Django** structurée (filtres, recherche, slugs pré-remplis, regroupement par `fieldsets`, ordre d'affichage).
- **Socle CMS** prêt en base de données (`CustomPage`) pour gérer des pages personnalisées (HTML/CSS/JS et métadonnées SEO).
- **Prêt pour la production** : conteneurisation Docker, serveur WSGI Gunicorn, fichiers statiques servis par WhiteNoise, configuration PostgreSQL via `DATABASE_URL` et en-têtes HTTPS compatibles reverse proxy (Coolify).

---

## Stack technique

| Couche | Technologies |
| --- | --- |
| **Backend** | Python 3.12+ (image Docker `python:3.12-slim`), Django 6.1 |
| **Base de données** | SQLite (développement local par défaut), PostgreSQL en production (`psycopg` 3.3.4 + `dj-database-url` 3.1.2) |
| **Frontend** | Templates Django, Bootstrap 5.3.8 (CDN), Bootstrap Icons 1.13.1 (CDN), Google Fonts (`Inter`), CSS/JS personnalisés |
| **Médias & Statiques** | Pillow 12.3.0 (`ImageField`), WhiteNoise 6.12.0 (`CompressedManifestStaticFilesStorage`) |
| **Serveur & Déploiement** | Gunicorn 26.1.0, Docker, compatible Coolify / reverse proxy HTTPS |
| **Localisation** | Langue `fr-fr`, fuseau horaire `Africa/Douala`, devise par défaut `XAF` |

---

## Architecture du projet

```text
kesiris/
├── kesiris/                     # Configuration globale du projet Django
│   ├── settings.py              # Paramètres (env, BDD, sécurité HTTPS, WhiteNoise, médias)
│   ├── urls.py                  # Routage principal (/admin/, core.urls, médias en DEBUG)
│   ├── wsgi.py                  # Point d'entrée WSGI (Gunicorn)
│   └── asgi.py                  # Point d'entrée ASGI
├── core/                        # Socle commun et page d'accueil
│   ├── models.py                # Modèle SiteSettings
│   ├── context_processors.py    # Injection globale de site_settings dans les templates
│   ├── views.py                 # Vue home (marques, services et produits mis en avant)
│   ├── urls.py                  # Route "/" (core:home)
│   ├── admin.py                 # Administration de SiteSettings
│   └── templates/core/
│       ├── base.html            # Layout HTML principal
│       ├── home.html            # Page d'accueil (Hero, Vision, Activités, Services, Produits, CTA)
│       └── partials/
│           ├── _header.html     # Barre de navigation responsive
│           └── _footer.html     # Pied de page (infos entreprise, liens, réseaux sociaux)
├── brands/                      # Catégories et marques / activités de l'écosystème
│   ├── models.py                # Modèles Category et Brand
│   └── admin.py                 # Administration CategoryAdmin et BrandAdmin
├── services/                    # Catalogue des services proposés
│   ├── models.py                # Modèle Service (lié à Category et Brand)
│   └── admin.py                 # Administration ServiceAdmin
├── products/                    # Catalogue des produits (SaaS, numériques, physiques, formations)
│   ├── models.py                # Modèle Product (lié à Category et Brand)
│   └── admin.py                 # Administration ProductAdmin
├── pages/                       # Pages personnalisées (CMS)
│   ├── models.py                # Modèle CustomPage (HTML, CSS, JS, SEO)
│   └── admin.py                 # Administration CustomPageAdmin
├── static/                      # Ressources statiques sources
│   ├── css/
│   │   ├── style.css            # Point d'entrée secondaire (importe home.css)
│   │   └── home.css             # Design system (:root) et styles mobile-first (min-width)
│   ├── js/
│   │   └── main.js              # Header scroll, drawer mobile, IntersectionObserver, parallaxe (< 3 KB minifié)
│   └── image/
│       ├── favicon.png
│       └── logo_kesiris_llc.png
├── CHANGELOG.md                 # Journal des évolutions
├── Dockerfile                   # Image de production (Python 3.12-slim + Gunicorn)
├── requirements.txt             # Dépendances Python
└── manage.py                    # Utilitaire CLI Django
```

---

## Modèles de données

```mermaid
erDiagram
    Category ||--o{ Brand : "catégorise"
    Category ||--o{ Service : "catégorise"
    Category ||--o{ Product : "catégorise"
    Brand ||--o{ Service : "propose"
    Brand ||--o{ Product : "édite"

    SiteSettings {
        string company_name
        string tagline
        text description
        image logo
        image favicon
        string email
        string phone
        string address
        url social_links
    }

    Category {
        string name
        slug slug
        string icon
        boolean is_active
        int order
    }

    Brand {
        string name
        slug slug
        string tagline
        image logo
        image cover_image
        url website_url
        boolean is_active
        boolean is_featured
        int order
    }

    Service {
        string name
        slug slug
        string price_text
        string cta_text
        url cta_url
        boolean is_active
        boolean is_featured
        int order
    }

    Product {
        string name
        slug slug
        string product_type
        string status
        decimal price
        string currency
        url website_url
        string cta_text
        url cta_url
        boolean is_active
        boolean is_featured
        int order
    }

    CustomPage {
        string title
        slug slug
        string meta_title
        text meta_description
        text html_content
        text css_content
        text js_content
        boolean is_published
    }
```

### Résumé par application

- **`core.SiteSettings`** : identité de l'entreprise (`company_name`, `tagline`, `description`, `logo`, `favicon`), coordonnées (`email`, `phone`, `address`) et réseaux sociaux (`facebook`, `instagram`, `youtube`, `linkedin`, `twitter`).
- **`brands.Category`** : catégories transversales utilisées par les marques, services et produits, avec icône Bootstrap (`bi bi-...`) et ordre d'affichage.
- **`brands.Brand`** : entreprises, marques ou initiatives de l'écosystème Kesiris (`logo`, `cover_image`, `icon`, `website_url`, `is_active`, `is_featured`, `order`).
- **`services.Service`** : prestations rattachées à une catégorie et/ou une marque (`price_text`, `icon`, `image`, `cta_text`, `cta_url`).
- **`products.Product`** : solutions rattachées à une catégorie et/ou une marque, typées via `ProductType` (`saas`, `digital`, `physical`, `training`, `other`), dotées d'un statut de disponibilité `ProductStatus` (`available` / *Disponible*, `beta` / *Bêta*, `coming_soon` / *Bientôt* — ajouté par la migration `products/migrations/0002_product_status.py`), d'un tarif (`price`, `currency` par défaut `XAF`) et de liens CTA.
- **`pages.CustomPage`** : pages libres composées de `html_content`, `css_content`, `js_content`, métadonnées SEO (`meta_title`, `meta_description`) et statut `is_published`.

---

## Routes disponibles

| URL | Nom | Description |
| --- | --- | --- |
| `/` | `core:home` | Page d'accueil publique (full-bleed) affichant les marques, services et produits mis en avant. |
| `/produits/` | `products:list` | Catalogue paginé des produits actifs. |
| `/produits/<slug>/` | `products:detail` | Fiche détaillée d'un produit actif (404 si inactif). |
| `/services/` | `services:list` | Catalogue paginé des services actifs. |
| `/services/<slug>/` | `services:detail` | Fiche détaillée d'un service actif (404 si inactif). |
| `/ecosysteme/` | `brands:list` | Catalogue paginé des marques et activités actives. |
| `/ecosysteme/<slug>/` | `brands:detail` | Fiche détaillée d'une marque active avec ses produits et services. |
| `/admin/` | `admin:index` | Interface d'administration Django. |
| `/media/...` | — | Fichiers médias uploadés (servis automatiquement par Django uniquement lorsque `DEBUG=True`). |

---

## Installation en local

### Prérequis

- Python **3.12+**
- `pip` et `venv`
- Git

### 1. Cloner le dépôt

```bash
git clone https://github.com/alphaEmiris/kesiris.git
cd kesiris
```

### 2. Créer et activer un environnement virtuel

**Windows (PowerShell) :**

```powershell
python -m venv ..\projet_kesiris_venv
..\projet_kesiris_venv\Scripts\Activate.ps1
```

**Linux / macOS :**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 4. Configurer les variables d'environnement locales

Par défaut, `DEBUG` vaut `False` dans `kesiris/settings.py`. Pour développer en local (et activer le service des fichiers statiques et médias sans `collectstatic`), définissez `DEBUG=True` dans votre session :

**Windows (PowerShell) :**

```powershell
$env:DEBUG = "True"
$env:ALLOWED_HOSTS = "127.0.0.1,localhost"
```

**Linux / macOS :**

```bash
export DEBUG=True
export ALLOWED_HOSTS=127.0.0.1,localhost
```

### 5. Appliquer les migrations et créer un administrateur

```bash
python manage.py migrate
python manage.py createsuperuser
```

### 6. Lancer le serveur de développement

```bash
python manage.py runserver
```

L'application est alors accessible sur :
- Site public : `http://127.0.0.1:8000/`
- Administration : `http://127.0.0.1:8000/admin/`

---

## Variables d'environnement

Toutes les options sensibles et spécifiques à l'environnement sont lues depuis `os.environ` dans `kesiris/settings.py` :

| Variable | Obligatoire en prod | Valeur par défaut | Description |
| --- | :---: | --- | --- |
| `SECRET_KEY` | Oui | `django-insecure-dev-key-change-in-production` | Clé secrète cryptographique Django. À remplacer impérativement en production. |
| `DEBUG` | Non | `False` | Active le mode debug (`True` en local, `False` en production). |
| `ALLOWED_HOSTS` | Oui | `127.0.0.1,localhost` | Liste de domaines autorisés séparés par des virgules (ex. `kesiris.com,www.kesiris.com`). |
| `CSRF_TRUSTED_ORIGINS` | Oui | `http://127.0.0.1,http://localhost` | Origines autorisées pour CSRF avec schéma (ex. `https://kesiris.com`). |
| `DATABASE_URL` | Recommandé | *(SQLite local `db.sqlite3`)* | URL de connexion PostgreSQL parsée par `dj-database-url` (ex. `postgres://user:pass@host:5432/dbname`). |
| `SECURE_SSL_REDIRECT` | Recommandé | `False` | Force la redirection HTTP vers HTTPS derrière le reverse proxy. |
| `SESSION_COOKIE_SECURE` | Recommandé | `False` | Restreint le cookie de session aux connexions HTTPS. |
| `CSRF_COOKIE_SECURE` | Recommandé | `False` | Restreint le cookie CSRF aux connexions HTTPS. |

> **Note sur les e-mails** : `EMAIL_BACKEND` bascule automatiquement sur `console.EmailBackend` lorsque `DEBUG=True` et sur `smtp.EmailBackend` lorsque `DEBUG=False` (les paramètres SMTP `EMAIL_HOST`, `EMAIL_PORT`, etc. restent à ajouter selon le fournisseur choisi).

---

## Administration et gestion du contenu

Une fois connecté sur `/admin/` :

1. **Configuration du site (`Core > Configuration du site`)** : créez une entrée unique renseignant le nom, le logo, l'adresse, l'e-mail, le téléphone (utilisé notamment pour le lien WhatsApp de la section contact) et les liens sociaux.
2. **Catégories (`Brands > Categories`)** : créez vos secteurs/catégories avec leurs classes Bootstrap Icons (ex. `bi bi-cpu`).
3. **Marques / Activités, Services et Produits** : pour apparaître sur la page d'accueil, chaque élément doit avoir les cases **`Active` (`is_active`)** et **`Afficher sur l'accueil` (`is_featured`)** cochées. L'ordre d'affichage suit le champ `order`, puis `name`.
4. **Pages personnalisées (`Pages > Pages personnalisees`)** : le modèle est prêt en administration ; les vues publiques correspondantes sont à raccorder (voir la roadmap).

---

## Déploiement (Docker / Coolify)

Le dépôt inclut un `Dockerfile` prêt à l'emploi basé sur `python:3.12-slim` :

- Installe `gcc` et `libpq-dev` pour `psycopg`
- Installe les dépendances de `requirements.txt`
- Exécute `python manage.py collectstatic --noinput` au build (WhiteNoise)
- Expose le port `8000` et démarre **Gunicorn** (3 workers, timeout 120s)

### Construction et exécution locale avec Docker

```bash
docker build -t kesiris:latest .

docker run -d \
  --name kesiris \
  -p 8000:8000 \
  -e SECRET_KEY="votre-cle-secrete-robuste" \
  -e DEBUG="False" \
  -e ALLOWED_HOSTS="kesiris.com,www.kesiris.com" \
  -e CSRF_TRUSTED_ORIGINS="https://kesiris.com,https://www.kesiris.com" \
  -e DATABASE_URL="postgres://user:password@host:5432/kesiris" \
  -e SECURE_SSL_REDIRECT="True" \
  -e SESSION_COOKIE_SECURE="True" \
  -e CSRF_COOKIE_SECURE="True" \
  kesiris:latest
```

### Étapes post-déploiement

Pensez à exécuter les migrations dans le conteneur (ou en commande de pré-démarrage Coolify) :

```bash
docker exec kesiris python manage.py migrate
docker exec -it kesiris python manage.py createsuperuser
```

> **Stockage des fichiers médias en production** : les images uploadées depuis l'administration sont enregistrées dans `MEDIA_ROOT` (`/app/media`). En production (`DEBUG=False`), prévoyez un volume persistant ainsi qu'un service dédié aux médias (reverse proxy Nginx/Caddy ou stockage objet type S3/Cloudflare R2).

---

## État d'avancement et roadmap

### En place
- Architecture modulaire 5 applications (`core`, `brands`, `services`, `products`, `pages`) et migrations (`products.0002_product_status`).
- Administration Django complète pour l'ensemble des modèles.
- Page d'accueil et pages catalogue/détail (`products`, `services`, `brands`) en layout full-width mobile-first.
- Configuration Docker + Gunicorn + WhiteNoise + PostgreSQL pour déploiement cloud/Coolify.

### Évolutions prévues
- [x] Vues et pages de détail / catalogue pour `brands`, `services` et `products`.
- [ ] Vue et routage dynamique des pages personnalisées (`pages.CustomPage`) avec gestion sécurisée du rendu.
- [ ] Pages légales (Confidentialité, Conditions) et formulaire de contact connecté à la configuration SMTP.
- [ ] Suite de tests automatisés (`tests.py`) pour les modèles, vues et context processors.
