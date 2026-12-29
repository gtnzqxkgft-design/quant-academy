## Un programme que l'on relit {#S1}

:::mission ref=K01 kp=INFO-301.C4:style retour=S6 titre="La collègue de juillet"
Tout marche aujourd'hui. Et dans six mois ?
--- apres ---
On lit un programme bien plus souvent qu'on ne l'écrit. Tout ce chapitre fait gagner du temps au lecteur, qui est souvent toi.
:::

:::predire ref=K02 kp=INFO-301.C4:style titre="Court ou clair ?"
Le même calcul, deux écritures.
--- apres ---
Un nom clair ne coûte rien à la machine, et fait gagner du temps à chaque lecture.
:::

## Des noms et une forme {#S2}

:::classer ref=K03 kp=INFO-301.C4:style titre="La forme du nom"
Trois familles de noms.
:::

:::carte ref=K04 kp=INFO-301.C4:style lire=def-style titre="Plus aucun nombre caché"
0,005 et 2 : que veulent dire ces nombres ?
:::

:::exemple ref=K05/1 kp=INFO-301.C4:style pourquoi_apres=1 titre="Mesurer une ligne"
Une ligne décalée de 2 niveaux, puis 80 caractères.
--- etape but="Les espaces" ---
$2 \times 4 = 8$ caractères.
--- etape but="La longueur" ---
$8 + 80 = 88$ caractères.
--- etape but="Le dépassement" ---
$88 - 79 = 9$ de trop. On coupe la ligne en deux.
:::

:::carte ref=K06 kp=INFO-301.C4:style titre="Écris ta première règle"
Un programme qui en surveille un autre.
:::

:::carte ref=K07 kp=INFO-301.C4:style titre="Un commentaire utile"
Une seule ligne de code, trois commentaires possibles.
:::

:::recap refs=P1,K05/2 kp=INFO-301.C4:style titre="Trop long de combien ?"
:::

## Annoncer les types {#S3}

:::predire ref=K08 kp=INFO-301.C4:types titre="Un texte à la place d'un entier"
L'annonce dit `int`.
--- apres ---
Une annotation est une promesse, pas un contrôle. Le **vérificateur de types** compare les promesses entre elles.
:::

:::classer ref=K09 kp=INFO-301.C4:types titre="Lire une signature"
Trois morceaux d'une même ligne.
:::

:::carte ref=K10 kp=INFO-301.C4:types lire=def-types titre="Une entrée, une sortie"
Écris la promesse de `moyenne`.
:::

:::predire ref=K12 kp=INFO-301.C4:types titre="Un avertissement gênant"
Le programme marchait pourtant.
--- apres ---
Un type qui contient `None` t'oblige à penser au cas absent. C'est son principal intérêt.
:::

:::estompe ref=K13 kp=INFO-301.C4:types montrer=2 titre="Zéro n'est pas absent"
**L'idée** : comparer à `None`, jamais « vrai ou faux ».
--- etape but="Ce que vaut 0" ---
`if 0:` est faux, comme `if None:`.
--- etape but="La bonne question" ---
« Est-ce l'objet `None` ? » s'écrit avec `is`.
--- etape but="Le contraire" ---
On compte quand ce n'est **pas** `None`.
:::

:::recap refs=P2,K11/1 kp=INFO-301.C4:types titre="Ce que l'outil est seul à voir"
:::

## Écouter le linter {#S4}

:::predire ref=K14 kp=INFO-301.C4:alertes titre="Une variable que personne ne lit"
`totl` : le linter a remarqué quelque chose.
--- apres ---
Un avertissement ennuyeux cache parfois une vraie erreur. On les traite tous, jusqu'à zéro.
:::

:::piege ref=K15 kp=INFO-301.C4:alertes confiance=oui titre="La liste qui se souvient"
Deux appels, une liste vide par défaut.
--- apres ---
Le piège le plus connu de Python. Il traverse les essais, car le premier appel est toujours juste.
:::

:::estompe ref=K16 kp=INFO-301.C4:alertes montrer=2 titre="Une liste neuve à chaque appel"
**L'idée** : créer la liste **dans** la fonction.
--- etape but="Le signal" ---
`liste=None` : « on ne m'a rien donné ».
--- etape but="La question" ---
A-t-on reçu une liste ?
--- etape but="La création" ---
Sinon, on en fabrique une, vide.
:::

:::piege ref=K17 kp=INFO-301.C4:alertes confiance=oui titre="Le filet trop large"
`except:` rattrape tout.
--- apres ---
Une erreur visible se répare en une minute. Une erreur cachée peut vivre des mois.
:::

:::carte ref=K19 kp=INFO-301.C4:alertes lire=def-linter titre="Un mot déjà pris"
`sum`, `list`, `max` : des noms à laisser à Python.
:::

:::carte ref=K20 kp=INFO-301.C4:alertes titre="La règle qui a trouvé totl"
Créés d'un côté, lus de l'autre.
:::

:::recap refs=P3,K29/1 kp=INFO-301.C4:alertes titre="Une seule liste pour tous"
:::

## Relire {#S5}

:::predire ref=K21 kp=INFO-301.C4:relire titre="40 lignes ou 900 lignes"
Le même soin, au départ.
--- apres ---
Une petite demande est relue vraiment. Une grande est souvent acceptée par fatigue.
:::

:::carte ref=K22 kp=INFO-301.C4:relire titre="Par où commencer"
Quatre étapes, du but au détail.
:::

:::carte ref=K23 kp=INFO-301.C4:relire lire=def-relire titre="La borne oubliée"
Un écart manque à la fin.
:::

:::classer ref=K24 kp=INFO-301.C4:relire titre="Bloquer, discuter, automatiser"
Trois remarques, trois destins.
:::

:::carte ref=K25 kp=INFO-301.C4:relire titre="Le dire bien"
La même remarque, trois façons.
:::

:::carte ref=K26 kp=INFO-301.C4:relire titre="Deux copies, une règle"
Le calcul n'est plus écrit qu'une fois.
:::

:::recap refs=P4,E08/1 kp=INFO-301.C4:relire titre="Relire à son rythme"
:::

## Comme en entretien {#S6}

:::carte ref=K31 kp=INFO-301.C4:relire titre="La pire baisse"
Un calcul de fonds, et une erreur que la machine ne voit pas.
:::

:::piege ref=K27 kp=INFO-301.C4:relire confiance=oui titre="200 lignes écrites par une IA"
Les essais passent.
--- apres ---
Une IA écrit vite, et se trompe avec assurance. Relire devient ton vrai travail.
:::

:::carte ref=K30 kp=INFO-301.C4:types titre="À quoi bon les types ?"
Une question classique.
:::

:::carte ref=K28 kp=INFO-301.C4:relire titre="Un bon code"
Une phrase suffit.
:::

:::recap refs=K29/2,K11/2 kp=INFO-301.C4:alertes titre="Compter les erreurs cachées"
:::
