## Huit élèves, aucune formule {#S1}

:::mission ref=K01 kp=PROB-203.C5:melanger retour=S3 titre="Huit élèves, aucune formule"
Un bel écart, très peu de données, et pas de cloche en vue.
--- apres ---
On peut tester un écart sans table et sans formule : on fabrique soi-même le hasard, et l'on compte.
:::

:::predire ref=K02 kp=PROB-203.C5:melanger titre="Et dans l'autre groupe ?"
Imagine un monde où la méthode ne sert à rien.
--- apres ---
Dans ce monde, les étiquettes sont interchangeables. On peut donc les redistribuer.
:::

## Mélanger les étiquettes {#S2}

:::estompe ref=K03 kp=PROB-203.C5:melanger montrer=0 titre="L'écart, puis un mélange"
**L'idée** : garder les huit notes, et changer seulement qui est dans quel groupe.
--- etape but="La moyenne de A" ---
$58 \div 4 = 14{,}5$.
--- etape but="L'écart observé" ---
$14{,}5 - 10{,}25 = 4{,}25$.
--- etape but="Après le mélange" ---
$12{,}75 - 12 = 0{,}75$.
:::

:::carte ref=K04/1 kp=PROB-203.C5:melanger lire=def-permutation titre="Combien de partages ?"
Choisir le groupe A suffit : les autres vont en B.
:::

:::piege ref=K05 kp=PROB-203.C5:melanger confiance=oui titre="Trop de mélanges"
Cent élèves, et un nombre à trente chiffres.
--- apres ---
Le résultat change un peu d'un calcul à l'autre. Avec 10 000 mélanges, ce petit flou ne gêne plus.
:::

:::recap refs=P1,K04/2 kp=PROB-203.C5:melanger titre="Compter les partages"
:::

## Compter la valeur p {#S3}

:::predire ref=K08 kp=PROB-203.C5:compter figure=histogramme-melanges titre="Mille écarts fabriqués"
Chaque barre compte des mélanges.
--- apres ---
Tu viens de lire une valeur p sans aucune formule : c'est la part du dessin située au-delà du trait.
:::

:::estompe ref=K06 kp=PROB-203.C5:compter montrer=0 titre="Les 70 partages"
**L'idée** : la valeur p est la part des partages au moins aussi extrêmes que l'observé.
--- etape but="Les compter" ---
L'observé, plus un autre : 2.
--- etape but="Vers le haut" ---
$2 \div 70 \approx 0{,}029$.
--- etape but="Dans les deux sens" ---
$4 \div 70 \approx 0{,}057$.
:::

:::carte ref=K07/1 kp=PROB-203.C5:compter lire=def-valeur-p titre="Une simple fraction"
Les mélanges extrêmes, sur tous les mélanges.
:::

:::piege ref=K09 kp=PROB-203.C5:compter confiance=oui titre="Zéro sur deux cents"
Un zéro qui en jette. À tort ?
--- apres ---
Avec 200 mélanges, on ne peut pas annoncer mieux que 0,005. Pour descendre plus bas, il faut plus de mélanges.
:::

:::recap refs=P2,K07/2 kp=PROB-203.C5:compter titre="Lire une valeur p"
:::

## Rejouer son échantillon {#S4}

:::predire ref=K10 kp=PROB-203.C5:retirer titre="Vingt clients, et une médiane"
On ne peut pas interroger d'autres clients aujourd'hui.
--- apres ---
Le nom vient d'une image anglaise : se soulever en tirant sur ses propres lacets.
:::

:::carte ref=K11 kp=PROB-203.C5:retirer lire=def-bootstrap titre="Remettre dans le sac"
Un client pioché retourne dans le sac avant le tirage suivant.
:::

:::classer ref=K12 kp=PROB-203.C5:retirer titre="Possible, ou pas ?"
Le sac contient trois nombres.
:::

:::manipuler modele=fonction famille=exponentielle u0=1 taux=-0.05 x=0 x_min=0 x_max=40 x_pas=1 y_min=0 y_max=1.2 niveau=0.5 nom_x="tirages" nom_y="pas encore sorti" sans=formule masquer=antecedent ref=K31 kp=PROB-203.C5:retirer titre="Le client oublié"
Avance, tirage après tirage.
--- apres ---
Voilà pourquoi chaque échantillon rejoué est différent : il en oublie toujours une bonne partie.
:::

:::exemple ref=K14/1 kp=PROB-203.C5:retirer pourquoi_apres=1 titre="Une médiane rejouée"
Le sac : 4, 8, 15, 16, 23. On pioche 16, 4, 16, 23, 8.
--- etape but="Ranger" ---
4, 8, 16, 16, 23.
--- etape but="Prendre le milieu" ---
La troisième valeur : 16. On la note, et l'on recommence mille fois.
:::

:::recap refs=P3,K14/2 kp=PROB-203.C5:retirer titre="Un échantillon rejoué"
:::

## L'intervalle, sans formule {#S5}

:::carte ref=K15 kp=PROB-203.C5:intervalle lire=met-quantiles titre="Couper les deux bouts"
Mille médianes bien rangées.
:::

:::carte ref=K16/1 kp=PROB-203.C5:intervalle titre="Quel rang ?"
Partage bien le reste entre les deux bouts.
:::

:::carte ref=K17/1 kp=PROB-203.C5:intervalle titre="Une erreur-type toute prête"
Attention à la division en trop.
:::

:::piege ref=K18 kp=PROB-203.C5:intervalle confiance=oui titre="Cent mille tirages"
L'ordinateur est gratuit. Pourquoi s'en priver ?
--- apres ---
Rejouer mille fois la même chanson ne t'apprend pas une nouvelle chanson.
:::

:::recap refs=P4,K16/2,K17/2 kp=PROB-203.C5:intervalle titre="Lire les tirages"
:::

## Quand cela échoue {#S6}

:::predire ref=K19 kp=PROB-203.C5:limites titre="Le plus gros client"
Le sac ne contient que vingt clients.
--- apres ---
Pour les valeurs extrêmes, il existe d'autres outils. Le bootstrap ordinaire donne une fausse assurance.
:::

:::piege ref=K21 kp=PROB-203.C5:limites confiance=oui titre="Vingt amis"
Un intervalle très propre, sur un échantillon qui l'est moins.
--- apres ---
Aucun calcul ne répare une mauvaise façon de choisir les gens.
:::

:::carte ref=K20 kp=PROB-203.C5:limites lire=prop-limites titre="Les jours de crise"
En bourse, les jours ne sont pas indépendants.
:::

:::classer ref=K22 kp=PROB-203.C5:limites titre="Choisir son outil"
Tester, donner une marge, ou s'abstenir ?
:::

:::recap refs=P5,K23/1 kp=PROB-203.C5:limites titre="Tirages, ou données ?"
:::

## Comme un quant {#S7}

:::carte ref=K25 kp=PROB-203.C5:limites titre="Expliquer le test en cinq étapes"
À savoir dire sans papier.
:::

:::carte ref=K28 kp=PROB-203.C5:intervalle titre="Un Sharpe de 0,70"
Cinq ans de résultats, et un investisseur pressé.
:::

:::carte ref=K24 kp=PROB-203.C5:limites titre="Le bon jour, ou la chance ?"
12 % en un an. Grâce à quoi ?
:::

:::carte ref=K27 kp=PROB-203.C5:retirer titre="La question sur la taille"
Courte, et souvent ratée.
:::

:::carte ref=K29 kp=PROB-203.C5:limites titre="La meilleure de cinquante"
Une valeur p superbe, après beaucoup d'essais.
:::

:::recap refs=K26 kp=PROB-203.C5:compter titre="Deux messages, 2 000 mélanges"
:::
