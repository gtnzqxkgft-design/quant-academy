# Quant Academy : guide de rédaction

Ce guide donne les règles de format et de correction des cours : ce que le linter exige, ce que le correcteur accepte,
et les défauts déjà commis puis corrigés. Pour écrire un premier chapitre, commence par
[ECRIRE_UN_CHAPITRE.md](ECRIRE_UN_CHAPITRE.md), qui est la consigne complète, et reviens ici quand tu cherches une règle
précise. Le format des cartes est dans [V2.md](V2.md), parties 3 et 4.

Les commentaires du code et des cours citent parfois `SPEC.md`, `DECISIONS.md` ou `recherche/` : ce sont des documents de
travail, non publiés. Ce guide, `V2.md` et le linter suffisent pour écrire.

Toutes les commandes se lancent depuis la racine du dépôt. Les paquets à installer sont dans
[INSTALLATION.md](INSTALLATION.md).

---

## 0. Règles absolues

1. **La personne qui apprend ne rédige pas et ne valide pas les clés.** La seconde saisie d'une clé (E037) est faite par
   quelqu'un qui n'a pas écrit l'item et qui ne voit que l'énoncé (§3).
2. **Un désaccord de clés se corrige dans l'item, jamais en recopiant la première clé** (§3).
3. **Un chapitre ne modifie pas le code** : `academy/engine`, `store`, `lab`, `ui`, `tools`, `app` et les tests. Un défaut
   du linter ou du correcteur se signale à part (une « issue »), il ne se contourne pas.
4. **Un identifiant publié n'est jamais renommé ni réutilisé** : module, chapitre, compétence, question, item, lab, fait,
   référence. La progression déjà enregistrée s'appuie dessus.
5. **On n'invente rien.**
   - Un nombre de marché ou de société n'apparaît que comme fait du registre, avec sa date (§7).
   - Une URL n'est remplie que si la page a été ouverte (§8).
   - Une source n'est citée que pour ce qu'elle couvre.
6. **Aucun compliment, aucun point d'exclamation dans les retours** (C190).
7. **Aucune information personnelle**, aucun chemin d'ordinateur, aucun mot de passe ni clé d'accès dans un fichier.

---

## 1. Les fichiers

Un module est un dossier `academy/content/modules/<MODULE>/` :

| Fichier | Contenu |
|---|---|
| `module.toml` | la fiche : objectifs, théorie, prérequis, compétences, chapitres, références, et en commentaire le plan de l'évaluation |
| `C<n>/lecon.md` | la leçon en texte suivi |
| `C<n>/cartes.md`, `cartes.toml` | la leçon en cartes de l'app, et leurs questions (`K01`, `K02`…) |
| `C<n>/quiz.toml`, `exercices.toml`, `diagnostic.toml` | les autres questions du chapitre |
| `C<n>/figures/`, `fichiers/` | figures SVG, fichiers de tableur |
| `C<n>/L01/`… | labs Python : `enonce.md`, `depart.py`, `tests.py`, `corrige.py` |
| `examen.toml` ou `dossier.toml` | l'évaluation finale du module |
| `cles_independantes.toml` | les secondes clés (§3) |

`python3 -m academy.tools.new_module <MODULE>.C<n>` crée les fichiers vides d'un chapitre de la fiche. Un fichier existant
n'est jamais remplacé. Chaque squelette porte la marque « À RÉDIGER », que le linter refuse dans un module terminé.

Le champ `statut` de la fiche dit où en est le module :

| Statut | Effet |
|---|---|
| `fiche` | le programme seul : les fichiers de chapitre sont ignorés |
| `brouillon` | les chapitres sont chargés et montrés dans l'app, mais pas dans la première version (W003 le rappelle) ; toutes les règles E s'appliquent |
| `redige` | module complet : les règles C101 à C190 (§4) et les secondes clés (E037) s'appliquent aussi |

---

## 2. Dans quel ordre travailler

1. Lire la fiche du module en entier, commentaires compris, et les chapitres déjà écrits du même module.
2. Lister les nombres réels dont le chapitre a besoin. S'il en manque un au registre, l'ajouter d'abord (§7).
3. Écrire la leçon et les cartes, puis les questions, avec la clé recalculée par un script (`fractions` ou `sympy`).
4. Faire noter par le vrai correcteur (`academy.engine.grading`) la clé, chaque piège et les réponses qu'un étudiant
   taperait naturellement.
5. `python3 -m academy.tools.controle_chapitre <MODULE>/C<n>`, puis `python3 -m academy lint --module <MODULE>`.
6. Faire relire par quelqu'un d'autre, qui part du principe que le chapitre contient des erreurs et **résout chaque question
   à partir de l'énoncé seul, avant de lire la clé**.

---

## 3. Secondes clés et désaccords

Un module `redige` a une seconde clé pour chaque question à choix, à texte, à ranger ou à vérification manuelle. Elle est
saisie par une personne qui n'a ni écrit ni relu l'item, à partir de la seule sortie de :

```bash
python3 -m academy.tools.blind_key --module MATH-102                # énoncés et options, sans clé ni solution
python3 -m academy.tools.blind_key --module MATH-102 --manquantes   # seulement ce qui n'a pas encore de seconde clé
```

La sortie se termine par un squelette à remplir, qui devient `cles_independantes.toml` (identifiants donnés en exemple) :

```toml
[[cle]]
question = 'MATH-102.C2.Q03'
choix = [0]

[[cle]]
question = 'FIN-102.C1.Q05/2'
texte = '''carnet d'ordres'''

[[cle]]
question = 'MATH-102.X.P2/b1'
partie = 'a'
texte = '4.5'
```

- `choix` : numéros comptés depuis 0, dans l'ordre affiché (toutes les options justes pour `qcm_multi` ; pour `ordre`, tous
  les numéros, rangés dans le bon ordre).
- `texte` : la réponse telle qu'un étudiant la tape.
- `partie` : recopiée du squelette, seulement pour une partie de problème.

La personne qui saisit note aussi **chaque item douteux**, même quand elle donne une clé : deux réponses défendables, une
donnée manquante, une hypothèse non dite.

**Quand les deux clés diffèrent**, ou quand un item est douteux :

- **l'item est ambigu ou faux** : corriger l'item (énoncé, choix, clé, réponses acceptées, pièges, solution), puis vérifier
  que la seconde réponse est notée juste si elle était défendable, et que chaque piège reste noté faux ;
- **l'item est clair et la seconde saisie contient une erreur démontrable** : corriger cette seule entrée et écrire au-dessus
  `# résolution : <raison en une ligne>`.

Dans le doute, corriger l'item. Ne jamais recopier la première clé pour faire taire E037.

---

## 4. Liste de contrôle « module complet » (codes C101 à C190)

Le linter vérifie tout ce qui suit sur un module `redige`, et seulement là. Les nombres viennent de
`academy/engine/rules.py`.

| Code | À vérifier | Comptes |
|---|---|---|
| C101 fiche | tous les champs d'un module `redige` remplis (le linter nomme ceux qui manquent) ; chaque compétence propre appartient à un chapitre ; module `examen` : 1 à 5 compétences critiques | fiche : ≥ 3 objectifs, ≥ 2 lignes de théorie, ≥ 1 démonstration (MATH et PROB), ≥ 3 compétences, ≥ 1 référence ; chapitre : ≥ 2 objectifs |
| C110 leçon (chaque chapitre) | exactement un `presentation` et un `objectifs` en `S1` ; ≥ 1 `definition` ; ≥ 1 `propriete`, chacune avec `demonstration` ou `admis` (ou `sans_propriete` sur le chapitre) ; en MATH et PROB, ≥ 1 propriété démontrée par chapitre ; ≥ 2 `exemple` ; ≥ 1 `finance` ; ≥ 1 `python` (ou `sans_python`) ; ≥ 2 `point` ; exactement un bloc `references` ; ≥ 2 sections | modèle : `MATH-101/C2/lecon.md`, et la structure de chapitre de `academy/prompts/master_prompt.md` §5 |
| C120 diagnostic (chaque chapitre) | chaque question a un `renvoi` vers la section qui enseigne la notion | ≥ 3 questions |
| C130 exercices | niveau non décroissant dans chaque fichier ; chaque exercice a ≥ 1 indice, une solution, ≥ 1 compétence ; chaque compétence propre dans ≥ 3 questions et ≥ 6 items | ≥ 30 par module ; niveaux 1/2/3/4 : ≥ 6 / 10 / 8 / 4 ; ≥ 4 par chapitre ; ≥ 1 de niveau 4 par chapitre |
| C140 quiz (chaque chapitre) | `n_questions = 8` ; ni `code` ni `ouverte` ; chaque compétence du chapitre dans ≥ 2 questions ; trois tirages successifs possibles sans réutiliser un item, avec au plus 3 QCM et au moins 3 items de niveau ≥ 2 par tirage | réserve ≥ 12 questions et ≥ 20 items ; ≥ 6 questions non QCM ; ≥ 5 questions de niveau ≥ 2 |
| C150 examen | 10 questions de 4 points (niveaux 3 × 1, 4 × 2, 3 × 3) et 3 problèmes de 20 points (deux de niveau 3, un de niveau 4) = 100 points ; ≥ 3 variantes et ≥ 6 items par emplacement, même type et mêmes parties ; `ouverte` ≤ 20 points ; QCM ≤ 20 points ; chaque compétence propre dans ≥ 2 parties auto-corrigées ; chaque compétence critique dans ≥ 4 ; **≥ 5 parties auto-corrigées sur `prerequis_critiques` s'il n'est pas vide** ; aucun énoncé identique à un exercice ou à un quiz après normalisation | QCM d'examen : ≥ 4 choix ; `probleme` : 2 à 5 parties dont ≥ 1 auto-corrigée (E035) |
| C155 dossier | `dossier.toml` passe E055 ; modules juridiques : critère « chaque affirmation juridique cite un texte officiel vérifié » et références vérifiées (E054) | ≥ 4 critères dont exactement un `documentation` ; ≥ 5 questions orales |
| C160 projet | `[projet] titre` rempli ; fichier du projet présent ; projet `redige` : ≥ 1 `controle` avec `verif`, E055, fichiers `depart` présents | ≥ 3 critères dont un `documentation` et un `reproductible` ; ≥ 3 questions orales |
| C170 labs (INFO) | ≥ 1 lab par chapitre à partir de C2 ; ≥ 1 problème d'examen avec une partie `code` ; ≥ 30 points d'examen de trace, de prédiction ou de débogage répondus dans l'application | chaque lab : ≥ 2 tests ; `corrige.py` passe, `depart.py` échoue |
| C180 clés aveugles | E037 passe pour chaque question : une seconde clé par item, et par partie de problème, `qcm`, `qcm_multi`, `texte` ou `verif = { manuel = … }` | voir §3 |
| C190 pas de flatterie | aucun des mots `bravo`, `félicitations`, `excellent`, `parfait`, `génial`, `super`, `impressionnant`, `brillant` dans les `retour` des choix et des pièges, dans `ui/texts.py` et dans les messages d'assertion de `tests.py` (les leçons et les énoncés ne sont pas scannés) | « carré parfait » dans un retour est refusé : reformuler |

**Règles E les plus souvent rencontrées.**

- **Format.** E002 (chaînes entre guillemets doubles ou avec un échappement), E021 (hygiène
  KaTeX).
- **Clés.** E031 (la clé n'obtient pas la note complète), E032 (un piège noté juste), E033
  (`verif` en désaccord : le message imprime la valeur calculée), E034 (QCM).
- **Jeux de valeurs.** E038.
- **Leçons.** E050 (bloc `finance` sans `faits`, ou sans aucune chaîne d'`affichage`), E051 (bloc
  `python` dont la sortie diffère).

**Ordres de grandeur pour un module de 4 ou 5 chapitres.**

| Banque | Ordre de grandeur |
|---|---|
| Quiz | 4 ou 5 quiz de 15 ou 16 questions et 30 à 42 items en moyenne |
| Exercices | 30 exercices et 57 à 120 items |
| Diagnostics de chapitre | 4 ou 5 diagnostics de 5 ou 6 questions |
| Examen | 13 emplacements, 3 ou 4 variantes, 90 à 107 items |

Ce sont les valeurs des trois premiers modules, qui comptent 287 à 463 items chacun. Un item est une question ou l'un de
ses jeux de valeurs.

**Niveaux.**

| Niveau | Ce qu'on demande |
|---|---|
| 1 | restituer ou reconnaître |
| 2 | appliquer une règle en une ou deux étapes |
| 3 | plusieurs étapes, sans guidage |
| 4 | contexte nouveau : problème financier, démonstration, combinaison de chapitres |

---

## 5. Règles d'auteur et conventions de format

### 5.1 Les dix règles, avec leurs conséquences pratiques

1. **Faits.**
   - Tout nombre tiré de données de marché ou de société est un fait de `faits.toml`, cité avec
     sa date et sous l'une de ses chaînes `affichage`.
   - Tout autre nombre est annoncé « exemple fictif », y compris dans les diagnostics, les
     points de contrôle et les blocs Python.
   - Un bloc `finance` porte `faits="id1,id2"` (par exemple `:::finance faits="spy_var_2025_pct"`)
     ou `sans_donnees` (E050).
2. **Symboles et démonstrations.**
   - Une formule n'est jamais donnée sans dire ce que représente chaque symbole.
   - Une démonstration commence par son idée, puis avance ligne par ligne.
   - Un résultat n'est pas utilisé avant d'être établi : sinon, renvoi explicite (« démontré à la
     section S3 », « vu au chapitre C5 du module MATH-101 »).
3. **Indices et retours.**
   - Un indice va d'une question à une étape de méthode et ne contient jamais la réponse.
   - Un `retour` pose une question en retour, sans donner la réponse, une valeur intermédiaire,
     ni un choix binaire qui la livre (§6.5).
4. **Solutions.** Une `solution` montre le raisonnement ligne par ligne, avec chaque valeur
   intermédiaire et l'arrondi annoncé.
5. **Niveaux.** Ce sont les niveaux 1 à 4 du tableau du §4.
6. **Variantes d'examen.**
   - Les variantes d'un emplacement testent la même compétence au même niveau, avec d'autres
     nombres **et** une autre forme de surface.
   - Les jeux de valeurs font varier les nombres d'une variante. On choisit des valeurs dont la
     substitution se lit correctement (E038).
   - Les valeurs dérivées sont des placeholders supplémentaires vérifiés par `verif`.
7. **Calculatrice.** `calculatrice = false` seulement si tout calcul de l'emplacement se fait à la
   main dans le temps imparti (entiers, fractions simples, au plus un produit de décimaux courts) ;
   sinon `calculatrice = true`.
8. **Python.**
   - Python 3.11 et plus, bibliothèque standard seule en `INFO-101`, jamais `input()`.
   - Affichage avec des f-strings ; fichiers ouverts avec `encoding='utf-8'`.
   - Même sortie de 3.11 à 3.14 (§6.6).
9. **Sources.** Une source est citée pour ce qu'elle couvre, avec une phrase « couvre ». Jamais
   pour un contenu qu'elle ne traite pas ; jamais de numéro de page, de citation ni de résultat
   attribué sans le document ouvert.
10. **Ton.** Aucun compliment et aucun point d'exclamation dans les retours (C190). Un retour
    énonce un fait : « Correct. », « Incorrect. », puis une question.

### 5.2 Conventions de format

**Chaînes TOML.**

- Uniquement entre apostrophes `'…'` ou en littéral `'''…'''`.
- Jamais de guillemets doubles ni d'échappement `\` hors littéral (E002).
- Pas d'apostrophe dans `'…'` : utiliser `'''…'''`.

**Fichiers.** UTF-8 sans BOM, fins de ligne LF, aucune tabulation (E005).

**Mathématiques, entre `$…$` seulement.**

- Seulement les commandes KaTeX que le linter connaît ; il nomme celle qu'il refuse.
- `\%` dans les maths ; virgule décimale `{,}` (`3{,}5`) ; jamais `€` en maths.
- Pas de `\(`, `\[` ni de HTML brut (E021).

**Valeurs de faits.** Dans le texte, `14,72 %` ; en maths, `14{,}72 \%`. On copie l'une des
chaînes `affichage` du fait, au caractère près.

**Jeux de valeurs.**

- Au plus 9 jeux.
- Placeholders `<<nom>>` uniquement entre `$…$` dans les champs de texte. Les noms de plusieurs
  lettres sont acceptés (`<<va>>`, `<<tb>>`).
- Valeurs : un entier, un décimal à point ou une fraction.
- Après substitution, ni `+ -`, ni `- -`, ni `\times -`, ni `= +` (E038).
- Les identifiants d'items sont suffixés `/1`…`/n`, ou `a1`… pour les variantes d'examen.

**Énoncés.** Un énoncé dit la forme attendue :

- « donne une fraction irréductible », « arrondis au centième », « en % » ;
- « tape seulement l'expression » ;
- « Réponds `True` ou `False` ».

**Erreurs.** Les étiquettes d'erreur ont la forme `famille:detail`. Les familles sont celles de
`academy/content/erreurs.toml` ; on n'invente que le détail.

### 5.3 Cartes : « manipuler », fichier de tableur, travail personnel, mise en ordre, édition

La grammaire complète et un exemple par modèle et par famille sont dans [V2.md](V2.md) §3.3. L'essentiel :

```
:::manipuler modele=position ref=K07 kp=PHYS-102.C2:pente titre="…" x0=0 v=2 v_min=-4 v_max=8 v_pas=0.5 t=0 t_min=0 t_max=10 t_pas=0.5
Consigne courte : ce qu'il faut régler et ce qu'il faut trouver.
--- apres ---
Ce qu'on vient de voir, en une ou deux phrases.
:::
```

Le mouvement n'est tracé que jusqu'à l'instant montré quand `t` est un curseur : la suite serait la réponse. Quand `t`
est fixe, toute la droite est tracée. Deux vecteurs sur une même droite sont écartés l'un de l'autre pour rester
visibles. Sur un écran bas (moins de 850 px), la figure perd 40 px, et sur un ordinateur portable les valeurs passent à
côté d'elle : garde une consigne de deux ou trois lignes, pour que le curseur reste à l'écran.

Pour les fonctions, les probabilités et les tirages, `famille` précise le modèle :

```
:::manipuler modele=fonction famille=exponentielle ref=K03 kp=MATH-102.C4:croissance titre="…" u0=1000 taux=0.05 x=0 x_min=0 x_max=30 x_pas=1 niveau=2000 unite_x=ans unite_y=€ masquer=antecedent
Fais avancer les années jusqu'à ce que le capital dépasse $2\,000$ €.
:::

:::manipuler modele=loi famille=binomiale ref=K04 kp=PROB-101.C6:queue titre="…" n=20 p=0.3 p_min=0.1 p_max=0.9 p_pas=0.1 seuil=10 cote=droite masquer=cumul
Règle $p$ sur $0{,}5$ et repère les bâtons colorés.
:::

:::manipuler modele=frequence famille=pari ref=K05 kp=PROB-101.C5:esperance titre="…" valeurs=-1,35 probas=36/37,1/37 graine=2 n=0 n_min=0 n_max=2000 n_pas=20 unite_x=€ masquer=esperance
Joue $2\,000$ parties et lis le gain moyen.
:::
```

Pour les limites, les dérivées, les vecteurs et les matrices, la fonction s'écrit comme un calcul, et un curseur peut
recevoir ses positions une à une (`h_crans`) :

```
:::manipuler modele=secante ref=K06 kp=MATH-103.C3:nombre-derive titre="…" f="x^2" a=1 h=1 h_crans=-1,-0.1,-0.01,0.01,0.1,1 x_min=-1 x_max=3 masquer=derivee
Rapproche $h$ de zéro, des deux côtés, et suis le taux d'accroissement.
:::

:::manipuler modele=limite ref=K07 kp=MATH-103.C1:limite-suite titre="…" u="2 - 1/n" limite=2 epsilon=0.5 epsilon_crans=0.1,0.25,0.5 rang=1 rang_min=1 rang_max=30 rang_pas=1 n_max=40
Règle $\varepsilon$ sur $0{,}1$, puis monte $N$ jusqu'à ce que plus aucun terme ne sorte.
:::

:::manipuler modele=combinaison ref=K08 kp=MATH-105.C1:combinaison titre="…" ux=1 uy=2 vx=3 vy=1 wx=-1 wy=3 a=0 a_min=-3 a_max=3 a_pas=1 b=0 b_min=-3 b_max=3 b_pas=1
Règle $a$ et $b$ pour que la somme arrive sur la cible.
:::

:::manipuler modele=matrice ref=K09 kp=MATH-105.C4:aire titre="…" a=1 b=0 b_min=-2 b_max=2 b_pas=0.5 c=0 d=1 masquer=aire
Fais varier $b$ et compare l'image du carré au carré de départ.
:::
```

Quand `x` est un curseur, la courbe s'arrête au `x` montré, pour la même raison que le mouvement ; `trace=complet` la
montre en entier, quand la question se lit justement sur toute la courbe.

| Modèle | Pour faire voir | Curseurs utiles |
|---|---|---|
| `position` | la vitesse est la pente de la droite ; deux mobiles se croisent | `v` et `t`, ou `t` seul |
| `vecteurs` | les composantes s'ajoutent une par une ; la norme | `ax` et `ay`, ou les quatre |
| `acceleration` | l'aire sous la vitesse est le déplacement | `a` et `t` |
| `pas_a_pas` | un pas plus petit donne un écart plus petit | `dt` |
| `fonction` | l'effet d'un paramètre ; où une courbe s'annule, culmine, atteint un niveau, en croise une autre | un paramètre et `x` |
| `loi` | où se trouve la probabilité, ce que mesurent espérance et écart-type, une queue de loi | `seuil`, ou `p`, ou `mise` |
| `frequence` | la fréquence se stabilise, mais lentement ; un gain moyen face à l'espérance | `n` (bouton « Lancer ») |
| `secante` | la sécante devient tangente ; l'erreur de l'approximation affine fond plus vite que `h` | `h` donné par `h_crans`, des deux côtés de zéro |
| `limite` | pour chaque bande, un rang (ou un δ) à partir duquel rien ne sort ; une suite qui n'a pas de limite | `epsilon` et `rang`, ou `epsilon` et `delta` |
| `combinaison` | tout point du plan s'atteint avec deux vecteurs non alignés, d'une seule façon ; sinon, une droite seulement | `a` et `b` |
| `matrice` | les colonnes sont les images des vecteurs de base ; l'aire est multipliée par a·d − b·c ; le plan s'écrase | un nombre, ou les quatre |

Règles d'écriture :

- **La figure sert à répondre.** La consigne dit quoi régler, la question `ref` dit quoi trouver. Si
  l'étudiant peut répondre sans toucher un curseur, la carte est inutile.
- **La question tient seule.** Elle revient en révision sans la figure : son énoncé redonne toutes
  les valeurs. Ne pas écrire « sur la figure », « avec le curseur ».
- **Les mêmes nombres des deux côtés.** Les valeurs de l'énoncé se règlent sur les curseurs ; la
  réponse tombe sur un cran (ou se lit sans arrondi). Une question à plusieurs jeux de valeurs se
  joue avec le premier : `ref=K07` désigne `K07/1`.
- **La réponse n'est pas affichée à l'ouverture.** La valeur de départ d'un curseur n'est pas la
  réponse. Si la figure écrit la valeur demandée, l'ajouter à `masquer`.
- **Rien que l'étudiant n'a pas encore vu.** Une parabole écrit son discriminant, une loi son espérance et
  son écart-type. Avant le chapitre qui les définit, les enlever avec `sans=…` (V2.md §3.3) ; `masquer` les
  montrerait après la réponse.
- **Une série de tirages est nommée pour ce qu'elle est.** Quand une pièce truquée ou une urne représente une
  autre expérience, l'écrire avec `experience="…"`.
- **Un ou deux curseurs.** Trois ou quatre seulement si la question les demande : sur un téléphone, la
  figure et les curseurs doivent tenir ensemble à l'écran.
- **Une figure n'est pas une preuve.** `limite` regarde les termes tracés, `secante` des écarts choisis : la solution de
  la question fait le raisonnement, pour tout `n` ou pour tout `h`.
- **Rien avant sa définition.** Avant le chapitre du nombre dérivé, `secante` prend `sans=derivee` ; avant celui du
  déterminant, `matrice` prend `sans=aire`.
- **Une parabole prend de la place** (discriminant, racines, sommet) : un curseur parmi `a`, `b`, `c`, et
  `x` si la question en a besoin. Avec un `niveau` en plus, la figure ne tient plus sur un petit téléphone.
- **Fonctions et hasard : montrer un usage.** La même courbe exponentielle est un capital, la même
  parabole un bénéfice, la même loi binomiale un nombre de jours de perte. Donner ce sens avec `nom_x`,
  `nom_y`, `unite_x` et `unite_y`.
- **Vérifier les valeurs avant d'écrire la clé.** `python3 -m academy.tools.manip modele=…` (les
  attributs du bloc) écrit ce que la figure montre pour chaque position de `x` ou de `n`.
- La carte ne compte pas pour la maîtrise de la notion : prévoir une autre question de la même notion,
  sans figure, plus loin dans la leçon.

**Un fichier de tableur** (`:::fichier`, V2.md §3.3). Le fichier va dans `C<n>/fichiers/` (`.csv` ou `.xlsx`, 200 Ko au
plus) ; la question `ref` est une question `K…` dont la réponse se tape.

```
:::fichier nom=ventes-2025.csv ref=K05 kp=PRO-104.C2:filtrer titre="Un an de ventes" corrige=ventes-2025-corrige.xlsx
Exemple fictif. Une ligne par vente. Dans ton tableur, additionne les montants du mois de mars.
--- apres ---
`SOMME.SI.ENS` additionne les montants dont la date est comprise entre le 1er et le 31 mars.
:::
```

- **Un nombre que seul un travail juste donne.** Ni lisible en parcourant le fichier, ni calculable de tête : quelques
  dizaines de lignes au moins, un filtre ou un regroupement. Le calculer deux fois, avec le tableur et en Python.
- **L'énoncé dit l'arrondi et l'unité** ; il redonne le nom du fichier. Prévoir un `[[question.piege]]` par erreur de
  tableur attendue : ligne de total comptée, doublon gardé, filtre oublié.
- **Le fichier est fictif et le dit**, ou il vient d'une source citée avec son lien et sa date. Aucun nom de personne
  réelle.
- **Écrire le CSV en Python** avec `encoding='utf-8-sig'` et `delimiter=';'`, nombres sous la forme `1250,50`, dates sous
  la forme `2025-03-04`. L'ouvrir une fois dans un tableur avant de le livrer.
- La question ne revient jamais en révision : prévoir au moins deux autres questions de la même notion.

**Un travail personnel** (`:::travail`, V2.md §3.3) : un récit, un message, un classeur que l'app ne peut pas corriger.

```
:::travail duree=30 titre="Ton parcours en 90 secondes"
Prépare ton parcours en trois étapes : ce que tu as fait, ce que tu en as tiré, ce que tu cherches. Enregistre-toi une fois, sans lire.
--- grille ---
- L'enregistrement dure entre 75 et 100 secondes.
- Chaque étape contient un fait vérifiable : une date, un nombre ou un résultat.
- La dernière phrase dit quel poste tu cherches et à partir de quand.
:::
```

- **Un critère se constate, il ne se ressent pas.** « Dure entre 75 et 100 secondes », « cite un chiffre et sa date » ;
  pas « est clair », « donne envie ». Un camarade qui coche à ta place coche la même case.
- **Un par chapitre, deux au plus**, à la fin d'une section. Il ne compte pour aucune notion et ne bloque rien : ce qui
  doit être su passe par une question corrigée.
- **La durée est celle d'un premier essai**, relecture comprise.

**Une mise en ordre** (`type = 'ordre'`, V2.md §3.3) : dans `cartes.toml`, `exercices.toml`, `quiz.toml` ou un examen.

```toml
[[question]]
id = 'PRO-107.C1.K03'
type = 'ordre'
niveau = 1
competences = ['PRO-107:candidater']
enonce = '''Range ces étapes d'une candidature, de la première à la dernière.'''
elements = [
  '''Lire l'annonce et noter ce que le poste demande''',
  '''Choisir les deux expériences qui y répondent''',
  '''Envoyer le CV et le message''',
  '''Relancer une semaine plus tard''',
]
solution = '''L'annonce décide du choix des expériences ; la relance ne vient qu'après l'envoi.'''
```

- **Un seul ordre est juste**, et l'énoncé dit dans quel sens ranger. Si deux éléments peuvent s'échanger sans erreur, en
  retirer un ou les réunir.
- `elements` est écrit dans le bon ordre : l'app les mélange. Pas de numéro ni de « d'abord », « enfin » dans les textes.

**Édition.** Réécrire les cartes d'un chapitre déjà publié : ajouter `edition = 2` (puis 3…) en tête de
`cartes.toml`, avant tout `[[…]]`. Sans cela, un étudiant qui avait commencé l'ancienne version voit de
nouvelles cartes « déjà faites ». Un chapitre converti qui reçoit son premier `cartes.md` n'a rien à
déclarer : il passe de l'édition 0 à l'édition 1.

---

## 6. Pièges rencontrés en écrivant les premiers modules

Chaque point ci-dessous est un défaut réel, trouvé à la relecture de `MATH-101`, `INFO-101`, `FIN-101` et des diagnostics
initiaux, puis corrigé. Les identifiants permettent de retrouver le fichier ; les valeurs citées sont les **anciennes**,
qui ne sont plus des clés.

### 6.1 Jeux de valeurs : ce que la substitution imprime vraiment (E038 et au-delà)

- **Exposant 1.** `MATH-101.C2.E06`, jeu 1, imprimait `2^{1}`. Choisir des exposants ≥ 2, ou
  écrire l'énoncé pour que l'exposant 1 ait un sens.
- **Coefficient 1.** `MATH-101.C3.Q08`, jeu 3 (a = 4, b = 1), imprimait « 1x » et « 12x + 1x ». La
  règle : relire **chaque jeu développé**, pas seulement le premier. On écarte les coefficients 1
  et 0 et les valeurs négatives placées après un signe.
- **Signes.** E038 refuse `+ -`, `- -`, `\times -` et `= +`, mais pas `+ 0` ni `1x`. Pour un terme
  négatif, écrire `- <<b>>` avec `b` positif, plutôt que `+ <<b>>` avec `b` négatif.
- **Accords.** « $1$ lignes », « $1$ virgules », « hausse(s) » (`INFO-101.C1.Q10`, `C4.Q04`,
  `C4.Q13`). Reformuler : « le nombre de lignes est $<<n>>$ ».
- **Solutions communes à tous les jeux.** Les placeholders sont numériques. Une solution commune
  ne peut donc pas affirmer « la condition est vraie » quand elle l'est pour un jeu et pas pour un
  autre (`INFO-101.C3.E05`, `C3.Q11`, `C4.Q13`). Deux remèdes :
  - séparer en deux questions ;
  - écrire une solution qui fait le test pour la valeur substituée, sans conclure à l'avance.
- **Valeurs dérivées.** Une valeur intermédiaire citée dans la solution ou dans un piège est un
  placeholder de plus, vérifié par `verif`. On ne la recalcule pas dans le texte.
- **Chaînes machine.** Une clé `texte` strict qui doit afficher `4.0` s'écrit `'4.0'` dans le jeu.
  La substitution des champs machine est littérale.

### 6.2 Arrondis et nombres flottants

- **Distance à la frontière d'arrondi.** La valeur exacte de chaque jeu doit rester loin de la
  frontière d'arrondi, c'est-à-dire du milieu entre deux valeurs arrondies.
  - Un premier seuil, 5 % d'un pas, ne suffit pas, comme le montre
    `FIN-101.C1.E07`, jeu 2, partie c : la
    valeur exacte 8,1745 était à 0,0005 de la frontière (exactement 5 % du pas d'un centième). Un
    étudiant qui arrondit d'abord au millième (8,175) obtient 8,18, noté faux. Les frais ont été changés pour
    éloigner la valeur.
  - **Règle** : au moins 10 % d'un pas, et le même arrondi final quand on arrondit les résultats
    intermédiaires au millième. Pour un arrondi au centième, avec `x` calculé en `Fraction` :

    ```python
    from fractions import Fraction
    assert abs((x * 100) % 1 - Fraction(1, 2)) >= Fraction(1, 10)
    ```

    Pour un arrondi au dixième, remplacer 100 par 10.
- **Parties enchaînées.** Une partie calculée à partir d'une réponse arrondie de la partie
  précédente doit accepter les deux routes : depuis la valeur exacte et depuis la valeur arrondie
  (FIN-101 : parties d de `X.P1` et de `X.P2`, partie c de `X.P3`).
  - Si les deux routes diffèrent de plus d'une tolérance raisonnable, on impose la route dans
    l'énoncé (« à partir de ta réponse arrondie à la question b »).
  - Exemple : MATH-101 `X.P3/a`, dont la clé change d'un centième quand on arrondit les
    coefficients d'abord ; la tolérance a été portée à 0,01.
- **Pièges au milieu.** Un piège ne doit pas tomber dans la tolérance de la clé. Les pièges
  d'arrondi se placent au milieu du pas d'arrondi, pas sur une valeur arrondie voisine de la clé.
  Plusieurs pièges des problèmes de FIN-101 (`X.P1/a2`, `X.P2/c2` et d'autres) ont été déplacés
  ainsi.
- **Un piège, tous ses arrondis.** Un piège n'est reconnu qu'à la tolérance de la question. Quand
  la clé est exacte et que l'erreur donne une fraction (2 ÷ 6 au lieu de 6 ÷ 2), l'étudiant tape
  0,3, 0,33 ou 0,333 : un piège `'0.33'` seul en manque deux sur trois. Lui donner sa propre
  tolérance, `tolerance = '0.04'`. Elle ne sert qu'au type `nombre`, dépasse celle de la question
  et n'atteint pas la clé (E032). Les pièges exacts sont lus d'abord. Au plus un pas d'arrondi :
  plus large, elle nommerait une erreur que l'étudiant n'a pas faite.
- **Deux routes pour une clé.** Une clé tirée d'un fait peut différer selon qu'on part des niveaux
  ou du taux arrondi : 0,02 d'écart dans un problème de FIN-101. Imposer la route ou accepter les
  deux.
- **Flottants dans `verif`.** `216**(1/3)` vaut `5.999999999999999` : utiliser
  `tolerance = '0.000001'`, ou vérifier un exposant par `ln`/`ln`.
- **Bornes d'un intervalle tirées d'un fait.** `MATH-101.C5` : les rendements extrêmes de SPY en
  2025 (−0,058543 et 0,105019) contredisaient l'encadrement « −0,0585 ≤ r ≤ 0,1050 » écrit avec
  des valeurs arrondies. C'était un défaut majeur. La règle : dire explicitement que les bornes
  sont arrondies, et dans quel sens.

### 6.3 Clés visibles ailleurs (fuites)

- **Une clé d'examen imprimée dans un autre module.** `MATH-101 X.P3/b` avait pour clé la
  variation de SPY en euros en 2025 (4,28 %). Ce fait était imprimé dans les leçons
  `FIN-101.C1` et `FIN-101.C3`, et demandé par `DIAG-FIN.Q09`. L'item a été remplacé par une
  variante sans rapport avec ces leçons.
- **Un exemple classique repris en examen** (MATH-101).
  - `X.P3/c1` (t = 20 %) avait pour clés −4 % et 25 %, deux exemples classiques des leçons.
  - `X.Q10/b3` reprenait l'exemple travaillé du chapitre C1.
  - `X.P3/d1` (t = 6 %) reprenait un exemple de la leçon `FIN-101.C3`.

  Leurs valeurs ont été changées.
- **Recouvrements.** `MATH-101 X.Q09/c1` et `X.Q06/a2` recouvraient des items de quiz de C3 et
  un exercice de C2.
- **Un point de contrôle repris ailleurs.** Le point de contrôle P4 de la leçon `MATH-101.C1`
  (un prix qui passe de 40 EUR à 46 EUR) revenait dans l'examen `MATH-101 X.Q03/a1` et dans les
  diagnostics `INFO-101.C2.D03` et `C4.D05`. Il ne reste aujourd'hui que dans la leçon. Même
  défaut et même correction pour la différence de fractions du point P3, que reprenaient
  `MATH-101.C4.D01` et `DIAG-MATH.Q01`. La revue transversale les a trouvés en extrayant les
  nombres de chaque énoncé (leçons, points de contrôle, items) et en comparant ces ensembles de
  nombres, pas seulement les textes.
- **Une leçon qui répond avant l'exemple.** La leçon `MATH-101.C1` répondait à « 2/5 de 3/4 »
  avant l'exemple qui le posait.
- **Les contrôles d'un projet imprimés dans une leçon.** La leçon `FIN-101.C3`, que `PRJ-M01`
  demande de lire d'abord, imprime les sept valeurs que le projet demandait au départ : les faits
  `spy_2025_nb_rendements`, `spy_2025_moyenne_pct`, `spy_2025_ecart_type_pct`,
  `spy_2025_vol_annualisee_pct`, `spy_2025_min_pct`, `spy_var_2025_pct` et
  `spy_2025_somme_rendements_pct`. **Corrigé** : les contrôles portent désormais sur le second
  semestre 2025 et sur des décomptes de séances (faits `spy_2025_nb_baisses`,
  `spy_2025_s2_moyenne_pct`, `spy_2025_s2_ecart_type_pct`, `spy_2025_s2_vol_annualisee_pct`,
  `spy_2025_nb_hors_2pct`, `spy_base100_2025_06_30`, `spy_var_s2_2025_pct`), qu'aucune leçon
  n'imprime ; les valeurs de l'année entière restent dans le notebook comme auto-vérifications
  non notées, et les saisir déclenche le piège `enonce:annee_entiere_au_lieu_du_semestre`. Les plans
  de `PRJ-M02` (taux 2005–2015 au lieu de 2015–2025) et d'`EXA-S1` ont été revus de la même façon.
  Règle : un contrôle de projet ou d'examen pratique ne réutilise jamais un fait imprimé par une
  leçon ; on crée un fait nouveau (recette dans `academy/tools/facts.py`).
- **Méthode.** Pour chaque clé d'examen, de quiz ou de contrôle de projet, chercher le nombre dans
  toutes les leçons, tous les `point`, tous les diagnostics et tous les items du module et des modules
  précédents (forme française `4,28`, forme maths `4{,}28`, forme machine `4.28`) :

  ```bash
  grep -rn -e '4,28' -e '4{,}28' -e '4\.28' academy/content/modules academy/content/diagnostics academy/content/projets
  ```

### 6.4 Items en double entre quiz, diagnostic, exercices et examen

- **Doublon entre chapitres.** `MATH-101.C4.Q09` reprenait `C2.Q11` (mêmes carrés à résoudre).
  `FIN-101.C3.E03`, jeu 1 (+25 % puis −20 %), reprenait `C3.D02`.
- **Doublon avec une leçon.** L'exemple de `MATH-101.C3` réutilisait les nombres de C4 (15,
  12 000, 800). `MATH-101.C3.Q02` recopiait mot pour mot un exemple de la leçon.
- **Doublon entre modules.** Voir le point de contrôle P4 de `MATH-101.C1` au §6.3.
  `DIAG-FIN.Q03` (dividendes S&P 500 contre SPY, sujet de leçon) a été remplacée par une question
  sur ce que mesure un indice.
- **Ce que le linter attrape.** C150 ne repère que les énoncés **identiques après normalisation**.
  Un même calcul avec d'autres mots passe. La vérification est donc un balayage des nombres et
  des clés, script à l'appui, sur tous les modules proches et les diagnostics.

### 6.5 Retours, pièges et étiquettes qui donnent la réponse

- **Retour qui livre une valeur.** Un retour de `INFO-101 X.Q05/f` citait la valeur
  intermédiaire, le décimal à multiplier par 100. Il donnait la moitié de la réponse.
- **Choix binaire.** « float ou int ? » dans les retours de `INFO-101 X.Q02/f` et `X.P2/b` offrait un
  choix à deux branches qui tranche la question. Un retour pose une question de méthode (« Quel
  type renvoie une division `/` en Python ? »), pas un choix entre la bonne et la mauvaise
  réponse.
- **Mot interdit.** « carré parfait » dans un retour déclenche C190 (« parfait »). Reformuler
  (« carré d'un entier »). Les leçons et les énoncés ne sont pas scannés.
- **Étiquette qui ne correspond pas au piège.** Exemples corrigés dans INFO-101 :
  - `X.Q06/c` → `methode:bareme_mal_applique` ;
  - `X.Q08/c` → `methode:abattement_oublie` ;
  - `X.Q10/b` → `signe:vente_ajoutee` ;
  - `C1.Q15`.

  L'étiquette nomme l'erreur que **cette** valeur révèle.
- **Un piège qui code deux erreurs.** `MATH-101.C5.Q13` : on a ajouté un piège à une seule erreur
  pour que le diagnostic soit lisible.
- **Un piège sans erreur typique derrière.** `INFO-101.C3.Q06`, jeu 2 : chaque piège doit
  correspondre à une erreur réelle d'étudiant.
- **Un retour faux.** `FIN-101.C2.Q02` affirmait qu'un type d'ordre « n'est plus proposé par
  personne ». Chaque affirmation d'un retour est vérifiée comme une affirmation de leçon.
- **Un énoncé qui se trahit.** `FIN-101 X.Q02/a` contenait sa propre réponse.
- **Une demande qui ne rapporte rien.** La partie e du problème `X.P3` de FIN-101 demandait un
  chiffre qu'aucun critère ne notait. Tout ce qu'un énoncé demande est noté, sinon on le retire.

### 6.6 Python : différences entre versions

Tout ce que l'étudiant voit (sortie d'un bloc, message d'erreur, trace à prédire) doit être
identique sous 3.11, 3.12, 3.13 et 3.14. Sinon, l'énoncé ne demande que la partie stable.

- **Carets.**
  - L'exemple `volume.py` de la leçon `INFO-101.C3` montrait une ligne `^^^^^`, mais 3.11 et 3.12
    n'impriment qu'un seul `^` pour cette erreur. La leçon le dit désormais.
  - Dans `INFO-101 X.P1/a`, la solution se trompait sur la position des carets : de 3.11 à 3.14,
    ils tombent sous le commentaire `# ligne 7`, en fin de ligne, là où manquait le deux-points.
  - Toujours exécuter la trace sous chaque version avant de l'écrire.
- **Messages.**
  - Recopier le message complet tel que Python l'imprime, par exemple
    `SyntaxError: unterminated string literal (detected at line 2)`.
  - La suggestion `Did you mean: 'prix'?` d'une `NameError` n'apparaît que si Python connaît un
    nom proche : la leçon doit le dire.
  - Certains messages diffèrent en 3.14. Une question de trace ne demande que ce qui est stable :
    le type d'exception et le numéro de ligne.
- **Valeurs surprenantes.**
  - `1 + t**12 - 1` peut valoir exactement `0.0` pour un petit `t` : dans `INFO-101.C2.E10`,
    l'option « correcte » était fausse.
  - `2 ** -1` est un `float`.
  - `(-8.0) ** 0.5` est un `complex`.
- **Sorties.** Exécuter chaque bloc et chaque code d'énoncé sous chaque interpréteur
  que tu as (3.11 et une version récente au moins) et comparer avec `diff`.

### 6.7 Faits, chaînes `affichage` et « exemple fictif »

- **Copier une chaîne `affichage` au caractère près**, avec le même nombre de décimales :
  `10,50` et non `10,5`. Citer la date du fait et mettre `faits=` sur le bloc `finance` (E050).
- **Cours ajusté.** Un cours ajusté n'est pas un cours coté. La phrase « une part vaut 555,16
  euros » a été supprimée : le CSV donne des cours ajustés en dollars.
- **Décimales du CSV.** `spy_2025.csv` a 4 décimales. Un lab qui affiche un cours de ce fichier
  imprime `577.6998`, pas `577,70` : l'énoncé doit le dire.
- **Nombres non enregistrés.** Un dénombrement absent du registre (« trois séances plus tard »)
  a été reformulé. Un nombre tiré des données qui n'est pas un fait ne s'écrit pas.
- **« Exemple fictif » oublié.** C'était le défaut le plus fréquent : `FIN-101.C1.D02`, `C3.D01`
  et `C3.D07` (un EUR/USD à 1,25 n'est pas un fait), `MATH-101.C5.D05`, et des blocs de
  `INFO-101` C2, C3 et C4. Tout nombre de marché plausible qui n'est pas un fait porte la mention.
- **Hypothèses de contexte non dites** :
  - TVA ignorée (`FIN-101.C4.Q12`, `DIAG-FIN.Q14`) ;
  - cotation en continu, alors que la leçon enseignait aussi la pré-ouverture
    (`FIN-101.C2.Q04`) ;
  - capitalisation calculée sur un flottant intégral (`FIN-101.C1.Q03`).

  Chaque hypothèse nécessaire est écrite dans l'énoncé.

### 6.8 Notation et ordre d'enseignement

- **Notion utilisée avant d'être enseignée.** Σ était utilisé dans `FIN-101.C2` avant que `C3`
  ne l'enseigne. `range` et `len` n'étaient pas expliqués dans un aperçu Python de `FIN-101.C3`.
  « PPCM » et « ordre au marché » n'étaient pas définis.
- **Un symbole, deux sens.** `s` désignait à la fois le cours EUR/USD et l'écart-type (et le
  spread en `FIN-101.C2`). La revue transversale a aligné les notations et ajouté des notes. Pour
  chaque nouvelle notation, vérifier qu'elle n'a pas déjà un autre sens dans les modules
  précédents.
- **Résultat utilisé avant sa démonstration.** Il faut un renvoi explicite (`MATH-101.C1`, `C2`).
- **Renvois faux ou invisibles.**
  - `FIN-101.C4` renvoyait à FIN-103 au lieu de FIN-104. `MATH-101.C5` renvoyait la règle des
    signes à C5 au lieu de C3.
  - « section S2 » est invisible pour l'étudiant : écrire « la section *Titre* du chapitre C2 ».
  - Les pointeurs entre modules ont la forme « règle vue au chapitre C5 du module MATH-101 ».
- **Prérequis des modules précédents.** Un rappel court au premier usage vaut mieux qu'une
  supposition.

### 6.9 Labs : `depart.py` et des tests qui n'imposent pas l'énoncé

- **Règle de calcul recopiée.** `INFO-101 X/L03` : une solution qui recopiait la règle des frais
  au lieu d'appeler la fonction `frais` passait les tests. On a ajouté :

  ```python
  assert "frais" in f.__code__.co_names, "resultat_net doit appeler ta fonction frais ..."
  ```

- **Valeur écrite en dur.** `INFO-101.C1.L01` : afficher « à 25 EUR » en dur passait. On a ajouté
  une assertion sur `source` (`"à 25 EUR" not in source`, `"250" not in source`).
- **Test qui ne distingue rien.** Dans `X/L01`, `>` et `>=` donnent le même résultat par
  construction des données. Choisir des données de test où chaque erreur plausible change le
  résultat (cas limite inclus).
- **`depart.py` qui plante de façon obscure.** Un `depart.py` contenant `...` dans un format
  produisait `unsupported format string passed to ellipsis.__format__`, incompréhensible pour un
  débutant. Les blancs à compléter doivent échouer avec un message clair des tests, pas avec une
  erreur interne.
- **Répertoire courant.** Un lab qui lit `donnees/` s'exécute depuis `travail/`
  (`cd travail; python INFO-101.C4.L02.py; cd ..`). L'énoncé le dit.
- **Tolérance de type volontaire.** L02 accepte l'entier `0` pour `0.0`. Si c'est voulu, le dire
  en commentaire dans `tests.py`.
- **Valeurs attendues calculées à la main**, en commentaire, comme dans `X/L03/tests.py`. Les
  messages d'assertion sont en français, sans compliment, et posent une question quand c'est
  possible.
- Lancer `python3 -m pytest tests/academy/test_lab_runner.py -q -p no:cacheprovider` : il vérifie
  que chaque `corrige.py` passe et que chaque `depart.py` échoue.

### 6.10 Ce que le correcteur accepte : formes, `strict`, synonymes

- **Développement.** « Développe et réduis », « Réduis », « Écris plus simplement » :
  `forme = 'reduite'`. Elle refuse un terme non calculé (`3x*2x`) et des termes semblables non
  regroupés (`x^2-2x+6x-12`). `forme = 'developpee'` accepte les deux : la garder quand l'énoncé
  demande seulement de développer.
- **Factorisation.** `forme = 'factorisee'` refuse un facteur non réduit ou qui se factorise encore
  (`1*(x^2-64)`, `3(3x^2-4x)`). Elle accepte plusieurs écritures finies : préciser laquelle est
  attendue, ou demander une racine. Au-delà du degré 2, elle ne vérifie rien de plus.
- **Équation tapée à la place d'une expression.** « q = (c-f)/v » est noté `invalide` : l'énoncé
  dit « tape seulement l'expression ».
- **Phrases ou lignes à relever.** Type `ensemble`, avec `forme = 'numeros'` (ou `forme=numeros` sur un
  `:::point`) ; la clé s'écrit `'{1 ; 4}'`. L'énoncé donne une vraie liste numérotée, un élément par ligne, et
  dit « Écris les numéros. », sans parler d'accolades : « 1 ; 4 », « 1,4 » et « 1 et 4 » sont la même réponse.
- **Probabilité.** Type `nombre`, sans `unite`, avec `forme = 'probabilite'` (ou `forme=probabilite`
  sur un `:::point`) : « 25 % », « 0,25 » et « 1/4 » sont la même réponse. La clé s'écrit comme on
  veut (`'1/6'`), entre 0 et 1.
  - Clé qui ne tombe pas juste : mettre une `tolerance`. Avec `'0,005'`, « 17 % », « 0,17 » et
    « 1/6 » passent pour `'1/6'`.
  - « 25 » pour 0,25 et une valeur hors de [0 ; 1] ont déjà leur retour : pas de piège à écrire. Un
    piège écrit par l'auteur passe avant.
  - Ne pas la mettre quand l'écriture est la question (« Écris 25 % sous forme décimale »). Pour une
    fraction irréductible exigée, garder le type `fraction`.
  - W007 signale une question « Quelle est la probabilité… » qui n'a pas cette forme.
- **Logarithmes et exponentielles.** Type `expression` : `ln(…)`, `log(…)` (décimal), `exp(…)`,
  `e^(2x)`, `racine(…)`. Clé d'exemple : `reponse = 'ln(2)/ln(1.05)'`.
  - Sans `tolerance`, la valeur exacte est exigée : « 14,2 » est faux, avec le retour « C'est une
    valeur approchée… ».
  - Avec `tolerance = '0,05'`, « ln(2)/ln(1,05) » et « 14,2 » sont justes. L'expression ne doit
    contenir aucune lettre. C'est le bon réglage pour « Au bout de combien d'années… ? ».
  - Une expression à lettres est comparée pour des valeurs tirées entre 0,5 et 3 (et leurs
    opposées) : `ln(x-3)` n'y est pas définie, le lint refuse la clé (E031). Choisir `ln(x+3)`, ou
    demander l'ensemble de définition.
- **Vecteurs, matrices, droites, limites, ensembles.** Le tableau de V2.md §4 donne, pour chaque forme, la clé et ce qui
  est compté juste, faux ou illisible. Une question complète par forme :

```toml
[[question]]
id = 'MATH-105.C1.K11'
type = 'vecteur'
niveau = 1
competences = ['MATH-105:vecteurs']
enonce = '''On donne $\vec{u} = (2 ; -1)$ et $\vec{v} = (1 ; 3)$. Donne $2\vec{u} - \vec{v}$.'''
reponse = '(3 ; -5)'
solution = '''$2 \times 2 - 1 = 3$ et $2 \times (-1) - 3 = -5$.'''
[question.verif]
calcul = '(2*2 - 1 ; 2*(-1) - 3)'

[[question.piege]]
reponse = '(5 ; 1)'
erreur = 'calcul:signe'
retour = '''Tu as ajouté $\vec{v}$. L'énoncé demande de le retirer.'''

[[question]]
id = 'MATH-105.C3.K11'
type = 'matrice'
niveau = 2
competences = ['MATH-105:matrices']
enonce = '''Calcule le produit $\begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix} \begin{pmatrix} 3 & 0 \\ 1 & 4 \end{pmatrix}$, une matrice à $2$ lignes et $2$ colonnes.'''
reponse = '5 ; 8 | 1 ; 4'
solution = '''Chaque nombre est une ligne de la première fois une colonne de la seconde : $1 \times 3 + 2 \times 1 = 5$, etc.'''
[question.verif]
calcul = '1*3 + 2*1 ; 1*0 + 2*4 | 0*3 + 1*1 ; 0*0 + 1*4'

[[question]]
id = 'MATH-103.C3.K11'
type = 'droite'
forme = 'reduite'
niveau = 2
competences = ['MATH-103:derivee_definition']
enonce = '''Donne l'équation réduite de la tangente à la courbe de $f(x) = x^2$ au point d'abscisse $3$.'''
reponse = 'y = 6x - 9'
solution = '''$f(3) = 9$ et $f'(3) = 6$ : $y = 9 + 6(x - 3) = 6x - 9$.'''
[question.verif]
calcul = 'y - 9 = 6(x - 3)'

[[question]]
id = 'MATH-103.C2.K11'
type = 'expression'
forme = 'limite'
niveau = 1
competences = ['MATH-103:limites']
enonce = '''Quelle est la limite de $x^2 - 5x$ quand $x$ tend vers $+\infty$ ?'''
reponse = '+inf'
solution = '''$x^2 - 5x = x(x - 5)$ : les deux facteurs dépassent tout nombre.'''
[question.verif]
calcul = '+inf'

[[question]]
id = 'MATH-103.C2.K12'
type = 'ensemble'
niveau = 1
competences = ['MATH-103:limites']
enonce = '''Quel est l'ensemble de définition de $f(x) = \dfrac{1}{x - 5}$ ?'''
reponse = 'R \ {5}'
solution = '''Le dénominateur est nul en $5$, et seulement là.'''
[question.verif]
calcul = ']-inf ; 5[ U ]5 ; +inf['
```

  - **Dire la taille d'une matrice dans l'énoncé** : la grille de réponse la montre. Si la taille est la question, la
    poser d'abord, à part.
  - **Un vecteur directeur ou un vecteur propre** : `forme = 'colineaire'`, sinon un multiple juste est compté faux.
  - **Demander « une équation »** laisse `type = 'droite'` sans forme ; « l'équation réduite » demande `forme = 'reduite'`.
  - **« Existe-t-elle ? »** : `forme = 'limite'` avec `reponse = 'pas de limite'`. L'énoncé demande la limite dans tous
    les cas, sans laisser deviner.
  - **Une dérivée** : type `expression`, sans forme, sauf si l'énoncé demande de factoriser. Toute écriture égale est
    juste. L'étudiant tape l'expression seule, sans « f'(x) = ».
- **Unités.** L'unité peut être tapée, écrite simplement : `m/s2`, `m^2`, `euros`, `ans`, `jours`
  (liste en V2.md §4). Un seul mot par grandeur dans la clé : `unite = 'ans'`, pas `'an(s)'`.
- **Commandes et sorties de programme : `strict = true`.** Sinon le pliage, qui ne garde que
  les lettres et les chiffres, accepte `python version` pour `python --version`, ou un chemin
  absolu (`/…`) à la place du chemin relatif demandé (`INFO-101 X.Q01` a, b et d).
  - Avec `strict`, on énumère toutes les formes justes dans `acceptees` : `python`, `python3` et
    `py` ; les préfixes `./` et `.\` ; `~/` ; la barre finale ; `cd..` sous Windows.
  - On ajoute un piège pour l'erreur typique, comme le chemin absolu
    (`notion:chemin_absolu_au_lieu_de_relatif`).
  - Un point de contrôle de leçon prend la même règle avec l'attribut `strict=true` :
    `:::point id=P2 type=texte reponse="python --version|python -V|…" strict=true`. Un point
    n'a pas de pièges : la liste `reponse` doit donc couvrir toutes les formes justes.
- **Synonymes.** On accepte ceux qu'un expert taperait : un synonyme français courant, un sigle
  (`VL`), le terme anglais (`face value`). Il en manquait dans `FIN-101.C1.Q07`. Un terme voisin
  mais ambigu (« dépositaire », `FIN-101.C2.Q15`) devient un piège, avec un retour qui demande le
  nom précis du rôle.
- **Majuscules.** `False` et `false` sont tous deux acceptés hors `strict` : c'est délibéré quand
  la notion testée est la valeur, pas l'orthographe.
- **QCM.** Il doit avoir une seule option défendable (`MATH-101.C4.Q02` en avait deux), et chaque
  idée fausse attendue doit être une option (`C1.D06`).
- **Cohérence.** La formulation ne doit contredire aucun jeu de valeurs (`MATH-101.C2.E07`). La
  forme attendue est dite (« Donne un entier »).
- **Ordre des options.** La bonne option peut être la première du fichier : l'app mélange les
  options avant de les montrer. Aucune vue d'export ou d'impression ne doit utiliser l'ordre du
  fichier.

### 6.11 Contrôles qui trompent

- **Renvoi dans un diagnostic initial.** `renvoi` est interdit dans un diagnostic initial
  (`academy/content/diagnostics/`) : le garder en commentaire (`# renvoi = 'FIN-103.C2'`).
- **Lint des diagnostics.** `lint --module diagnostics` est refusé (E012) : utiliser
  `--module DIAG-MATH` (ou `DIAG-PY`, `DIAG-FIN`, `DIAG-PROBA`, `DIAG-ANAFIN`), ou le lint complet.
  `blind_key --module diagnostics` est, lui, valide.
- **Clés concordantes.** Deux clés égales ne prouvent pas que l'énoncé est clair. Sur les premiers
  modules, les secondes clés concordaient toutes, et ce sont les listes d'items douteux (§3) qui ont
  révélé les défauts restants.
- **Charge.** Les premiers modules dépassaient leur budget d'heures, avec des leçons de 4 800 à 8 900
  mots par chapitre. Estimer le temps de lecture (à titre indicatif, 150 mots par minute pour un texte
  technique) et le temps d'exercices de chaque chapitre, et les comparer à `duree_min`.

---

## 7. Ajouter des données gelées et des faits

Un **fait** est un nombre réel que les cours ont le droit de citer. Il est daté, sa source est un fichier de
`academy/content/data/`, et une petite fonction Python le recalcule à chaque test. Un chapitre qui a besoin d'un nombre
réel absent du registre ajoute d'abord le fait, ou écrit « exemple fictif ».

### 7.1 Ajouter un fichier de données

1. **Le droit de le publier.** Vérifier d'abord que la source autorise la redistribution. Sinon, le fichier ne va pas dans
   le dépôt : le décrire dans `academy/content/data/non_publiees.toml`, avec la raison et la commande qui permet de
   l'obtenir chez soi. Le linter (W008), les tests et les labs disent alors clairement ce qui manque.
2. **Le format.** Un CSV en UTF-8, virgule comme séparateur, point décimal, dates sous la forme `AAAA-MM-JJ`. Il est
   **gelé** : une fois publié, il ne change plus, sinon les réponses des cours changeraient.
3. **Les décimales.** Assez pour que les calculs du cours ne changent pas. Pour SPY, 4 décimales : avec 2, 22 rendements
   journaliers de 2025 changent, dont le minimum. Pour un indice, 2 ; pour un taux de change, 4.
4. **`SOURCES.md`.** Ajouter une ligne au tableau de `academy/content/data/SOURCES.md` : fichier, source, ticker, colonnes,
   période, lignes, décimales, et la date d'extraction.

`academy/tools/freeze_data.py` est l'outil qui a fabriqué les CSV de cours et de comptes à partir de données téléchargées
qui ne sont pas publiées. Tu n'en as pas besoin pour ajouter un fichier à la main.

### 7.2 Ajouter un fait

1. Une entrée dans `academy/content/data/faits.toml`, avec exactement les six champs :

   ```toml
   [[fait]]
   id = 'cac40_var_2024_pct'
   description = '''Variation du CAC 40 (indice de prix) en 2024, de la clôture du 2023-12-29 à celle du 2024-12-31, en %.'''
   fichiers = ['cac40_fin_annee.csv']
   valeur = -2.15
   tolerance = 0.005
   affichage = ['-2,15', '2,15', '2{,}15']
   ```

   Cet exemple n'est pas dans le registre : on ne crée un fait que si un contenu en a besoin. La valeur
   exacte, −2,1535 %, est recalculée par la recette à chaque test.
2. **Règles de l'`affichage`, vérifiées par `test_faits.py`.**
   - La première chaîne vaut exactement `valeur`.
   - Toutes ont une virgule décimale et aucun point.
   - Toutes valent `valeur` au signe près : un fait négatif peut avoir `'5,85'` pour « une baisse
     de 5,85 % ».
   - Les formes maths utilisent `{,}` et `\,` (`'5\,881{,}63'`), sans virgule nue.
   - Pas de doublon.
3. **Dates de la description.** Chaque date `AAAA-MM-JJ` de la description doit figurer dans un
   des `fichiers` du fait. Pour les comptes annuels, écrire « exercice 2023 ».
4. **Recette.** Ajouter une fonction dans `academy/tools/facts.py`, nommée exactement comme le
   fait, de 2 à 5 lignes de pandas. On réutilise `_serie(d, fichier)`, `_variation_pct`,
   `_rendements_spy_2025` et `_poste`, et on ajoute la fonction **au tuple de `RECIPES`**. La
   valeur rendue n'est pas arrondie.

   ```python
   def cac40_var_2024_pct(d: Path) -> float:
       return _variation_pct(d, 'cac40_fin_annee.csv', '2023-12-29', '2024-12-31')
   ```

   Pièges de pandas 3 :
   - `parse_dates=['date']` ;
   - `dropna()` avant `pct_change()` ;
   - `resample('YE')` ;
   - `Series.std()` divise par *n* − 1.
5. **Vérifier.**

   ```bash
   python3 -m academy.tools.facts                                   # chaque fait : recette, valeur, écart, ok
   python3 -m pytest tests/academy/test_faits.py -q -p no:cacheprovider
   python3 -m academy lint                                          # E050 et E052 passent
   ```

---

## 8. Ajouter ou vérifier une référence

Le registre est `academy/content/references.toml`.

1. **Champs** : `id` (`^[a-z0-9-]+$`), `type` (`cours`, `livre`, `documentation`,
   `guide`, `programme`, `article`, `texte_officiel`), `titre`, `institution`, `auteurs`, `url`,
   `verifie_le` (`AAAA-MM-JJ`), `note`. Tous sont requis ; `auteurs`, `url`, `verifie_le` et
   `note` peuvent être vides.
2. **Ajout.** Les sources préférées sont listées dans `academy/prompts/master_prompt.md` §7 : universités,
   institutions, textes officiels, publications. Sans vérification, `url` et `verifie_le` restent vides :
   l'interface affiche « référence non vérifiée » et W001 la compte.
3. **Vérification.**
   - Ouvrir la page de l'éditeur ou de l'institution le jour même.
   - Remplir `url` et `verifie_le` avec la date du jour.
   - Écrire dans `note` exactement ce qui a été vu : existence, intitulé, édition, auteurs.
   - Si la page n'a pas pu être ouverte et que l'identité repose sur des résultats de recherche,
     **la note le dit** (« page non ouverte »).
4. **Citation.** Dans une leçon, la citation se fait au niveau d'un cours, d'un livre ou d'un
   texte officiel, avec une phrase « couvre ». Jamais de page, de citation, de titre d'article ni
   de résultat chiffré attribué sans le document ouvert.
5. **Modules juridiques** (matière `HF.juridique_operationnel`). Chaque référence citée doit être
   vérifiée (E054), et le dossier ajoute le critère sur les textes officiels.
6. **Contrôle.** `python3 -m academy lint` : W001 compte les références non vérifiées citées par
   module ; W004 signale un chapitre dont toutes les citations sont non vérifiées.

---

## 9. Modèles à imiter

| Besoin | Modèle |
|---|---|
| Fiche complète d'un module rédigé | `academy/content/modules/MATH-101/module.toml` |
| Leçon en cartes, avec figures à manipuler | `academy/content/modules/MATH-103/C2/cartes.md`, `cartes.toml` |
| Leçon de mathématiques avec démonstrations | `academy/content/modules/MATH-101/C2/lecon.md` |
| Leçon de finance avec faits et aperçu pandas | `academy/content/modules/FIN-101/C3/lecon.md` |
| Leçon Python pour débutant | `academy/content/modules/INFO-101/C1/lecon.md`, `C3/lecon.md` |
| Exercices avec jeux de valeurs et `verif` | `academy/content/modules/MATH-101/C2/exercices.toml` |
| Quiz (12 questions et plus, 20 items et plus) | `academy/content/modules/FIN-101/C2/quiz.toml` |
| Examen | `academy/content/modules/MATH-101/examen.toml` |
| Examen INFO avec labs d'examen (C170) | `academy/content/modules/INFO-101/examen.toml`, `INFO-101/X/L01` à `L03` |
| Labs dont les tests imposent l'énoncé | `academy/content/modules/INFO-101/X/L03/tests.py`, `C1/L01/tests.py` |
| Secondes clés | `academy/content/modules/*/cles_independantes.toml` |
| Projet avec notebook de départ | `academy/content/projets/PRJ-M01.toml`, `PRJ-M01/depart.ipynb` |
| Faits et recettes | `academy/content/data/faits.toml`, `academy/tools/facts.py` |
| Plan d'examen ou de dossier écrit en commentaire de la fiche | `academy/content/modules/MATH-102/module.toml`, `PRO-101/module.toml` |

---

## Annexe : les commandes

```bash
# vérifier
python3 -m academy.tools.controle_chapitre MODULE/C1   # un chapitre en cartes : « prêt à être relu » ou la liste des défauts
python3 -m academy lint [--module ID] [--sans-execution] [--erreurs]
python3 -m academy lint --regles                       # liste des codes
python3 -m pytest tests/academy -q -p no:cacheprovider

# créer
python3 -m academy.tools.new_module MODULE.C3          # les fichiers d'un chapitre de la fiche
python3 -m academy.tools.new_module MODULE --contenu   # tous les chapitres, l'examen ou le dossier, les secondes clés

# voir ce que montre une figure, avant d'écrire la clé
python3 -m academy.tools.manip modele=fonction famille=exponentielle u0=1000 taux=0.05 x=0 x_min=0 x_max=30 x_pas=1

# secondes clés, faits, labs
python3 -m academy.tools.blind_key --module MODULE --manquantes
python3 -m academy.tools.facts
python3 -m academy lab start ID && python3 -m academy lab check ID
```
