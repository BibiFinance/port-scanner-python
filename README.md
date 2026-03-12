# Python Port Scanner

Teaching python port scanner exercice

## Getting started

- Clone the repo
- Create the virtual environement with `python3 -m venv venv`
- Activate the `venv` with `source venv/bin/activate`
- Install dependencies with `pip install -r requirements.txt`
- Run the app with `flask --app src run --debug`

---

## 🛠 Modern Tooling (TP 5)

Ce projet a été mis à jour avec des outils de développement modernes pour garantir la qualité du code et faciliter la gestion des dépendances.

### 📦 Gestion des dépendances avec `uv`
Nous utilisons désormais [uv](https://docs.astral.sh/uv/) pour une gestion plus rapide et sécurisée.
- **Tout installer** : `uv sync`
- **Ajouter un paquet** : `uv add <nom>`
- **Ajouter un outil de dev** : `uv add <nom> --dev`

### ⚡ Command Runner (`just` ou `make`)
Pour éviter de taper des commandes complexes, utilisez le `justfile` (ou le `Makefile`) :
- **Lancer l'app** : `just run` (ou `make run`)
- **Nettoyer le projet** : `just clean`
- **Installer les outils de dev** : `just install-dev`

### 🛡️ Qualité & Validation du code
Le projet intègre des outils d'analyse statique :
- **Linter & Formatter** : `uv run ruff check .` (détecte les erreurs de style et imports inutilisés).
- **Type Checker** : `uv run ty check` (vérifie la cohérence des types avant l'exécution).

---

### ✅ Pourquoi ces changements ?
Le passage au fichier `pyproject.toml` et à `uv` permet de résoudre les limites de `pip` :
1. **Reproductibilité** : Le fichier `uv.lock` garantit que tous les développeurs utilisent exactement les mêmes versions.
2. **Sécurité** : Chaque paquet est vérifié par un hash cryptographique.
3. **Performance** : Installation et synchronisation jusqu'à 10x plus rapides.