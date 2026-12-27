## Du hasard à un nombre {#S1}

:::mission ref=K01 kp=PROB-101.C5:prix-juste retour=S5 titre="Un dé, un droit de relancer : combien paierais-tu ?"
On te vend une partie. Quel est le prix juste ? Choisis une réponse et indique ta confiance.
--- apres ---
La relance vaut $3{,}50$ € : garde $4$, $5$ et $6$, relance le reste. $\dfrac{4 + 5 + 6}{6} + \dfrac12 \times 3{,}5 = 4{,}25$ €. Le **droit** de relancer vaut donc $0{,}75$ €. Un droit a un prix, et ce prix se calcule en partant de la fin : c'est ainsi qu'on évalue une option.
:::

:::predire ref=K02 kp=PROB-101.C5:loi titre="Quatre issues, combien de résultats ?"
Le hasard produit des issues ; ton compte en banque, lui, ne voit que le total.
--- apres ---
Une règle qui associe un nombre à chaque issue s'appelle une **variable aléatoire**. Plusieurs issues peuvent donner le même nombre.
:::

:::carte ref=K03 kp=PROB-101.C5:loi lire=def-loi titre="La loi, carte d'identité d'une variable"
La **loi** de $X$ est la liste de ses valeurs, chacune avec sa probabilité. Le total vaut $1$. Avec elle, on répond à toutes les questions : $P(X \leq 2)$ est la somme des probabilités des valeurs qui ne dépassent pas $2$.
:::

:::exemple ref=K04 kp=PROB-101.C5:loi pourquoi_apres=1 titre="Deux obligations, une loi"
Deux prêts de $100$ €, chacun perdu avec une probabilité de $0{,}1$, indépendants. $X$ est la somme récupérée. Quelle est sa loi ?
--- etape but="Lister les valeurs" ---
$X$ vaut $200$, $100$ ou $0$ €.
--- etape but="Le cas du milieu" ---
L'une ou l'autre fait défaut : $2 \times 0{,}9 \times 0{,}1 = 0{,}18$.
--- etape but="Compléter et contrôler" ---
$P(X = 200) = 0{,}81$ et $P(X = 0) = 0{,}01$. Total : $0{,}81 + 0{,}18 + 0{,}01 = 1$.
:::

:::estompe ref=K05 kp=PROB-101.C5:loi montrer=1 parties=b,c titre="Deux opérations, avec de l'aide"
La même méthode, avec des gains et des pertes.
--- etape but="Deux gains" ---
$S = 6$ : $0{,}6 \times 0{,}6 = 0{,}36$.
--- etape but="Un gain et une perte" ---
$S = 1$ : $2 \times 0{,}6 \times 0{,}4 = 0{,}48$.
--- etape but="Lire la loi" ---
$P(S \leq 1) = 1 - 0{,}36 = 0{,}64$.
:::

:::piege ref=K06 kp=PROB-101.C5:loi confiance=oui titre="Un seuil qui n'est pas sur le dé"
--- apres ---
$P(X \leq x)$ existe pour tout nombre $x$. Entre deux valeurs, elle ne bouge pas ; sur une valeur, elle fait un saut.
:::

:::recap refs=K03,P1 titre="Sans regarder"
:::

## Le prix juste {#S2}

:::manipuler modele=loi famille=finie ref=K07 kp=PROB-101.C5:prix-juste titre="Quelle prime pour cette option ?" valeurs=0,10,20 probas=0.5,0.3,0.2 mise=12 mise_min=0 mise_max=12 mise_pas=1 nom_x="gain net" unite_x=€
Une **option** donne un droit pour plus tard, contre une prime payée aujourd'hui. La prime déplace tous les résultats d'un bloc. Baisse-la jusqu'à ce que le point d'équilibre tombe sur $0$.
--- apres ---
À $7$ €, tu perds une fois sur deux et pourtant le contrat est équitable. Le vrai prix d'une option se calcule de la même façon, avec des probabilités ajustées que tu verras plus tard.
:::

:::carte ref=K08 kp=PROB-101.C5:esperance figure=balance lire=def-esperance titre="L'espérance, point d'équilibre"
L'**espérance** est la moyenne des valeurs, pesées par leurs probabilités :
$$E(X) = x_1 p_1 + x_2 p_2 + \dots + x_n p_n.$$
Pose un poids $p_i$ à chaque valeur $x_i$ sur une règle : elle tient en équilibre exactement en $E(X)$. Les physiciens parlent de centre de gravité.
:::

:::exemple ref=K09 kp=PROB-101.C5:esperance pourquoi_apres=2 titre="Gagner moins souvent, gagner quand même"
Une opération rapporte $300$ € avec une probabilité de $0{,}45$ et perd $200$ € sinon (exemple fictif). Est-elle intéressante ?
--- etape but="Peser chaque résultat" ---
$300 \times 0{,}45 = 135$ et $-200 \times 0{,}55 = -110$.
--- etape but="Additionner" ---
$E(X) = 135 - 110 = 25$ €.
--- etape but="Lire le résultat" ---
Elle perd plus souvent qu'elle ne gagne, et laisse pourtant $25$ € par opération, en moyenne : la taille des gains compte autant que leur fréquence.
:::

:::estompe ref=K10 kp=PROB-101.C5:prix-juste montrer=1 titre="Combien de fois faut-il avoir raison ?"
Gagner $400$ €, ou perdre $100$ €. On cherche la probabilité $p$ qui rend l'espérance nulle.
--- etape but="Écrire l'espérance" ---
$E = 400p - 100(1 - p)$.
--- etape but="Réduire" ---
$E = 500p - 100$.
--- etape but="Annuler" ---
$p = \dfrac{100}{500} = 0{,}2$.
:::

:::piege ref=K11 kp=PROB-101.C5:prix-juste confiance=oui titre="Neuf fois sur dix"
--- apres ---
C'est le profil de qui vend des assurances trop peu chères : des gains réguliers, puis un jour qui efface tout. Un taux de réussite, seul, ne veut rien dire.
:::

:::manipuler modele=frequence famille=pari ref=K12 kp=PROB-101.C5:esperance titre="La roulette, longtemps" valeurs=-1,1 probas=19/37,18/37 graine=37 n=0 n_min=0 n_max=2000 n_pas=50 unite_x=€ masquer=esperance
Lance les mises par paquets de $50$ et suis le total. Es-tu perdant tout de suite ?
--- apres ---
Pendant des centaines de tours, le hasard cache l'espérance. Au bout de $2\,000$, ce joueur a perdu $72$ €. Un joueur sur dix environ gagne encore à ce stade. Le casino, lui, additionne les mises de tous les joueurs, tous les soirs.
:::

:::pont ref=K13 kp=PROB-101.C5:prix-juste domaine=finance titre="Le métier du teneur de marché"
Il achète et vend toute la journée, à deux prix différents. La distance entre les deux s'appelle l'écart de prix (*spread*).
--- apres ---
$400$ € sans jamais parier sur le dé. Son travail tient en deux nombres : la valeur juste, et l'écart autour. Son danger : un client qui connaît déjà le résultat du dé.
:::

:::carte ref=K14 kp=PROB-101.C5:prix-juste titre="À toi : brut ou net ?"
Avant de payer pour jouer, la seule question qui compte.
:::

:::pont ref=K15 kp=PROB-101.C5:esperance domaine=ia titre="Comment un programme choisit son coup"
Un programme de jeu essaie des milliers de parties imaginaires, estime la probabilité de chaque résultat, puis compare des espérances.
--- apres ---
$1{,}2$ contre $1$ : il choisit B, le coup risqué. Quatre fois sur cinq, il aura l'air d'avoir eu tort. Juger une décision sur un seul résultat, c'est juger la chance.
:::

:::python kp=PROB-101.C5:esperance titre="L'espérance en quatre lignes"
```python
x = [-10, 0, 20]
p = [0.25, 0.25, 0.5]
e = 0
for i in range(3):
    e = e + x[i] * p[i]
print(e)
```
```sortie
7.5
```
--- apres ---
$-2{,}5 + 0 + 10 = 7{,}5$. La boucle marche telle quelle pour une loi à mille valeurs : il suffit de changer les listes et `range(3)`.
:::

:::recap refs=K08,P2 titre="Sans regarder"
:::

## Additionner sans compter {#S3}

:::predire ref=K16 kp=PROB-101.C5:linearite titre="Dix dés, soixante millions d'issues"
Personne ne va écrire la liste.
--- apres ---
$E(X + Y) = E(X) + E(Y)$. On découpe une question énorme en dix petites, on répond à chacune, on additionne. C'est l'outil le plus rentable du chapitre.
:::

:::estompe ref=K17 kp=PROB-101.C5:linearite montrer=1 titre="Pourquoi les moyennes s'additionnent"
L'idée : calculer l'espérance issue par issue, puis ranger les termes autrement.
--- etape but="Écrire issue par issue" ---
$E(X + Y) = (x_1 + y_1)p_1 + \dots + (x_n + y_n)p_n$.
--- etape but="Développer" ---
$(x_1 + y_1)p_1 = x_1 p_1 + y_1 p_1$, et de même pour les autres.
--- etape but="Ranger" ---
Les $x$ ensemble donnent $E(X)$, les $y$ ensemble donnent $E(Y)$.
--- etape but="Relire les hypothèses" ---
On n'a rien demandé sur le lien entre $X$ et $Y$.
:::

:::carte ref=K18 kp=PROB-101.C5:linearite lire=prop-linearite titre="Un facteur, un montant fixe"
Multiplier tous les résultats par $a$ multiplie la moyenne par $a$. Ajouter $b$ à tous les résultats ajoute $b$ à la moyenne :
$$E(aX + b) = aE(X) + b.$$
:::

:::exemple ref=K19 kp=PROB-101.C5:linearite pourquoi_apres=1 titre="Combien de changements de sens ?"
Une action monte ou baisse chaque jour, une chance sur deux, sans mémoire (exemple fictif). Sur $10$ séances, combien de fois son sens change-t-il d'un jour à l'autre, en moyenne ?
--- etape but="Poser des compteurs" ---
Un compteur par couple de jours voisins : $1$ si le sens change, $0$ sinon. Il y en a $9$.
--- etape but="Un seul compteur" ---
Une chance sur deux : son espérance est $\dfrac12$.
--- etape but="Additionner" ---
$9 \times \dfrac12 = 4{,}5$. Aucun besoin de lister les $1\,024$ trajets.
:::

:::piege ref=K20 kp=PROB-101.C5:linearite confiance=oui titre="Deux positions qui se compensent"
--- apres ---
L'indépendance est inutile pour additionner des espérances. Elle sera indispensable pour additionner des variances. Retiens la différence : elle fait tomber beaucoup de candidats.
:::

:::carte ref=K21 kp=PROB-101.C5:linearite titre="À toi : des défauts tirés sans remise"
Les tirages sont liés. Est-ce que cela te gêne ?
:::

:::recap refs=K18,P3 titre="Sans regarder"
:::

## Mesurer le risque {#S4}

:::predire ref=K22 kp=PROB-101.C5:variance figure=meme-esperance titre="La moyenne des écarts"
Même point d'équilibre, deux risques très différents. Il faut un nombre pour la largeur. Première idée : la moyenne des écarts.
--- apres ---
Cette idée échoue : les écarts à gauche annulent toujours les écarts à droite. Deuxième idée : les élever au **carré**, pour qu'ils soient tous positifs.
:::

:::carte ref=K23 kp=PROB-101.C5:variance lire=def-variance titre="Variance et écart-type"
La **variance** est la moyenne des carrés des écarts à $m = E(X)$ :
$$V(X) = E\big((X - m)^2\big).$$
Son unité est un carré, des euros au carré par exemple. L'**écart-type** $\sigma(X) = \sqrt{V(X)}$ revient à l'unité de départ : c'est la distance typique à la moyenne.
:::

:::exemple ref=K24 kp=PROB-101.C5:variance pourquoi_apres=1 titre="Le risque d'un placement, résolu"
Un placement rapporte $-10$ % (probabilité $0{,}2$), $0$ % ($0{,}5$) ou $10$ % ($0{,}3$). Quel est son écart-type ?
--- etape but="L'espérance d'abord" ---
$-2 + 0 + 3 = 1$ %.
--- etape but="Les carrés des écarts" ---
$(-11)^2 = 121$ ; $(-1)^2 = 1$ ; $9^2 = 81$.
--- etape but="Leur moyenne pondérée" ---
$121 \times 0{,}2 + 1 \times 0{,}5 + 81 \times 0{,}3 = 24{,}2 + 0{,}5 + 24{,}3 = 49$.
--- etape but="La racine" ---
$\sigma = \sqrt{49} = 7$ points : gagner $1$ % en moyenne, à $7$ points près.
:::

:::estompe ref=K25 kp=PROB-101.C5:variance montrer=1 titre="Une formule plus rapide"
L'idée : développer le carré, puis utiliser l'addition des espérances.
--- etape but="Développer" ---
$V(X) = E(X^2 - 2mX + m^2) = E(X^2) - E(2mX) + E(m^2)$.
--- etape but="Sortir ce qui est fixe" ---
$E(2mX) = 2m \times m = 2m^2$, et $E(m^2) = m^2$.
--- etape but="Réduire" ---
$V(X) = E(X^2) - 2m^2 + m^2 = E(X^2) - m^2$. C'est la **formule de König-Huygens** : moyenne des carrés moins carré de la moyenne.
:::

:::carte ref=K26 kp=PROB-101.C5:variance titre="À toi, avec la formule rapide"
Moyenne des carrés, moins carré de la moyenne. Un résultat négatif signale une erreur : une variance ne l'est jamais.
:::

:::piege ref=K27 kp=PROB-101.C5:changer-echelle confiance=oui titre="Doubler la mise"
--- apres ---
$V(aX + b) = a^2 V(X)$, donc $\sigma(aX + b) = \lvert a \rvert\,\sigma(X)$. Le montant fixe $b$ disparaît : il déplace, il n'étale pas.
:::

:::carte ref=K28 kp=PROB-101.C5:changer-echelle titre="À toi : taille et frais"
Deux changements à la fois. Lequel touche au risque ?
:::

:::pont ref=K29 kp=PROB-101.C5:variance domaine=finance titre="Même prix, deux risques"
Miser sur rouge ou sur un numéro coûte la même chose en moyenne : $2{,}70$ % de la mise. Avec rouge, l'écart-type est d'environ $1$ €. Et avec un numéro ?
--- apres ---
Près de six fois plus de risque, pour la même espérance. Deux produits peuvent avoir la même moyenne et ne pas s'adresser à la même personne : il faut toujours **deux** nombres pour décrire un pari.
:::

:::carte ref=K30 kp=PROB-101.C5:diversifier lire=prop-somme titre="Le risque d'une somme"
Si $X$ et $Y$ sont **indépendantes**, leurs variances s'additionnent :
$$V(X + Y) = V(X) + V(Y).$$
Les écarts-types, eux, ne s'additionnent pas : une bonne surprise compense parfois une mauvaise.
:::

:::pont ref=K31 kp=PROB-101.C5:diversifier domaine=finance titre="Cent petites positions plutôt qu'une grosse"
Même espérance au total, un autre découpage.
--- apres ---
Dix fois moins de risque, sans rien perdre en moyenne : c'est la **diversification**. Le calcul tient au mot « indépendantes ». Le jour où tout baisse ensemble, on revient vers $8\,000$ €.
:::

:::recap refs=K26,P4 titre="Sans regarder"
:::

## Comme en entretien {#S5}

:::carte ref=K32 kp=PROB-101.C5:loi titre="À toi : le plus grand de deux dés"
Une loi à construire, puis une espérance. Cherche un comptage rapide.
--- apres ---
Le comptage rapide : « le plus grand ne dépasse pas $k$ » correspond à $k^2$ couples. Et sans calcul, tu sais déjà que la moyenne est au-dessus de $3{,}5$ : garder le meilleur de deux tirages a une valeur.
:::

:::carte ref=K33 kp=PROB-101.C5:esperance titre="À toi : attendre le premier pile"
La réponse tient en une équation d'une ligne.
--- apres ---
Une équation suffit : $m = 1 + \dfrac12 m$. De même, un événement de probabilité $p$ se fait attendre $\dfrac1p$ essais en moyenne. Retiens-le, la question revient sans cesse.
:::

:::carte ref=K34 kp=PROB-101.C5:prix-juste titre="À toi : deux droits de relancer"
Ne pars surtout pas du début.
--- apres ---
Chaque droit supplémentaire vaut moins que le précédent : $6$ € pour le premier, $3{,}60$ € pour le second. On évalue de la même façon, de la fin vers le début, une option que l'on peut exercer à plusieurs dates.
:::

:::carte ref=K35 kp=PROB-101.C5:linearite titre="À toi : la collection complète"
Un monstre à découper en six petites attentes.
--- apres ---
Six attentes qui s'additionnent : $1 + 1{,}2 + 1{,}5 + 2 + 3 + 6$. Le dernier modèle coûte à lui seul plus que les quatre premiers réunis. Finir une collection, c'est surtout attendre la dernière pièce.
:::

:::carte ref=K36 kp=PROB-101.C5:prix-juste confiance=oui titre="À toi : le jeu qui double"
Avant de calculer, dis-toi combien tu paierais vraiment.
--- apres ---
Chaque lancer ajoute $1$ €. Sans plafond, la somme n'aurait pas de fin, et pourtant personne ne paierait $1\,000$ €. L'espérance ne dit pas tout : elle ignore le risque, et la taille de la banque en face.
:::
