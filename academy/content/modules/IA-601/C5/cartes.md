## Soixante essais contre un {#S1}

:::mission ref=K01 kp=IA-601.C5:budget retour=S2 titre="84 contre 81"
Ton équipe attend ta décision pour ce soir. Une petite note, sous le tableau, donne le nombre de réglages.
--- apres ---
**Un score est le résultat d'une méthode et d'une recherche.** Tant que les deux recherches n'ont pas la même taille, l'écart ne dit pas laquelle des deux a gagné.
:::

:::predire ref=K02 kp=IA-601.C5:maximum titre="Un lancer contre dix"
Même dé, même table.
--- apres ---
**Garder le meilleur, c'est garder aussi la chance.** Remplace le dé par un entraînement, et les lancers par des réglages : le nombre d'essais avantage déjà quelqu'un.
:::

## Compter les essais {#S2}

:::exemple ref=K03/3 kp=IA-601.C5:budget pourquoi_apres=1 titre="Deux noms, une seule méthode"
A a 15 essais, B en a 5.
--- etape but="Tous les essais" ---
$15 + 5 = 20$ scores. Rien ne les distingue.
--- etape but="La part de A" ---
$15 / 20 = 0{,}75$. A gagne trois fois sur quatre, alors qu'elle n'a rien de mieux que B.
:::

:::estompe ref=K06 kp=IA-601.C5:budget montrer=0 titre="Pourquoi cette règle tient"
**L'idée** : le meilleur score choisit son essai au hasard.
--- etape but="Compter" ---
Les essais des deux méthodes, ensemble.
--- etape but="Un essai" ---
Aucun n'a d'avantage sur les autres.
--- etape but="Une méthode" ---
Elle gagne si l'un de ses essais gagne.
:::

:::carte ref=K05 kp=IA-601.C5:budget lire=prop-symetrie titre="La part de chance, en code"
Un tableau compare souvent plus de deux méthodes.
:::

:::classer ref=K04 kp=IA-601.C5:budget titre="Trois phrases d'article"
Elles se cachent souvent dans l'annexe.
:::

:::carte ref=K07 kp=IA-601.C5:budget titre="Le contrôle"
Tu as l'article, son annexe et une machine.
:::

:::piege ref=K08 kp=IA-601.C5:budget confiance=oui titre="« Leurs propres réglages »"
L'argument semble généreux.
--- apres ---
Que faire de ces réglages d'origine ? **Les garder comme un des essais de la rivale**, et chercher autour avec le même budget que pour la nouvelle.
:::

:::recap refs=P1,K03/1 kp=IA-601.C5:budget titre="Les essais"
:::

## Le meilleur de n essais {#S3}

:::exemple ref=K09/3 kp=IA-601.C5:maximum pourquoi_apres=1 titre="Au moins un bon"
Un réglage sur dix est bon. On en essaie trois.
--- etape but="Tout rater" ---
$0{,}9 \times 0{,}9 \times 0{,}9 = 0{,}729$.
--- etape but="Le contraire" ---
$1 - 0{,}729 = 0{,}271$. Avec trois essais, une bonne méthode paraît mauvaise près de trois fois sur quatre.
:::

:::manipuler ref=K13 kp=IA-601.C5:maximum modele=fonction famille=exponentielle u0=100 taux=-0.5 x=1 x_min=0 x_max=8 x_pas=1 y_min=0 y_max=100 niveau=6.25 nom_x="essais" nom_y="chance de rater, en %" sans=formule masquer=antecedent titre="Encore un essai"
Ajoute des essais. Où la courbe touche-t-elle le niveau ?
--- apres ---
**Les premiers essais comptent le plus.** Passer de 1 à 5 essais change beaucoup de choses. Passer de 100 à 105, presque rien.
:::

:::estompe ref=K10 kp=IA-601.C5:maximum montrer=0 titre="La moyenne du meilleur"
**L'idée** : imaginer un essai de plus, et demander s'il gagne.
--- etape but="L'essai de plus" ---
Il est semblable aux quatre autres.
--- etape but="La place au-dessus" ---
Où doit-il tomber pour dépasser M ?
--- etape but="La moyenne" ---
Les deux façons de compter donnent le même nombre.
:::

:::carte ref=K11 kp=IA-601.C5:maximum lire=prop-meilleur titre="Le meilleur lancer, en code"
Un dé remplace l'entraînement : le calcul devient exact.
:::

:::carte ref=K12 kp=IA-601.C5:maximum titre="Cent essais, une chance sur cent"
Pas de calculatrice.
:::

:::piege ref=K14 kp=IA-601.C5:maximum confiance=oui titre="« Neuf essais »"
Neuf entraînements ont bien tourné toute la nuit.
--- apres ---
Comment mieux employer cette nuit ? **En tirant les deux boutons au hasard, dans tout leur intervalle.** On essaie alors neuf valeurs du bouton utile au lieu de trois, sans savoir d'avance lequel c'est.
:::

:::recap refs=P2,K09/1 kp=IA-601.C5:maximum titre="Le meilleur"
:::

## Refaire à budget égal {#S4}

:::predire ref=K19 kp=IA-601.C5:egal titre="Deux courbes"
Deux méthodes, réglées avec le même nombre d'essais, à deux moments.
--- apres ---
**« La meilleure » n'a pas de sens sans budget.** On trace le meilleur score attendu selon le nombre d'essais, pour chaque méthode, et on lit à son propre budget.
:::

:::exemple ref=K15/3 kp=IA-601.C5:egal pourquoi_apres=1 titre="Le même temps de machine"
80 heures chacune. Un essai de A dure 8 heures, un essai de B en dure 2.
--- etape but="Les essais de chacune" ---
A : $80 / 8 = 10$. B : $80 / 2 = 40$.
--- etape but="L'écart" ---
$40 - 10 = 30$ essais de plus pour B. L'égalité en heures donne une inégalité en essais : il faut dire laquelle on a choisie.
:::

:::estompe ref=K16 kp=IA-601.C5:egal montrer=0 titre="Ramener B à deux essais"
**L'idée** : oublier au hasard une partie des essais de B.
--- etape but="Les tirages possibles" ---
L'ordre des deux essais ne compte pas.
--- etape but="Le plus haut" ---
Avec qui peut-il être tiré ?
--- etape but="La moyenne" ---
Chaque paire compte autant.
:::

:::carte ref=K17 kp=IA-601.C5:egal titre="Toutes les paires, en code"
Quatre essais se font à la main. Quarante, non.
:::

:::carte ref=K18 kp=IA-601.C5:egal titre="Vingt et vingt"
Le tableau dit « même budget ».
:::

:::piege ref=K20 kp=IA-601.C5:egal confiance=oui titre="« Elle n'apporte rien »"
Les deux nombres sont égaux, au dixième près.
--- apres ---
Que faut-il écrire à la place ? **« À cent essais, nous ne voyons pas de différence. À cinq, la nouvelle mène de huit points. »** Une méthode facile à régler a déjà une qualité.
:::

:::recap refs=P3,K15/1 kp=IA-601.C5:egal titre="Le budget égal"
:::

## Choisir l'adversaire et le terrain {#S5}

:::predire ref=K22 kp=IA-601.C5:reference titre="Un nombre recopié"
Recopier coûte une minute. Relancer coûte une semaine.
--- apres ---
**Le programme compte aussi.** Henderson et ses collègues l'ont constaté, et Colas le rappelle : un même algorithme, avec les mêmes réglages, peut donner des résultats très différents selon le programme utilisé.
:::

:::exemple ref=K21/3 kp=IA-601.C5:reference pourquoi_apres=1 titre="Les jeux de l'annexe"
10 jeux montrés, 9 gagnés. 10 autres en annexe, tous perdus.
--- etape but="Tous les jeux" ---
$10 + 10 = 20$.
--- etape but="La part gagnée" ---
$9 / 20 = 45\,\%$. Le tableau principal laissait croire 90 %. Aucun nombre n'y est faux : c'est le choix des jeux qui trompe.
:::

:::carte ref=K24 kp=IA-601.C5:reference titre="Ce qui reste du gain"
Tu as relancé la rivale, avec le même budget.
:::

:::carte ref=K23 kp=IA-601.C5:reference titre="Qui choisit, qui mesure ?"
Le programme tourne sans erreur. Son résultat est trop beau.
:::

:::carte ref=K25 kp=IA-601.C5:reference titre="Quatre jeux sur douze"
Le tableau est net, tout en gras.
:::

:::piege ref=K26 kp=IA-601.C5:reference confiance=oui titre="« Elles sont dépassées »"
Cinq victoires, cinq rivales connues.
--- apres ---
À quoi ressemble la surprise ? **Exemple inventé** : les cinq rivales font de 78 à 81, la nouvelle 82. La méthode simple, avec le même budget de réglage, fait 83.
:::

:::recap refs=P4,K21/1 kp=IA-601.C5:reference titre="L'adversaire"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=IA-601.C5:budget titre="« Avant les scores ? »"
Elle pose un article devant toi, ouvert à la page du tableau.
--- apres ---
Ajoute un exemple : **« Soixante essais contre un : deux méthodes identiques donneraient déjà la victoire à la première, 60 fois sur 61. »**
:::

:::predire ref=K28 kp=IA-601.C5:maximum titre="« Sans aucun progrès ? »"
Il attend une image simple.
--- apres ---
Donne aussi la limite : **« L'effet dépend de la variabilité. »** Si tous les réglages donnent le même score, essayer plus ne rapporte rien.
:::

:::carte ref=K29 kp=IA-601.C5:egal titre="« Cent heures »"
Elle note ta réponse au tableau.
:::

:::carte ref=K30 kp=IA-601.C5:reference titre="« Pas les moyens »"
La réponse des auteurs tient en une ligne.
:::

:::recap refs=K15/2,K21/2 kp=IA-601.C5:egal titre="Avant de partir"
:::
