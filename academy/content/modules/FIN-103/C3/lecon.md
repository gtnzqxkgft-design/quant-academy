## Des ventes au bénéfice {#S1}

:::presentation
Une dépêche tombe : le bénéfice d'un groupe chute de $30$ %. Dans dix minutes, quelqu'un te demandera si l'activité va mal. Le chiffre est exact, et il ne répond pas à la question. Ce chapitre t'apprend à descendre d'un compte de résultat sans te perdre, à retirer ce qui ne se répétera pas, à retrouver où sont passés les loyers, et à dire ce que chaque action a gagné.
:::

:::objectifs
- Descendre un compte de résultat consolidé et s'arrêter à la bonne marche.
- Séparer le courant de ce qui ne se répète pas, puis calculer un bénéfice comparable après impôt.
- Corriger un EBITDA des loyers que la norme a déplacés.
- Calculer un résultat par action, simple puis dilué.
:::

Halverine (exemple fictif), un groupe qui fabrique des instruments de mesure, a vendu pour $560$ millions d'euros (M€) en 2025. Son compte de résultat part de ce nombre et enlève les charges une à une, jusqu'au bénéfice. Quinze lignes. Trois drapeaux suffisent.

:::definition id=def-cascade titre="Trois drapeaux dans la descente"
- **EBITDA** : ce que les ventes laissent avant l'usure des machines, les intérêts et l'impôt.
- **Résultat opérationnel courant** : l'EBITDA, moins l'usure et les provisions. Il juge l'activité.
- **Résultat net** : ce qui reste après les banques, l'impôt et tout ce qui est arrivé d'inhabituel.
:::

:::exemple titre="Halverine en 2025, marche par marche"
Exemple fictif, en M€. Ventes $560$, achats $252$, charges externes $86$, personnel $132$, amortissements et provisions $42$, éléments inhabituels $10$, intérêts $8$, impôt $9$, quote-part d'une société influencée $+3$. Que valent les trois drapeaux ?

--- solution ---

1. EBITDA : $560 - 252 - 86 - 132 = 90$.
2. Résultat opérationnel courant : $90 - 42 = 48$.
3. Résultat net : $48 - 10 - 8 - 9 + 3 = 24$ M€.
:::

La dernière ligne surprend : la **quote-part** des sociétés que le groupe influence arrive après l'impôt. Ces sociétés ont déjà payé le leur. On n'impose pas deux fois le même bénéfice.

:::definition id=def-2027 titre="À partir de 2027, trois totaux obligatoires"
Pour les exercices ouverts dès le 1er janvier 2027, une norme nouvelle, IFRS 18, impose trois totaux : le **résultat d'exploitation**, le **résultat avant financement et impôts**, le **résultat net**. Tous les groupes les définissent de la même façon.
:::

:::attention
Avant 2027, « résultat opérationnel courant » est une expression que chaque société remplit à sa manière. Elle pourra continuer à la publier, dans une note, à condition de montrer le chemin jusqu'à un total officiel.
:::

:::point id=P1 type=nombre reponse="34" unite="M€"
Exemple fictif, en M€. Ventes $310$, achats $124$, charges externes $52$, personnel $78$, amortissements $22$, intérêts $6$, impôt $7$. Que laisse l'activité, usure des machines comprise, avant les banques et l'impôt ?
:::

## Ce qui ne reviendra pas {#S2}

:::definition id=def-non-recurrent titre="Courant ou non récurrent"
Un élément est **non récurrent** si rien ne laisse penser qu'il reviendra : vendre un terrain, fermer une usine, déprécier un écart d'acquisition. Le reste est **courant**. Chaque société dresse sa propre liste : lis-la dans les notes.
:::

Un mot compte plus que l'étiquette : **reviendra**. Une restructuration annoncée comme exceptionnelle quatre années de suite est une charge courante qui se cache.

:::definition id=def-comparable titre="Le bénéfice comparable"
Le bénéfice que l'on aurait eu sans les éléments non récurrents. Trois gestes : prendre le montant, lui appliquer l'impôt, corriger le bénéfice. On **rajoute** une charge, on **retire** un gain.
:::

Pourquoi l'impôt ? Une charge de $4$ M€ fait baisser le bénéfice imposable, donc l'impôt : à $25$ %, elle ne coûte que $3$ M€. On ne remet que ces $3$ M€.

:::attention
La dépréciation d'un écart d'acquisition ne fait en général économiser aucun impôt. On la rajoute en entier.
:::

:::exemple titre="Halverine en 2025, corrigé"
Bénéfice part du groupe $21$ M€. Dans les notes : une restructuration de $4$ M€ et une dépréciation d'écart d'acquisition de $6$ M€. Impôt : $25$ %. Quel bénéfice comparable ? (Exemple fictif.)

--- solution ---

1. Restructuration après impôt : $0{,}75 \times 4 = 3$ M€, que l'on rajoute.
2. Dépréciation : $6$ M€, que l'on rajoute en entier.
3. $21 + 3 + 6 = 30$ M€.
:::

:::python
```python
# bénéfice part du groupe, charges et gains non récurrents imposés, dépréciation d'écart
annees = {2024: (30, 6 + 2, 6, 0), 2025: (21, 4, 0, 6)}
comparable = {}
for an, (net, charges, gains, ecart) in annees.items():
    comparable[an] = net + 0.75 * (charges - gains) + ecart
    print(an, net, comparable[an])
print(round(100 * (comparable[2025] / comparable[2024] - 1), 1), "%")
```

```sortie
2024 30 31.5
2025 21 30.0
-4.8 %
```
:::

:::point id=P2 type=nombre reponse="31" unite="M€"
Exemple fictif. Bénéfice publié $29$ M€. Il contient une plus-value de $12$ M€, une restructuration de $8$ M€ et une dépréciation d'écart d'acquisition de $5$ M€. Impôt : $25$ %, sauf sur la dépréciation. Quel est le bénéfice comparable, en M€ ?
:::

## Où sont passés les loyers ? {#S3}

Depuis 2019, un loyer long ne figure plus parmi les charges externes d'un groupe coté. La norme IFRS 16 a déplacé la charge.

:::definition id=def-ebitda-loyers titre="Un loyer devient deux charges"
Le loyer sort des charges externes. À sa place : l'**amortissement du droit d'utilisation**, plus bas dans la descente, et des **intérêts**, plus bas encore. L'EBITDA ne contient donc plus aucun loyer long.
:::

Les magasins n'ont pas changé, les loyers non plus. Seules les lignes ont bougé.

:::exemple titre="Halverine en 2025"
Exemple fictif, en M€. Loyers payés $12$, remplacés par $11$ d'amortissement et $2$ d'intérêts. EBITDA publié $90$. Que devient chaque étage ?

--- solution ---

1. EBITDA sans la norme : $90 - 12 = 78$. La norme l'a gonflé de $12$.
2. Résultat opérationnel : $+12 - 11 = +1$.
3. Résultat avant impôt : $+12 - 11 - 2 = -1$.
:::

:::attention
Ne compare pas l'EBITDA d'un groupe en normes internationales à l'excédent brut d'exploitation d'une société française seule. Le second a encore ses loyers en charges.
:::

Au début d'un bail, les intérêts sont élevés, et la norme pèse un peu sur le bénéfice. À la fin, c'est l'inverse. Sur toute la durée du bail, le total des charges est le même.

:::point id=P3 type=nombre reponse="69" unite="M€"
Exemple fictif. Un groupe publie un EBITDA de $83$ M€. Il a payé $14$ M€ de loyers, que la norme a remplacés par $12$ M€ d'amortissement et $3$ M€ d'intérêts. Quel aurait été son EBITDA avant cette norme, en M€ ?
:::

## Le bénéfice de chaque action {#S4}

:::definition id=def-par-action titre="Le résultat par action"
$$\frac{\text{résultat net, part du groupe}}{\text{nombre moyen d'actions de l'année}}$$
**Part du groupe**, car les minoritaires des filiales ne détiennent pas ces actions. **Moyen**, car une action née en juillet n'a servi que six mois.
:::

:::definition id=def-dilue titre="Le résultat dilué"
Une société promet souvent des actions, à ses salariés par exemple. Le **résultat dilué** par action divise par toutes les actions, promises comprises. Il est inférieur ou égal au résultat simple.
:::

:::propriete id=prop-par-action titre="Deux vitesses"
Le bénéfice est multiplié par $1 + b$ et le nombre d'actions par $1 + a$. Le résultat par action est multiplié par $\dfrac{1 + b}{1 + a}$ : il ne monte que si $b > a$.
:::

:::demonstration de=prop-par-action
**Idée.** Écrire les deux années, puis diviser.

1. Au départ, le résultat par action vaut $\dfrac{B}{N}$.
2. À l'arrivée, il vaut $\dfrac{B(1 + b)}{N(1 + a)} = \dfrac{B}{N} \times \dfrac{1 + b}{1 + a}$.
3. Le second facteur dépasse $1$ exactement quand $1 + b > 1 + a$, donc quand $b > a$.
:::

Soustraire les deux pourcentages donne une approximation, acceptable pour de petits taux seulement.

:::finance sans_donnees="comptes publiés de L'Oréal, recopiés et contrôlés par un test"
En 2025, le résultat net par action de L'Oréal passe de 11,99 € à 11,48 € : il baisse. Le même, sans les éléments non récurrents, passe de 12,70 € à 12,75 € : il monte un peu. Les comptes citent notamment une contribution exceptionnelle de 252,7 M€, versée en France. Deux phrases opposées, toutes deux exactes. Ce sont des chiffres pour apprendre à lire, pas un avis sur l'action.
:::

:::point id=P4 type=nombre reponse="1.75" unite="€"
Exemple fictif. Résultat net $47$ M€, dont $5$ M€ aux minoritaires. $20$ millions d'actions toute l'année, et $4$ millions d'actions promises aux salariés. Quel est le résultat **dilué** par action, en € ?
:::

## Comme en entretien {#S5}

Une réponse utile tient en trois morceaux : le chiffre publié, ce qui ne se répète pas, ce qui reste.

:::exemple titre="Le bénéfice chute de 30 %"
Halverine (exemple fictif) : bénéfice part du groupe de $30$ à $21$ M€. En 2024, une plus-value de $6$, des frais d'achat de $2$, une restructuration de $6$. En 2025, une restructuration de $4$ et une dépréciation d'écart d'acquisition de $6$. L'activité va-t-elle mal ?

--- solution ---

1. **Comment y penser.** Corriger les **deux** années, sinon on compare une année propre à une année brute.
2. 2024 : $30 + 0{,}75 \times (2 + 6 - 6) = 31{,}5$. 2025 : $21 + 0{,}75 \times 4 + 6 = 30$.
3. $\dfrac{30}{31{,}5} - 1 \approx -4{,}8$ %.
4. **À voix haute.** « Le titre est exact, mais la baisse vient surtout d'éléments qui ne se répètent pas. Sans eux, le bénéfice recule d'environ cinq pour cent. Je surveille la restructuration : c'est la deuxième année de suite. »
:::

:::exemple titre="Plus de bénéfice, moins par action"
Bénéfice de $60$ à $66$ M€, actions de $20$ à $24$ millions. Bonne nouvelle pour l'actionnaire ? (Exemple fictif.)

--- solution ---

1. **Comment y penser.** Le gâteau grossit, mais le nombre de parts grossit plus vite.
2. $\dfrac{60}{20} = 3$ €, puis $\dfrac{66}{24} = 2{,}75$ €.
3. **À voix haute.** « Non : chaque action gagne huit pour cent de moins, alors que le bénéfice monte de dix. »
:::

:::resume
- Trois drapeaux : EBITDA, résultat opérationnel courant, résultat net. Choisis la marche selon la question.
- La quote-part des sociétés influencées arrive après l'impôt.
- Bénéfice comparable : montant, impôt, correction. La dépréciation d'un écart se rajoute en entier.
- « Exceptionnel » deux ou trois années de suite est courant.
- Les loyers longs ont quitté l'EBITDA : amortissement et intérêts les remplacent.
- Résultat par action : part du groupe sur nombre moyen d'actions. Le dilué compte aussi les actions promises.
:::

:::references
- [vernimmen] couvre : la cascade du compte de résultat, les éléments non récurrents et le résultat par action, présentation française.
- [loreal-urd-2025] couvre : le compte de résultat consolidé 2023 à 2025, les résultats par action, avec et sans éléments non récurrents.
- [reglement-ue-2026-338] couvre : les trois totaux imposés au compte de résultat à partir de 2027 et les mesures définies par la direction.
- [openstax-finance] couvre : la lecture d'un compte de résultat, en anglais.
:::
