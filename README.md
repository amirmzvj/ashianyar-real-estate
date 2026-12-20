# 🏠 AshianYar — Real-Estate Platform

### آشیان‌یار · پلتفرم املاک فارسی (راست‌چین)

[![CI](https://github.com/amirmzvj/ashianyar-real-estate/actions/workflows/ci.yml/badge.svg)](https://github.com/amirmzvj/ashianyar-real-estate/actions/workflows/ci.yml)
![Django](https://img.shields.io/badge/Django-5.x-092E20?logo=django&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
[![Live Demo](https://img.shields.io/badge/Live-Demo-brightgreen)](https://amirmzvj.github.io/ashianyar-real-estate/)


> ## 🌐 [**Open the live website →**](https://amirmzvj.github.io/ashianyar-real-estate/)
>
> 💻 Source code: https://github.com/amirmzvj/ashianyar-real-estate

A modern blue/white Persian RTL real-estate (proptech) platform, built twice in one repo: a self-contained **HTML / CSS / JavaScript** live version and a full **Django** backend with listing/agent models, a mortgage JSON API, admin panel and tests. Built by **Amir Mahdi Zeynali**.

> **Honest note:** this is a portfolio demo project. The listings, agents and data are fictional.

## Features

| Area | What it does |
|---|---|
| 🏘️ Listings | 12 listings across 4 cities with detail view and viewing requests |
| 🔎 Search & filters | Keyword search plus city / type / price / rooms filters |
| ❤️ Favorites | Save favorite listings on a separate favorites page |
| 📝 Submit a listing | Separate submit-listing page with full validation (incl. Iranian mobile); new listings appear in the grid immediately and persist in the browser |
| 🧮 Mortgage calculator | Separate calculator page — live monthly payment, total interest and total repayment (Django JSON API in the backend version) |
| 👥 Agents | Agent profiles section and animated platform stats |
| 🛠️ Admin | Django admin for listings and agents |
| 📱 Design | Fully responsive Persian RTL layout, SEO/OpenGraph meta, ARIA basics, no external images |

## Pages & routes

**Static live version** (single-page, hash routing):

| Page | Route |
|---|---|
| Home / listings | [`/`](https://amirmzvj.github.io/ashianyar-real-estate/) |
| Submit a listing | [`/#submit-listing`](https://amirmzvj.github.io/ashianyar-real-estate/#submit-listing) |
| Mortgage calculator | [`/#mortgage-calculator`](https://amirmzvj.github.io/ashianyar-real-estate/#mortgage-calculator) |

**Django version:**

| Page | Route |
|---|---|
| Listing list | `/` |
| Listing detail | `/listing/<id>/` |
| Favorites | `/favorites/` |
| Submit a listing | `/submit/` |
| Mortgage calculator | `/calculator/` |
| Mortgage API (JSON) | `/api/mortgage/` |
| Admin | `/admin/` |

## Architecture

| Version | Where | Stack | Purpose |
|---|---|---|---|
| Static live site | `index.html` (repo root) | HTML5 · CSS3 · vanilla JavaScript | Public demo on GitHub Pages, zero dependencies; user listings persist in `localStorage` |
| Django backend | `django/` | Django 5 · Python · SQLite · Django templates | Runnable full-stack version: `Listing` / `Agent` models, validated submit form, favorites, mortgage JSON API, migrations, seed command, admin, tests |

Both versions share the same visual design and feature set; the Django version persists listings in a database.

## Tech stack

Django 5 · Python 3.12 · HTML5 · CSS3 · JavaScript · SQLite · GitHub Pages · GitHub Actions

## Quick start

### Static live version (HTML / CSS / JavaScript)

No build step and no dependencies — open `index.html` in a browser, or serve it:

```bash
python -m http.server 8000
# then open http://127.0.0.1:8000/
```

### Django version (full backend)

```bash
cd django
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo       # seeds 4 agents + 12 listings (idempotent)
python manage.py runserver
```

Open http://127.0.0.1:8000/ — admin panel at `/admin/` after `python manage.py createsuperuser`.

### Tests

```bash
cd django
python manage.py test
```


**10 Django tests** cover listings, filters, favorites, submit-listing validation, the calculator and its API — all passing, and run in CI on every push.

## Project structure

```
.
├── index.html                  # static live site (GitHub Pages)
├── README.md
├── LICENSE                     # MIT
├── .gitignore
└── django/
    ├── manage.py
    ├── requirements.txt        # Django>=5,<6
    ├── config/                 # settings, urls, wsgi/asgi
    ├── templates/base.html
    └── real_estate/
        ├── models.py           # Listing, Agent
        ├── views.py / urls.py / forms.py
        ├── admin.py
        ├── templates/real_estate/  # list, detail, favorites, submit, calculator
        ├── static/real_estate/     # css + js
        ├── management/commands/seed_demo.py
        ├── migrations/
        └── tests.py            # 10 tests
```

## Author

**Amir Mahdi Zeynali** — AI & Computer Vision Developer · Tabriz, Iran

[GitHub](https://github.com/amirmzvj) · [LinkedIn](https://www.linkedin.com/in/amir-mahdi-zeynali) · [ML Portfolio](https://github.com/amirmzvj/amir-mahdi-zeynali-machine-learning-portfolio-)

## License

MIT — see [LICENSE](LICENSE).
