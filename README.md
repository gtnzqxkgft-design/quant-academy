# Quant Academy

Une app gratuite pour apprendre les maths, la finance, l'intelligence artificielle, la programmation, la physique et le chinois, du lycée vers le master, une carte à la fois.

**[Ouvrir l'app](https://quant-academy-six.vercel.app)** : rien à installer, pas de compte à créer.

![L'accueil : la leçon en cours, les révisions du jour, les erreurs à corriger et les matières](docs/quant_academy/images/accueil.png)

On n'y lit pas un manuel : on essaie, on se trompe, on manipule une figure, puis on recommence plus tard. Chaque réponse est corrigée tout de suite, avec la raison de l'erreur. Les notions reviennent en révision au bon moment.

| Une leçon | Le moteur sur un PDF | Le carnet |
|---|---|---|
| ![Une corde à déplacer pour trouver la pente de la tangente](docs/quant_academy/images/lecon.png) | ![Une question posée à un PDF : la phrase citée, sa page et les étapes du moteur](docs/quant_academy/images/studio.png) | ![Le carnet : chaque erreur avec la réponse donnée et l'explication](docs/quant_academy/images/carnet.png) |

## Ce qu'il y a dedans

- des leçons en cartes : prédire, manipuler, s'exercer, puis un quiz avec des valeurs qui changent ;
- un carnet qui garde chaque erreur avec la réponse donnée, l'explique, et la repose jusqu'à deux réussites de suite, dont une un autre jour ;
- des parcours (intelligence artificielle, préparer un master de finance, quant, crédit aux entreprises, trésorerie et marchés, négoce, banque et hedge funds) ou tout le programme ; d'autres sont en préparation ;
- Python, NumPy, pandas, SQL, un terminal et Git, exécutés dans le navigateur ;
- un cours de chinois pour débutant, avec des mots dits par de vraies personnes, et des phrases en voix de synthèse ;
- une app qui s'installe sur le téléphone et marche sans réseau ;
- une progression gardée sur ton appareil, que tu peux exporter dans un fichier et importer ailleurs.

Les cours s'écrivent encore : le programme complet est visible dans l'app, et les chapitres pas encore rédigés y sont signalés.

## En chiffres

<!-- chiffres -->
Mesuré le 31 décembre 2026 :

| | |
|---|---|
| Chapitres écrits | 842, dans 149 modules |
| Cartes de leçon | 31 287 |
| Questions corrigées par programme | 49 452 |
| Tests automatiques | 4 565 en Python, 731 en TypeScript |
<!-- /chiffres -->

## Comment ça marche

```mermaid
flowchart LR
  subgraph Atelier["À la construction (Python)"]
    A["Cours<br/>Markdown + TOML"] --> B["Contrôles<br/>solutions recalculées, pièges, sources"]
    B --> C["Export<br/>fichiers JSON"]
  end
  subgraph Navigateur["Dans le navigateur (TypeScript)"]
    C --> D["Leçon<br/>cartes, figures, curseurs"]
    D --> E["Correcteur<br/>réponse, piège reconnu, relance"]
    E --> F["Journal des réponses<br/>IndexedDB"]
    F --> G["Révisions espacées<br/>FSRS"]
    G --> D
    D --> P["Python et SQL<br/>Pyodide"]
  end
  F -. facultatif .-> H["Compte<br/>Supabase"]
```

Trois choix à connaître avant de lire le code :

- **Le correcteur existe deux fois**, en Python et en TypeScript. Avant chaque publication, environ quatre millions de réponses sont notées par les deux, et la moindre différence arrête tout.
- **Rien n'est effacé** : la progression est un journal d'événements. L'état de chaque notion se recalcule, et deux appareils se réunissent sans conflit.
- **Aucun modèle de langage ne tourne dans l'app.** Une réponse à un exercice est juste ou fausse par calcul, jamais par avis d'une machine. L'app marche donc sans réseau, sans clé et sans facture.

## Le moteur qui interroge un PDF

[`moteur/`](moteur/) lit un PDF, le découpe en passages, cherche ceux qui ressemblent à la question (BM25), puis cite une phrase mot pour mot avec sa page. S'il ne trouve pas, il se tait. Quatre étapes, quatre fichiers Python courts. Il tourne dans le navigateur, et le fichier ne quitte pas l'appareil. [L'essayer](https://quant-academy-six.vercel.app/#/studio/document).

Ce qu'il vaut, mesuré par `python3 -m moteur.evaluer` sur un document jamais regardé pendant les réglages :

| | |
|---|---|
| La première page citée est la bonne | 10 fois sur 20 |
| La bonne page est parmi les cinq passages trouvés | 20 fois sur 20 |
| Il se tait quand la réponse n'est pas dans le document | 10 fois sur 12 |
| La première page citée est la bonne, question posée en langage courant | 1 fois sur 20 |

Il compare des mots, pas du sens : c'est sa limite principale, et la dernière ligne la mesure. Un petit modèle de sens (multilingual-e5-small, essayé sur le document de réglage) ne la corrige pas : 2 fois sur 20 en langage courant. Les pièces suivantes, **qui n'existent pas encore** : comprendre une question courante et faire rédiger la réponse par un modèle de langage qui passe par les mêmes barrières, puis tirer d'un document une carte de notions et des exercices.

## Comment il est fait

Le code et les cours ont été écrits avec une IA (Claude), dirigée par l'auteur du projet. Chaque chapitre passe des contrôles automatiques : les solutions sont recalculées, les pièges vérifiés, les chiffres réels rattachés à une source. Les phrases chinoises n'ont pas encore été relues par une personne de langue chinoise. Si tu trouves une erreur, ouvre une « issue ».

| Dossier ou fichier | Contenu |
|---|---|
| `moteur/` | le moteur qui interroge un PDF, ses questions de test et ses résultats |
| `academy/content/` | les cours, en Markdown et TOML |
| `academy/engine/`, `academy/tools/` | le correcteur, les contrôles et l'export, en Python |
| `app/` | l'app : React, TypeScript, Vite |
| `docs/quant_academy/` | [installer](docs/quant_academy/INSTALLATION.md), [écrire un chapitre](docs/quant_academy/ECRIRE_UN_CHAPITRE.md), [règles de rédaction](docs/quant_academy/AUTHORING.md), [comment marche l'app](docs/quant_academy/V2.md) |
| `tests/academy/`, `app/tests/` | les tests |
| `quant_academy.py`, `academy/ui/`, `web/`, `assets/` | la première version de l'app, avec les examens complets et les labs |

Des commentaires citent `SPEC.md`, `DECISIONS.md` ou `recherche/` : ce sont des documents de travail, non publiés.

## La lancer chez toi

Il faut Python 3.11 ou plus et Node 22.

```
npm ci --prefix app
npm run content --prefix app
npm run dev --prefix app
```

Puis ouvre <http://localhost:5173>.

La première version se lance avec `QA_LOCAL_DURABLE=1 streamlit run quant_academy.py`, une fois les paquets Python ci-dessous installés. Le détail, les labs et les notebooks sont dans [INSTALLATION.md](docs/quant_academy/INSTALLATION.md).

## Vérifier et tester

Installe d'abord les paquets Python :

```
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

Puis :

```
python3 -m academy lint                  # les cours
python3 -m pytest tests/academy          # le code Python
npm run test:grading --prefix app        # une première fois : prépare les cas de référence (environ 2 minutes, 260 Mo)
npm test --prefix app                    # l'app
```

Les essais dans un navigateur (`app/e2e/`) sont facultatifs : ils demandent d'installer `playwright` en plus.

## Un compte en ligne

Le compte en ligne de l'app publiée est réservé à son auteur. Celle que tu construis depuis ce dépôt n'a pas de compte : tes réponses restent sur ton appareil.

Pour retrouver ta progression sur plusieurs appareils, tu peux brancher ton propre projet [Supabase](https://supabase.com) :

1. Dans l'éditeur SQL du projet, exécute `app/supabase/schema.sql`.
2. Dans les réglages d'authentification, ferme les inscriptions publiques (« Allow new users to sign up »).
3. Tire un code d'activation au hasard :

   ```
   python3 -c "import secrets,hashlib; a='ABCDEFGHJKLMNPQRSTUVWXYZ23456789'; c=''.join(secrets.choice(a) for _ in range(20)); print(c, hashlib.sha256(c.encode()).hexdigest())"
   ```

   Le premier mot est le code : garde-le pour toi, il permet de créer un compte et de changer un mot de passe oublié. Le second est son empreinte.
4. Dans les secrets des fonctions du projet, crée `QA_CODE_SHA256` avec cette empreinte. Sans elle, la fonction refuse toute demande.
5. Déploie la fonction `app/supabase/functions/compte` sans contrôle de jeton (`verify_jwt = false`) : elle fait ses propres contrôles.
6. Construis l'app avec l'adresse du projet et sa clé **publique** (« publishable »), jamais la clé secrète :

   ```
   VITE_QA_CLOUD_URL=https://<ton-projet>.supabase.co VITE_QA_CLOUD_KEY=<clé publique> npm run build --prefix app
   ```

L'écran « Moi » propose alors de créer un compte, avec ton code. La fonction accepte trois comptes au plus. Pour réserver le mot de passe oublié à un second code, donne aussi son empreinte dans `QA_SECOURS_SHA256`. Le reste est dans [V2.md](docs/quant_academy/V2.md), partie 5.

## Licences

Le code est sous [licence MIT](LICENSE), les cours sous [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr). Les sons, les dictionnaires, les données et les polices faits par d'autres gardent leur propre licence : voir [LICENCES.md](LICENCES.md).
