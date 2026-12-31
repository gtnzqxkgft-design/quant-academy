## Deux juges à l'essai {#S1}

:::presentation
Faire comparer des réponses par des personnes prend du temps. On entraîne donc un modèle à prédire leurs choix : il lit une réponse et rend une note. Tu calcules ce qu'une comparaison lui apprend, tu vérifies si ses chances disent vrai, et tu cherches les endroits où sa note ne repose sur rien.
:::

:::objectifs
- Calculer la perte sur une comparaison, et l'estimer de tête.
- Retrouver la règle qui corrige les poids.
- Vérifier si les chances annoncées correspondent aux faits.
- Voir ce que le modèle de note n'a jamais vu.
:::

## La perte d'une comparaison {#S2}

:::definition id=def-perte titre="Perte d'une paire"
Soit $d$ la note de la réponse préférée moins la note de l'autre. Le modèle annonce la chance $p = \frac{1}{1 + e^{-d}}$. La perte de cette paire vaut $-\ln p = \ln(1 + e^{-d})$. Celle d'un lot est la moyenne des pertes de ses paires.
:::

:::propriete id=prop-loin titre="Deux estimations de tête"
Quand il se trompe largement ($d$ très négatif), la perte est proche de l'écart sans son signe. Quand il a largement raison ($d$ très positif), elle est proche de $e^{-d}$, donc presque nulle. À égalité, elle vaut $\ln 2 \approx 0{,}693$.
:::

:::attention
Une perte basse dit que le modèle prédit bien les choix des juges. Elle ne dit pas que les juges ont raison.
:::

:::point id=P1 type=nombre reponse="9"
La préférée a la note −3, l'autre la note 6. Estime la perte, à l'unité près.
:::

## Des paires aux poids {#S3}

Prenons une note très simple : une somme de traits, chacun multiplié par un poids. Un trait est un nombre qui décrit la réponse, comme son exactitude ou sa longueur. Dans un grand modèle, les traits sont eux aussi appris, mais la correction part de la même surprise.

:::propriete id=prop-pente titre="La règle de correction"
Pour une paire, soit $c$ l'écart d'un trait : la préférée moins l'autre. La pente de la perte par rapport au poids de ce trait vaut $-(1 - p)\,c$. Un pas de descente change donc ce poids de pas × $(1 - p)$ × $c$.
:::

:::demonstration de=prop-pente
Avec un seul trait, l'écart des notes est $d = wc$, et la perte $\ln(1 + e^{-wc})$. Sa dérivée par rapport à $w$ vaut $\frac{-c\,e^{-wc}}{1 + e^{-wc}}$. Or $\frac{e^{-wc}}{1 + e^{-wc}} = 1 - \frac{1}{1 + e^{-wc}} = 1 - p$. Il reste $-(1 - p)\,c$. Avec plusieurs traits, les autres termes de $d$ ne dépendent pas de ce poids : le calcul est le même.
:::

:::exemple titre="Quand la descente n'arrive nulle part"
Dans toutes les paires, la préférée a 1 de plus sur le seul trait. Quel poids rend la perte la plus basse ?

--- solution ---

La perte vaut $\ln(1 + e^{-w})$. Pour $w = 1$, elle vaut 0,31. Pour $w = 2$, 0,13. Pour $w = 4$, 0,02. Elle baisse encore pour tout poids plus grand : aucun poids n'est le meilleur. On ajoute alors une pénalité sur les gros poids, ou on arrête l'entraînement quand la perte sur des paires neuves remonte.
:::

:::point id=P2 type=nombre reponse="0.9"
Le pas vaut 0,5. Le modèle donnait 0,4 à la préférée, qui a 3 de plus que l'autre sur un trait. De combien bouge le poids de ce trait ?
:::

## Des chances qui disent vrai {#S4}

:::definition id=def-calibre titre="Modèle calibré"
Un modèle est calibré si, parmi les paires où il annonce une chance $p$, la réponse qu'il désigne gagne avec une fréquence $p$. Pour le vérifier, on range des paires neuves en cases, selon la chance annoncée, puis on compare l'annonce et la réussite dans chaque case.
:::

:::propriete id=prop-honnete titre="La perte récompense l'honnêteté"
Si les juges préfèrent A avec une chance $q$, la perte moyenne est la plus basse quand le modèle annonce $p = q$.
:::

:::demonstration de=prop-honnete
La perte moyenne vaut $-q \ln p - (1 - q)\ln(1 - p)$. Sa dérivée par rapport à $p$ est $-\frac{q}{p} + \frac{1 - q}{1 - p} = \frac{p - q}{p\,(1 - p)}$. Le bas est positif. La dérivée est donc négative avant $q$ et positive après : la perte descend jusqu'à $p = q$, puis remonte.
:::

Pourquoi un modèle entraîné avec cette perte peut-il être trop sûr de lui ? Parce que la propriété parle de la moyenne sur tous les juges. L'entraînement, lui, ne voit que quelques choix. Sur ces choix-là, annoncer 100 % peut sembler juste.

:::methode titre="Corriger un excès de confiance"
1. Garde des paires neuves, jugées par des personnes.
2. Divise toutes les notes par un même nombre, plus grand que 1.
3. Essaie plusieurs nombres, et garde celui qui donne la perte la plus basse sur ces paires.
4. Vérifie case par case, sur d'autres paires encore.

L'ordre des réponses ne change pas : seules les chances annoncées bougent.
:::

:::point id=P3 type=nombre reponse="12" unite="points"
Le modèle annonce 70 % sur 50 paires. Il a raison sur 29. De combien de points est-il trop sûr de lui ?
:::

## Ce qu'il n'a jamais vu {#S5}

Le domaine d'un modèle de note, ce sont les cas proches des paires sur lesquelles il a appris. En dehors, il rend une note comme d'habitude.

:::propriete id=prop-trou titre="Ce que les paires ne fixent pas"
Si un trait est le même des deux côtés dans toutes les paires, son poids reste à sa valeur de départ, tant que l'on n'ajoute pas de pénalité. Si deux traits ont le même écart dans toutes les paires, seule la somme de leurs poids est apprise.
:::

:::demonstration de=prop-trou
Premier cas : l'écart $c$ est nul pour chaque paire, donc chaque correction, pas × $(1 - p)$ × $c$, est nulle aussi. Second cas : avec un écart commun $c$, l'écart des notes contient $w_1 c + w_2 c = (w_1 + w_2)\,c$. La perte ne voit que la somme. Les deux poids reçoivent la même correction : partis de zéro, ils restent égaux.
:::

:::exemple titre="Même perte, deux notes contraires"
Dans les paires, exactitude et longueur varient ensemble. Le modèle M a pour poids 2 et 0. Le modèle N a pour poids 0 et 2. Que disent-ils d'une réponse d'exactitude 1 et de longueur 9, face à une réponse d'exactitude 5 et de longueur 5 ?

--- solution ---

Sur les paires d'entraînement, la somme des poids vaut 2 pour les deux : ils ont exactement la même perte. Sur la nouvelle paire, M donne 2 contre 10, et choisit la réponse exacte. N donne 18 contre 10, et choisit la réponse longue. La perte ne pouvait pas les départager. Il fallait des paires où la longueur varie sans l'exactitude.
:::

Avec de vraies personnes, on ne peut pas faire vérifier chaque nouvelle réponse. En 2023, Gao, Schulman et Hilton contournent la difficulté. Un modèle de note « étalon » joue le juge, et un second modèle apprend sur ses étiquettes. On peut alors comparer la note apprise à la note de l'étalon, réponse par réponse. L'étalon reste un modèle : cette vérité est celle du laboratoire.

La même année, Sharma et ses collègues choisissent des réponses contre un modèle de préférence. Certaines formes de flatterie augmentent, d'autres diminuent, et la vérité est parfois sacrifiée. Une note qui prédit bien des choix peut donc aussi reprendre leurs défauts.

:::point id=P4 type=nombre reponse="12"
Longueur et exactitude ont le même écart dans toutes les paires. Partis de zéro, les deux poids ont pour somme 4. Quelle note reçoit une réponse d'exactitude 1 et de longueur 5 ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Notre modèle de note a 85 % de réussite. On le branche ? »"
Le test contient des paires neuves, tirées des mêmes demandes que l'entraînement. L'exemple est inventé.

--- solution ---

Comment raisonner : 85 % dit que le classement est bon sur des demandes connues. Il manque trois choses. Ses chances disent-elles vrai, case par case ? Quels traits varient toujours ensemble dans nos paires ? Quelle part des demandes réelles ressemble à ce test ?

Comment le dire : « Je le branche d'abord sur les demandes proches de son entraînement, et j'envoie à un humain celles où plusieurs modèles de note se contredisent. Avant d'aller plus loin, je veux des paires de même longueur et un test sur les sujets nouveaux. »
:::

## Récapitulatif {#S7}

:::resume
- Perte d'une paire : $\ln(1 + e^{-d})$.
- Un poids bouge de pas × surprise × écart de trait.
- Sans pénalité, un trait qui gagne partout pousse son poids sans fin.
- Calibré : les annonces correspondent aux faits.
- Diviser les notes garde l'ordre.
- Ce qui ne varie pas n'est pas appris.
:::

:::references
- [gao-2023] couvre : l'expérience du modèle de note étalon. En anglais.
- [sharma-2023] couvre : la flatterie et les préférences humaines. En anglais.
- [ouyang-2022] couvre : l'accord de 72,6 % entre annotateurs. En anglais.
:::
