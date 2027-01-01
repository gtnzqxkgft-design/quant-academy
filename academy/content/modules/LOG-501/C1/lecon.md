## L'usine des autres {#S1}

:::presentation
On raconte beaucoup d'histoires sur la chaîne d'Apple. Ce chapitre les pose sur la table, à côté des rapports annuels. Tu vas calculer ses jours de stock, chercher les promesses d'achat que le stock ne montre pas, séparer un fait d'une légende, et regarder qui paie le prix du modèle. Les nombres d'Apple sont datés et viennent de ses documents publics ou de leurs comptes rendus. Les autres entreprises sont fictives.
:::

:::objectifs
- Calculer des jours de stock avec un rapport annuel, et dire comment.
- Comparer le stock aux engagements d'achat.
- Dater un fait, et signaler une légende.
- Nommer ce qui rend un modèle possible, et ce qu'il coûte.
:::

## Lire un stock en jours {#S2}

:::definition id=def-jours titre="Les jours de stock"
Le stock, divisé par le coût des ventes d'un jour. Le résultat dépend de deux choix : la **date** du bilan, et la **période** qui sert à calculer ce coût. On écrit toujours les deux à côté du nombre.
:::

:::exemple titre="1996, 1997, 1998"
Dans son rapport de 1998, Apple donne elle-même son stock en jours, aux clôtures de trois années : 33, puis 31, puis 6. Le stock passe de 662 à 437, puis à 78 millions de dollars. Que peut-on dire, et que ne peut-on pas dire ?

--- solution ---

On peut dire que la réserve a fondu, et que la baisse est trop forte pour être un hasard de calendrier. On ne peut pas dire qui l'a fait, ni par quel moyen. On ne peut pas dire non plus que le stock valait 78 millions tous les jours de l'année. Un rapport répond à la question « combien ? ». Pour « comment ? », il faut ouvrir d'autres documents.
:::

:::attention
Un stock bas le jour de la clôture peut être un hasard du calendrier, ou un effort d'une semaine. Regarde plusieurs dates.
:::

:::python
```python
def jours(stock, cout, t):
    return stock / (cout / t)

print(round(jours(5718, 220960, 365), 1))
print(round(jours(14541, 245232, 365), 1))
```
```sortie
9.4
21.6
```
:::

:::point id=P1 type=nombre unite="jours" reponse="10"
Une entreprise a 6 000 millions de stock. Ses ventes de l'année lui ont coûté 219 000 millions. Combien de jours tient le stock ?
:::

## Ce que le stock ne montre pas {#S3}

:::definition id=def-engagement titre="L'engagement d'achat"
Une promesse d'acheter des pièces qui ne sont pas encore livrées. Elle n'est **pas dans le stock**. Elle se lit dans les notes du rapport annuel. Si les ventes tombent, il faut quand même payer, ou négocier.
:::

:::exemple titre="Un stock qui fond, des promesses qui montent"
Apple avait 78 millions de dollars de stock à la clôture de 1998. À celle de 2025, elle avait 56,2 milliards d'engagements d'achat. A-t-elle supprimé son risque ?

--- solution ---

Elle l'a changé de place. Une pièce en stock peut vieillir sur une étagère. Une pièce promise peut devenir inutile avant même d'exister. Le second risque se voit moins, parce qu'aucune étagère ne le porte. Il a pourtant un avantage : promettre tôt permet d'être servi quand les pièces manquent. Une entreprise échange donc un risque contre un autre, et elle a parfois raison.
:::

:::attention
Un engagement d'achat n'est pas un engagement des clients. L'entreprise a promis d'acheter. Personne n'a promis d'acheter chez elle.
:::

:::point id=P2 type=nombre reponse="8"
Une marque a 5 milliards d'euros de stock et 40 milliards d'engagements d'achat. Combien de fois les engagements valent-ils le stock ?
:::

## Le fait, la légende et la date {#S4}

:::definition id=def-legende titre="Fait, légende, date"
Un **fait** a un document et une date. Une **légende** a un héros et une belle phrase. La même affirmation peut être un fait une année, et une légende dix ans plus tard.
:::

:::methode titre="Vérifier une histoire célèbre"
1. Écrire la phrase telle qu'on l'a lue, avec la source.
2. Chercher le document d'origine.
3. Noter l'année dont il parle.
4. Refaire le calcul avec l'année la plus récente.
5. Chercher ce qui a changé en même temps.
6. Dire ce que l'on n'a pas trouvé.
:::

:::exemple titre="Fermer des entrepôts"
Une étude de cas raconte que Tim Cook, arrivé en 1998, a gardé 24 fournisseurs sur 100, et fermé 10 entrepôts sur 19. Est-ce lui qui a fait tomber le stock ?

--- solution ---

En partie, et l'on ne sait pas mesurer la part. La même année, la gamme a été réduite, et davantage d'assemblage a été confié à d'autres. Avec moins de modèles, chaque prévision devient plus facile. Avec moins d'entrepôts, il y a moins d'endroits où oublier un carton. Ces décisions s'aident entre elles. Un bon récit les cite toutes, même si cela gâche un peu la photo de couverture.
:::

:::attention
« Moins d'une semaine de stock » était vrai à la clôture de 1998. Ce ne l'était plus à celle de 2026. Une phrase sans date vieillit mal.
:::

:::point id=P3 type=nombre unite="%" reponse="75"
Un stock passe de 400 à 100 millions d'euros. De quel pourcentage a-t-il baissé ?
:::

## Le prix du modèle {#S5}

:::definition id=def-prix titre="Le prix du modèle"
Ce que le modèle demande à d'autres, et qui n'apparaît pas dans ses résultats : la fragilité d'un lieu unique, la pression sur les délais, les horaires des gens qui assemblent.
:::

:::propriete id=prop-deux titre="Deux usines, le même risque moyen"
Une usine fait toute la production, et s'arrête avec une probabilité $p$. On la remplace par deux usines indépendantes, qui font chacune la moitié et s'arrêtent chacune avec la probabilité $p$. La perte moyenne reste $p$. La probabilité de tout perdre passe de $p$ à $p^2$.
:::

:::demonstration de=prop-deux
Chaque usine fait perdre la moitié de la production avec la probabilité $p$, donc $\frac{p}{2}$ en moyenne. Les deux ensemble font perdre $\frac{p}{2} + \frac{p}{2} = p$ en moyenne. Pour tout perdre, il faut que les deux s'arrêtent. Comme elles sont indépendantes, on multiplie : $p \times p = p^2$. Si une même tempête peut fermer les deux, elles ne sont plus indépendantes, et la deuxième partie ne tient plus.
:::

:::exemple titre="Trois usines, trente-cinq mille réponses"
En 2012, un contrôleur visite trois usines d'un assembleur d'Apple, à la demande de la marque. Plus de trente-cinq mille personnes répondent. Il trouve des semaines plus longues que la loi. Que vaut un tel rapport ?

--- solution ---

Beaucoup, et pas tout. Il donne des nombres là où il n'y avait que des soupçons. L'assembleur promet de revenir à la limite légale en juillet 2013. Mais le contrôleur avait été choisi par la marque, et des chercheurs ont jugé ses rapports trop indulgents. À la fin de 2013, un nouveau rapport signalait encore des dépassements. Pour juger, on lit le rapport, puis ses critiques, puis ce qui s'est passé un an après.
:::

:::attention
Un modèle peut être admirable et avoir un prix. Cite les deux. Ceux qui paient ce prix ne lisent pas souvent les études de cas.
:::

:::point id=P4 type=nombre unite="%" reponse="24"
Une usine assemble 80 % des téléphones d'une marque. Un arrêt lui fait perdre 30 % de sa production. Quel pourcentage des téléphones de la marque manque ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le tablier"
Mon oncle tenait un restaurant dont tout le monde parlait. Douze tables, pleines tous les soirs. On disait : « Il a un don. » Un dimanche, il m'a demandé de venir l'aider. Qu'ai-je trouvé ?

--- solution ---

Son don était en tablier bleu, et s'appelait Martine. Elle arrivait à six heures, elle épluchait, elle goûtait, elle corrigeait. Elle avait mal au dos depuis l'hiver. Personne, en salle, ne connaissait son nom. Je l'ai dit à mon oncle. Il est resté un moment sans parler. Le mois suivant, sur la carte, sous le nom du restaurant, il y avait une ligne de plus : « Cuisine de Martine et de Paul. » Elle a fait semblant de ne pas la voir. Elle en a gardé une, pliée en quatre, dans sa poche.
:::

## Récapitulatif {#S7}

:::resume
Calcule les jours de stock, et donne la date et la recette. Cherche ensuite les engagements d'achat, dans les notes. Une histoire célèbre a besoin d'une année et d'un document. Un modèle admiré tient souvent à sa taille, et quelqu'un en paie le prix. Écris ce prix à côté du résultat.
:::

:::references
- [apple-10k-1998] couvre : le stock et ses jours, de 1996 à 1998.
- [apple-10k-2025] couvre : le stock, le coût des ventes et les engagements de 2025.
- [apple-10k-2026] couvre : les mêmes nombres, un an plus tard.
- [apple-stock-memoire] couvre : la hausse du stock de 2026.
- [apple-composants-2026] couvre : la part des composants.
- [apple-10k-2012] couvre : les avances versées en 2012.
- [apple-10q-2013] couvre : les machines installées chez les sous-traitants.
- [cas-cook-416-0034] couvre : les fournisseurs et les entrepôts en 1998.
- [36kr-apple] couvre : ce qui a changé en même temps.
- [stock-analysis-apple] couvre : les jours de stock de 2022 et 2024.
- [motleyfool-2014] couvre : la phrase sur la semaine de stock.
- [marketingprofs-2009] couvre : une première origine de la citation.
- [supplychaindigital-cook] couvre : une autre origine de la même citation.
- [apple-communique-2022] couvre : l'usine au ralenti, en 2022.
- [usine-depart-2022] couvre : les départs d'ouvriers, en 2022.
- [fla-foxconn-2012] couvre : l'enquête dans trois usines.
- [fla-reponses-2012] couvre : le nombre de personnes interrogées.
- [fla-critique-epi] couvre : la critique du contrôleur.
- [foxconn-suite-2013] couvre : les dépassements signalés en 2013.
- [foxconn-heures-2012] couvre : la durée moyenne déclarée.
- [foxconn-limites-2012] couvre : la limite légale.
:::
