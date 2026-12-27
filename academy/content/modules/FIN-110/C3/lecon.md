## Quatre coûts pour une tonne {#S1}

:::presentation
Tu vends $175$ € une tonne qui t'en coûte $288$. Faut-il fermer l'usine ? L'intuition dit oui. Tant que le crédit et le terrain restent à payer, elle se trompe. La réponse tient dans une question plus étroite : que change **la prochaine** tonne ? Avec elle, on sait combien produire, quand baisser le rideau, et pourquoi les gros profits attirent des voisins.
:::

:::objectifs
- Séparer coûts fixes et coûts variables, puis calculer les deux coûts moyens.
- Calculer un coût marginal et choisir la quantité où le prix lui est égal.
- Décider de fermer ou de continuer à perte, avec le seuil d'arrêt.
- Passer du calcul d'une usine à l'offre du marché, puis à l'arrivée de concurrents.
:::

Boisclair (exemple fictif) presse de la sciure pour en faire des granulés de chauffage. Son prix de vente s'affiche chaque matin : c'est le **cours**, noté $P$, le même pour toutes les usines du pays. Boisclair ne choisit que sa quantité, notée $q$, en tonnes par jour.

:::definition id=def-couts titre="Fixe, variable, total, moyen"
- **Coûts fixes**, notés $CF$ : ils ne dépendent pas de la quantité produite. Ici, $1\,280$ € par jour de crédit, de terrain et de contrats.
- **Coûts variables**, notés $CV(q)$ : ils suivent la production. Ici, le bois et le courant.
- **Coût total** : $C(q) = CF + CV(q)$.
- **Coût moyen total** : $\dfrac{C(q)}{q}$. **Coût variable moyen** : $\dfrac{CV(q)}{q}$.
:::

Dans toute la leçon, les coûts fixes restent dus même à l'arrêt, et fermer puis rouvrir ne coûte rien. Un jour, ces deux hypothèses tombent : la dernière section y revient.

:::exemple titre="Quatre tonnes, puis dix"
Coûts variables : $480$ € pour $4$ tonnes, $1\,800$ € pour $10$ tonnes. Que coûte une tonne, en moyenne ?

--- solution ---

1. À $4$ tonnes : $\dfrac{1\,280}{4} + \dfrac{480}{4} = 320 + 120 = 440$ €.
2. À $10$ tonnes : $128 + 180 = 308$ €. La part fixe a fondu, la part variable a gonflé.
3. Entre les deux, la moyenne passe par un point plus bas : à $8$ tonnes, elle vaut $280$ €.
:::

:::attention
Un coût peut ne pas suivre la quantité et disparaître quand même à l'arrêt : un chariot loué à la journée, par exemple. Pour décider de fermer, on compte ce qui reste à payer, pas ce qui porte l'étiquette « fixe ».
:::

:::point id=P1 type=nombre reponse="30" unite="€"
Exemple fictif. Un atelier fabrique $40$ pièces. Coûts fixes : $480$ €. Coûts variables : $720$ €. Quel est le coût moyen total d'une pièce, en € ?
:::

## Encore une ? {#S2}

Sept tonnes coûtent $2\,015$ €, huit tonnes $2\,240$ €. La huitième ajoute donc $225$ €. Ce n'est ni $288$ €, ni $280$ € : les moyennes parlent de toutes les tonnes, l'écart parle de la suivante.

:::definition id=def-marginal titre="Le coût marginal"
Le **coût marginal** est la dérivée du coût total :
$$C'(q) = \lim_{h \to 0} \frac{C(q + h) - C(q)}{h}.$$
Il se lit en euros par unité ajoutée. Pour une unité entière de plus, $C'(q)$ n'est qu'une approximation de $C(q + 1) - C(q)$, d'autant meilleure qu'une unité pèse peu dans la production.
:::

Boisclair a pour coût total $C(q) = 5q^3 - 60q^2 + 280q + 1\,280$. En dérivant : $C'(q) = 15q^2 - 120q + 280$. La constante a disparu. Un coût fixe ne dit rien de la tonne suivante.

:::exemple titre="À sept tonnes"
Que coûte un tout petit peu plus de production, à $7$ tonnes ?

--- solution ---

1. $C'(7) = 15 \times 49 - 120 \times 7 + 280 = 735 - 840 + 280 = 175$ € par tonne.
2. La 7e tonne entière a coûté $135$ €, la 8e coûterait $225$ €. La dérivée passe entre les deux : à Boisclair, une tonne est un gros morceau, et l'approximation est grossière.
:::

Le coût marginal descend jusqu'à $4$ tonnes, puis remonte. Les premières tonnes chauffent les presses ; les dernières demandent des heures supplémentaires.

:::point id=P2 type=nombre reponse="46" unite="€"
Exemple fictif. Un atelier a pour coût total $C(q) = 4q^2 + 6q + 90$, en €. Quel est son coût marginal à $5$ unités, en € par unité ?
:::

## Où s'arrêter {#S3}

Une entreprise est **preneuse de prix** (*price taker*) quand elle est trop petite pour changer le prix du marché. Elle vend tout ce qu'elle veut à ce prix. Son **résultat** est la recette moins le coût total : $P q - C(q)$.

:::propriete id=prop-prix-marginal titre="Prix égale coût marginal"
Le coût total est dérivable, et rien ne limite la capacité. Si une entreprise preneuse de prix a intérêt à produire, sa meilleure quantité $q > 0$ vérifie $P = C'(q)$, à un endroit où $C'$ **monte**.
:::

:::demonstration de=prop-prix-marginal
On dérive le résultat : $\big(Pq - C(q)\big)' = P - C'(q)$. Il monte quand $C'(q) < P$ et descend quand $C'(q) > P$. Un maximum atteint pour $q > 0$ est donc un point où $C'(q)$ passe de « sous $P$ » à « au-dessus de $P$ » : les deux y sont égaux, et $C'$ monte.
:::

:::exemple titre="Deux matins à Boisclair"
Quelle quantité choisir à $175$ €, puis à $415$ € ?

--- solution ---

1. À $175$ € : $15q^2 - 120q + 280 = 175$ donne $q^2 - 8q + 7 = 0$, donc $q = 1$ ou $q = 7$.
2. Le coût marginal descend à $1$ tonne et monte à $7$. On garde $7$. Résultat : $1\,225 - 2\,015 = -790$ €.
3. À $415$ € : $q^2 - 8q - 9 = 0$, donc $q = 9$. Résultat : $3\,735 - 2\,585 = 1\,150$ €.
:::

:::attention
À $1$ tonne, l'égalité est vraie aussi, et le résultat vaut $-1\,330$ € : **pire** que de ne rien produire. Écrire l'équation ne suffit pas, il faut regarder si le coût marginal monte.
:::

:::point id=P3 type=nombre reponse="16"
Exemple fictif. Une entreprise preneuse de prix vend $40$ € l'unité. Son coût total est $C(q) = q^2 + 8q + 50$, et elle a intérêt à produire. Quelle quantité choisit-elle ?
:::

## Fermer ou continuer {#S4}

Fermée, l'entreprise perd ses coûts fixes. Ouverte, elle encaisse $Pq$ et paie en plus $CV(q)$. Les coûts fixes sont dans les deux colonnes : ils ne départagent rien. On ouvre s'il existe une quantité $q$ telle que $Pq > CV(q)$, c'est-à-dire $P > \dfrac{CV(q)}{q}$.

:::definition id=def-seuils titre="Seuil d'arrêt, seuil de rentabilité"
- **Seuil d'arrêt** (*shutdown point*) : le coût variable moyen le plus bas. Sous ce prix, on ferme. À ce prix exactement, ouvrir ou fermer revient au même.
- **Seuil de rentabilité** (*break-even price*) : le coût moyen total le plus bas. Au-dessus, on gagne de l'argent.
- Entre les deux, on perd de l'argent en produisant, mais moins qu'en fermant.
:::

:::exemple titre="Les deux seuils de Boisclair"
Où sont-ils ?

--- solution ---

1. Coût variable moyen : $\dfrac{CV(q)}{q} = 5q^2 - 60q + 280$. Minimum en $q = \dfrac{60}{10} = 6$ : $180 - 360 + 280 = 100$ €. C'est le seuil d'arrêt.
2. Coût moyen total : il est au plus bas à $8$ tonnes, à $280$ €. C'est le seuil de rentabilité. La propriété suivante donne la vérification : $C'(8) = 280$ et $\dfrac{C(8)}{8} = \dfrac{2\,240}{8} = 280$.
3. À $175$ €, on est entre les deux : $-790$ € ouverte, $-1\,280$ € fermée. On ouvre. À $90$ €, on ferme.
:::

:::propriete id=prop-moyen-marginal titre="Le marginal coupe la moyenne à son point le plus bas"
Tant que $C'(q) < \dfrac{C(q)}{q}$, le coût moyen descend. Dès que $C'(q) > \dfrac{C(q)}{q}$, il monte. Même règle avec le coût variable moyen.
:::

:::demonstration de=prop-moyen-marginal
La dérivée d'un quotient donne
$$\left(\frac{C(q)}{q}\right)' = \frac{q\,C'(q) - C(q)}{q^2} = \frac{1}{q}\left(C'(q) - \frac{C(q)}{q}\right).$$
Comme $q > 0$, le signe est celui de la parenthèse. La dérivée de $CV$ est aussi $C'$ : le même calcul marche pour le coût variable moyen.
:::

C'est la règle des notes : une note au-dessus de ta moyenne la fait monter, une note en dessous la fait baisser.

:::attention
Une hausse des coûts **fixes**, dus aussi à l'arrêt, ne change ni la meilleure quantité, ni le seuil d'arrêt. Elle baisse le résultat et relève le seuil de rentabilité. « Produire plus pour diluer le loyer » n'a de sens que si chaque unité ajoutée rapporte plus qu'elle ne coûte.
:::

:::point id=P4 type=nombre reponse="11" unite="€"
Exemple fictif. Une entreprise a pour coûts variables $CV(q) = q^3 - 6q^2 + 20q$, en €. Ses coûts fixes restent dus à l'arrêt. Quel est son seuil d'arrêt, en € ?
:::

## Quand d'autres usines arrivent {#S5}

:::definition id=def-offre titre="La courbe d'offre"
Pour chaque prix, l'**offre** d'une entreprise est la quantité qu'elle choisit : zéro sous le seuil d'arrêt ; au-dessus, la solution de $P = C'(q)$ là où $C'$ monte. L'offre du **marché** est la somme des quantités de toutes les entreprises.
:::

:::exemple titre="Vingt usines identiques"
Vingt usines comme Boisclair. Quelle quantité proposent-elles à $175$ €, puis à $90$ € ?

--- solution ---

1. À $175$ €, chacune fait $7$ tonnes : $20 \times 7 = 140$ tonnes.
2. À $90$ €, sous le seuil d'arrêt : aucune ne produit.
3. De vraies usines diffèrent. Les moins efficaces ferment les premières, et la marche devient une pente.
:::

:::definition id=def-long-terme titre="Le long terme et la libre entrée"
À **long terme**, tous les coûts peuvent changer : on construit, on revend, on s'en va. Quand l'entrée est libre, un profit attire de nouvelles entreprises, une perte en fait partir. Si toutes ont les mêmes coûts, et si leur nombre ne fait pas monter le prix du bois ou des machines, le prix revient au **coût moyen total le plus bas**.
:::

À $415$ €, chaque usine gagne $1\,150$ € par jour. D'autres ouvrent, les tonnes s'ajoutent, le cours baisse. À $280$ €, le profit est nul et plus personne n'a de raison de venir.

:::attention
Profit nul ne veut pas dire « travailler pour rien ». En économie, les coûts comprennent le salaire du patron et ce que son argent rapporterait ailleurs. Un profit nul veut dire : ni mieux, ni moins bien qu'ailleurs.
:::

Le modèle a des bords. Il suppose un produit identique partout, un prix que personne ne peut bouger seul, une entrée sans barrière. Quand une entreprise est assez grande pour déplacer le prix, elle devient **faiseuse de prix**, et la règle change.

:::point id=P5 type=nombre reponse="800"
Exemple fictif. Cinquante producteurs identiques ont chacun pour coût marginal $C'(q) = q + 10$, en €, et produisent tous au prix de $26$ €. Quelle quantité proposent-ils ensemble ?
:::

:::point id=P6 type=nombre reponse="24" unite="€"
Exemple fictif. Chaque entreprise d'un marché a pour coût total $C(q) = q^2 + 4q + 100$, en €. L'entrée est libre. Vers quel prix le marché revient-il à long terme, en € ?
:::

## Comme en entretien {#S6}

On te donnera souvent une moyenne, et un conseil qui en découle. Demande-toi ce que la décision **ajoute**, des deux côtés.

:::exemple titre="« Vous vendez sous votre coût, arrêtez ! »"
Exemple fictif. Une piscine privée coûte $900$ € par jour, dont $700$ € de bail et de crédit, dus même fermée. Un mardi de pluie, elle encaisse $350$ €. Faut-il ouvrir ?

--- solution ---

1. **Comment y penser.** Ouvrir ajoute $350$ € de recette et $900 - 700 = 200$ € de dépenses. Gain : $150$ €.
2. Ouverte : $350 - 900 = -550$ €. Fermée : $-700$ €. L'écart est bien de $150$ €.
3. **À voix haute.** « Je perds de l'argent ce mardi dans les deux cas. J'ouvre, parce que l'ouverture paie ses propres dépenses et une part du bail. Si tous les jours ressemblaient à ce mardi, je ne renouvellerais pas le bail. »
:::

Deux nuances font la différence. D'abord, arrêter a souvent un prix : une équipe à rappeler, des machines à relancer. On peut alors tenir quelque temps sous le seuil d'arrêt. Ensuite, un coût dû aujourd'hui ne l'est plus à la fin du contrat : ce qui est perdu à court terme redevient un choix à long terme.

:::resume
- Coût total : fixe plus variable. Souvent, le coût moyen descend quand on partage le fixe, puis remonte quand la production fatigue.
- Coût marginal : la dérivée du coût total. Les coûts fixes n'y figurent pas.
- Une entreprise preneuse de prix produit jusqu'à $P = C'(q)$, là où $C'$ monte.
- Sous le coût variable moyen le plus bas, elle ferme. Entre ce seuil et le coût moyen total le plus bas, elle perd de l'argent et reste ouverte.
- L'offre du marché additionne les choix de chaque entreprise.
- Quand l'entrée est libre et les coûts identiques, les profits attirent des concurrents et le prix revient au coût moyen total le plus bas.
:::

:::references
- [cfa-programme] couvre : le thème Economics du niveau I ; la page décrit les thèmes, pas leur contenu.
:::
