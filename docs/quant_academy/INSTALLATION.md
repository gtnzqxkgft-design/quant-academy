# Quant Academy : installation

Ce guide part de zéro : obtenir le dépôt, préparer Python, lancer l'app sur ton ordinateur, faire les labs de programmation
et les notebooks de projet. Chaque commande se tape dans un terminal, depuis le dossier du dépôt (celui qui contient le
dossier `academy`), sauf indication contraire. Elles sont écrites pour Linux et macOS ; sous Windows, passe par WSL, car
plusieurs scripts appellent `python3`.

Pour seulement suivre les cours, tu n'as rien à installer : l'app publiée s'ouvre dans un navigateur.

1. Ce qu'il te faut
2. Obtenir le dépôt et préparer Python
3. Lancer l'app
4. Les labs, à la main
5. La première version de l'app : progression, code d'accès, fuseau horaire
6. Les notebooks de projet et les données non publiées
7. Sauvegarder, puis effacer la progression de la première version
8. Lancer les tests
9. Dépannage

---

## 1. Ce qu'il te faut

- **Python 3.11 ou plus récent** : `python3 --version`.
- **Node 22**, pour l'app : `node --version`.
- **Git**, ou le bouton « Code » puis « Download ZIP » de la page GitHub du dépôt.
- Un éditeur de texte pour les labs, par exemple VS Code avec l'extension « Python ».

## 2. Obtenir le dépôt et préparer Python

```bash
git clone https://github.com/gtnzqxkgft-design/quant-academy.git
cd quant-academy
```

Un environnement virtuel (« venv ») est un dossier qui contient un Python et des bibliothèques réservés au projet. Crée-le
une fois :

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

L'app et ses cours se fabriquent sans ces bibliothèques. Elles servent à vérifier les cours, aux tests et à la première
version de l'app.

**À chaque nouveau terminal**, réactive l'environnement avec `source .venv/bin/activate` : le début de la ligne affiche
alors `(.venv)`, et `python` désigne le Python du projet.

`python -m academy doctor` dit ce qui est installé et ce qui manque. Une ligne `[ATTENTION]` n'empêche rien ; une ligne
`[ERREUR]` est à corriger.

## 3. Lancer l'app

```bash
npm ci --prefix app
npm run content --prefix app
npm run dev --prefix app
```

Puis ouvre <http://localhost:5173>. La deuxième commande transforme les cours de `academy/content/` en fichiers pour l'app :
relance-la après chaque changement d'un cours. Pour arrêter l'app : Ctrl+C dans le terminal.

Ta progression reste dans ton navigateur. L'écran « Moi » permet de l'exporter dans un fichier. Il n'y a pas de compte en
ligne tant que tu n'as pas branché ton propre service : la marche à suivre est dans le [README](../../README.md).

## 4. Les labs, à la main

Les labs sont les exercices où tu écris du vrai code. L'app ne l'exécute jamais : tu le fais toi-même, dans ton terminal.
Exemple avec le premier lab.

1. Voir les labs d'un module :

   ```bash
   python -m academy lab list INFO-101
   ```

2. Récupérer le fichier de départ :

   ```bash
   python -m academy lab start INFO-101.C1.L01
   ```

   La commande crée `travail/INFO-101.C1.L01.py` et affiche l'énoncé. Relancée, elle ne remplace jamais ton travail. Si le
   lab a des données, elle les copie dans `travail/donnees/`.

3. Écrire ton code dans ce fichier, à la place des `...`. N'utilise pas `input()` : un lab ne lit pas le clavier.

4. L'exécuter toi-même, **depuis le dossier `travail`** : c'est de là qu'un lab trouve ses fichiers `donnees/…`.

   ```bash
   cd travail
   python INFO-101.C1.L01.py
   cd ..
   ```

5. Le faire vérifier :

   ```bash
   python -m academy lab check INFO-101.C1.L01
   ```

   La commande donne le nombre de tests réussis et le message de chaque test en échec, enregistre l'essai, puis affiche un
   reçu (une ligne qui commence par `QA2.`), à coller dans l'écran « Coding Lab » de la première version si elle ne partage
   pas ta progression.

## 5. La première version de l'app : progression, code d'accès, fuseau horaire

La première version (`quant_academy.py`, `academy/ui/`) reste utile pour les examens complets et les labs. Elle marche avec
Streamlit :

```bash
QA_LOCAL_DURABLE=1 streamlit run quant_academy.py
```

Puis ouvre <http://localhost:8501>.

**Où va ta progression.** Dans `academy/data/progress.db`, un fichier local que Git ignore. Les quiz et les examens ne
s'ouvrent que si l'enregistrement est durable : `QA_LOCAL_DURABLE=1` déclare que le disque de ton ordinateur l'est. Sans ce
réglage, les cours et les exercices restent ouverts et un bandeau dit pourquoi le reste est fermé. Tu peux écrire la ligne
`QA_LOCAL_DURABLE=1` une fois pour toutes dans un fichier `.env` à la racine du dépôt ; ce fichier n'est jamais envoyé sur
GitHub.

**Les réglages**, dans `.env` ou dans les secrets de Streamlit Cloud :

| Réglage | Rôle |
|---|---|
| `QA_LOCAL_DURABLE=1` | déclare durable le fichier local ; seulement sur ton ordinateur |
| `QA_PASSCODE` | code d'accès demandé à l'ouverture ; obligatoire avec Supabase, sinon lecture seule |
| `SUPABASE_URL`, `SUPABASE_KEY` | facultatifs : garder la même progression sur plusieurs ordinateurs |
| `QA_TZ` | ton fuseau horaire, par exemple `America/Montreal` ; `Europe/Paris` par défaut |

**Avec Supabase** (facultatif) : crée un projet, colle `academy/store/schema.sql` dans son « SQL Editor », puis Run.
`SUPABASE_KEY` est la clé **secrète** du projet : elle ouvre toute la base. Elle ne va que dans `.env` ou dans les secrets du
serveur, jamais dans le code ni dans une page web. Vérifie ensuite avec `python -m academy doctor`.

**Le fuseau horaire.** Il sert à savoir quel jour on est pour ton planning. Il lui faut une base des fuseaux : Linux et macOS
en ont une ; sinon, `python -m pip install tzdata`. Sans elle, ou avec un nom inconnu, les jours sont comptés en UTC et
l'app le signale.

## 6. Les notebooks de projet et les données non publiées

Les notebooks de projet demandent trois bibliothèques de plus, et le cours de l'ETF SPY jour par jour, que le dépôt n'a pas
le droit de redistribuer. Une commande le télécharge pour ton usage personnel :

```bash
python -m pip install notebook pandas matplotlib yfinance
python -m academy.tools.donnees
```

Elle écrit `spy_2025.csv` et `sp500_2007_2013.csv` dans `academy/content/data/` (le lab `INFO-101.C4.L02` lit aussi le premier), et n'écrit rien
si les nombres téléchargés ne correspondent pas aux cours de fin d'année du dépôt. Ne publie pas ces deux fichiers.

Travaille ensuite sur une copie, hors du dépôt. Exemple avec `PRJ-M01` :

```bash
mkdir -p ~/quant-academy-projets/PRJ-M01
cp academy/content/projets/PRJ-M01/depart.ipynb academy/content/data/spy_2025.csv ~/quant-academy-projets/PRJ-M01/
cd ~/quant-academy-projets/PRJ-M01
jupyter notebook
```

Jupyter s'ouvre dans le navigateur. Pour l'arrêter : Ctrl+C dans le terminal.

## 7. Sauvegarder, puis effacer la progression de la première version

```bash
python -m academy export sauvegarde.json    # tout, dans un fichier ; un fichier existant n'est jamais remplacé
python -m academy import sauvegarde.json    # réunit avec ce qui est là ; ne supprime rien
```

Il n'y a pas de remise à zéro dans l'application, volontairement : l'historique des évaluations rend les reprises honnêtes.
Pour tout effacer quand même :

1. exporte une copie, puis arrête l'application partout ;
2. avec Supabase, dans « SQL Editor » : `delete from public.academy_events where user_id = 'default';` ;
3. sur chaque ordinateur, supprime `academy/data/progress.db`.

Fais les trois : un seul journal oublié renvoie tout au moment de la synchronisation suivante.

## 8. Lancer les tests

```bash
python -m academy lint                                  # les cours : 0 erreur attendue
python -m pytest tests/academy -q -p no:cacheprovider   # le code Python
npm run test:grading --prefix app                       # une fois : prépare les cas de référence du correcteur
npm test --prefix app                                   # l'app
```

## 9. Dépannage

| Symptôme | Cause probable | Solution |
|---|---|---|
| `No module named academy` | terminal hors du dossier du dépôt | `cd` vers le dossier qui contient `academy` |
| `No module named streamlit`, `pandas` ou `pytest` | environnement non activé, ou paquets non installés | section 2 |
| L'app s'ouvre sans aucun cours | `npm run content` pas encore lancé | section 3 |
| « Stockage non durable », quiz fermés dans la première version | `QA_LOCAL_DURABLE` absent | section 5 |
| « Lecture seule » dans la première version | Supabase configuré sans `QA_PASSCODE` | section 5 |
| Un lab ou un projet dit que `spy_2025.csv` manque | donnée non publiée | section 6 |
| `export` : « Le fichier … existe déjà » | un export ne remplace jamais un fichier | choisis un autre nom |
