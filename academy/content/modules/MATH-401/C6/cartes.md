## La carte déformée {#S1}

:::mission ref=K01 kp=MATH-401.C6:densite retour=S2 titre="Le monde, pesé autrement"
Sur la première carte, les déserts sont immenses. Sur la seconde, ils ont presque disparu, et les grandes villes débordent.
--- apres ---
**On peut changer les chances sans changer les scénarios.** Un multiplicateur suffit. Avec lui, on donne un prix à une option sans connaître la probabilité de hausse, et l'on simule en mille tirages un accident qui arrive une fois sur un million. C'est le dernier outil du module, et le plus surprenant.
:::

:::predire ref=K02 kp=MATH-401.C6:absolue titre="Zéro, multiplié par combien ?"
Tout le poids sur un seul nombre. Tu disposes d'une règle graduée et d'un multiplicateur aussi grand que tu veux.
--- apres ---
**Repeser ne crée rien.** Ce qui avait un poids nul le garde. C'est la seule limite à cette technique, et elle a un nom : l'absolue continuité.
:::

## Changer les poids {#S2}

:::estompe ref=K03 kp=MATH-401.C6:densite montrer=0 titre="Une pièce, deux regards"
**L'idée** : combien de fois plus, combien de fois moins.
--- etape but="Pile" ---
De 0,5 à 0,8.
--- etape but="Face" ---
De 0,5 à 0,2.
--- etape but="S'en servir" ---
On garde la pièce équilibrée, et l'on multiplie le gain.
:::

:::piege ref=K04 kp=MATH-401.C6:densite confiance=oui titre="Avant ou après la moyenne ?"
Il a la moyenne, il a le multiplicateur. Il les multiplie. L'ordre lui paraît sans importance.
--- apres ---
**Le multiplicateur dépend du scénario, il reste donc sous l'intégrale.** On écrit $E_Q(X) = E_P(Z X)$. Cette ligne est tout le chapitre.
:::

:::exemple ref=K05/3 kp=MATH-401.C6:densite pourquoi_apres=1 titre="De 0,8 à 0,6"
Un scénario passe de 0,8 à 0,6.
--- etape but="Le multiplicateur" ---
$0{,}6 \div 0{,}8 = 0{,}75$.
--- etape but="Vérifier" ---
$0{,}8 \times 0{,}75 = 0{,}6$. L'autre scénario passe de 0,2 à 0,4 : son multiplicateur vaut 2. En moyenne, $0{,}8 \times 0{,}75 + 0{,}2 \times 2 = 1$. Fais toujours cette vérification. Elle prend cinq secondes, et elle attrape presque toutes les erreurs.
:::

:::carte ref=K06 kp=MATH-401.C6:densite lire=def-densite titre="Le bon multiplicateur"
On te propose un tableau de multiplicateurs. Avant de l'utiliser, deux contrôles.
:::

:::predire ref=K07 kp=MATH-401.C6:densite titre="Trois, dans une case"
Un tableau de scénarios. Dans la colonne $Z$, une case attire ton œil.
--- apres ---
**Lis $Z$ comme un rapport d'opinions.** Là où il est grand, le nouveau regard insiste. Là où il est petit, il néglige. Le dessin de $Z$ montre d'un coup le désaccord entre deux probabilités.
:::

:::carte ref=K08 kp=MATH-401.C6:densite titre="Un événement entier"
Cette fois, ce n'est plus un scénario, c'est un groupe de scénarios. Même geste.
:::

:::recap refs=P1,K05/1 kp=MATH-401.C6:densite titre="Le nouveau sur l'ancien"
:::

## Quand une densité existe {#S3}

:::carte ref=K09 kp=MATH-401.C6:absolue lire=prop-radon-nikodym titre="Une seule condition"
Le théorème tient en une ligne. Trouve la condition qui le fait marcher.
:::

:::estompe ref=K10 kp=MATH-401.C6:absolue montrer=0 titre="Favoriser les grands nombres"
**L'idée** : la densité est une hauteur, la probabilité est une aire.
--- etape but="La première moitié" ---
Un petit triangle.
--- etape but="La seconde" ---
Le total vaut 1.
--- etape but="La moyenne" ---
Chaque $x$, multiplié par son poids.
:::

:::piege ref=K11 kp=MATH-401.C6:absolue confiance=oui titre="Un virgule huit"
Il connaît la règle : entre zéro et un. Il a trouvé un contrevenant.
--- apres ---
**Une hauteur peut dépasser 1, une aire de probabilité non.** Un tirage uniforme sur un segment de longueur 0,1 a une densité de 10. Rien d'étrange : dix fois plus de poids par unité de longueur, sur dix fois moins de longueur.
:::

:::exemple ref=K12/3 kp=MATH-401.C6:absolue pourquoi_apres=1 titre="Le reste doit compenser"
$Z$ vaut 0,5 sur un événement de probabilité 0,2.
--- etape but="Ce que l'événement prend" ---
$0{,}5 \times 0{,}2 = 0{,}1$ du nouveau total.
--- etape but="Ce qui reste" ---
0,9, à répartir sur une ancienne probabilité de 0,8.
--- etape but="La constante" ---
$0{,}9 \div 0{,}8 = 1{,}125$. On a réduit un peu, il faut augmenter ailleurs. C'est un vase communicant : on ne baisse pas un niveau sans en monter un autre.
:::

:::carte ref=K13 kp=MATH-401.C6:absolue lire=def-equivalentes titre="D'accord sur l'impossible"
Deux experts se disputent sur toutes les chances. Il reste un point sur lequel ils sont d'accord.
:::

:::predire ref=K14 kp=MATH-401.C6:absolue titre="Le billet de retour"
Tu as converti tes euros en dollars. Il te reste de la monnaie. Quel est le taux dans l'autre sens ?
--- apres ---
**Les densités se comportent comme des taux de change.** On les inverse pour revenir, on les multiplie pour enchaîner. L'écriture $\frac{dQ}{dP}$ vient de là, et elle aide à ne pas se tromper de sens.
:::

:::recap refs=P2,K12/1 kp=MATH-401.C6:absolue titre="Un total qui reste à un"
:::

## La probabilité des prix {#S4}

:::predire ref=K15 kp=MATH-401.C6:neutre titre="Deux avis, un prix"
Ana est optimiste. Ben hésite. Ils regardent la même option, sur le même écran.
--- apres ---
**Quand on peut recopier, on ne discute pas du prix.** Il suffit de payer les ingrédients. Mais le calcul de la recette a une forme étrange : c'est exactement une espérance, avec une probabilité que personne n'a choisie.
:::

:::estompe ref=K16 kp=MATH-401.C6:neutre montrer=0 titre="Cent vingt ou quatre-vingt-quinze"
**L'idée** : des poids qui rendent l'action équitable.
--- etape but="Les poids" ---
100 est plus près de 95 que de 120.
--- etape but="Le prix" ---
Une moyenne, avec ces poids.
--- etape but="Le désaccord" ---
Nouveau poids, sur vrai poids.
:::

:::exemple ref=K17/3 kp=MATH-401.C6:neutre pourquoi_apres=1 titre="Cent dix ou soixante"
L'action vaut 100, demain 110 ou 60.
--- etape but="Les distances" ---
De 60 à 100 : 40. De 60 à 110 : 50.
--- etape but="La probabilité" ---
$40 \div 50 = 0{,}8$. La baisse serait énorme, la hausse est modeste. Pour que la moyenne reste à 100, il faut un grand poids sur la hausse. Cela ne dit pas que la hausse est probable. Cela dit que le prix d'aujourd'hui est bien plus près de 110 que de 60.
:::

:::manipuler ref=K18 kp=MATH-401.C6:neutre modele=fonction famille=affine m=50 p=90 x=0.5 x_min=0 x_max=1 x_pas=0.1 y_min=80 y_max=150 niveau=100 nom_x="poids q" nom_y="prix moyen" sans=formule masquer=antecedent titre="Régler la balance"
Change le poids de la hausse, jusqu'à ce que demain vaille aujourd'hui, en moyenne.
:::

:::carte ref=K19 kp=MATH-401.C6:neutre lire=def-risque-neutre titre="La méthode des prix"
Cinq étapes, dont aucune ne demande si l'action va monter.
:::

:::piege ref=K20 kp=MATH-401.C6:neutre confiance=oui titre="Ce que pense le marché"
Il lit 20 % sur son écran. Il écrit déjà le titre de son article.
--- apres ---
**Un prix contient une chance et une peur.** Un scénario redouté coûte cher à couvrir, donc son poids gonfle. Pour parler de probabilité, il faut encore enlever la peur, et personne ne sait la mesurer avec certitude.
:::

:::recap refs=P3,K17/1 kp=MATH-401.C6:neutre titre="Le poids de la hausse"
:::

## Provoquer les événements rares {#S5}

:::predire ref=K21 kp=MATH-401.C6:rare titre="Dix mille journées calmes"
L'ordinateur simule. Une journée, deux journées, dix mille journées. Pas un nuage.
--- apres ---
**Attendre un événement rare coûte trop cher.** On le provoque donc, et l'on tient les comptes. C'est le joueur ruiné du chapitre 4, mais cette fois tu sais comment voir ce qu'il ne voyait pas.
:::

:::estompe ref=K22 kp=MATH-401.C6:rare montrer=0 titre="L'accident à pile ou face"
**L'idée** : exagérer la fréquence, puis réduire le poids.
--- etape but="La vérité" ---
Coût, fois vraie probabilité.
--- etape but="Le poids" ---
La vraie chance, sur celle de la pièce.
--- etape but="Un accident pondéré" ---
Le coût, fois le poids.
:::

:::carte ref=K23 kp=MATH-401.C6:rare lire=prop-preferentiel titre="Dans quel sens ?"
Une fraction, deux façons de l'écrire. L'une corrige, l'autre aggrave.
:::

:::exemple ref=K24/3 kp=MATH-401.C6:rare pourquoi_apres=1 titre="Trois sur mille, une fois sur deux"
Vraie probabilité 0,003, tirage avec 0,5.
--- etape but="Le poids de l'événement" ---
$0{,}003 \div 0{,}5 = 0{,}006$.
--- etape but="Le poids des autres" ---
$0{,}997 \div 0{,}5 = 1{,}994$. La moyenne des poids vaut 1, ou presque, sur un grand nombre de tirages. C'est un bon contrôle : si elle s'en éloigne, il y a une erreur, ou trop peu de tirages.
:::

:::piege ref=K25 kp=MATH-401.C6:rare confiance=oui titre="Le scénario oublié"
Il veut aller vite. Il supprime un scénario ennuyeux. Les poids, dit-il, sont là pour ça.
--- apres ---
**On peut tirer peu, on ne peut pas ne pas tirer.** Un tirage rare avec un grand poids est juste, même s'il est bruyant. Un scénario absent reste absent. Et la moyenne ne t'avertit pas.
:::

:::carte ref=K26 kp=MATH-401.C6:rare titre="Tenir les comptes"
Une liste de zéros et de uns, tirés avec une pièce généreuse. Retrouve la vraie rareté.
:::

:::recap refs=P4,K24/1 kp=MATH-401.C6:rare titre="Réduire ce qui est trop fréquent"
:::

## Comme à l'oral {#S6}

:::predire ref=K27 kp=MATH-401.C6:densite titre="« Une densité, simplement »"
On te demande une définition sans symbole. Tu as une carte du monde en tête.
--- apres ---
**Dis « multiplicateur », puis écris l'intégrale.** Ajoute les deux conditions : positif, de moyenne 1. Avec ces trois éléments, ta réponse est complète.
:::

:::carte ref=K28 kp=MATH-401.C6:absolue titre="« L'énoncé, s'il vous plaît »"
Un théorème au nom double. Sa condition tient en quelques mots.
:::

:::piege ref=K29 kp=MATH-401.C6:neutre confiance=oui titre="« Est-ce la vraie ? »"
Beaucoup de candidats hésitent ici. La réponse tient en une syllabe, l'explication en deux phrases.
--- apres ---
**Prix d'un côté, prévision de l'autre.** Pour vendre une option, on utilise la probabilité risque neutre. Pour savoir combien on peut perdre demain, on utilise la vraie, ou ce que l'on en sait. Les confondre est une faute grave.
:::

:::carte ref=K30 kp=MATH-401.C6:rare titre="« Une fois sur un million »"
On t'observe. Vas-tu demander plus de machines, ou une meilleure idée ?
:::

:::recap refs=K24/2 kp=MATH-401.C6:rare titre="Encore un poids"
:::
