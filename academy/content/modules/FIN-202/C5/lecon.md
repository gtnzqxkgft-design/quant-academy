## Avoir raison, et perdre {#S1}

:::presentation
Une thèse d'investissement tient sur une page. Elle dit ce que tu penses, combien cela vaut, quand on le saura, et ce que tu perds si tu te trompes. Ce chapitre t'apprend à l'écrire, avec des nombres que l'on peut vérifier.
:::

:::objectifs
- Écrire trois scénarios cohérents, et leur donner un prix.
- Calculer une valeur espérée et un rendement par an.
- Comparer ce qu'on peut gagner et ce qu'on peut perdre.
- Rédiger une page : position, désaccord, nombres, dates.
:::

Les sociétés et les nombres sont inventés. Rien ici n'est un conseil d'achat ou de vente.

## Trois histoires {#S2}

:::definition id=def-scenario titre="Scénario d'investissement"
Une histoire cohérente de l'avenir, traduite en bénéfice par action, puis en prix. On en écrit trois : haut, central, bas. Chacune reçoit une probabilité, et les trois probabilités font $1$.
:::

:::point id=P1 type=nombre reponse="80" unite="€"
Un scénario suppose $5$ € de bénéfice par action, payé $16$ fois. Combien vaut l'action dans cette histoire ?
:::

## Peser les histoires {#S3}

:::propriete id=prop-esperance titre="Valeur espérée"
C'est la somme de chaque valeur multipliée par sa probabilité. Déplacer une probabilité $q$ d'un scénario de valeur $C$ vers un scénario de valeur $B$ change la valeur espérée de $q(B - C)$.
:::

:::demonstration de=prop-esperance
Avant : $p_C C + p_B B$. Après : $(p_C - q)C + (p_B + q)B$. La différence est $qB - qC = q(B - C)$.
:::

:::attention
La valeur espérée est une moyenne, pas une prévision. Et tes probabilités sont des jugements : montre toujours ce que devient le résultat quand on les bouge.
:::

:::point id=P2 type=nombre reponse="60" unite="€"
Une chance sur deux de valoir $80$ €, une chance sur deux de valoir $40$ €. Quelle est la valeur espérée ?
:::

## Par an, toujours {#S4}

:::definition id=def-rendement titre="Rendement par an"
Si un placement passe de $P$ à $V$ en $n$ ans, son rendement par an est $\left(\frac{V}{P}\right)^{1/n} - 1$. Les dividendes reçus s'ajoutent à ce que tu récupères.
:::

:::methode titre="Trouver le prix maximum"
1. Fixe le rendement par an que tu exiges, $r$.
2. Prends ta valeur espérée $V$, à l'horizon $n$.
3. Calcule $\frac{V}{(1 + r)^n}$.
4. Au-dessus de ce prix, tu attends.
:::

:::point id=P3 type=nombre reponse="25" unite="%"
Le cours est de $40$ €, ta valeur espérée de $50$ €. Quel est le rendement espéré, au total ?
:::

## Gagner combien, perdre combien {#S5}

:::propriete id=prop-seuil titre="Probabilité cachée dans un cours"
Avec deux issues, $H$ et $B$, un cours $P$ égal à la valeur espérée suppose une probabilité de réussite $p = \frac{P - B}{H - B}$.
:::

:::demonstration de=prop-seuil
$P = pH + (1 - p)B = B + p(H - B)$. On retranche $B$, puis on divise par $H - B$.
:::

:::point id=P4 type=nombre reponse="3"
Cours : $50$ €. Scénario haut : $80$ €. Scénario bas : $40$ €. Combien d'euros à gagner, pour un euro à perdre ?
:::

## Quand le saura-t-on ? {#S6}

:::definition id=def-catalyseur titre="Catalyseur"
Un événement **daté**, situé avant ton horizon, dont le résultat est encore inconnu et peut révéler la valeur : un vol, un vote, une publication, une décision de justice.
:::

:::point id=P5 type=nombre reponse="75" unite="€"
Ta cible est de $90$ € dans un an. Tu demandes $20$ % par an. Combien vaut-elle aujourd'hui ?
:::

## Une page, pas quarante {#S7}

:::definition id=def-these titre="Thèse d'investissement"
Une page, dans cet ordre : position, prix cible et horizon ; ce que le cours suppose ; ton désaccord et sa preuve ; trois scénarios chiffrés ; les dates à surveiller ; ce qui te ferait changer d'avis.
:::

:::methode titre="Relire sa page au stylo rouge"
1. Souligne chaque fait : a-t-il une source et une date ?
2. Entoure chaque hypothèse : est-elle défendue ?
3. Barre chaque opinion.
4. Cherche la phrase qui peut te donner tort. Si elle manque, recommence.
:::

:::point id=P6 type=nombre reponse="121" unite="€"
Tu paies une action $100$ € et tu demandes $10$ % par an. Quelle valeur ta thèse doit-elle justifier, dans deux ans ?
:::

## Comme en entretien {#S8}

:::exemple titre="Kessara, en une page"
Cours : $60$ €. Le marché attend une troisième fusée en septembre. Tu penses qu'elle volera dès mars. Écris la page.

--- solution ---

1. **Position.** Acheter jusqu'à $57$ €, valeur espérée de $69$ € dans deux ans.
2. **Le cours suppose** $14$ vols et un multiple de $18$.
3. **Désaccord.** Deux essais sur trois sont déjà réussis ; il en restait trois à la même date pour la fusée précédente.
4. **Scénarios.** Haut $96$ € ($25$ %), central $72$ € ($50$ %), bas $36$ € ($25$ %). Valeur espérée : $24 + 36 + 9 = 69$ €.
5. **Dates.** Dernier essai en janvier, premier vol en mars, comptes en septembre.
6. **J'ai tort si** l'essai de janvier échoue, ou si aucun client n'a signé en juin.
7. **Verdict.** À $60$ €, le rendement espéré est de $15$ % en deux ans, soit $7{,}2$ % par an. En exigeant $10$ %, le prix maximum est de $57$ €. On attend.
:::

**Ton tour.** Prends une société que tu connais. Écris sa page en vingt minutes, sans dépasser une feuille. Puis donne-la à quelqu'un qui n'y connaît rien : s'il ne sait pas dire ce que tu proposes, réécris la première phrase.

## Récapitulatif {#S9}

:::resume
- Trois histoires cohérentes, trois prix.
- Valeur espérée : chaque prix, fois sa chance.
- Rendement : toujours par an, dividendes compris.
- Gain possible contre perte possible.
- Un catalyseur a une date.
- Une page, et une phrase qui peut te donner tort.
:::

:::references
- [bkm-investments] couvre : l'analyse par scénarios, le rendement espéré et son calcul ; en anglais.
- [cfa-programme] couvre : la recommandation, le prix cible et le rapport de recherche ; en anglais.
- [vernimmen] couvre : les scénarios et la valeur d'une action.
:::
