## La meilleure joueuse {#S1}

:::mission ref=K01 kp=IA-401.C3:abandon retour=S2 titre="La meilleure joueuse"
Elle marque tous les points. Les autres la regardent.
--- apres ---
**S'entraîner avec des absents rend l'équipe plus solide.** On fait pareil avec les neurones d'un réseau : à chaque pas, on en éteint quelques-uns, au hasard.
:::

:::predire ref=K02 kp=IA-401.C3:donnees titre="Tous vers la gauche"
Pas de budget, pas de temps, pas d'autre chat.
--- apres ---
**Un bon exemple peut en donner dix.** Il suffit de le transformer sans changer la réponse. C'est souvent le remède le plus efficace, et le moins cher.
:::

## L'abandon aléatoire {#S2}

:::exemple ref=K03/3 kp=IA-401.C3:abandon pourquoi_apres=1 titre="Compter les présents"
80 neurones, 25 % éteints.
--- etape but="La part qui reste" ---
75 %.
--- etape but="Le nombre" ---
$80 \times 0{,}75 = 60$ en moyenne. Au pas suivant, ce seront soixante autres. Aucun neurone ne peut compter sur un voisin précis : chacun doit apprendre quelque chose d'utile par lui-même.
:::

:::carte ref=K04 kp=IA-401.C3:abandon titre="Compenser les absents"
Moins de voix. Chacune parle plus fort.
:::

:::estompe ref=K05 kp=IA-401.C3:abandon montrer=0 titre="Deux tirages"
**L'idée** : en moyenne, rien ne doit changer.
--- etape but="Sans abandon" ---
On additionne tout.
--- etape but="Un tirage" ---
Deux présents, doublés.
--- etape but="Un autre tirage" ---
Deux autres présents.
:::

:::carte ref=K06 kp=IA-401.C3:abandon titre="Le masque"
Des 1 et des 0, et une division.
:::

:::carte ref=K07 kp=IA-401.C3:abandon titre="Le jour du match"
Une vraie image, un vrai client.
:::

:::carte ref=K08 kp=IA-401.C3:abandon titre="Un air de famille"
Tu as déjà vu cette idée, avec des arbres.
:::

:::piege ref=K09 kp=IA-401.C3:abandon confiance=oui titre="« Il l'abîme »"
La courbe d'apprentissage est moins belle qu'avant.
--- apres ---
Combien en éteindre ? **Entre 10 et 50 % des neurones cachés, à choisir en validation.** Les petits réseaux en supportent moins.
:::

:::recap refs=P1,K03/1 kp=IA-401.C3:abandon titre="L'abandon"
:::

## Fabriquer des exemples {#S3}

:::exemple ref=K10/3 kp=IA-401.C3:donnees figure=variantes pourquoi_apres=1 titre="Une image, dix-huit versions"
50 images, un miroir, neuf positions.
--- etape but="Par image" ---
$2 \times 9 = 18$ versions.
--- etape but="En tout" ---
$50 \times 18 = 900$ images. Elles ne valent pas neuf cents vraies photos, car elles se ressemblent. Mais le réseau ne peut plus réciter la position exacte d'une oreille.
:::

:::classer ref=K11 kp=IA-401.C3:donnees titre="Même réponse ?"
Mets-toi à la place de celui qui étiquette.
:::

:::carte ref=K13 kp=IA-401.C3:donnees titre="Le miroir"
Les colonnes s'inversent. Et les lignes ?
:::

:::carte ref=K12 kp=IA-401.C3:donnees titre="La Bourse à l'envers"
L'astuce a doublé le fichier en une seconde.
:::

:::piege ref=K14 kp=IA-401.C3:donnees confiance=oui titre="« 99 % »"
Toute l'équipe regarde l'écran. Personne n'ose douter.
--- apres ---
Dans quel ordre faut-il travailler ? **Couper d'abord, fabriquer ensuite.** Et la validation garde ses images d'origine.
:::

:::recap refs=P2,K10/1 kp=IA-401.C3:donnees titre="Les variantes"
:::

## Normaliser en route {#S4}

:::exemple ref=K15/3 kp=IA-401.C3:norme pourquoi_apres=1 titre="Ramener à la même taille"
Valeur 20, moyenne du paquet 5, écart type 10.
--- etape but="L'écart à la moyenne" ---
$20 - 5 = 15$.
--- etape but="En écarts types" ---
$15 / 10 = 1{,}5$. C'est le geste que tu fais déjà sur les colonnes d'un tableau. Ici, on le refait entre les couches, à chaque pas.
:::

:::estompe ref=K16 kp=IA-401.C3:norme montrer=0 titre="Un paquet, à la main"
**L'idée** : moyenne, écart type, puis on ramène.
--- etape but="La moyenne" ---
Quatre valeurs.
--- etape but="L'écart type" ---
À quelle distance de la moyenne sont-elles ?
--- etape but="Ramener" ---
Plus petit que la moyenne : quel signe ?
:::

:::carte ref=K17 kp=IA-401.C3:norme figure=sens titre="Une colonne, un neurone"
Dans quel sens calcule-t-on la moyenne ?
:::

:::carte ref=K18 kp=IA-401.C3:norme lire=def-norme titre="Deux nombres de plus"
On vient de tout ramener à zéro et un. Et on peut le défaire.
:::

:::carte ref=K19 kp=IA-401.C3:norme titre="Seule au guichet"
Pas de paquet, pas de voisins.
:::

:::piege ref=K20 kp=IA-401.C3:norme confiance=oui titre="« C'est un bug »"
Même code, même réseau. Seule la taille du paquet a changé.
--- apres ---
Où rencontre-t-on ce problème ? **Avec de très grandes images : on n'en charge que deux à la fois.** Les modèles de langage, eux, normalisent exemple par exemple.
:::

:::recap refs=P3,K15/1 kp=IA-401.C3:norme titre="La normalisation"
:::

## Doser {#S5}

:::manipuler modele=fonction famille=trinome ref=K21 kp=IA-401.C3:dosage titre="La bonne dose" a=40 b=-32 c=14.4 x=0 x_min=0 x_max=0.8 x_pas=0.05 y_min=0 y_max=16 nom_x="part éteinte" nom_y="erreur de validation" sans=racines,delta,formule masquer=sommet
Fais varier la part de neurones éteints. Où l'erreur est-elle la plus basse ?
--- apres ---
**Un remède a une dose.** Cette courbe est inventée, mais sa forme est courante : trop peu, puis trop.
:::

:::exemple ref=K22/3 kp=IA-401.C3:dosage pourquoi_apres=1 titre="Des poids qui fondent"
Poids 8, pas 0,5, pénalité 0,25.
--- etape but="Le facteur" ---
$1 - 0{,}5 \times 0{,}25 = 0{,}875$.
--- etape but="Le poids" ---
$8 \times 0{,}875 = 7$. À chaque pas, tous les poids fondent un peu. Seuls survivent ceux que les exemples font remonter sans cesse. C'est la pénalité ridge, vue autrement.
:::

:::classer ref=K23 kp=IA-401.C3:dosage titre="Deux modes"
Apprendre et répondre : deux moments très différents.
:::

:::carte ref=K24 kp=IA-401.C3:dosage titre="Le bon passage"
Cinq passages. Lequel garde-t-on ?
:::

:::carte ref=K25 kp=IA-401.C3:dosage titre="91 %, puis 64 %"
Le client a cliqué deux fois. Il est perplexe.
:::

:::piege ref=K26 kp=IA-401.C3:dosage confiance=oui titre="« Tout, à fond »"
Quatre remèdes, quatre réglages, un seul lancement.
--- apres ---
Comment procéder ? **Fais d'abord réciter le réseau, exprès.** S'il en est capable, ajoute un remède à la fois, et garde ceux qui aident.
:::

:::recap refs=P4,K22/1 kp=IA-401.C3:dosage titre="Le dosage"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-401.C3:abandon titre="« L'abandon ? »"
En anglais, on dit *dropout*.
--- apres ---
Ajoute le détail qui compte : **« On compense les absents, et l'on désactive tout en service. »**
:::

:::predire ref=K28 kp=IA-401.C3:donnees titre="« Peu d'images »"
Deux cents photos. Pas une de plus.
--- apres ---
Donne un exemple de limite : **« Un 6 retourné devient un 9. Je vérifie donc chaque transformation à l'œil. »**
:::

:::carte ref=K29 kp=IA-401.C3:norme titre="« Pourquoi normaliser ? »"
Pense à la taille du signal, étage après étage.
:::

:::carte ref=K30 kp=IA-401.C3:dosage titre="« Dans quel ordre ? »"
Il ne demande pas une liste. Il demande des priorités.
:::

:::recap refs=K04/2,K15/2 kp=IA-401.C3:norme titre="Avant de partir"
:::
