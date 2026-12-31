## Cent points {#S1}

:::mission ref=K01 kp=IA-405.C4:reference retour=S4 titre="Cent points"
Un robot livreur choisit entre deux rues. Il vient de rentrer, et son compteur affiche un nombre.
--- apres ---
**Un gain ne dit rien tout seul.** On le compare à une référence, choisie avant d'agir. Au-dessus, on pousse vers l'action. En dessous, on s'en éloigne. En moyenne, le sens de la correction reste le même, et il peut y avoir beaucoup moins de bruit.
:::

:::predire ref=K02 kp=IA-405.C4:politique titre="Un bouton, aucune formule"
Le robot marche mal. Tu as la main sur le bouton.
--- apres ---
**On peut améliorer une conduite sans connaître les règles du monde.** Il suffit d'essayer, de mesurer, et de pousser le réglage du côté qui rapporte.
:::

## Une conduite, un réglage {#S2}

:::exemple ref=K03/3 kp=IA-405.C4:politique pourquoi_apres=1 titre="Ce que rapporte une conduite"
A rapporte 5, B rapporte 10. Le robot prend A avec une chance de 0,8.
--- etape but="Chaque rue selon sa chance" ---
A apporte $0{,}8 \times 5 = 4$. B apporte $0{,}2 \times 10 = 2$.
--- etape but="Le gain moyen" ---
$4 + 2 = 6$. Le robot prend surtout la moins bonne rue : il y a de la place pour progresser.
:::

:::manipuler ref=K04 kp=IA-405.C4:politique modele=fonction famille=affine m=6 p=4 x=0.5 x_min=0 x_max=1 x_pas=0.05 y_min=0 y_max=12 niveau=8.5 nom_x="chance de A" nom_y="gain moyen" sans=formule,racines masquer=antecedent titre="Monter jusqu'à 8,5"
Augmente la chance de A. Où le gain moyen atteint-il la ligne ?
--- apres ---
**Le gain moyen est une droite en fonction de la chance.** Sa pente est l'écart entre les deux gains.
:::

:::carte ref=K05 kp=IA-405.C4:politique lire=def-conduite titre="Du bouton au gain"
Une courbe en S change le réglage en chance.
:::

:::estompe ref=K06 kp=IA-405.C4:politique montrer=0 titre="La pente, en trois pas"
**L'idée** : le réglage fait bouger la chance, et la chance fait bouger le gain.
--- etape but="Le réglage pousse la chance" ---
Deux facteurs, dont l'un est $1 - p$.
--- etape but="La chance pousse le gain" ---
On remplace un B par un A.
--- etape but="Les deux à la suite" ---
Un effet, puis l'autre.
:::

:::classer ref=K07 kp=IA-405.C4:politique titre="Quel sens ?"
Trois villes, trois paires de rues.
:::

:::piege ref=K08 kp=IA-405.C4:politique confiance=oui titre="« Fixons-la à 1 »"
Le chef de projet est pressé.
--- apres ---
**Le hasard de la conduite est ce qui permet d'apprendre.** Il diminue quand les essais s'accumulent. Le couper trop tôt fige une erreur possible.
:::

:::recap refs=P1,K03/1 kp=IA-405.C4:politique titre="La conduite"
:::

## Un essai, une correction {#S3}

:::estompe ref=K10 kp=IA-405.C4:estimer montrer=0 titre="L'astuce du logarithme"
**L'idée** : on ne connaît pas les gains d'avance. On veut une pente que des essais peuvent donner.
--- etape but="Dériver un logarithme" ---
$p$ est à l'intérieur, et il bouge.
--- etape but="Retourner l'égalité" ---
On veut $p'$ tout seul.
--- etape but="Le score de A" ---
On utilise la pente de la courbe en S.
--- etape but="À quoi bon ?" ---
Qu'est-ce qu'une somme de valeurs, chacune multipliée par sa chance ?
:::

:::exemple ref=K11/3 kp=IA-405.C4:estimer pourquoi_apres=1 titre="Un essai par B"
La chance de A vaut 0,4. Le robot tire B et gagne 5.
--- etape but="Le score de B" ---
Monter le réglage éloigne de B. Son score est négatif : $-0{,}4$.
--- etape but="Gain fois score" ---
$5 \times (-0{,}4) = -2$. Le réglage baisse un peu, et B sortira plus souvent.
:::

:::estompe ref=K12 kp=IA-405.C4:estimer montrer=0 titre="Et en moyenne ?"
**L'idée** : un essai est bruyant. On regarde la moyenne de tous les essais possibles.
--- etape but="Si A sort" ---
Le gain de A, fois son score.
--- etape but="Si B sort" ---
Attention au signe.
--- etape but="La moyenne" ---
Chaque cas compte selon sa chance.
--- etape but="La conclusion" ---
Compare avec le calcul direct.
:::

:::carte ref=K13 kp=IA-405.C4:estimer titre="Un tour complet"
Le robot est chargé, la conduite est prête.
:::

:::carte ref=K14 kp=IA-405.C4:estimer lire=prop-log titre="L'estimation, en code"
Une action, un gain, une poussée.
:::

:::piege ref=K09 kp=IA-405.C4:estimer confiance=oui titre="« La méthode est fausse »"
Le collègue montre son écran : le réglage a reculé.
--- apres ---
**On ne juge pas cette méthode sur un pas.** On la juge sur beaucoup de petits pas, dont les erreurs se compensent. D'où l'intérêt de réduire ces erreurs.
:::

:::recap refs=P2,K11/1 kp=IA-405.C4:estimer titre="L'estimation"
:::

## Comparer à une référence {#S4}

:::predire ref=K15 kp=IA-405.C4:reference titre="104 contre 100"
Deux rues presque égales, et de gros gains.
--- apres ---
**Un essai ne voit pas l'écart de 4 points. Il voit 100 points.** La poussée utile est noyée dans une poussée énorme, tantôt vers A, tantôt vers B.
:::

:::exemple ref=K16/3 kp=IA-405.C4:reference pourquoi_apres=1 titre="Une déception"
La chance de A vaut 0,2. Le robot tire B, gagne 30, et la référence est 55.
--- etape but="L'écart à la référence" ---
$30 - 55 = -25$. C'est moins bien que d'habitude.
--- etape but="Fois le score de B" ---
$-25 \times (-0{,}2) = 5$. Le réglage monte, vers A. Sans référence, ce même essai aurait poussé vers B.
:::

:::estompe ref=K17 kp=IA-405.C4:reference montrer=0 titre="A-t-on triché avec la pente ?"
**L'idée** : on calcule ce que la référence retire en moyenne.
--- etape but="Le score moyen" ---
Chaque score compte selon sa chance.
--- etape but="Ce que l'on retire" ---
Un nombre fixe, fois ce score moyen.
--- etape but="La condition" ---
Qu'a-t-il fallu pour sortir le 50 du calcul ?
:::

:::carte ref=K18 kp=IA-405.C4:reference lire=prop-reference titre="Mesurer le bruit"
Même pente, deux références. Compare les deux résultats.
:::

:::estompe ref=K19 kp=IA-405.C4:reference montrer=0 titre="Le gain moyen, mauvaise idée ?"
**L'idée** : une conduite presque décidée, et une référence qui semble naturelle.
--- etape but="Si A sort" ---
A fait à peine mieux que la référence.
--- etape but="Si B sort" ---
C'est rare, et très loin de la référence.
--- etape but="Le bilan" ---
Compare l'écart entre les deux estimations, avant et après.
:::

:::piege ref=K20 kp=IA-405.C4:reference confiance=oui titre="« Une référence par rue »"
L'idée paraît plus fine que la tienne.
--- apres ---
**La référence peut dépendre de la situation, pas de l'action tirée.** Un jour de pluie peut avoir sa propre référence : on connaît la pluie avant de choisir la rue.
:::

:::recap refs=P3,K16/1 kp=IA-405.C4:reference titre="La référence"
:::

## Quand la conduite se bloque {#S5}

:::predire ref=K21 kp=IA-405.C4:bloquer titre="Partir d'une mauvaise marche"
Des chiens robots Aibo, à l'université du Texas à Austin.
--- apres ---
**Une pente ne voit que ses environs.** D'après l'équipe, la marche de départ faisait moins de 150 mm/s. Après environ 3 heures d'essais, les robots atteignaient 291 mm/s.
:::

:::exemple ref=K22/3 kp=IA-405.C4:bloquer pourquoi_apres=1 titre="Une pente qui s'éteint"
A rapporte 60 points de plus. Sa chance vaut déjà 0,9.
--- etape but="La pente de la chance" ---
$0{,}9 \times 0{,}1 = 0{,}09$.
--- etape but="La pente du gain" ---
$0{,}09 \times 60 = 5{,}4$. Au milieu, elle serait de 15. Avec une chance de 0,1, on aurait aussi 5,4 : la pente s'éteint autant du mauvais côté que du bon.
:::

:::estompe ref=K23 kp=IA-405.C4:bloquer montrer=0 titre="Un seul essai de malchance"
**L'idée** : de gros gains, un pas de 0,1, et la mauvaise rue sort la première.
--- etape but="L'estimation" ---
Le gain de B, fois son score.
--- etape but="Le nouveau réglage" ---
On part de 0.
--- etape but="La chance de revoir A" ---
Un ordre de grandeur suffit.
:::

:::carte ref=K24 kp=IA-405.C4:bloquer lire=prop-plat titre="Combien de pas ?"
Une boucle qui s'arrête quand la conduite est presque décidée.
:::

:::carte ref=K25 kp=IA-405.C4:bloquer titre="Le progrès des robots"
Deux vitesses, publiées par Kohl et Stone en 2004.
:::

:::piege ref=K26 kp=IA-405.C4:bloquer confiance=oui titre="« Sur n'importe quel robot »"
La phrase est en gras dans une présentation.
--- apres ---
**Une incertitude ne couvre que ce que l'on a répété.** Pour parler d'autres robots, il faudrait en essayer d'autres, et laisser autant de temps à la personne qui règle à la main.
:::

:::recap refs=P4,K22/1 kp=IA-405.C4:bloquer titre="Le blocage"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-405.C4:politique titre="« Pourquoi la conduite ? »"
Elle dessine une patte de robot au tableau.
--- apres ---
Donne aussi le prix : **« J'apprends directement ce que je veux, mais mes estimations sont bruyantes, et il me faut des essais neufs après chaque changement. »**
:::

:::predire ref=K28 kp=IA-405.C4:estimer titre="« Sans formule ? »"
Il efface la formule du gain, et te tend le feutre.
--- apres ---
En deux phrases : **« La pente d'une chance est la chance, fois la pente de son logarithme. La pente du gain devient donc une moyenne, que j'estime en agissant. »**
:::

:::carte ref=K29 kp=IA-405.C4:reference titre="« Votre avis sur l'article ? »"
Cherche un cas avec des nombres avant de répondre.
:::

:::carte ref=K30 kp=IA-405.C4:bloquer titre="« Il n'apprend plus »"
La courbe d'apprentissage est plate depuis hier.
:::

:::recap refs=K11/2,K16/2 kp=IA-405.C4:reference titre="Avant de partir"
:::
