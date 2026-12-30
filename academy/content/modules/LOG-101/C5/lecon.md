## Six couleurs, un seul fil {#S1}

:::presentation
Un produit en plusieurs versions oblige à deviner laquelle plaira. Ce chapitre montre comment repousser ce choix : on fabrique la base d'avance, et l'on finit quand on sait. Il apprend aussi à refuser cette idée quand elle coûte trop. Produits et montants sont des exemples fictifs.
:::

:::objectifs
- Comparer un stock par version et un stock commun.
- Estimer le stock évité avec la règle de la racine.
- Placer le stock là où le client accepte d'attendre.
- Calculer si finir plus tard vaut son coût.
:::

## Le stock commun {#S2}

:::definition id=def-commun titre="Stock commun"
Un stock qui peut servir plusieurs demandes : pulls blancs à teindre, entrepôt pour plusieurs villes, pièces pour plusieurs modèles. Le surplus de l'une couvre le manque de l'autre.
:::

:::point id=P1 type=nombre reponse="30"
Tu as 100 pièces noires et 100 blanches. Les clients veulent 130 noires et 70 blanches. Combien de ventes gagnerais-tu avec un stock commun de 200 pièces ?
:::

## La règle de la racine {#S3}

:::propriete id=prop-racine titre="Le stock de sécurité en commun"
Pour $n$ versions indépendantes, d'importance égale, qui demandent chacune une sécurité $S$ :

- séparées : $n \times S$ ;
- en commun : $\sqrt{n} \times S$.
:::

:::demonstration de=prop-racine
La sécurité est proportionnelle à l'écart-type des ventes, noté $\sigma$ pour une version. Pour des ventes indépendantes, les variances s'ajoutent : la variance du total vaut $n \sigma^2$, donc son écart-type vaut $\sqrt{n \sigma^2} = \sqrt{n} \times \sigma$. La sécurité du total est donc $\sqrt{n}$ fois celle d'une version. Si les ventes montent toutes ensemble, les variances ne s'ajoutent plus ainsi, et la règle tombe.
:::

:::point id=P2 type=nombre reponse="3"
Neuf versions indépendantes passent en stock commun. Par combien le stock de sécurité total est-il divisé ?
:::

## Jusqu'où pousser, d'où tirer {#S4}

:::definition id=def-bascule titre="Point de bascule"
L'endroit de la chaîne où l'on garde le stock principal. Avant lui, on fabrique d'après une **prévision**. Après lui, on fabrique d'après une **commande**.
:::

:::point id=P3 type=nombre reponse="2" unite="jours"
Tricoter prend 10 jours, teindre 2 jours. Les pulls sont tricotés d'avance, et le client vient les chercher à l'atelier. Combien de jours attend-il ?
:::

## Est-ce que ça paie ? {#S5}

:::methode titre="Décider de finir plus tard"
1. Compte les versions, et cherche leur base commune.
2. Vérifie que la dernière étape tient dans le délai du client, même un samedi.
3. Calcule le surcoût, sur **toutes** les pièces.
4. Calcule les pertes évitées, sur les **invendus et les manques**.
5. Compare. Garde d'avance les versions que tu es certain de vendre.
:::

:::point id=P4 type=nombre reponse="30000" unite="€"
Teindre plus tard coûte 20 000 € par an et évite 50 000 € d'invendus. Combien gagnes-tu par an ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Notre catalogue a doublé, notre stock aussi. Que proposez-vous ? »"
Une idée, un calcul, une limite.

--- solution ---

« Je chercherais ce que les produits ont en commun, et l'étape qui les rend différents. Si cette étape est courte, je la déplacerais à la fin, et je garderais la base en stock commun. Avec seize versions indépendantes, le stock de sécurité serait divisé par quatre environ. Je comparerais ce gain au surcoût de l'étape, sur toutes les pièces. Ma limite : si les versions se vendent toutes en même temps, le stock commun protège peu. »
:::

## Récapitulatif {#S7}

:::resume
- Un stock commun couvre les surprises de plusieurs versions.
- Règle de la racine : $n$ versions indépendantes, sécurité divisée par $\sqrt{n}$.
- Le délai accepté par le client fixe la place du stock.
- Avant le point de bascule, on prévoit ; après, on répond.
- Le surcoût touche toutes les pièces, le gain quelques-unes.
:::

:::references
- [mit-15-762j] couvre : la différenciation retardée et la mise en commun des stocks. En anglais.
- [mit-esd-260j] couvre : stocks de sécurité et regroupement d'entrepôts. En anglais.
:::
