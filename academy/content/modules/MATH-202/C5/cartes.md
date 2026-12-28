## Des colonnes au lieu de rectangles {#S1}

:::mission ref=K01 kp=MATH-202.C5:facteur-r retour=S5 titre="Assez d'habitants pour une laverie ?"
Une chaîne de laveries étudie une ville ronde. L'associé a déjà fait son calcul de tête et veut signer le bail. Ville fictive.
--- apres ---
La moitié extérieure du rayon couvre les trois quarts de la surface, et elle est presque vide. Une moyenne se pèse par la **surface**, pas par la distance.
:::

:::predire ref=K02 kp=MATH-202.C5:riemann-double titre="Compter par quartiers"
Avant la ville ronde, une ville en quatre carrés. Une densité par quartier.
--- apres ---
Densité fois surface, quartier par quartier. C'est le volume de quatre colonnes posées sur la carte.
:::

:::carte ref=K03/1 kp=MATH-202.C5:riemann-double lire=def-integrale-double figure=colonnes titre="Le mot : intégrale double"
On coupe le domaine en petites cases. Sur chacune, une colonne de hauteur $f(x \,; y)$. L'**intégrale double** est la limite du volume total quand les cases deviennent minuscules. On la note $\int\!\!\!\int f$.
:::

:::manipuler modele=limite u="4*(n+1)^2/n^2" limite=4 epsilon=1 epsilon_crans=0.25,0.5,1 rang=1 rang_min=1 rang_max=40 rang_pas=1 n_max=60 y_min=3 y_max=10 ref=K04 kp=MATH-202.C5:riemann-double titre="Combien de colonnes ?"
Chaque point donne le volume des colonnes, avec $n$ tranches dans chaque sens. Règle l'écart permis sur $0{,}5$.
--- apres ---
Presque trois cents colonnes pour une réponse encore grossière. Il faut une meilleure idée.
:::

:::exemple ref=K05 kp=MATH-202.C5:fubini pourquoi_apres=1 titre="Trancher, puis additionner"
$x + 2y$ sur le rectangle $0 \leq x \leq 3$, $0 \leq y \leq 2$.
--- etape but="Aire d'une tranche" ---
$x$ bloqué : $\int_0^2 (x + 2y)\,\mathrm{d}y = 2x + 4$.
--- etape but="Additionner les tranches" ---
$\int_0^3 (2x + 4)\,\mathrm{d}x = 21$.
--- etape but="L'autre ordre, pour vérifier" ---
$\int_0^2 (4{,}5 + 6y)\,\mathrm{d}y = 21$.
:::

:::carte ref=K06/1 kp=MATH-202.C5:fubini lire=prop-fubini titre="À toi : une tranche, puis tout"
**Fubini** : sur un rectangle, on intègre une variable, puis l'autre, dans l'ordre qu'on veut. Tu retrouves l'astuce du module : bloquer une entrée.
:::

:::piege ref=K07 kp=MATH-202.C5:fubini confiance=oui titre="Couper en deux intégrales"
C'est tentant : un calcul en $x$, un calcul en $y$, et on multiplie.
--- apres ---
C'est permis pour un **produit** sur un **rectangle**. Il faut les deux conditions.
:::

:::recap refs=P1 titre="Sans regarder"
:::

## Un bord qui n'est pas droit {#S2}

:::predire ref=K08 kp=MATH-202.C5:domaine-courbe figure=traits titre="Où s'arrête la tranche ?"
Le domaine est un triangle. Regarde le trait vertical.
--- apres ---
La borne du haut **dépend** de $x$. Place le trait, lis ses deux bouts : tu as les bornes du dedans.
:::

:::estompe ref=K09 kp=MATH-202.C5:domaine-courbe montrer=0 titre="Peser une plaque"
**L'idée** : une tranche verticale d'abord, puis on additionne les tranches.
--- etape but="Une tranche" ---
$\int_0^{x/2} 3x\,\mathrm{d}y = 3x \times \frac{x}{2} = \frac{3x^2}{2}$.
--- etape but="Toutes les tranches" ---
$\int_0^4 \frac{3x^2}{2}\,\mathrm{d}x = 32$ kg.
:::

:::carte ref=K10/1 kp=MATH-202.C5:domaine-courbe lire=prop-domaine titre="Les bornes qui dépendent"
Les bornes du **dedans** peuvent dépendre de la variable du dehors. Celles du **dehors** sont toujours des nombres.
:::

:::piege ref=K11 kp=MATH-202.C5:domaine-courbe confiance=oui titre="Le calcul de l'associé"
Il est allé vite. Lis ses bornes, sans rien calculer.
--- apres ---
Test rapide : quand tout est intégré, il ne doit rester **aucune** lettre.
:::

:::predire ref=K12 kp=MATH-202.C5:changer-ordre titre="Bloqué ? Tourne la tête"
Une intégrale impossible dans un sens peut être facile dans l'autre.
--- apres ---
On n'échange pas les bornes telles quelles. On **redessine** le domaine, avec un trait horizontal.
:::

:::carte ref=K13/1 kp=MATH-202.C5:changer-ordre lire=prop-domaine figure=traits titre="Le trait horizontal"
Le même triangle, lu de gauche à droite. Le trait entre par la droite oblique et sort par le bord vertical.
:::

:::recap refs=P2,K03/2 titre="Sans regarder"
:::

## La ville en couronnes {#S3}

:::predire ref=K14 kp=MATH-202.C5:polaires titre="Repérer un habitant"
Retour à la ville ronde. Découper un disque en rectangles, c'est pénible au bord.
--- apres ---
On change de découpage : des **couronnes** au lieu de rectangles.
:::

:::carte ref=K15/1 kp=MATH-202.C5:polaires lire=def-polaires titre="Le mot : coordonnées polaires"
Un point est repéré par sa distance $r$ à l'origine et son angle $\theta$ : $x = r\cos\theta$, $y = r\sin\theta$. Un tour complet vaut $2\pi$. Et toujours $x^2 + y^2 = r^2$.
:::

:::piege ref=K16 kp=MATH-202.C5:facteur-r confiance=oui figure=case-polaire titre="L'aire qui manque"
Même pas pour $r$, même pas pour l'angle. Les cases ont-elles toutes la même taille ?
--- apres ---
Loin du centre, le même angle balaie un arc plus long. La case vaut $r\,\mathrm{d}r\,\mathrm{d}\theta$.
:::

:::manipuler modele=secante f="pi*x^2" a=4 h=0.5 h_crans=0.01,0.1,0.5 x_min=0 x_max=6 masquer=derivee nom_x="rayon, km" nom_y="aire, km²" ref=K17 kp=MATH-202.C5:facteur-r titre="Ce qu'ajoute une couronne"
La courbe donne l'aire du disque selon son rayon. Rapproche le second point : vers quelle pente vas-tu ?
--- apres ---
La pente de l'aire, c'est la longueur du tour : $2\pi r$. Déroule la couronne : un long ruban, très fin.
:::

:::estompe ref=K18 kp=MATH-202.C5:facteur-r montrer=0 titre="L'aire exacte d'une case"
**L'idée** : une grande part de tarte, moins une petite.
--- etape but="Une part de disque" ---
$\frac{\mathrm{d}\theta}{2\pi} \times \pi R^2 = \frac{R^2}{2}\,\mathrm{d}\theta$.
--- etape but="La grande moins la petite" ---
$\frac{(r + \mathrm{d}r)^2 - r^2}{2}\,\mathrm{d}\theta = \left(r\,\mathrm{d}r + \frac{\mathrm{d}r^2}{2}\right)\mathrm{d}\theta$.
--- etape but="Garder l'essentiel" ---
$\frac{\mathrm{d}r^2}{2}$ est minuscule devant $r\,\mathrm{d}r$. Il reste $r\,\mathrm{d}r\,\mathrm{d}\theta$.
:::

:::carte ref=K19/1 kp=MATH-202.C5:facteur-r lire=prop-polaires titre="La règle des couronnes"
Si $f$ ne dépend que de $r$, sur un disque de rayon $R$ :
$$\int\!\!\!\int f = \int_0^R f(r)\,2\pi r\,\mathrm{d}r$$
Hauteur, fois longueur du tour, fois épaisseur.
:::

:::carte ref=K20 kp=MATH-202.C5:facteur-r titre="La mission, jusqu'au bout"
Tu as tout pour refaire le calcul de l'associé, correctement cette fois.
:::

:::pont ref=K27 kp=MATH-202.C5:facteur-r domaine=pro titre="Arroser une pelouse"
Le même piège attend l'ingénieur qui mesure de l'eau, du bruit ou de la chaleur autour d'un point.
--- apres ---
Une mesure au bord parle pour beaucoup plus de terrain qu'une mesure au centre.
:::

:::recap refs=P3,K06/2 titre="Sans regarder"
:::

## L'aire sous la cloche {#S4}

:::python kp=MATH-202.C5:gauss titre="Un nombre étrange"
```python
import math

s = 0
for i in range(-500, 501):
    x = i / 100
    s += math.exp(-x * x) * 0.01

print(round(s, 4), round(s * s, 4))
```
```sortie
1.7725 3.1416
```
--- apres ---
La fonction $e^{-x^2}$ dessine une **cloche**. On ne connaît aucune formule pour sa primitive. Le programme, lui, additionne de petits rectangles.
:::

:::predire ref=K21 kp=MATH-202.C5:gauss titre="Reconnais-tu ce carré ?"
Le programme affiche l'aire sous la cloche, puis son carré.
--- apres ---
Que vient faire un cercle dans cette histoire ? Le **carré** met sur la piste : une aire, au carré, c'est une intégrale double.
:::

:::piege ref=K22 kp=MATH-202.C5:gauss confiance=oui titre="Mettre une intégrale au carré"
L'associé a une idée pour aller vite.
--- apres ---
Deux lettres différentes, et tout change : $e^{-x^2} \times e^{-y^2} = e^{-(x^2 + y^2)} = e^{-r^2}$. Le cercle est là.
:::

:::estompe ref=K23 kp=MATH-202.C5:gauss montrer=0 titre="La preuve : un carré entre deux disques"
**L'idée** : sur un disque, on sait calculer. On coince donc le carré entre deux disques.
--- etape but="Le bon domaine" ---
$x$ et $y$ vont de $-R$ à $R$ : un carré de côté $2R$.
--- etape but="Le calcul sur un disque" ---
$\int_0^R 2\pi r\,e^{-r^2}\,\mathrm{d}r = \pi\left(1 - e^{-R^2}\right)$.
--- etape but="Coincer" ---
Disque de rayon $R$ dedans, disque de rayon $R\sqrt2$ dehors. Les deux tendent vers $\pi$.
:::

:::carte ref=K25/1 kp=MATH-202.C5:gauss lire=prop-gauss titre="Le résultat à garder"
$$\int_{-\infty}^{+\infty} e^{-x^2}\,\mathrm{d}x = \sqrt{\pi}$$
Glisser la cloche ne change pas son aire. L'étirer par $c$ la multiplie par $c$.
:::

:::manipuler modele=limite f="1 - exp(-x^2)" en=inf limite=1 epsilon=0.1 epsilon_crans=0.01,0.05,0.1 rang=0.5 rang_min=0.5 rang_max=3 rang_pas=0.1 x_min=0 x_max=4 nom_x="rayon" nom_y="part du volume" ref=K24 kp=MATH-202.C5:gauss titre="Presque tout est au milieu"
Règle l'écart permis sur $0{,}01$, puis cherche le rayon à partir duquel la courbe reste dans la bande.
--- apres ---
La cloche s'éteint très vite. C'est ce qui la rend pratique, et parfois trompeuse.
:::

:::predire ref=K26 kp=MATH-202.C5:gauss titre="La promesse tenue"
Le module sur les intégrales avait admis un nombre. Tu peux maintenant le trouver.
--- apres ---
D'où le $\sqrt{2\pi}$ écrit devant la **loi normale**, partout en statistiques : c'est lui qui ramène l'aire à $1$.
:::

:::pont ref=K29 kp=MATH-202.C5:gauss domaine=finance titre="Le jour qui n'existait pas"
Données réelles. On compare une année de bourse à la cloche qui lui ressemble le plus.
--- apres ---
La cloche est un **modèle**. Utile les jours ordinaires, dangereux pour estimer le pire.
:::

:::travail duree=30 titre="Peser par la surface"
Trouve une carte de densité ou de bruit autour d'un lieu, ou mesure une grandeur autour d'un point : le volume d'une enceinte, par exemple.
--- grille ---
- Quatre distances au moins, avec une mesure pour chacune.
- La moyenne simple est calculée.
- La moyenne pesée par la surface de chaque couronne aussi.
- Une phrase explique l'écart entre les deux.
--- apres ---
Si les deux moyennes sont proches, la grandeur varie peu. Sinon, tu sais laquelle croire.
:::

:::recap refs=P4,K19/2 titre="Sans regarder"
:::

## Comme un quant {#S5}

:::carte ref=K30 kp=MATH-202.C5:facteur-r titre="À toi : où vit le plus de monde ?"
**Par où attaquer** : ce n'est pas la densité qu'il faut maximiser.
:::

:::carte ref=K28 kp=MATH-202.C5:facteur-r titre="À toi : la distance moyenne"
**Par où attaquer** : chaque distance compte autant de fois qu'il y a de surface à cette distance.
:::

:::carte ref=K31 kp=MATH-202.C5:changer-ordre titre="À toi : une intégrale impossible"
**Par où attaquer** : dessine le triangle, et change l'ordre.
:::

:::carte ref=K32 kp=MATH-202.C5:gauss titre="À toi : glisser et étirer"
**Par où attaquer** : ramène-la à $e^{-u^2/2}$ par un changement de variable.
:::

:::carte ref=K33 kp=MATH-202.C5:gauss confiance=oui titre="À toi : la queue de la cloche"
**Par où attaquer** : remplace la fonction par une plus grande, que tu sais intégrer.
:::
