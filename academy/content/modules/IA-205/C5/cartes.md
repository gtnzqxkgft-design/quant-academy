## Module introuvable {#S1}

:::mission ref=K01 kp=IA-205.C5:boite retour=S2 titre="Chez moi, ça marche"
Tu as copié tes fichiers un par un, sans rien oublier.
--- apres ---
**Un programme ne voyage jamais seul.** Tu sauras l'emballer avec ce qu'il lui faut, sortir les clés du code, dresser des contrôles qui disent non, et revenir en arrière en quelques minutes.
:::

:::predire ref=K02 kp=IA-205.C5:chaine titre="Vingt-trois étapes"
La procédure tient sur trois pages, très bien écrites.
--- apres ---
Une publication rare est une grosse publication. **Rendre le geste facile, c'est le rendre petit et fréquent.**
:::

## La boîte qui marche partout {#S2}

:::classer ref=K03 kp=IA-205.C5:boite titre="Dedans, ou dehors ?"
La boîte sera copiée sur dix serveurs.
:::

:::carte ref=K04 kp=IA-205.C5:boite titre="La recette de la boîte"
Chaque couche repose sur la précédente.
:::

:::exemple ref=K05/3 kp=IA-205.C5:boite pourquoi_apres=1 titre="Vingt changements"
90 secondes de bibliothèques, 3 secondes de code.
--- etape but="Ce qui est repris" ---
La couche des bibliothèques n'a pas bougé : 90 secondes gagnées.
--- etape but="Sur la semaine" ---
$20 \times 90 = 1800$ secondes, soit une demi-heure. Il a suffi de mettre le code en dernier.
:::

:::carte ref=K06 kp=IA-205.C5:boite titre="Des versions fixées"
La liste marche aujourd'hui. Et dans six mois ?
:::

:::piege ref=K07 kp=IA-205.C5:boite confiance=oui titre="« Pareil en ligne »"
La boîte est exactement la même, au bit près.
--- apres ---
Comment réduire l'écart ? **Un lieu d'essai, réglé comme le vrai**, avec de fausses données et dix demandes à la fois.
:::

:::recap refs=P1,K05/1 kp=IA-205.C5:boite titre="La boîte"
:::

## Réglages et secrets {#S3}

:::classer ref=K08 kp=IA-205.C5:reglage titre="Où cela va-t-il ?"
Change-t-il d'un lieu à l'autre ? Est-il dangereux ?
:::

:::carte ref=K09 kp=IA-205.C5:reglage titre="Refuser de démarrer"
Avant le premier client, une dernière vérification.
:::

:::carte ref=K10 kp=IA-205.C5:reglage titre="Effacée au commit suivant"
Trois minutes seulement, et personne n'a rien dit.
:::

:::exemple ref=K11/3 kp=IA-205.C5:reglage pourquoi_apres=1 titre="Trois lieux"
4 réglages et 3 secrets dans chacun.
--- etape but="Un lieu" ---
$4 + 3 = 7$ valeurs.
--- etape but="Les trois" ---
$3 \times 7 = 21$ valeurs. À la main, une erreur est presque sûre : le service doit vérifier au démarrage.
:::

:::carte ref=K12 kp=IA-205.C5:reglage titre="Deux clés"
Une seule suffirait, en apparence.
:::

:::piege ref=K13 kp=IA-205.C5:reglage confiance=oui titre="Vingt euros, en dur"
Le nombre n'a pas bougé depuis un an.
--- apres ---
Qu'est-ce qui mérite d'être un réglage ? **Ce que tu voudrais changer un samedi, depuis ton téléphone.**
:::

:::recap refs=P2,K11/1 kp=IA-205.C5:reglage titre="Hors du code"
:::

## Les contrôles avant la porte {#S4}

:::carte ref=K14 kp=IA-205.C5:chaine titre="Dans quel ordre ?"
Regarde les durées.
:::

:::exemple ref=K15/3 kp=IA-205.C5:chaine pourquoi_apres=1 titre="S'arrêter tôt"
4 s, 45 s, puis 900 s. Le deuxième échoue.
--- etape but="Le temps passé" ---
$4 + 45 = 49$ secondes.
--- etape but="Le temps évité" ---
Les 900 secondes du jeu de test : un quart d'heure, et le prix de tous ses appels.
:::

:::estompe ref=K16 kp=IA-205.C5:chaine figure=chaine montrer=2 titre="La chaîne en Python"
**L'idée** : on avance tant que tout va bien.
--- etape but="Noter" ---
Un contrôle lancé est noté, réussi ou non.
--- etape but="Sortir" ---
`break` arrête la boucle.
--- etape but="Écrire la condition" ---
Dans quel cas sort-on ?
:::

:::carte ref=K17 kp=IA-205.C5:chaine titre="Quand on y pense"
Lundi, oui. Jeudi, on a oublié.
:::

:::carte ref=K18 kp=IA-205.C5:chaine titre="La note minimale"
La version est presque bonne.
:::

:::piege ref=K19 kp=IA-205.C5:chaine confiance=oui titre="Il finit par passer"
Trois clics de plus, et la version part.
--- apres ---
D'où vient souvent l'hésitation ? **D'une heure, d'un ordre, ou d'un tirage au hasard dans l'essai.** Fixe-les, et il devient fiable.
:::

:::recap refs=P3,K15/1 kp=IA-205.C5:chaine titre="La chaîne"
:::

## Publier sans surprise {#S5}

:::exemple ref=K20/3 kp=IA-205.C5:publier pourquoi_apres=1 titre="Petit et souvent"
90 changements, 15 publications par mois.
--- etape but="Par publication" ---
$90 \div 15 = 6$ changements.
--- etape but="Le jour d'une panne" ---
Six suspects, au lieu de quatre-vingt-dix. L'enquête dure une heure, pas une semaine.
:::

:::carte ref=K21 kp=IA-205.C5:publier titre="La fiche d'une version"
Dans un mois, on te demandera ce qui tournait ce jour-là.
:::

:::classer ref=K22 kp=IA-205.C5:publier titre="Ajouter, puis retirer"
L'ancien code et le nouveau vivent ensemble quelques minutes.
:::

:::manipuler ref=K23 kp=IA-205.C5:publier modele=fonction famille=affine m=15 p=0 x=0 x_min=0 x_max=16 x_pas=1 y_min=0 y_max=260 nom_x="publications" nom_y="minutes gagnées" niveau=180 sans=formule,racines masquer=antecedent titre="Automatiser, ou pas ?"
Avance publication par publication.
:::

:::estompe ref=K24 kp=IA-205.C5:publier montrer=2 titre="La version à remettre"
**L'idée** : la plus récente parmi les bonnes.
--- etape but="Les candidates" ---
Toutes, sauf la dernière, qui vient de casser.
--- etape but="Les bonnes" ---
On ne garde que celles qui marchaient.
--- etape but="Choisir" ---
Laquelle rends-tu ?
:::

:::carte ref=K25 kp=IA-205.C5:publier titre="Une boîte de 4 Go"
Le code, lui, pèse deux mégaoctets.
:::

:::piege ref=K26 kp=IA-205.C5:publier confiance=oui titre="Vendredi, 18 heures"
Les bureaux se vident, l'idée paraît bonne.
--- apres ---
Et le mardi, que fais-tu après l'envoi ? **Tu restes une demi-heure devant les pannes et l'attente**, un doigt sur le retour en arrière.
:::

:::recap refs=P4,K20/1 kp=IA-205.C5:publier titre="La publication"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-205.C5:boite titre="Un conteneur, sans jargon"
La question vient de la directrice commerciale.
--- apres ---
Ajoute l'intérêt pour elle : **« il démarre pareil chez nous et chez le client, en une minute »**.
:::

:::predire ref=K28 kp=IA-205.C5:reglage titre="Où sont vos clés ?"
On attend une réponse sans hésiter.
--- apres ---
Prépare la question suivante : **« et comment en change-t-on une ? »** Réponse : en deux minutes, sans publier.
:::

:::carte ref=K29 kp=IA-205.C5:chaine titre="Qui dit non ?"
Le chef est pressé, le client aussi.
:::

:::piege ref=K30 kp=IA-205.C5:publier confiance=oui titre="Revenir en arrière"
La question arrive toujours à la fin.
--- apres ---
Pourquoi l'essayer un jour calme ? **Un retour jamais essayé est un espoir, pas un plan.**
:::

:::recap refs=K20/2,K15/2 kp=IA-205.C5:publier titre="Avant le grand public"
:::
