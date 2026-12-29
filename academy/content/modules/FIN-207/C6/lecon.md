## Dix minutes {#S1}

:::presentation
Le chapitre précédent tenait sur une feuille. Ici, le rachat entre dans un modèle à trois états : un achat, une dette qui baisse, un bilan qui tombe juste, une revente. Une fois tout relié, tester un EBITDA qui stagne prend dix secondes.
:::

:::objectifs
- Équilibrer les emplois et les ressources, et en déduire la mise.
- Construire le bilan du soir de l'achat.
- Faire rembourser la dette sans créer de boucle.
- Lire le multiple et le rendement, puis tester de mauvais scénarios.
:::

Tarvenne et Solmire sont des entreprises fictives. Les montants sont en millions d'euros.

:::propriete id=prop-mise titre="Emplois et ressources"
Les emplois (prix des actions, ancienne dette remboursée, frais) sont égaux aux ressources (dette nouvelle, caisse utilisée, mise du fonds). La mise est donc : emplois, moins dette nouvelle, moins caisse utilisée.
:::

## Un nouveau bilan {#S2}

:::definition id=def-ecart titre="Écart d'acquisition"
L'écart d'acquisition est le prix des actions, moins les capitaux propres de la société achetée. On suppose ici que ses actifs sont déjà à leur vraie valeur : sinon, on les réévalue d'abord.
:::

Le soir de l'achat, on efface les anciens capitaux propres, on inscrit la mise diminuée des frais, on remplace l'ancienne dette par la nouvelle, et l'on ajoute l'écart d'acquisition à l'actif.

:::point id=P1 type=nombre reponse="150" unite="M€"
Un fonds doit payer $420$ M€ en tout. La banque prête $250$ M€, et il utilise $20$ M€ de caisse. Quelle est sa mise, en M€ ?
:::

## La dette, année après année {#S3}

:::methode titre="Une année du modèle"
1. Intérêts : dette d'ouverture, multipliée par le taux.
2. Résultat net : EBITDA, moins dotations, intérêts et impôt.
3. Caisse disponible : résultat net, plus dotations, moins hausse du BFR, moins investissements.
4. Remboursement : le plus petit nombre entre la caisse disponible et la dette d'ouverture.
5. Dette à la clôture : dette d'ouverture, moins remboursement.
:::

:::attention
Des intérêts calculés sur la dette moyenne sont un peu plus justes, mais ils créent une boucle : le tableur affiche une référence circulaire. La dette d'ouverture évite ce problème.
:::

:::point id=P2 type=nombre reponse="30"
Résultat net $30$, dotations $12$, hausse du BFR $4$, investissements $8$. Quelle est la caisse disponible pour la dette ?
:::

## Le bilan qui surveille {#S4}

Rembourser une dette fait baisser la caisse et la dette du même montant : les capitaux propres ne bougent pas. Un écart constant entre actif et passif vient du premier jour ; un écart qui grandit vient d'une formule répétée chaque année.

## Revendre {#S5}

:::propriete id=prop-sortie titre="Ce que touche le fonds"
À la revente, le fonds touche le prix de la société, moins la dette restante, plus la caisse. Le multiple de la mise est ce montant divisé par la mise. Sur $n$ années, le rendement annuel vaut $m^{1/n} - 1$, où $m$ est ce multiple, si rien n'est versé entre-temps.
:::

:::demonstration de=prop-sortie
Une mise $M$ placée au taux annuel $r$ devient $M(1+r)^n$. Elle doit valoir $mM$, donc $(1+r)^n = m$ et $r = m^{1/n} - 1$.
:::

:::point id=P3 type=nombre reponse="340" unite="M€"
Une société est revendue $500$ M€. Il reste $180$ M€ de dette et $20$ M€ de caisse. Que touche le fonds, en M€ ?
:::

## Comme en entretien {#S6}

:::finance sans_donnees="société fictive, pour montrer le geste"
Un comité ne demande pas seulement le rendement prévu. Il demande ce qui se passe si l'EBITDA stagne, si les acheteurs paient moins cher, et à partir de quand le contrat de prêt est rompu.
:::

:::definition id=def-covenant titre="Covenant"
Un covenant est une promesse chiffrée faite à la banque, par exemple une dette qui reste sous $5{,}5$ fois l'EBITDA. S'il est rompu, la banque peut demander un remboursement immédiat, même si les intérêts sont payés.
:::

:::point id=P4 type=nombre reponse="1.5"
EBITDA plat à $30$ M€, revente à $6$ fois. Dette nette restante : $60$ M€. Mise : $80$ M€. Quel est le multiple de la mise ?
:::

:::resume
- Emplois égaux aux ressources : la mise bouche le trou.
- Écart d'acquisition : prix des actions, moins anciens capitaux propres.
- Intérêts sur la dette d'ouverture : pas de boucle.
- Part du fonds : prix, moins dette, plus caisse.
- Un EBITDA plat rapporte encore, grâce à la dette remboursée ; une marge qui baisse détruit la mise.
:::

:::references
- [macabacus-lbo] couvre : la construction pas à pas d'un LBO au tableur ; en anglais.
- [vernimmen-operations] couvre : des notes d'opérations financières réelles, en français.
:::
