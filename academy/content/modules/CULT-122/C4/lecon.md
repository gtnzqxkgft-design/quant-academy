## Dix questions, dix fourchettes {#S1}

:::presentation
On te pose dix questions difficiles. Pour chacune, tu donnes un minimum et un maximum, et tu te dis sûr à 90 %. Tu devrais avoir raison neuf fois. Dans les études, les gens ont raison moins d'une fois sur deux. Ce chapitre montre comment mesurer sa propre confiance, et comment la régler.
:::

:::objectifs
- Dire ce que veut dire « sûr à 90 % ».
- Noter une prévision, une fois la suite connue.
- Distinguer trois excès de confiance.
- Tenir un carnet, et s'en servir.
:::

## Sûr à combien ? {#S2}

:::definition id=def-confiance titre="Niveau de confiance"
La part de cas où l'on s'attend à **avoir raison**. « Sûr à 90 % » veut dire : sur cent affirmations pareilles, j'accepte d'en rater dix.
:::

:::exemple titre="Des professionnels, pendant vingt ans"
De 2003 à 2023, des prévisionnistes ont donné des fourchettes pour l'indice de la bourse allemande. Le vrai résultat tombait dedans environ 40 % du temps. Que leur manquait-il ?

--- solution ---

De la largeur. Sur cent fourchettes, une soixantaine manquait la cible. Ces personnes connaissaient leur sujet. Elles connaissaient moins bien l'étendue de ce qu'elles ignoraient. Il ne s'agit pas d'un conseil pour placer de l'argent : il s'agit d'un exemple de fourchettes trop étroites.
:::

:::attention
Une fourchette large n'est pas un aveu de faiblesse. Une fourchette étroite et fausse trompe tout le monde, toi compris.
:::

:::point id=P1 type=nombre unite="fourchettes" reponse="40"
Tu donnes 50 fourchettes sûres à 80 %. Combien devraient contenir la bonne réponse ?
:::

## Noter une prévision {#S3}

:::definition id=def-brier titre="Note de Brier"
Le **carré de l'écart** entre la chance annoncée et ce qui arrive, compté 1 si l'événement a lieu, 0 sinon. On fait la moyenne sur beaucoup de prévisions. **Plus la note est basse, mieux c'est.**
:::

:::propriete id=prop-brier titre="Une note honnête"
Si un événement a vraiment la chance $p$ d'arriver, annoncer $p$ donne, en moyenne, la meilleure note possible.
:::

:::demonstration de=prop-brier
Annonçons $a$. La note moyenne vaut $p(1 - a)^2 + (1 - p)a^2$. En développant, on trouve $p - 2pa + a^2$, c'est-à-dire $(a - p)^2 + p - p^2$. Seul le premier terme dépend de ce que l'on annonce. Il est nul quand $a = p$, et positif sinon. On ne gagne donc rien à exagérer, ni à se cacher derrière 50 %.
:::

:::exemple titre="Dix jours à 90 %"
Tu annonces 90 % de pluie pendant dix jours. Il pleut neuf fois. Quelle est ta note moyenne ?

--- solution ---

Neuf fois $(1 - 0{,}9)^2 = 0{,}01$, et une fois $(0 - 0{,}9)^2 = 0{,}81$. La moyenne vaut $(0{,}09 + 0{,}81) \div 10 = 0{,}09$. Tu étais bien réglé, et la note n'est pas nulle : il reste le jour de soleil, et il compte pour presque tout.
:::

:::python
```python
def note(p, arrive):
    return round((p - arrive) ** 2, 2)

for p in [0.5, 0.7, 0.9, 1]:
    print(p, note(p, 1), note(p, 0))
```
```sortie
0.5 0.25 0.25
0.7 0.09 0.49
0.9 0.01 0.81
1 0 1
```
:::

:::attention
Une seule prévision ne dit presque rien de celui qui l'a faite.
:::

:::point id=P2 type=nombre reponse="0.49"
Tu annonces 70 % de chances. L'événement n'arrive pas. Quelle est ta note de Brier ?
:::

## Trois façons d'être trop sûr {#S4}

:::definition id=def-exces titre="Trois excès de confiance"
**Se croire meilleur que l'on n'est.** **Se croire meilleur que les autres.** **Être trop précis**, c'est-à-dire donner des fourchettes trop étroites. Ce sont trois erreurs différentes. La troisième est la plus tenace.
:::

:::exemple titre="Facile, puis difficile"
On répète que « les gens se croient tous au-dessus de la moyenne ». Est-ce vrai ?

--- solution ---

Pour les tâches faciles, souvent oui. Pour les tâches très difficiles, c'est l'inverse : beaucoup se croient moins bons que les autres. Les chercheurs Don Moore et Paul Healy l'ont montré en 2008, en séparant les trois excès. Chacun sent sa propre peine et oublie celle du voisin. La phrase que tout le monde répète était, elle aussi, trop sûre d'elle.
:::

:::attention
L'assurance de quelqu'un ne remplace pas ses résultats. Philip Tetlock a noté longtemps les prévisions d'experts politiques : ils étaient trop sûrs d'eux.
:::

:::point id=P3 type=nombre unite="personnes" reponse="18"
Sur 80 personnes, 58 se disent dans la meilleure moitié. Combien se trompent, au moins ?
:::

## Le carnet {#S5}

:::definition id=def-reglage titre="Être bien réglé"
Quelqu'un est bien réglé quand ce qu'il annonce à 70 % arrive **sept fois sur dix**, ce qu'il annonce à 20 % deux fois sur dix, et ainsi de suite.
:::

:::methode titre="Tenir un carnet"
1. Écris un fait vérifiable, et une date.
2. Écris tes chances, en pour cent.
3. À la date dite, note ce qui est arrivé. Ne corrige rien.
4. Après une cinquantaine de lignes, groupe-les par niveau de confiance.
5. Compare, et change tes prochains chiffres.
:::

:::exemple titre="Moins d'une heure"
Dans un grand tournoi de prévisions, une partie des participants reçoit une formation de moins d'une heure. Qu'obtient-on ?

--- solution ---

Leurs prévisions sont plus justes de 6 à 11 %, mesurées avec la note de Brier. C'est modeste, et cela coûte très peu. Ils apprennent à chercher des cas semblables, à donner des chances, et à revenir sur leurs erreurs. Le carnet fait le reste.
:::

:::attention
Méfie-toi de « je le savais ». Une fois la fin connue, on se souvient mal de ce que l'on pensait avant.
:::

:::point id=P4 type=nombre unite="points" reponse="18"
Tu as noté 50 prévisions à 80 %. 31 se réalisent. De combien de points étais-tu trop sûr ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Les cinq qui restent"
Ma mère devait être opérée. Le chirurgien avait dit : « Quatre-vingt-quinze pour cent. » Mon père est rentré, il a posé ses clés, et il a répété le chiffre à voix haute, comme on lit une étiquette. Puis il a demandé : « Et les cinq qui restent, on en fait quoi ? » Qu'en a-t-il fait ?

--- solution ---

Il a appelé ma tante, pour qu'elle arrive la veille. Il a rempli le congélateur. Il a retrouvé le nom du monsieur qui réparait la chaudière. Et le matin même, dans le couloir, il s'est penché, et il a dit à ma mère une chose que je n'ai pas entendue. Elle est rentrée le jeudi suivant. On a mangé des lasagnes pendant un mois. Je lui ai demandé, des années plus tard, ce qu'il lui avait dit, ce matin-là. Elle a souri. « Ça, c'est à moi. » Puis : « Il a bien fait de ne pas attendre d'en être sûr. »
:::

## Récapitulatif {#S7}

:::resume
« Sûr à 90 % » est une promesse : se tromper une fois sur dix. Nos fourchettes sont souvent trop étroites. On note une prévision par le carré de son écart, et annoncer ce que l'on pense vraiment donne la meilleure note. L'assurance d'une personne n'est pas une preuve. Un carnet, lui, montre où l'on est trop sûr.
:::

:::references
- [moore-healy-2008] couvre : les trois excès de confiance et les fourchettes à 90 %.
- [dax-fourchettes-2024] couvre : les prévisionnistes de la bourse allemande.
- [chang-entrainement-2016] couvre : la formation de moins d'une heure.
- [tetlock-wharton] couvre : les experts politiques trop sûrs d'eux.
- [carnet-kahneman] couvre : l'idée du carnet de décisions.
:::
