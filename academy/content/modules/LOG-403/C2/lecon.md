## Une seule prévision {#S1}

:::presentation
Trois services, trois prévisions, et une seule usine. Si chacun travaille avec son nombre, l'un achète pour 1 200, l'autre fabrique pour 800, et le troisième explique à la banque qu'on en vendra 900. Ce chapitre apprend à corriger les habitudes de chacun, à réunir les avis, à en faire un plan qui tient mois par mois, et à écrire la décision pour qu'elle existe encore dans quinze jours. Les entreprises sont fictives. Les faits réels portent leur source.
:::

:::objectifs
- Mesurer le biais d'une prévision, et le corriger.
- Réunir plusieurs avis sans qu'ils se copient.
- Vérifier un plan mois par mois.
- Écrire un arbitrage : un choix, un nom, une date, un seuil.
:::

## Trois prévisions, trois biais {#S2}

:::definition id=def-biais titre="Biais"
L'erreur moyenne d'une prévision, **avec son signe** : prévu moins vendu. Positive, on voit trop grand. Négative, trop petit. Un biais peut être **voulu**, parce qu'on y gagne quelque chose, ou **involontaire**, parce qu'une information manque.
:::

:::exemple titre="Une entreprise, deux maladies"
Rogelio Oliva et Noel Watson ont étudié une entreprise d'électronique où les ventes, les opérations et la finance prévoyaient chacune de leur côté. Qu'ont-ils trouvé ?

--- solution ---

Deux sortes de biais, mélangés. Certains venaient des intérêts : chacun poussait le nombre qui l'arrangeait. D'autres venaient d'angles morts : on ne savait pas ce que le voisin savait. L'entreprise a donc changé deux choses. Elle a partagé les mêmes faits, et elle a organisé la discussion. Les auteurs préviennent aussi que la nouvelle organisation peut créer ses propres biais. Il faut donc continuer à mesurer.
:::

:::attention
Ne mélange pas l'erreur et le biais. Se tromper de 100 un mois vers le haut, un mois vers le bas, donne un biais nul et une prévision médiocre.
:::

:::point id=P1 type=nombre reponse="80"
Une équipe prévoit 100 de trop en janvier, et 60 de trop en février. Quel est son biais moyen ?
:::

## Réunir les prévisions {#S3}

:::definition id=def-commune titre="Prévision commune"
Un seul nombre, utilisé par tous, obtenu en quatre temps : les mêmes faits, des avis séparés, une discussion sur les écarts, puis une moyenne pesée selon la précision passée de chacun.
:::

:::propriete id=prop-entre titre="Entre les deux"
Quand deux prévisions $x$ et $y$ sont pesées avec des poids positifs $p$ et $1 - p$, le résultat $p x + (1 - p) y$ se trouve toujours entre $x$ et $y$.
:::

:::demonstration de=prop-entre
Supposons $x \leq y$. Alors $p x + (1 - p) y - x = (1 - p)(y - x)$. C'est le produit de deux nombres positifs ou nuls, donc le résultat est au moins égal à $x$. De même, $y - \left(p x + (1 - p) y\right) = p (y - x)$ est positif ou nul, donc le résultat est au plus égal à $y$. Une moyenne ne peut donc pas inventer un nombre que personne n'a approché. Si la vérité est hors de l'intervalle, aucun poids ne la trouvera : il faut une information de plus.
:::

:::attention
Le plus gradé parle en dernier. Ce n'est pas de la politesse. Un nombre entendu attire les suivants.
:::

:::point id=P2 type=nombre reponse="1100"
Deux prévisions : 1 000, avec un poids de 80 %, et 1 500, avec un poids de 20 %. Quel est le nombre commun ?
:::

## Le plan du mois {#S4}

:::definition id=def-plan titre="Plan global"
La suite des quantités à fabriquer, à acheter et à vendre, mois par mois, en pièces puis en euros. Le stock de la fin d'un mois est celui du début du suivant.
:::

:::python
```python
p = [1000, 1000, 1000, 1000]
v = [800, 900, 1300, 950]
s = 0
for i in range(4):
    s = s + p[i] - v[i]
    print(i + 1, s)
```
```sortie
1 200
2 300
3 0
4 50
```
:::

:::exemple titre="Lire le tableau"
Quel mois de ce plan est le plus dangereux, et que fait-on ?

--- solution ---

Le troisième : le stock y tombe à zéro. Le quatrième est à peine plus tranquille, avec 50 pièces. Une petite panne en deuxième mois, et l'on rate des ventes au troisième. Trois réponses possibles : fabriquer un peu plus au début, garder des heures en réserve, ou prévenir certains clients qu'ils seront servis en début de mois suivant. La plus mauvaise réponse est d'attendre le troisième mois pour en parler.
:::

:::attention
Un total juste ne prouve rien. Le plan doit tenir à la fin de chaque mois, et non seulement à la fin du dernier.
:::

:::point id=P3 type=nombre unite="pièces" reponse="350"
On prévoit 500 ventes. On veut garder 100 pièces à la fin du mois. On en a déjà 250. Combien faut-il en fabriquer ?
:::

## L'arbitrage écrit {#S5}

:::definition id=def-arbitrage titre="Arbitrage"
Un choix entre des demandes qui ne tiennent pas ensemble. Il dit ce que l'on fait, **qui y perd**, qui a décidé, et ce qui ferait rouvrir la question.
:::

:::methode titre="Cinq lignes, avant de se lever"
1. Ce que nous faisons, avec un nombre.
2. Ce que nous ne faisons pas, et qui le regrette.
3. Qui fait le premier geste, et avant quand.
4. Le nombre qui ferait rouvrir la question.
5. La date où l'on regarde si nous avions raison.
:::

:::exemple titre="Un nom sur la porte"
Ce rendez-vous mensuel entre les ventes, la production et la finance s'est répandu à partir des années 1980. Pourquoi a-t-il changé de nom en route ?

--- solution ---

Dick Ling, l'un de ceux qui l'ont mis au point, raconte qu'on parlait d'abord d'un plan de production. Un dirigeant a fait remarquer que les ventes et la finance y participaient aussi. Le nom a suivi. Ce n'est pas un détail : tant que la réunion porte le nom d'un seul service, les autres y viennent en invités. Et un invité ne débarrasse pas la table.
:::

:::attention
« Nous allons essayer » n'est pas une décision. « Léa appelle mardi » en est une.
:::

:::point id=P4 type=nombre unite="ventes" reponse="540"
Le plan prévoit 600 ventes. On rouvre la question à 10 % de moins. À partir de combien de ventes ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Les vacances à cinq"
Cinq cousins veulent partir ensemble. L'un dit la montagne, un autre la mer, le troisième « comme vous voulez ». Depuis trois ans, ils ne partent pas. Comment ont-ils fini par partir ?

--- solution ---

Ma cousine a distribué des papiers. Chacun a écrit, seul, ce qu'il voulait faire un matin, à neuf heures. On les a retournés. « Dormir. » « Dormir. » « Nager. » « Dormir. » Et le dernier, celui du « comme vous voulez » : « Être avec vous. » Personne n'a parlé pendant un moment. On a loué une maison, à dix minutes d'un lac. C'était écrit sur une feuille, avec une date, et les cinq signatures. Elle est encore sur le réfrigérateur.
:::

## Récapitulatif {#S7}

:::resume
Mesure le biais de chacun, avec son signe, et retire-le. Donne à tous les mêmes faits, fais écrire les avis avant d'en parler, et ouvre les grands écarts. Vérifie le plan mois par mois. Puis écris la décision : un choix, celui qui y perd, un nom, une date, et le seuil qui la ferait rouvrir.
:::

:::references
- [oliva-watson-leitax] couvre : biais voulus et involontaires, prévision commune.
- [insead-foule-sage] couvre : des avis séparés, pesés selon leur précision.
- [ling-sop] couvre : la naissance du plan commun.
- [mit-scm-catalogue] couvre : la place de ce sujet dans un cursus.
:::
