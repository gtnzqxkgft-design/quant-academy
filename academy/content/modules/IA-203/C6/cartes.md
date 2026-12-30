## Vendredi, tout marchait {#S1}

:::mission ref=K01 kp=IA-203.C6:seuil retour=S2 titre="Les factures vont mieux, les contrats non"
Lundi matin, trois messages t'attendent déjà.
--- apres ---
**Une amélioration peut casser ailleurs.** Un seuil écrit d'avance, un score par famille et un test lancé à chaque changement te préviennent avant tes utilisateurs.
:::

:::predire ref=K02 kp=IA-203.C6:regression titre="84, puis 86"
Le tableau de bord est vert.
--- apres ---
Une moyenne additionne tout. **Demande toujours le détail** : c'est là que se cachent les mauvaises surprises.
:::

## Un seuil avant de publier {#S2}

:::carte ref=K03 kp=IA-203.C6:seuil titre="Quand l'écrire ?"
Une ligne dans un fichier. Le moment compte plus que le nombre.
:::

:::exemple ref=K04/3 kp=IA-203.C6:seuil pourquoi_apres=1 titre="90 % de cent vingt"
Combien de réponses justes au minimum ?
--- etape but="La part" ---
$0.9 \times 120 = 108$.
--- etape but="Ce que cela permet" ---
Douze erreurs au plus. Écrit ainsi, le seuil se comprend mieux.
:::

:::classer ref=K05 kp=IA-203.C6:seuil titre="Quelle exigence ?"
Demande-toi qui relit, et ce que coûte une erreur.
:::

:::carte ref=K06 kp=IA-203.C6:seuil titre="Chaque famille a son seuil"
Une seule famille trop basse, et rien ne part.
:::

:::piege ref=K07 kp=IA-203.C6:seuil confiance=oui titre="À un point près"
Il est 18 h, et tout le monde veut rentrer.
--- apres ---
Un seuil peut-il changer ? **Oui, un autre jour**, avec une raison écrite, et sans avoir le résultat sous les yeux.
:::

:::recap refs=P1,K04/1 kp=IA-203.C6:seuil titre="Les seuils"
:::

## Ce que la moyenne cache {#S3}

:::classer ref=K08 kp=IA-203.C6:regression titre="Avant, après"
Trois questions, trois histoires.
:::

:::exemple ref=K09/3 kp=IA-203.C6:regression pourquoi_apres=1 titre="Trente points, presque invisibles"
Une famille de 50 questions perd 30 points. Le jeu en compte 500.
--- etape but="Les questions perdues" ---
$0.3 \times 50 = 15$.
--- etape but="Sur tout le jeu" ---
$15 \div 500 = 0.03$ : trois points seulement.
:::

:::estompe ref=K10 kp=IA-203.C6:regression montrer=0 figure=familles titre="Contrats et factures"
**L'idée** : le score général monte, une famille tombe.
--- etape but="Le score général" ---
Les deux familles ensemble.
--- etape but="Les factures" ---
Sur leurs cinquante questions.
--- etape but="La décision" ---
Qui sera mécontent lundi ?
:::

:::carte ref=K11 kp=IA-203.C6:regression titre="L'alarme"
Deux tableaux de scores, une tolérance.
:::

:::carte ref=K12 kp=IA-203.C6:regression titre="Dix points sur dix questions"
Le pourcentage fait peur. Compte les questions.
:::

:::piege ref=K13 kp=IA-203.C6:regression confiance=oui titre="86, et encore 86"
Le graphique est tout plat.
--- apres ---
Comment le voir ? **Compte les gagnées et les perdues**, jamais seulement leur différence.
:::

:::recap refs=P2,K09/1 kp=IA-203.C6:regression titre="Les régressions"
:::

## Un test à chaque changement {#S4}

:::carte ref=K14 kp=IA-203.C6:automatique titre="Du changement à la publication"
Du plus rapide au plus lent.
:::

:::exemple ref=K15/3 kp=IA-203.C6:automatique pourquoi_apres=1 titre="Le prix de la tranquillité"
200 questions à 0,01 €, 25 fois par mois.
--- etape but="Un passage" ---
$200 \times 0.01 = 2$ €.
--- etape but="Le mois" ---
$2 \times 25 = 50$ €.
:::

:::estompe ref=K16 kp=IA-203.C6:automatique montrer=0 titre="Une minute, ou quinze ?"
**L'idée** : un test trop lent, on finit par l'oublier.
--- etape but="Tout, à chaque fois" ---
Huit changements par jour.
--- etape but="Le court, puis le complet" ---
Compte aussi celui du soir.
--- etape but="La règle" ---
Quand n'as-tu pas le choix ?
:::

:::carte ref=K17 kp=IA-203.C6:automatique titre="Trois états"
Rouge, orange, vert, en six lignes.
:::

:::carte ref=K18 kp=IA-203.C6:automatique titre="Personne n'a rien touché"
Le message est arrivé à trois heures du matin.
:::

:::piege ref=K19 kp=IA-203.C6:automatique confiance=oui titre="Relance, ça va passer"
Au troisième essai, la case devient verte.
--- apres ---
Que faire d'un test qui hésite ? **Lance trois fois chaque question, et garde la majorité.** Si le résultat hésite encore, l'outil hésite vraiment.
:::

:::recap refs=P3,K15/1 kp=IA-203.C6:automatique titre="Le test automatique"
:::

## La troisième pièce du moteur {#S5}

:::carte ref=K20 kp=IA-203.C6:piece titre="Pourquoi te croire ?"
Un recruteur a dix minutes, et il en a vu d'autres.
:::

:::manipuler ref=K23 kp=IA-203.C6:piece modele=fonction famille=affine m=8 p=28 x=0 x_min=0 x_max=12 x_pas=1 y_min=0 y_max=130 nom_x="soirs" nom_y="questions corrigées" niveau=100 sans=formule,racines masquer=antecedent titre="Jusqu'à cent"
Avance soir après soir.
:::

:::exemple ref=K22/3 kp=IA-203.C6:piece pourquoi_apres=1 titre="Le taux d'inventions"
40 questions sans réponse, 36 refus.
--- etape but="Les inventions" ---
$40 - 36 = 4$.
--- etape but="Le taux" ---
$4 \div 40 = 0.1$ : une fois sur dix.
:::

:::estompe ref=K21 kp=IA-203.C6:piece montrer=0 titre="Répondre, ou refuser"
**L'idée** : deux façons de réussir, deux taux à montrer.
--- etape but="Le score général" ---
Les bonnes réponses et les bons refus.
--- etape but="Les refus" ---
Sur les questions sans réponse.
--- etape but="La suite" ---
Lequel des deux taux est le plus bas ?
:::

:::carte ref=K24 kp=IA-203.C6:piece titre="Le journal des versions"
Dans un mois, tu auras oublié ce que tu as changé.
:::

:::carte ref=K25 kp=IA-203.C6:piece titre="Une ligne du tableau"
Un nom, un score, rien de plus.
:::

:::piege ref=K26 kp=IA-203.C6:piece confiance=oui titre="97 % de réussite"
C'est écrit en très gros.
--- apres ---
Que montrer à la place ? **Le nombre de questions, qui les a écrites, la marge, et dix réponses fausses.**
:::

:::travail duree=120 titre="La troisième pièce de ton moteur"
Donne un tableau de résultats à ton moteur : cent questions corrigées à la main, un programme qui les pose, et un score par famille que tout le monde peut refaire.
--- grille ---
- Cent questions, dont vingt sans réponse dans les documents.
- Le corrigé est écrit avant de lancer l'outil, et vingt questions restent cachées jusqu'à la fin.
- Une seule commande refait le tableau en entier.
- Le tableau donne un score, une marge et un nombre de questions par famille.
- Les seuils sont écrits dans un fichier, et le programme s'arrête si l'un d'eux n'est pas atteint.
- Dix réponses fausses sont montrées, avec leur cause.
--- apres ---
Garde ce tableau : chaque pièce que tu ajouteras devra **le faire monter, ou au moins ne pas l'abîmer**.
:::

:::recap refs=P4,K22/1 kp=IA-203.C6:piece titre="La pièce"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-203.C6:seuil titre="À partir de quel score ?"
On attend un nombre, et une raison.
--- apres ---
Ajoute la suite : **un utilisateur sur dix d'abord**, puis tout le monde si rien ne casse en une semaine.
:::

:::predire ref=K28 kp=IA-203.C6:automatique titre="Vendredi, 18 h"
Tout le monde a déjà vécu cette histoire.
--- apres ---
Cette réponse montre que tu penses **à l'équipe**, pas seulement à ton code.
:::

:::carte ref=K29 kp=IA-203.C6:regression titre="Et qu'est-ce qui a baissé ?"
Le sourire a disparu. La question est sérieuse.
:::

:::piege ref=K30 kp=IA-203.C6:piece confiance=oui titre="Puis-je refaire vos chiffres ?"
Ton projet est ouvert à l'écran.
--- apres ---
Comment t'y préparer ? **Demande à un ami de lancer ton projet sans ton aide.** Ce qu'il ne comprend pas, un recruteur ne le comprendra pas non plus.
:::

:::recap refs=K09/2,K22/2 kp=IA-203.C6:piece titre="Avant les agents"
:::
