## Mille motifs, deux nombres {#S1}

:::mission ref=K01 kp=IA-404.C4:coder retour=S2 titre="Mille motifs, deux nombres"
Une fabrique de tissus, inventée, veut des motifs neufs pour lundi.
--- apres ---
**Résumer ne suffit pas pour créer.** Il faut des résumés sans vide entre eux, dans une loi où l'on sait tirer. On paie donc deux choses : l'erreur du dessin, et l'écart du nuage à cette loi. Si le second prix est trop fort, le résumé se vide.
:::

:::predire ref=K02 kp=IA-404.C4:effondre titre="Le prix d'un détail"
La règle des points est affichée au mur.
--- apres ---
**Un résumé peut se vider sans aucune panne.** Il suffit que chaque information coûte plus qu'elle ne rapporte. La question utile devient : combien rapporte-t-elle, et combien coûte-t-elle ?
:::

## Résumer, puis créer {#S2}

:::exemple ref=K03/3 kp=IA-404.C4:coder pourquoi_apres=1 titre="Combien de cases vides ?"
3 nombres par résumé, 5 tranches par axe, 40 motifs.
--- etape but="Toutes les cases" ---
$5 \times 5 \times 5 = 125$.
--- etape but="La part occupée" ---
$40 / 125 = 32\,\%$. Plus de deux cases sur trois sont vides. Avec un quatrième nombre, il y aurait cinq fois plus de cases, et toujours 40 motifs.
:::

:::carte ref=K04 kp=IA-404.C4:coder lire=def-vae titre="Un nuage au lieu d'un point"
Le même motif passe dix fois. Son résumé change un peu à chaque passage.
:::

:::carte ref=K05 kp=IA-404.C4:coder titre="Un pas d'entraînement"
Deux réseaux, un tirage entre les deux.
:::

:::carte ref=K06 kp=IA-404.C4:coder titre="Compter les trous"
Un axe, quelques nuages, et des endroits où personne n'est passé.
:::

:::classer ref=K07 kp=IA-404.C4:coder titre="Qui fait quoi ?"
Trois rôles, trois moments.
:::

:::piege ref=K08 kp=IA-404.C4:coder confiance=oui titre="« Presque sans erreur »"
Les mille motifs et leurs copies sont côte à côte.
--- apres ---
Quel essai trancherait ? **Tirer cent résumés au sort, les décoder, et regarder.** Cet essai n'utilise pas l'encodeur : il montre ce que valent les endroits entre les données.
:::

:::recap refs=P1,K03/1 kp=IA-404.C4:coder titre="Les cases"
:::

## Les deux termes de la perte {#S3}

:::predire ref=K09 kp=IA-404.C4:pertes titre="Un terme en moins"
Quelqu'un simplifie le code un vendredi soir.
--- apres ---
**Chaque terme protège quelque chose.** L'erreur du dessin protège la donnée. La divergence protège le flou, donc la possibilité de tirer au sort.
:::

:::exemple ref=K10/3 kp=IA-404.C4:pertes pourquoi_apres=1 titre="Le prix d'un nuage"
$m = 3$, $s^2 = 0{,}1$, $\ln(s^2) \approx -2{,}3$.
--- etape but="Le haut de la fraction" ---
$9 + 0{,}1 - 1 + 2{,}3 = 10{,}4$.
--- etape but="La moitié" ---
$10{,}4 / 2 = 5{,}2$. La moyenne en paie 4,5 à elle seule. L'étroitesse coûte le reste, environ 0,7.
:::

:::estompe ref=K12 kp=IA-404.C4:pertes montrer=0 titre="Le nuage gratuit"
**L'idée** : chercher où les deux pentes s'annulent.
--- etape but="La moyenne" ---
Une pente nulle, un seul endroit possible.
--- etape but="La variance" ---
Remplace, puis surveille le signe.
--- etape but="La direction" ---
Une pente dit de quel côté la courbe descend.
:::

:::carte ref=K11 kp=IA-404.C4:pertes lire=prop-termes titre="Deux termes, en code"
Un nombre pour le dessin, un nombre pour le nuage.
:::

:::carte ref=K13 kp=IA-404.C4:pertes titre="On élargit"
Un seul bouton tourne. Deux aiguilles bougent.
:::

:::carte ref=K15 kp=IA-404.C4:pertes titre="Combien, à peu près ?"
Pas de calculatrice, trente secondes.
:::

:::piege ref=K14 kp=IA-404.C4:pertes confiance=oui titre="« De 5 à 4 »"
Une seule courbe est affichée, et elle descend.
--- apres ---
Un cas possible : **3 + 2 devient 3,6 + 0,4.** Le total baisse de 1, et le dessin est moins bon. On trace donc deux courbes, une par terme.
:::

:::recap refs=P2,K10/1 kp=IA-404.C4:pertes titre="Les deux termes"
:::

## Un gradient à travers un tirage {#S4}

:::predire ref=K17 kp=IA-404.C4:tirage titre="Deux appels, deux hasards"
Le programme tourne deux fois.
--- apres ---
**On sort le hasard du calcul.** On tire d'abord un bruit $e$, de moyenne 0 et d'écart-type 1. Puis on calcule $z = m + s\,e$. À bruit fixé, l'effet de $m$ et de $s$ se lit sans ambiguïté.
:::

:::exemple ref=K16/3 kp=IA-404.C4:tirage pourquoi_apres=1 titre="La pente, à bruit fixé"
$x = 5$, $m = 1$, $s = 0{,}5$, $e = 2$.
--- etape but="Le résumé" ---
$z = 1 + 0{,}5 \times 2 = 2$.
--- etape but="La pente par rapport à z" ---
$z - x = 2 - 5 = -3$.
--- etape but="La pente par rapport à s" ---
$-3 \times 2 = -6$. Quand $s$ monte de 1, z monte de $e$, donc de 2. Une descente va ici augmenter $s$ : ce tirage poussait z vers $x$.
:::

:::carte ref=K19 kp=IA-404.C4:tirage titre="Deux pentes, en code"
Le bruit arrive comme un nombre ordinaire.
:::

:::estompe ref=K20 kp=IA-404.C4:tirage montrer=0 titre="Juste en moyenne ?"
**L'idée** : faire les deux tirages possibles, puis la moyenne.
--- etape but="Un premier tirage" ---
D'abord z, ensuite l'écart avec x.
--- etape but="Le second, puis la moyenne" ---
Le bruit pousse cette fois de l'autre côté.
--- etape but="La comparaison" ---
Calcule la pente de la perte moyenne, avec les mêmes nombres.
:::

:::piege ref=K18 kp=IA-404.C4:tirage confiance=oui titre="Le résumé à pile ou face"
Un collègue réutilise l'astuce, avec un résumé qui vaut 0 ou 1.
--- apres ---
Où l'astuce casse-t-elle ? **À la marche.** z saute de 0 à 1 d'un coup, et reste plat partout ailleurs. Il faut une autre méthode pour les résumés discrets, ou une marche adoucie.
:::

:::carte ref=K21 kp=IA-404.C4:tirage lire=prop-tirage titre="Régler le nuage"
Deux mille petits pas, deux forces contraires.
:::

:::recap refs=P3,K16/1 kp=IA-404.C4:tirage titre="Les pentes"
:::

## Quand le résumé ne sert plus {#S5}

:::classer ref=K22 kp=IA-404.C4:effondre titre="Un seul bouton"
Le même modèle, trois réglages.
:::

:::exemple ref=K23/3 kp=IA-404.C4:effondre pourquoi_apres=1 titre="Un résumé timide"
$w = 2$, $x = 9$, $v = 2$.
--- etape but="Le haut et le bas" ---
$w x = 18$ et $w^2 + v = 6$.
--- etape but="La moyenne du nuage" ---
$18 / 6 = 3$. Le dessin vaut alors $2 \times 3 = 6$, et non 9. La divergence tire le résumé vers 0, et d'autant plus que la tolérance est grande.
:::

:::estompe ref=K24 kp=IA-404.C4:effondre montrer=0 titre="À partir de quand z est-il inutile ?"
**L'idée** : suivre la pente de la perte, et voir où elle s'arrête.
--- etape but="Faible tolérance" ---
Trouve T, puis retire ce que la tolérance apporte.
--- etape but="Forte tolérance" ---
Pars de $w = 0$ et lis le signe.
--- etape but="La conclusion" ---
T ne peut pas descendre sous la tolérance.
:::

:::manipuler ref=K25 kp=IA-404.C4:effondre modele=fonction famille=affine m=0.0005 p=0 x=100 x_min=0 x_max=2000 x_pas=100 y_min=0 y_max=1 niveau=0.6 nom_x="pas" nom_y="poids" sans=formule,racines masquer=antecedent titre="Le poids monte"
Avance dans l'entraînement. Quand le poids atteint-il la ligne ?
--- apres ---
**Au début, z est gratuit : le décodeur apprend à s'en servir.** Puis le prix monte. Dans leurs essais de 2019, Lucas et ses coauteurs voient cette introduction progressive réduire le problème.
:::

:::piege ref=K26 kp=IA-404.C4:effondre confiance=oui titre="« La faute de la divergence »"
L'accusation revient dans beaucoup de travaux.
--- apres ---
Que garder des deux camps ? **Un poids trop fort vide le résumé, et une tolérance trop forte aussi.** Avant d'accuser un terme, regarde la tolérance choisie pour le décodeur.
:::

:::recap refs=P4,K23/1 kp=IA-404.C4:effondre titre="Le résumé utile"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-404.C4:coder titre="« Simple ou variationnel ? »"
Elle dessine deux entonnoirs au tableau.
--- apres ---
Raisonne par l'usage : que faut-il pour créer ? Puis dis-le : **« Le simple apprend à résumer. Le variationnel apprend en plus où tirer. »**
:::

:::predire ref=K28 kp=IA-404.C4:pertes titre="« Et ce second terme ? »"
Il entoure la fin de la formule.
--- apres ---
Donne aussi son prix : **« Elle rend le tirage possible, et elle coûte de la précision sur le dessin. »** Un terme se défend mieux avec son défaut.
:::

:::carte ref=K29 kp=IA-404.C4:tirage titre="« Une phrase »"
Un mot long, une idée courte.
:::

:::carte ref=K30 kp=IA-404.C4:effondre titre="« Comment le voyez-vous ? »"
On te montre un tableau de bord avec deux courbes.
:::

:::recap refs=K10/2,K16/2 kp=IA-404.C4:pertes titre="Avant de partir"
:::
