## Une prise trop pressée {#S1}

:::presentation
Vers 1990, les imprimantes de Hewlett-Packard se vendent bien, et leur stock grossit, surtout en Europe. Chaque pays veut sa prise et sa notice. La réponse est devenue un cas d'école : expédier un appareil commun, et poser la prise près du client. Un autre module t'a montré l'idée. Ici, tu apprends à la juger : ce qu'elle rapporte, ce qu'elle coûte, et quand il ne faut pas la copier. Les calculs d'entreprise sont fictifs, sauf indication.
:::

:::objectifs
- Mesurer combien de semaines on gagne en choisissant plus tard.
- Estimer une réserve commune, et sa condition.
- Faire le bilan d'une finition tardive.
- Calculer le surcoût maximal par pièce, avant de dessiner.
:::

## Le moment du choix {#S2}

:::definition id=def-tard titre="Finir tard"
Fabriquer d'abord tout ce qui est **commun** à tous les clients, et garder pour la fin ce qui **change** de l'un à l'autre. Ce n'est pas livrer en retard : c'est choisir en retard.
:::

:::exemple titre="Quatre ou cinq semaines de mer"
Un diaporama de cours situe l'usine à Vancouver, et le trajet vers l'Europe à quatre ou cinq semaines. Pendant ce temps, que sait l'usine des ventes en Italie ?

--- solution ---

Elle sait ce qu'elle savait au départ. Le bateau n'apprend rien à personne. Si la prise est déjà posée, l'information qui arrivera pendant le voyage ne servira à rien. Si elle ne l'est pas, chaque semaine de mer est une semaine où l'on apprend. Finir tard ne raccourcit donc pas le trajet. Cela rend l'attente utile.
:::

:::attention
Finir tard demande un appareil dessiné pour cela. Si l'alimentation est vissée au fond, personne ne la changera dans un entrepôt.
:::

:::point id=P1 type=nombre unite="semaines" reponse="8"
L'usine pose la prise du pays. L'imprimante passe ensuite 5 semaines en mer et 3 semaines en entrepôt. Combien de semaines entre le choix du pays et la vente ?
:::

## Une réserve pour tous {#S3}

:::definition id=def-commun titre="La réserve commune"
Un seul stock de sécurité pour plusieurs pays ou plusieurs versions. Il est plus petit que la somme des stocks séparés quand les surprises se **compensent**. Il exige que l'article soit le **même** pour tous.
:::

:::propriete id=prop-gain titre="Ce que la réunion fait gagner"
Si $n$ pays ont des surprises indépendantes et de même taille, chacun gardant une réserve $s$, la réserve commune vaut $s\sqrt{n}$. La part économisée est $1 - \frac{1}{\sqrt{n}}$. Elle grandit avec $n$, mais de moins en moins vite.
:::

:::demonstration de=prop-gain
Séparées, les réserves valent $n s$. Réunies, elles valent $s\sqrt{n}$, d'après la règle de la racine. La part économisée est $\frac{n s - s\sqrt{n}}{n s} = 1 - \frac{\sqrt{n}}{n} = 1 - \frac{1}{\sqrt{n}}$. Quand $n$ grandit, $\frac{1}{\sqrt{n}}$ diminue vers zéro, donc la part économisée monte vers 1 sans l'atteindre. De 1 à 4 pays, on passe de 0 à 50 %. De 4 à 9, on gagne seulement 17 points de plus.
:::

:::python
```python
for n in (1, 2, 4, 9, 16, 25):
    part = 1 - 1 / n ** 0.5
    print(n, round(100 * part))
```
```sortie
1 0
2 29
4 50
9 67
16 75
25 80
```
:::

:::exemple titre="Supprimer le choix"
Pour une autre imprimante, l'entreprise étudie une alimentation universelle, qui marche partout. Est-ce mieux que de finir tard ?

--- solution ---

C'est plus radical : il n'y a plus de version électrique du tout, donc plus rien à deviner. Mais chaque appareil paie la pièce la plus chère, même celui qui n'en avait pas besoin. Finir tard coûte un geste à l'entrepôt. Supprimer le choix coûte une pièce plus riche dans chaque carton. Le bon choix dépend du nombre d'appareils, et du prix de la pièce.
:::

:::attention
Si tous les pays achètent la même semaine, rien ne se compense. La règle de la racine ne s'applique plus.
:::

:::point id=P2 type=nombre unite="imprimantes" reponse="500"
4 pays gardent chacun 250 imprimantes de sécurité. Leurs surprises sont indépendantes. Combien en faut-il, dans une seule réserve commune ?
:::

## Faire le bilan {#S4}

:::definition id=def-bilan titre="Le bilan d'une finition tardive"
Le **coût de garde** du stock évité, chaque année, moins le **surcoût** de la finition sur toutes les pièces. On compare ensuite ce bilan au prix payé **une fois** pour redessiner le produit.
:::

:::exemple titre="Dix-huit pour cent, ou trente-trois"
Un résumé du cas parle d'environ 18 % de stock en moins. Un diaporama d'étudiants passe de 19 089 à 12 792 imprimantes de sécurité, soit 33 % de moins. Lequel croire ?

--- solution ---

Aucun des deux sans l'étude. Ils ne mesurent peut-être pas la même chose : tout le stock d'un côté, la seule réserve de sécurité de l'autre. L'article d'origine, publié en 1993 par Hau Lee, Corey Billington et Brent Carter, n'a pas été lu en entier pour écrire ce chapitre. Il faut le dire. Ce que les sources confirment ensemble, c'est le sens : moins de stock, pour le même service.
:::

:::attention
L'argent sorti du stock revient une seule fois. Le coût de garde, lui, baisse chaque année. Ne les additionne pas.
:::

:::point id=P3 type=nombre unite="€" reponse="35000"
On évite 2 000 imprimantes à 150 €. Garder du stock coûte 20 % par an. Finir tard coûte 0,25 € de plus sur 100 000 imprimantes. Quel est le bilan d'une année ?
:::

## Ce qu'il faut pour réussir {#S5}

:::definition id=def-condition titre="Les conditions de réussite"
Finir tard aide surtout quand les **versions** sont nombreuses, que la demande de chacune est **difficile à deviner**, que le produit se **démode** vite, et que la finition est **facile** à faire loin de l'usine.
:::

:::methode titre="Juger avant de copier"
1. Compter les versions, et mesurer l'erreur de prévision.
2. Estimer la réserve commune.
3. Calculer le coût de garde évité.
4. Le diviser par le nombre de pièces : c'est le surcoût maximal.
5. Demander à l'entrepôt ce qu'il lui faut.
6. Essayer sur un seul pays.
:::

:::exemple titre="Trois autres idées"
L'étude de cas cite trois autres solutions envisagées : l'avion, une planification plus sérieuse, une usine en Europe. Sont-elles mauvaises ?

--- solution ---

Non. L'avion raccourcit l'attente, mais chaque appareil paie son billet. Une meilleure planification coûte peu, et laisse le même problème en plus petit. Une usine en Europe rapproche tout, et demande d'acheter des murs. Chacune règle une partie du problème. Finir tard s'attaque à la cause : on choisissait le pays trop tôt. On peut aussi les combiner. Une entreprise qui finit tard continue d'avoir besoin de prévoir combien d'appareils communs envoyer.
:::

:::attention
Un entrepôt qui finit des produits devient un petit atelier. Il lui faut de la place, des contrôles et des gens formés. Compte-les.
:::

:::point id=P4 type=nombre unite="€" reponse="0.6"
Finir tard fait gagner 48 000 € par an, sur 80 000 imprimantes. Jusqu'à quel surcoût par imprimante y gagne-t-on ?
:::

## Comme face à un proche {#S6}

:::exemple titre="La robe sans ourlet"
Ma grand-mère a cousu la robe de mariée de ma cousine. Elle a tout fini, sauf l'ourlet. Ma cousine s'inquiétait : « Mamie, c'est dans deux jours. » Pourquoi n'avait-elle pas fini ?

--- solution ---

« Parce que je ne sais pas encore tes chaussures. » Elle avait raison. Ma cousine a changé d'avis la veille : des plates, pour pouvoir danser. L'ourlet s'est fait dans la cuisine, à onze heures du soir. Ma cousine était debout sur un tabouret, et toute la famille donnait son avis. C'est la photo que tout le monde a gardée. On y voit surtout les pieds. Dans l'ourlet, elle avait glissé un bout de sa propre robe.
:::

## Récapitulatif {#S7}

:::resume
Finir tard, c'est choisir tard. On envoie un appareil commun, et l'on garde une seule réserve, plus petite si les surprises se compensent. Compte le coût de garde évité, retire le surcoût, et compare au prix du nouveau dessin. L'idée convient aux versions nombreuses et mal prévues. Sinon, garde-la pour plus tard.
:::

:::references
- [feitzinger-lee-1997] couvre : l'appareil redessiné pour être fini près du client.
- [hp-cas-a] couvre : le stock qui monte, vers 1990.
- [hp-cas-b] couvre : les autres solutions envisagées.
- [lee-billington-carter-1993] couvre : l'étude d'origine.
- [hp-diaporama] couvre : les calculs d'étudiants, et la durée du trajet.
- [hp-universel] couvre : l'alimentation qui marche partout.
- [johnson-derives] couvre : les produits à vie courte.
- [lee-tang-1997] couvre : trois manières de retarder le choix.
:::
