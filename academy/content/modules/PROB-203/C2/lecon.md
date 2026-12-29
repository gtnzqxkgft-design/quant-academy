## Un bon traitement à la poubelle {#S1}

:::presentation
Un test peut annoncer un effet qui n'existe pas. Il peut aussi rater un effet bien réel, surtout quand il y a peu de données. Ce chapitre apprend à mesurer ce second risque, à calculer combien de mesures il faut avant de commencer, et à lire une étude selon sa force.
:::

:::objectifs
- Distinguer fausse alerte et effet raté.
- Calculer la puissance d'un test pour un effet donné.
- Trouver le nombre de mesures nécessaire.
- Lire un résultat « non significatif » sans se tromper.
:::

Tous les exemples de ce chapitre sont fictifs.

## Deux façons de se tromper {#S2}

:::definition id=def-puissance titre="Deux erreurs, et la puissance"
- **Première espèce** : annoncer un effet qui n'existe pas. Sa probabilité est le seuil $\alpha$, souvent 5 %.
- **Seconde espèce** : rater un effet qui existe. Sa probabilité se note $\beta$.
- La **puissance** vaut $1 - \beta$ : c'est la probabilité de voir un effet qui existe.
:::

| | Aucun effet | Un effet existe |
|---|---|---|
| Le test annonce | fausse alerte | bonne découverte |
| Le test se tait | silence justifié | effet raté |

:::point id=P1 type=nombre reponse="10"
On teste 200 médicaments inutiles, au seuil de 5 %. Combien de fausses alertes attends-tu ?
:::

## Calculer la puissance {#S3}

:::propriete id=prop-puissance titre="Puissance d'un test"
Si le vrai effet est $\delta$ et l'erreur-type $e$, la statistique vaut $\frac{\delta}{e}$ en moyenne, avec un écart-type de 1. Pour un effet positif et un seuil de $1{,}96$, la puissance est environ la probabilité que la cloche centrée dépasse $1{,}96 - \frac{\delta}{e}$.
:::

« Environ », car on néglige la très petite chance de rejeter du mauvais côté.

:::point id=P2 type=nombre reponse="3"
Vrai effet : 6. Erreur-type : 2. Combien vaut la statistique, en moyenne ?
:::

## Combien de mesures ? {#S4}

:::propriete id=prop-taille titre="Taille d'échantillon"
Au seuil de 5 % dans les deux sens, et pour une puissance de 80 %, il faut que l'effet vaille environ $2{,}8$ erreurs-types. Donc :
- un seul groupe : $n \approx 8\left(\frac{\sigma}{\delta}\right)^2$ ;
- deux groupes : $n \approx 16\left(\frac{\sigma}{\delta}\right)^2$ **par groupe**.
:::

:::demonstration de=prop-taille
La puissance vaut $0{,}80$ si $1{,}96 - \frac{\delta}{e} = -0{,}84$, donc si $\frac{\delta}{e} = 2{,}8$. Avec $e = \frac{\sigma}{\sqrt{n}}$, on obtient $\sqrt{n} = \frac{2{,}8\,\sigma}{\delta}$, puis $n = 7{,}84\left(\frac{\sigma}{\delta}\right)^2$. Avec deux groupes, la variance de l'écart double, et le nombre de mesures par groupe aussi.
:::

:::point id=P3 type=nombre reponse="32"
Écart-type : 10. Effet à détecter : 5. Avec la règle du 8, combien de mesures faut-il ?
:::

## Ce qui aide, et ce que cela coûte {#S5}

:::methode titre="Quatre leviers"
1. **Plus de mesures** : efficace, mais la précision avance comme une racine.
2. **Moins de bruit** : meilleur appareil, mesures appariées.
3. **Un effet plus grand** : une dose plus forte, une situation plus nette.
4. **Un seuil moins strict** : plus de puissance, mais plus de fausses alertes.
:::

:::attention
Refaire le test chaque jour, et s'arrêter au premier résultat significatif, n'augmente pas la puissance de façon honnête : cela multiplie les fausses alertes.
:::

:::point id=P4 type=nombre reponse="4"
Par combien faut-il multiplier le nombre de mesures, pour diviser l'erreur-type par 2 ?
:::

## Que vaut un silence ? {#S6}

:::propriete id=prop-visible titre="Plus petit effet visible"
Avec une erreur-type $e$, une étude voit un effet de $2{,}8\,e$ quatre fois sur cinq. Un effet plus petit sera souvent raté : le silence de l'étude ne dit alors presque rien.
:::

Et quand une étude faible trouve quand même quelque chose, son chiffre est en général exagéré : seuls les résultats poussés par la chance dépassent le seuil.

:::point id=P5 type=nombre reponse="14"
Erreur-type : 5. Quel est le plus petit effet visible, avec une puissance de 80 % ?
:::

## Comme un quant {#S7}

:::exemple titre="La question d'entretien"
« Une stratégie a un ratio de Sharpe de 0,5 par an. De combien d'années as-tu besoin pour y croire ? » (exemple fictif)

--- solution ---

1. **La statistique.** Après $T$ années, elle vaut en moyenne $0{,}5\sqrt{T}$.
2. **Le seuil ne suffit pas.** À $1{,}96$, je ne la verrais qu'une fois sur deux. Je vise $2{,}8$.
3. **Le calcul.** $\sqrt{T} = 5{,}6$, donc $T \approx 31$ ans.
4. **Ce que cela veut dire.** Dix ans d'historique ne suffisent pas. Il me faut d'autres raisons d'y croire : une explication économique, d'autres marchés.
5. **Le doute de plus.** Si j'ai essayé vingt stratégies, le seuil doit être plus strict encore.
:::

**Ton tour.** Pense à une habitude que tu voudrais tester sur toi : dormir plus, courir le matin. Quel effet serait assez grand pour t'intéresser ? Combien de jours faudrait-il ?

## Récapitulatif {#S8}

:::resume
- Fausse alerte, ou effet raté : deux erreurs.
- Puissance : la probabilité de voir un effet qui existe.
- Il faut 2,8 erreurs-types pour 80 %.
- Un effet deux fois plus petit : quatre fois plus de mesures.
- Un silence ne vaut que par la puissance de l'étude.
:::

:::references
- [mit-18-05] couvre : la puissance, les deux erreurs et la taille d'échantillon ; en anglais.
- [cfa-programme] couvre : la puissance d'un test appliqué aux rendements ; en anglais.
:::
