## Mille pas, quelle forme ? {#S1}

:::mission ref=K01 kp=QUANT-301.C3:lognormale retour=S6 titre="La forme du hasard"
Mille petits pas, mille et un cours possibles.
--- apres ---
Le **logarithme** du cours dessine une cloche. Le cours, lui, suit une loi **lognormale**, étirée vers le haut.
:::

:::predire ref=K02 kp=QUANT-301.C3:somme titre="Trois pas de logarithme"
Un peu plus, un peu moins, un peu plus.
--- apres ---
Avec les logarithmes, l'arbre devient une simple **somme** de petits mouvements.
:::

## Additionner les pas {#S2}

:::exemple ref=K03/1 kp=QUANT-301.C3:somme pourquoi_apres=2 titre="Où va la somme, en moyenne ?"
+0,1 avec une probabilité de 0,55, −0,1 sinon. **Dix** pas.
--- etape but="Un seul pas" ---
$0{,}55 \times 0{,}1 - 0{,}45 \times 0{,}1 = 0{,}01$.
--- etape but="Tous les pas" ---
Les espérances s'ajoutent.
--- etape but="Le total" ---
$10 \times 0{,}01 = 0{,}1$.
:::

:::estompe ref=K04 kp=QUANT-301.C3:somme montrer=0 titre="Et l'agitation ?"
**L'idée** : ce sont les variances qui s'ajoutent, pas les écarts-types.
--- etape but="Un pas" ---
À pile ou face, la variance est le carré du mouvement.
--- etape but="Cent pas" ---
Les pas sont indépendants.
--- etape but="L'écart-type" ---
La racine de la variance totale.
:::

:::piege ref=K05 kp=QUANT-301.C3:somme confiance=oui titre="5 % en moyenne, vraiment ?"
Le cours et son logarithme n'ont pas la même moyenne.
--- apres ---
La moyenne du logarithme vaut $(r - \frac{\sigma^2}{2}) T$. La volatilité la tire vers le bas.
:::

:::manipuler ref=K06 kp=QUANT-301.C3:somme modele=fonction famille=trinome a=-0.5 b=0 c=0.08 x=0.1 x_min=0 x_max=0.6 x_pas=0.05 y_min=-0.12 y_max=0.1 nom_x="volatilité" nom_y="logarithme moyen" sans=formule,delta,sommet masquer=racines titre="Quand l'agitation mange le taux"
Augmente la volatilité. Où la courbe touche-t-elle zéro ?
:::

:::recap refs=P1,K07/1 kp=QUANT-301.C3:somme titre="Moyenne et variance"
:::

## Vers la loi normale {#S3}

:::predire ref=K08 kp=QUANT-301.C3:normale titre="Cent petits hasards"
Vers le haut ou vers le bas, cent fois.
--- apres ---
C'est le **théorème central limite** : $\ln(S_T/S_0)$ suit presque une loi normale.
:::

:::carte ref=K09/1 kp=QUANT-301.C3:normale lire=def-limite titre="À quelle distance ?"
Un seuil, une moyenne, un écart-type.
:::

:::carte ref=K10 kp=QUANT-301.C3:normale titre="Changer d'échelle"
Du cours vers son logarithme.
:::

:::estompe ref=K11 kp=QUANT-301.C3:normale montrer=0 titre="La chance de dépasser un seuil"
**L'idée** : passer en logarithmes, puis lire une table.
--- etape but="Le milieu de la cloche" ---
$(r - \frac{\sigma^2}{2}) T$.
--- etape but="La distance" ---
Seuil moins moyenne, divisé par l'écart-type.
--- etape but="La table" ---
$N$ compte ce qui est en dessous.
:::

:::piege ref=K12 kp=QUANT-301.C3:normale confiance=oui titre="Au-dessus du départ ?"
Un petit taux, une grande volatilité.
--- apres ---
Une action peut rapporter en moyenne, et finir plus bas **plus d'une fois sur deux**.
:::

:::recap refs=P2,K13/1 kp=QUANT-301.C3:normale titre="Lire la table"
:::

## La loi du cours final {#S4}

:::predire ref=K14 kp=QUANT-301.C3:lognormale figure=cloche titre="Symétrique, vraiment ?"
Deux logarithmes à égale distance du centre.
--- apres ---
L'exponentielle étire les hausses et tasse les baisses. C'est la loi **lognormale**.
:::

:::carte ref=K15/1 kp=QUANT-301.C3:lognormale lire=prop-lognormale titre="Le cours du milieu"
Une chance sur deux d'être au-dessus.
:::

:::classer ref=K16 kp=QUANT-301.C3:lognormale titre="Trois nombres, trois rôles"
Moyenne, médiane, écart-type.
:::

:::piege ref=K17 kp=QUANT-301.C3:lognormale confiance=oui titre="Deux fois plus agitée"
Même taux, même départ.
--- apres ---
Plus de volatilité écarte la moyenne et la médiane : la moyenne tient, la médiane **descend**.
:::

:::recap refs=P3,K18/1 kp=QUANT-301.C3:lognormale titre="La loi en deux nombres"
:::

## Simuler pour valoriser {#S5}

:::predire ref=K19 kp=QUANT-301.C3:simuler titre="Un tirage pile au milieu"
Un seul nombre au hasard suffit pour un cours final.
--- apres ---
$S_T = S_0 e^{(r - \sigma^2/2)T + \sigma \sqrt{T} Z}$ : un tirage de $Z$, un cours.
:::

:::estompe ref=K20 kp=QUANT-301.C3:simuler montrer=0 titre="Un prix par simulation"
**L'idée** : la moyenne actualisée du chapitre 1, avec des tirages.
--- etape but="Un gain" ---
Cours final moins prix d'exercice, ou zéro.
--- etape but="La moyenne" ---
Toutes les simulations comptent, même à zéro.
--- etape but="Aujourd'hui" ---
On actualise.
:::

:::piege ref=K21 kp=QUANT-301.C3:simuler confiance=oui titre="Un chiffre de plus"
Dix fois plus précis, à quel prix ?
--- apres ---
Dix fois moins d'erreur coûte **cent** fois plus de tirages.
:::

:::carte ref=K22/1 kp=QUANT-301.C3:simuler titre="L'erreur de la simulation"
Des gains dispersés, beaucoup de tirages.
:::

:::recap refs=P4,K23/1 kp=QUANT-301.C3:simuler titre="Du tirage au cours"
:::

## Comme un quant {#S6}

:::carte ref=K25 kp=QUANT-301.C3:lognormale titre="Le fonds qui monte et qui ruine"
Une question d'entretien classique.
:::

:::carte ref=K28 kp=QUANT-301.C3:simuler titre="Un contrôle avant tout"
Ton simulateur tourne. Est-il juste ?
:::

:::carte ref=K24/1 kp=QUANT-301.C3:normale titre="Le petit écart à un demi"
Il porte à lui seul le taux et la correction.
:::

:::carte ref=K27/1 kp=QUANT-301.C3:normale titre="Où finit l'action, presque toujours ?"
Une zone de 95 %.
:::

:::recap refs=K29,K30 kp=QUANT-301.C3:lognormale titre="Avant de continuer"
:::
