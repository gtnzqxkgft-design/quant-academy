## Une colline dans le vent {#S1}

:::mission ref=K01 kp=MATH-401.C4:bosse retour=S2 titre="Le sable qui s'affine"
Une petite dune, un vent régulier. Chaque matin, elle est plus haute et plus mince que la veille.
--- apres ---
**Limite et intégrale ne donnent pas la même chose selon l'ordre.** C'est le piège central de l'analyse. Trois théorèmes le désamorcent : l'un pour ce qui monte, l'un pour ce qui est positif, l'un pour ce qui tient sous un couvercle. Tu vas savoir lequel prendre.
:::

:::predire ref=K02 kp=MATH-401.C4:monotone titre="Toujours plus haut"
Une fonction se pose. Une autre la recouvre. Puis une autre encore. Personne ne redescend.
--- apres ---
**Ce qui ne fait que monter ne peut rien cacher.** Ce théorème porte le nom de convergence monotone. Il ne demande ni borne, ni continuité. Il accepte même l'infini.
:::

## La masse qui disparaît {#S2}

:::estompe ref=K03 kp=MATH-401.C4:bosse montrer=0 titre="Une aiguille d'aire un"
**L'idée** : regarder l'aire, puis regarder un point, et comparer.
--- etape but="L'aire" ---
Hauteur fois largeur.
--- etape but="Un point fixe" ---
La bosse va de 0 à $\frac{1}{50}$.
--- etape but="La limite" ---
Le même raisonnement vaut pour chaque point.
:::

:::piege ref=K04 kp=MATH-401.C4:bosse confiance=oui titre="Point par point"
Il a vérifié en 0,1, en 0,01, en 0,001. Partout, la suite finit par valoir zéro. Il conclut.
--- apres ---
**« En chaque point » laisse chaque point aller à son rythme.** Les points proches de zéro attendent très longtemps. Pendant ce temps, ils portent toute l'aire. À aucun moment, elle n'est perdue : elle se cache là où tu ne regardes pas encore.
:::

:::exemple ref=K05/3 kp=MATH-401.C4:bosse pourquoi_apres=1 titre="Quatre n sur un quart de n"
Hauteur $4n$, largeur $\frac{0{,}25}{n}$.
--- etape but="Simplifier" ---
$4n \times \frac{0{,}25}{n} = 1$. Toutes les aires valent 1.
--- etape but="Comparer" ---
La limite des aires vaut 1. La fonction limite est nulle, son aire vaut 0. Si la largeur était $\frac{0{,}25}{n^2}$, l'aire tendrait vers 0 et tout irait bien. L'accident demande un équilibre précis entre hauteur et largeur.
:::

:::carte ref=K06 kp=MATH-401.C4:bosse titre="Trois portes de sortie"
Une bosse veut s'enfuir. Elle connaît trois sorties. On t'en montre une fausse.
:::

:::predire ref=K07 kp=MATH-401.C4:bosse titre="Dans l'autre sens ?"
De l'aire peut s'évanouir. Tu te demandes si de l'aire peut surgir.
--- apres ---
**Fatou n'a besoin que d'une chose : le signe.** Il ne dit pas combien on perd. Mais il donne toujours une borne, sans aucune autre vérification. C'est souvent le premier pas d'une démonstration.
:::

:::carte ref=K08 kp=MATH-401.C4:bosse lire=prop-fatou titre="Cinq, cinq, cinq…"
Toutes les aires valent 5. Et celle de la limite ?
:::

:::recap refs=P1,K05/1 kp=MATH-401.C4:bosse titre="Hauteur fois largeur"
:::

## Monter sans redescendre {#S3}

:::carte ref=K09 kp=MATH-401.C4:monotone lire=prop-monotone titre="Deux conditions"
Un théorème court. Deux mots suffisent pour ses hypothèses.
:::

:::estompe ref=K10 kp=MATH-401.C4:monotone montrer=0 titre="Couper de plus en plus haut"
**L'idée** : des fonctions coupées, qui montent vers la vraie.
--- etape but="Couper à 10" ---
Remplace $n$ dans la formule.
--- etape but="Une bonne précision" ---
Combien manque-t-il pour atteindre 2 ?
--- etape but="Ne plus couper" ---
Fais grandir $n$ sans fin.
:::

:::piege ref=K11 kp=MATH-401.C4:monotone confiance=oui titre="Le même, à l'envers"
Il retourne le théorème comme une chaussette. Cela a l'air de marcher sur tous ses exemples. Tu en as un autre.
--- apres ---
**Descendre depuis l'infini ne dit pas où l'on arrive.** Si la première fonction a une aire finie, on regarde ce que l'on a retiré : cela monte, et le théorème s'applique. Sinon, on ne peut rien soustraire.
:::

:::exemple ref=K12/3 kp=MATH-401.C4:monotone pourquoi_apres=1 titre="Une série qui descend lentement"
Des intégrales 2, puis 1,8, puis 1,62 : chacune vaut 0,9 fois la précédente.
--- etape but="Le droit d'échanger" ---
Les fonctions sont positives : on additionne les intégrales.
--- etape but="La somme" ---
$\frac{2}{1 - 0{,}9} = 20$. L'aire de la somme est finie, donc la somme elle-même est finie presque partout. On n'avait aucune information sur elle point par point. Une seule addition de nombres vient d'en donner une.
:::

:::carte ref=K13 kp=MATH-401.C4:monotone titre="Une infinité d'additions"
Tu empiles des fonctions positives, sans fin. Quelqu'un te demande si tu as le droit.
:::

:::predire ref=K14 kp=MATH-401.C4:monotone titre="Relever le plafond"
Un contrat d'assurance, ligne dix : « dans la limite de 100 000 € ». L'an prochain, la limite double.
--- apres ---
**Couper, calculer, relever le plafond : la méthode sert partout.** On démontre d'abord un résultat pour des quantités bornées. Puis on laisse monter le plafond, et la convergence monotone fait le reste.
:::

:::recap refs=P2,K12/1 kp=MATH-401.C4:monotone titre="Additionner sans fin"
:::

## Un plafond qui ne bouge pas {#S4}

:::predire ref=K15 kp=MATH-401.C4:dominee titre="Fermer les sorties"
La bosse a trois portes. Tu n'as qu'un seul objet pour les fermer toutes.
--- apres ---
**Un couvercle d'aire finie ferme tout.** La fonction $g$ ne dépend pas de $n$, elle passe au-dessus de toutes les autres, et son intégrale est finie. C'est la convergence dominée, le théorème le plus utilisé du cours.
:::

:::estompe ref=K16 kp=MATH-401.C4:dominee montrer=0 titre="Des puissances qui s'écrasent"
**L'idée** : un couvercle évident, une limite facile.
--- etape but="Une aire" ---
Remplace $n$ par 9.
--- etape but="Le couvercle" ---
Entre 0 et 1, $x^n$ ne dépasse pas 1.
--- etape but="La limite" ---
Et le point 1, est-ce un problème ?
:::

:::exemple ref=K17/3 kp=MATH-401.C4:dominee pourquoi_apres=1 titre="Avant un, après un"
$\frac{3 + 8\, x^n}{1 + x^n}$ sur $[0 ; 2]$.
--- etape but="La limite, point par point" ---
Avant 1, $x^n$ disparaît : il reste 3. Après 1, $x^n$ écrase tout : il reste 8.
--- etape but="Le couvercle" ---
La fraction est une moyenne de 3 et de 8 : elle reste sous 8, d'aire 16 sur le segment.
--- etape but="L'échange" ---
$3 \times 1 + 8 \times 1 = 11$. L'intégrale de $f_n$ n'a pas de formule simple. Sa limite, si.
:::

:::manipuler ref=K18 kp=MATH-401.C4:dominee modele=fonction famille=exponentielle u0=80 taux=-0.5 x=0 x_min=0 x_max=6 x_pas=1 y_min=0 y_max=90 niveau=10 nom_x="distance T" nom_y="aire au-delà" sans=formule masquer=antecedent titre="Loin, il ne reste presque rien"
Éloigne-toi, et regarde ce que le couvercle laisse encore passer.
:::

:::carte ref=K19 kp=MATH-401.C4:dominee lire=prop-dominee titre="Le mode d'emploi"
Cinq lignes, toujours les mêmes. Tu les écriras dans chaque démonstration.
:::

:::piege ref=K20 kp=MATH-401.C4:dominee confiance=oui titre="Un couvercle élastique"
Sa phrase est grammaticalement correcte. Le mot « constante » y figure. Et pourtant, la bosse s'est enfuie.
--- apres ---
**« Pour chaque $n$, il existe un couvercle » n'est pas « il existe un couvercle pour tous les $n$ ».** L'ordre des mots change tout. C'est l'erreur la plus fréquente avec ce théorème, et elle ne se voit pas dans les calculs.
:::

:::recap refs=P3,K17/1 kp=MATH-401.C4:dominee titre="Deux limites en une"
:::

## L'échange au travail {#S5}

:::predire ref=K21 kp=MATH-401.C4:usage titre="Doubler, ou tout perdre"
Pile. Pile. Pile encore. Ta mise a été multipliée par huit. Tu relances.
--- apres ---
**L'espérance et le destin d'un joueur peuvent se contredire.** Les deux calculs sont justes. Ce sont l'espérance de la limite et la limite des espérances, et rien n'autorise à les échanger.
:::

:::estompe ref=K22 kp=MATH-401.C4:usage montrer=0 titre="Dix parties d'affilée"
**L'idée** : une fortune énorme, une chance minuscule.
--- etape but="Le gros lot" ---
Double dix fois.
--- etape but="Ce qu'il vaut en moyenne" ---
Combien de suites de dix lancers sont possibles ?
--- etape but="Sans fin" ---
La chance de ne jamais perdre est nulle.
:::

:::carte ref=K23 kp=MATH-401.C4:usage lire=prop-derivation titre="Dériver à travers l'intégrale"
Une lettre $t$ se promène sous le signe d'intégration. Tu veux dériver par rapport à elle.
:::

:::exemple ref=K24/3 kp=MATH-401.C4:usage pourquoi_apres=1 titre="Une machine à moyennes"
$X$ vaut 4 une fois sur cinq, 0 sinon.
--- etape but="Écrire F" ---
$F(t) = 0{,}8 + 0{,}2\, e^{4t}$.
--- etape but="Dériver" ---
$F'(t) = 0{,}8\, e^{4t}$, donc $F'(0) = 0{,}8$. C'est bien $4 \times 0{,}2$. En dérivant encore, on aurait l'espérance de $X^2$, puis de $X^3$. Une seule fonction contient tous ces nombres : on l'appelle génératrice des moments.
:::

:::piege ref=K25 kp=MATH-401.C4:usage confiance=oui titre="Mille joueurs ruinés"
L'ordinateur a tourné toute la nuit. Mille colonnes, mille zéros. Le verdict paraît clair.
--- apres ---
**Une simulation ne montre que ce qui est assez fréquent.** Quand la moyenne repose sur un événement très rare, il faut un calcul, ou une autre façon de tirer au sort. C'est un problème bien réel pour évaluer un krach, ou la panne d'une centrale.
:::

:::carte ref=K26 kp=MATH-401.C4:usage titre="À partir de quand ?"
Le théorème promet que l'aire tend vers zéro. Toi, tu veux savoir quand elle sera assez petite.
:::

:::recap refs=P4,K24/1 kp=MATH-401.C4:usage titre="Fortune et espérance"
:::

## Comme à l'oral {#S6}

:::predire ref=K27 kp=MATH-401.C4:bosse titre="« Un contre-exemple, vite »"
Il y en a un que tout le monde attend. Il se dessine en trois traits.
--- apres ---
**Fais le dessin avant de parler.** Trois rectangles, de plus en plus hauts et étroits. Écris l'aire dans chacun : 1, 1, 1. Puis montre un point, et dis ce qu'il voit.
:::

:::carte ref=K28 kp=MATH-401.C4:monotone titre="« Tout est positif »"
Un mot dans l'énoncé change toute la réponse. L'as-tu remarqué ?
:::

:::piege ref=K29 kp=MATH-401.C4:dominee confiance=oui titre="« Énoncez, précisément »"
Une seule lettre au mauvais endroit, et le théorème devient faux.
--- apres ---
**Dis que le couvercle ne dépend pas de $n$.** Ajoute-le même si on ne te le demande pas. Celui qui t'écoute saura que tu connais l'endroit dangereux.
:::

:::carte ref=K30 kp=MATH-401.C4:usage titre="« N'est-ce pas contradictoire ? »"
Un jeu équitable, un joueur ruiné. On attend de toi que tu restes calme.
:::

:::recap refs=K24/2 kp=MATH-401.C4:usage titre="Encore une dérivée"
:::
