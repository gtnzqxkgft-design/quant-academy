## Une bière de plus {#S1}

:::presentation
Une petite hausse des ventes devient une énorme commande à l'usine. Ce chapitre refait le calcul étage par étage, cherche les quatre causes, puis les remèdes. La chaîne, les produits et les nombres sont des exemples fictifs.
:::

:::objectifs
- Calculer une commande quand les ventes changent.
- Suivre une hausse sur plusieurs étages.
- Reconnaître les quatre causes du coup de fouet.
- Choisir un remède et mesurer son effet.
:::

## Une commande prudente {#S2}

:::definition id=def-regle titre="La règle de commande"
Les ventes passent de $a$ à $b$. On garde $s$ semaines de ventes en stock. La commande vaut

$$b + s \times (b - a)$$

Le premier morceau remplace ce qui est parti. Le second agrandit le stock.
:::

:::point id=P1 type=nombre reponse="120"
Les ventes passent de 100 à 110 par semaine. Tu gardes une semaine de ventes en stock. Combien commandes-tu ?
:::

## La vague monte {#S3}

:::propriete id=prop-vague titre="La hausse à chaque étage"
Si tous les étages gardent $s$ semaines de stock, une hausse $h$ chez les clients devient, $n$ étages plus haut :

$$h \times (1 + s)^n$$
:::

:::demonstration de=prop-vague
Un étage reçoit une demande qui passe de $a$ à $b = a + h$. Il commande $b + s(b - a) = a + h + s h = a + (1+s)h$. Sa commande a donc monté de $(1+s)h$. L'étage suivant reçoit cette hausse et la multiplie encore par $1+s$. Après $n$ étages, le facteur vaut $(1+s)^n$.
:::

:::point id=P2 type=nombre reponse="80"
Les clients achètent 10 de plus. Chaque étage double la hausse. De combien monte la commande, trois étages plus haut ?
:::

## Quatre causes {#S4}

:::propriete id=prop-causes titre="Les quatre causes"
1. **Prévoir sur les commandes reçues**, au lieu des ventes réelles.
2. **Grouper les commandes**, pour remplir un camion ou une journée.
3. **Faire varier les prix** : les clients achètent d'avance.
4. **La peur de manquer** : chacun demande plus que son besoin.
:::

:::point id=P3 type=nombre reponse="600"
Un magasin vend 100 pièces par semaine. Il commande seulement par camions de 600. Combien le grossiste reçoit-il de commandes, en pièces, la semaine où le camion part ?
:::

## Calmer la vague {#S5}

:::methode titre="Un remède par cause"
1. Montrer les **ventes en caisse** à tous les étages.
2. Commander **plus souvent**, en partageant les camions.
3. Garder des **prix réguliers**.
4. En pénurie, répartir selon les **achats passés**.
5. Et partout : **raccourcir les délais**, supprimer un étage.
:::

:::point id=P4 type=nombre reponse="115"
Les ventes passent de 100 à 110. Grâce à un délai plus court, tu ne gardes qu'une demi-semaine de ventes en stock. Combien commandes-tu ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Votre usine alterne nuits de travail et semaines vides. Pourquoi ? »"
Une hypothèse, un chiffre à demander, un remède.

--- solution ---

« Je soupçonne un coup de fouet. Je demanderais les ventes en caisse, semaine par semaine, et je les poserais sur la courbe de production. Si les ventes sont plates et la production en dents de scie, la chaîne fabrique sa propre vague. Je chercherais alors qui crée les pics : une promotion, des camions groupés, une peur de manquer. Ma limite : si les ventes en caisse bougent autant que l'usine, le problème est ailleurs. »
:::

## Récapitulatif {#S7}

:::resume
- Commande = ventes, plus la hausse du stock voulu.
- À chaque étage, la hausse est multipliée par $1 + s$.
- Quatre causes : prévisions sur commandes, commandes groupées, prix, peur de manquer.
- Remèdes : ventes visibles, commandes fréquentes, prix réguliers, délais courts.
:::

:::references
- [lee-coup-de-fouet] couvre : les quatre causes et leurs remèdes, pour aller plus loin. En anglais.
- [mit-beer-game] couvre : une simulation où l'on tient un étage de la chaîne. En anglais.
:::
