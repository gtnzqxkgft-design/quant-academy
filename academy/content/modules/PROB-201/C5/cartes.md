## Combien de contrats ? {#S1}

:::mission ref=K01 kp=PROB-201.C5:couverture retour=S6 titre="Dormir quand il pleut"
Un été couvert, et la coopérative perd un tiers de son revenu. Un courtier propose un contrat qui paie ces années-là. « Prenez-en beaucoup », dit-il. La présidente hésite.
--- apres ---
Une couverture se **règle** : trop peu protège mal, trop refait un risque. Le bon nombre dépend de deux choses : le lien entre les deux hasards, et leurs tailles.
:::

:::predire ref=K02 kp=PROB-201.C5:covariance confiance=oui titre="Quatre saisons, deux colonnes"
La trésorière ressort ses carnets. Pour chaque saison, elle note l'écart à la moyenne du revenu, puis celui du contrat.
--- apres ---
Un simple coup d'œil aux **signes** suffit. Reste à dire « de combien ».
:::

## Bouger ensemble {#S2}

:::exemple ref=K03 kp=PROB-201.C5:covariance pourquoi_apres=1 titre="Un nombre pour « ensemble »"
Comment résumer les quatre saisons en un seul nombre, qui dise le sens du lien ?
--- etape but="Multiplier les écarts, saison par saison" ---
$40 \times (-4)$, $40 \times (-28)$, $-40 \times 28$ et $-40 \times 4$.
--- etape but="Prendre la moyenne" ---
$\frac{-160 - 1\,120 - 1\,120 - 160}{4} = -640$.
:::

:::carte ref=K04/1 kp=PROB-201.C5:covariance lire=def-covariance titre="Le mot : covariance"
La moyenne du produit des écarts s'appelle la **covariance** :
$$\operatorname{Cov}(X \,; Y) = E(XY) - E(X)E(Y)$$
Positive : ils montent ensemble. Négative : l'un monte quand l'autre descend.
:::

:::piege ref=K05 kp=PROB-201.C5:covariance confiance=oui titre="Moins six cent quarante millions"
Le courtier refait le calcul en euros, et s'exclame : « Quel lien énorme ! »
--- apres ---
Retiens le **signe** d'une covariance. Pour la force du lien, il faut un nombre sans unité.
:::

:::estompe ref=K06 kp=PROB-201.C5:correlation montrer=0 titre="Enlever les unités"
**L'idée** : diviser par la taille habituelle des deux écarts.
--- etape but="Diviser par les deux écarts-types" ---
$\frac{-640}{40 \times 20} = -0{,}8$.
--- etape but="Changer d'unité pour voir" ---
En euros, le haut et le bas grandissent autant : encore $-0{,}8$.
:::

:::carte ref=K07/1 kp=PROB-201.C5:correlation lire=def-correlation titre="Le mot : corrélation"
$$\rho = \frac{\operatorname{Cov}(X \,; Y)}{\sigma_X\,\sigma_Y}$$
Elle est toujours entre $-1$ et $1$. Aux deux bouts, les points sont **alignés**.
:::

:::carte ref=K08 kp=PROB-201.C5:correlation titre="Pourquoi jamais plus que 1 ?"
Une seule idée : une variance ne peut pas être négative. Remets la démonstration en ordre.
:::

:::piege ref=K09 kp=PROB-201.C5:correlation confiance=oui titre="Une pente minuscule"
Quand $X$ gagne $100$, $Y$ gagne $1$. Le lien paraît faible.
--- apres ---
La corrélation mesure l'**alignement**, pas la pente. Un lien exact peut être tout plat.
:::

:::python kp=PROB-201.C5:covariance titre="La même chose en boucle"
```python
revenu = [40, 40, -40, -40]
contrat = [-4, -28, 28, 4]
total = 0
for i in range(4):
    total = total + revenu[i] * contrat[i]
print(total / 4)
```
```sortie
-640.0
```
--- apres ---
Change un seul nombre et relance : par exemple, mets $28$ à la place de $-28$. Une saison suffit à changer le lien.
:::

:::recap refs=P1,P2 titre="Sans regarder"
:::

## Zéro ne veut pas dire « rien » {#S3}

:::classer ref=K10 kp=PROB-201.C5:zero-pas-independant figure=nuages titre="Quatre nuages"
Chaque point est une journée. Cherche d'abord une **direction**, ensuite l'épaisseur du nuage.
--- apres ---
Le V est un piège : un lien net, et une corrélation nulle. Elle ne voit que les droites.
:::

:::estompe ref=K11 kp=PROB-201.C5:zero-pas-independant montrer=0 titre="Un lien que la corrélation ne voit pas"
**L'idée** : à gauche, le produit $XY$ est négatif ; à droite, il est positif, de même taille.
--- etape but="Calculer E(XY) − E(X)E(Y)" ---
$E(X) = 0$, et $E(XY) = 0$ par symétrie : covariance $0$.
--- etape but="Se demander ce que X apprend sur Y" ---
$X = -0{,}7$ donne $Y = 0{,}7$, sans aucun hasard.
:::

:::pont ref=K12 kp=PROB-201.C5:zero-pas-independant domaine=finance titre="« Il ne dépend pas du marché »"
Un vendeur présente un placement. Il montre un seul nombre : corrélation avec le marché, $0$.
--- apres ---
Indépendants entraîne corrélation nulle. **Jamais l'inverse.** Devant un zéro, demande à voir le nuage.
:::

:::recap refs=K04/2,K07/2 titre="Sans regarder"
:::

## Le risque d'un total {#S4}

:::predire ref=K13 kp=PROB-201.C5:variance-somme confiance=oui titre="Une saline de plus"
La coopérative rachète une seconde saline, de l'autre côté de la baie. Quand l'une souffre, l'autre s'en sort plutôt bien.
--- apres ---
Un risque ajouté peut ne **rien** ajouter. Voici d'où vient ce nombre.
:::

:::estompe ref=K14 kp=PROB-201.C5:variance-somme montrer=0 titre="Le double produit"
**L'idée** : une variance est la moyenne d'un carré. Et $(a + b)^2$ a trois termes.
--- etape but="Développer le carré" ---
$(X' + Y')^2 = X'^2 + Y'^2 + 2X'Y'$.
--- etape but="Prendre la moyenne de chaque terme" ---
$V(X) + V(Y) + 2\operatorname{Cov}(X \,; Y) = 36 + 64 - 28 = 72$.
:::

:::carte ref=K15/1 kp=PROB-201.C5:variance-somme lire=prop-variance-somme titre="Le risque d'un total"
$$V(X + Y) = \sigma_X^2 + \sigma_Y^2 + 2\rho\,\sigma_X\sigma_Y$$
On calcule **toujours** avec les variances. La racine vient à la fin.
:::

:::piege ref=K16 kp=PROB-201.C5:variance-somme confiance=oui titre="Et si l'on soustrait ?"
Bénéfice = ventes − coûts. Les deux sont incertains, et sans lien.
--- apres ---
$V(X - Y) = V(X) + V(Y) - 2\operatorname{Cov}(X \,; Y)$. Seul le terme croisé change de signe.
:::

:::estompe ref=K17 kp=PROB-201.C5:combinaison montrer=0 titre="Un portefeuille à deux actifs"
**L'idée** : chaque part multiplie le risque de son actif. Ensuite, c'est un total comme les autres.
--- etape but="Les deux risques, chacun avec sa part" ---
$0{,}75 \times 20 = 15$ et $0{,}25 \times 40 = 10$ : $225 + 100 = 325$.
--- etape but="Le terme croisé, puis la racine" ---
$325 - 36 = 289$, et $\sqrt{289} = 17$ %.
:::

:::carte ref=K15/2 kp=PROB-201.C5:combinaison lire=prop-portefeuille titre="La formule du portefeuille"
$$V(aX + bY) = a^2\sigma_X^2 + b^2\sigma_Y^2 + 2ab\,\rho\,\sigma_X\sigma_Y$$
Avec $a = b = 1$, on retrouve le total. Essaie.
:::

:::manipuler modele=secante f="racine(450+450*x)" a=0 a_min=-1 a_max=0.8 a_pas=0.1 h=0.1 h_crans=0.1,0.2 x_min=-1 x_max=1 nom_x="corrélation" nom_y="risque du mélange" unite_y=% sans=derivee,formule ref=K18 kp=PROB-201.C5:combinaison titre="Le mélange, selon le lien"
Deux salines, $30$ % de risque chacune, moitié-moitié. Déplace la corrélation, et regarde le risque du mélange.
--- apres ---
À $1$, mélanger ne sert à rien. Partout ailleurs, on **gagne**, sans rien prévoir. C'est toute l'idée de la diversification.
:::

:::recap refs=P3,P4 titre="Sans regarder"
:::

## Régler la couverture {#S5}

:::manipuler modele=fonction famille=trinome a=400 b=-1280 c=1600 x=0 x_min=0 x_max=4 x_pas=0.1 nom_x="contrats achetés" nom_y="variance du total" sans=racines,delta,formule masquer=sommet ref=K19 kp=PROB-201.C5:couverture titre="Le bas de la courbe"
Chaque contrat change la variance du revenu. Fais glisser le nombre de contrats, et trouve le point le plus bas.
--- apres ---
Une couverture a un **meilleur** nombre. Au-delà, chaque contrat de plus ajoute du risque.
:::

:::predire ref=K30 kp=PROB-201.C5:couverture confiance=oui titre="Un lien fort protège-t-il beaucoup ?"
Le courtier affiche fièrement sa corrélation : $-0{,}8$. Parie avant de calculer.
--- apres ---
Une corrélation de $0{,}8$ semble énorme. Elle laisse pourtant plus de la moitié du risque.
:::

:::estompe ref=K20 kp=PROB-201.C5:couverture montrer=0 figure=parabole titre="Combien de risque reste-t-il ?"
**L'idée** : remplacer $h$ par $1{,}6$, puis revenir à l'écart-type.
--- etape but="La variance au point le plus bas" ---
$400 \times 2{,}56 - 1\,280 \times 1{,}6 + 1\,600 = 576$.
--- etape but="La racine" ---
$\sqrt{576} = 24$ : il reste $60$ % du risque de départ.
:::

:::carte ref=K21/1 kp=PROB-201.C5:couverture lire=prop-couverture titre="La règle de couverture"
$$h = -\rho\,\frac{\sigma_X}{\sigma_Y} \qquad \text{risque restant} : \sigma_X\sqrt{1 - \rho^2}$$
Le rapport des tailles, corrigé par la corrélation.
:::

:::python kp=PROB-201.C5:couverture titre="Essayer tous les nombres"
```python
from math import sqrt
meilleur = 1000
for i in range(41):
    h = i / 10
    risque = sqrt(400 * h**2 - 1280 * h + 1600)
    if risque < meilleur:
        meilleur = risque
        choix = h
print(choix, round(meilleur, 1))
```
```sortie
1.6 24.0
```
--- apres ---
Deux chemins, un même nombre. Quand tu doutes d'une formule, une boucle qui essaie tout est un bon témoin.
:::

:::estompe ref=K22 kp=PROB-201.C5:normales montrer=0 titre="Deux récoltes, deux cloches"
**L'idée** : « B dépasse A » veut dire « $A - B$ est négatif ». Et la différence de deux normales **indépendantes** est normale.
--- etape but="La loi de la différence" ---
Moyenne $31 - 26 = 5$, variance $9 + 16 = 25$.
--- etape but="Centrer et réduire" ---
$z = \frac{0 - 5}{5} = -1$, et $\Phi(-1) \approx 0{,}159$.
:::

:::pont ref=K23/1 kp=PROB-201.C5:normales domaine=physique titre="Pythagore et les erreurs"
Un laboratoire additionne deux longueurs, chacune mesurée avec une petite erreur. Les deux erreurs n'ont aucun lien.
--- apres ---
Les risques sans lien s'additionnent comme les côtés d'un triangle rectangle : le total est l'**hypoténuse**.
:::

:::recap refs=P5,K21/2,K23/2 titre="Sans regarder"
:::

## Comme un quant {#S6}

:::carte ref=K29 kp=PROB-201.C5:zero-pas-independant confiance=oui titre="À toi : la ligne fausse"
Un candidat parle vite, avec de bons chiffres. L'une de ses trois phrases le trahit.
:::

:::carte ref=K24 kp=PROB-201.C5:couverture titre="À toi : la moitié du risque"
**Par où attaquer** : écris la part de risque qui **reste**, puis demande qu'elle vaille un demi.
:::

:::carte ref=K26 kp=PROB-201.C5:correlation titre="À toi : la première et le total"
**Par où attaquer** : la première saison fait partie du total. Avec les trois autres, elle n'a aucun lien.
:::

:::carte ref=K25 kp=PROB-201.C5:normales titre="À toi : un angle"
**Dessine** : deux normales indépendantes forment un nuage rond. Une information enlève la moitié du plan.
:::

:::carte ref=K28 kp=PROB-201.C5:variance-somme titre="À toi : le plus petit et le plus grand"
**Par où attaquer** : aucune intégrale. Que vaut le plus petit **plus** le plus grand ?
:::

:::carte ref=K27 kp=PROB-201.C5:correlation titre="À toi : l'ami de mon ami"
**Encadre** d'abord avec ton intuition. Puis calcule les deux bouts, et regarde l'écart.
:::
