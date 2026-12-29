## Cinquante fois plus vite {#S1}

:::mission ref=K01 kp=INFO-203.C5:vectoriser retour=S6 titre="Le même calcul, deux vitesses"
Même résultat, même ordinateur.
--- apres ---
Écrire un calcul pour tout un tableau s'appelle le **vectoriser**. Une simulation d'une heure peut alors tenir en une minute.
:::

:::predire ref=K02 kp=INFO-203.C5:vectoriser titre="Avec, puis sans"
La boucle et le masque disent-ils la même chose ?
--- apres ---
Une version lente et simple reste utile : elle sert à vérifier la version rapide.
:::

## Écrire sans boucle {#S2}

:::classer ref=K04 kp=INFO-203.C5:vectoriser titre="Trois boucles, trois lignes"
Que fait un tour ?
:::

:::carte ref=K03 kp=INFO-203.C5:vectoriser lire=def-vectoriser titre="Un plus haut par chemin"
Aucun `for`, même avec un million de chemins.
:::

:::predire ref=K30 kp=INFO-203.C5:vectoriser titre="Une petite ligne, un grand tableau"
Deux formes différentes.
--- apres ---
Quand les colonnes correspondent, NumPy répète la petite ligne partout.
:::

:::piege ref=K05 kp=INFO-203.C5:vectoriser confiance=oui titre="Où mettre la boucle ?"
Cette fois, il en faut une.
--- apres ---
La boucle va sur la dimension la plus **courte**. NumPy s'occupe de la plus longue.
:::

:::estompe ref=K06 kp=INFO-203.C5:vectoriser figure=colonne montrer=2 titre="Tous les scénarios, jour après jour"
**L'idée** : un tour de boucle fait avancer tout le monde d'un jour.
--- etape but="Le départ" ---
Un zéro par scénario.
--- etape but="La boucle" ---
Un tour par jour.
--- etape but="Un tour" ---
Garder une part, ajouter la colonne du jour.
:::

:::recap refs=P1,K08/1 kp=INFO-203.C5:vectoriser titre="De tête"
:::

## Le temps et la mémoire {#S3}

:::carte ref=K09 kp=INFO-203.C5:mesurer titre="Lancer le chrono"
On mesure avant d'optimiser.
:::

:::carte ref=K14 kp=INFO-203.C5:mesurer titre="Cinq mesures"
Le même calcul, et une durée bizarre.
:::

:::exemple ref=K15/1 kp=INFO-203.C5:mesurer pourquoi_apres=1 titre="Accélérer la bonne partie"
Une partie prend 60 % du temps. On la rend 3 fois plus rapide.
--- etape but="Ce qu'il en reste" ---
$60 \div 3 = 20$ %.
--- etape but="Le gain" ---
$60 - 20 = 40$ % du temps total.
:::

:::piege ref=K11 kp=INFO-203.C5:mesurer confiance=oui titre="Mémoire pleine"
Un tableau trop grand d'un seul coup.
--- apres ---
On n'a pas besoin de garder les scénarios, seulement ce qui sert à calculer la moyenne et son erreur.
:::

:::estompe ref=K12 kp=INFO-203.C5:mesurer montrer=2 titre="Réunir les paquets"
**L'idée** : tous les paquets n'ont pas la même taille, donc pas le même poids.
--- etape but="Chaque paquet" ---
Sa moyenne, fois sa taille : on retrouve son total.
--- etape but="Le nombre de scénarios" ---
La somme des tailles.
--- etape but="La moyenne de tous" ---
Le grand total, divisé par ce nombre.
:::

:::recap refs=P2,K10/1,K07/1 kp=INFO-203.C5:mesurer titre="Des octets et des secondes"
:::

## Refaire, et comparer {#S4}

:::classer ref=K16 kp=INFO-203.C5:reproduire titre="Qu'est-ce qui change ?"
Le résultat, le temps, ou rien.
:::

:::predire ref=K17 kp=INFO-203.C5:reproduire titre="Graine 1, graine 2"
Deux graines voisines.
--- apres ---
Des graines voisines ne donnent pas des suites voisines.
:::

:::piege ref=K18 kp=INFO-203.C5:reproduire confiance=oui titre="Un match équitable"
Deux stratégies, un simulateur.
--- apres ---
On appelle cela des **tirages communs**. La même idée sert à comparer deux prix, deux réglages, deux modèles.
:::

:::carte ref=K20 kp=INFO-203.C5:reproduire titre="Au huitième chiffre"
Deux ordinateurs, une graine.
:::

:::recap refs=P3,K19/1,K21/1 kp=INFO-203.C5:reproduire titre="Des écarts plus petits"
:::

## Un résultat qu'on peut défendre {#S5}

:::carte ref=K23 kp=INFO-203.C5:defendre titre="Le contrôle automatique"
Une ligne à garder dans chaque programme.
:::

:::classer ref=K26 kp=INFO-203.C5:defendre titre="Trois fautes, trois contrôles"
Aucun contrôle ne voit tout.
:::

:::piege ref=K24 kp=INFO-203.C5:defendre confiance=oui titre="Sept chiffres après la virgule"
L'ordinateur en affiche beaucoup.
--- apres ---
Un nombre trop précis fait moins sérieux qu'un nombre honnête. La fourchette dit combien de chiffres garder.
:::

:::recap refs=P4,K28/1 kp=INFO-203.C5:defendre titre="Les bornes"
:::

## Comme un quant {#S6}

:::carte ref=K22 kp=INFO-203.C5:defendre lire=met-rapport titre="Un prix pour demain"
Cinq gestes, un seul gros calcul.
:::

:::carte ref=K25 kp=INFO-203.C5:defendre titre="Un programme qui se contrôle"
Six lignes en désordre.
:::

:::carte ref=K29 kp=INFO-203.C5:vectoriser titre="Douze mois, douze volatilités"
Une seule multiplication.
:::

:::carte ref=K27 kp=INFO-203.C5:vectoriser titre="L'option à barrière"
Tout le module, en sept lignes.
:::

:::recap refs=K13/1,K19/2 kp=INFO-203.C5:mesurer titre="Plus vite, plus juste"
:::
