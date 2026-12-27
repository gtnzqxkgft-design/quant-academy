## L'EBITDA n'est pas sur le compte {#S1}

:::presentation
Une petite verrerie gagne $480$, doit $140$ à ses banques, et ses associés veulent se partager une bonne part du reste. Leur calcul tient en une soustraction. Les laisserais-tu faire ? Ce chapitre suit l'argent depuis l'EBITDA jusqu'à la porte de la banque, compte combien de fois il couvre la dette, puis cherche la question qui intéresse vraiment un prêteur : de combien l'activité peut-elle chuter avant que cela ne passe plus ?
:::

:::objectifs
- Passer de l'EBITDA à l'argent disponible pour la dette, sans compter une ligne deux fois.
- Calculer une couverture de la dette et la dire en une phrase.
- Mesurer ce qu'une mauvaise année enlève aux prêteurs, avec et sans impôt à économiser.
- Trouver la baisse d'EBITDA qu'une société supporte, en pourcentage.
:::

Vivacorde (exemple fictif), une chaîne de salles de sport, a un EBITDA de $100$ M€ et verse $56$ M€ à ses banques. Le compte n'a pourtant monté que de $2$ M€. Rien n'a disparu : l'EBITDA, le résultat avant intérêts, impôt et amortissements, s'arrête trop tôt pour le voir.

:::definition id=def-disponible titre="L'argent disponible pour la dette"
C'est l'EBITDA, moins :

- l'**impôt** payé ;
- la **hausse du BFR** (une baisse s'ajoute) ;
- les **investissements** payés avec l'argent de l'activité.

On le mesure **avant** de payer les prêteurs, intérêts compris. En anglais : *cash flow available for debt service*. On dira « le disponible ».
:::

:::exemple titre="De 100 à 58"
Vivacorde (exemple fictif), en M€. EBITDA $100$, amortissements $16$, intérêts $36$, impôt de $25$ % du bénéfice. Les abonnés passent au paiement mensuel : le BFR monte de $25$. Tapis neufs : $5$. Quel est le disponible ?

--- solution ---

1. Bénéfice imposable : $100 - 16 - 36 = 48$. L'amortissement et les intérêts sont des charges, l'État les déduit.
2. Impôt : $0{,}25 \times 48 = 12$.
3. Disponible : $100 - 12 - 25 - 5 = 58$ M€.
:::

:::attention
Trois erreurs reviennent sans cesse.

- Retirer l'amortissement du disponible : il ne sort pas de la caisse. Il sert **seulement** à trouver l'impôt.
- Déduire le capital remboursé du bénéfice imposable : rendre un emprunt n'est pas une charge.
- Retirer les intérêts du disponible, puis les compter encore dans la dette à payer.
:::

Nos conventions, dans tout le chapitre : impôt de $25$ % sauf mention contraire, payé dans l'année et nul en cas de perte ; intérêts déductibles en entier ; TVA ignorée. Les loyers sont déjà retirés de l'EBITDA. Dans des comptes aux normes internationales, les loyers longs n'y sont plus : il faut alors les ajouter à ce que la société doit payer.

:::point id=P1 type=nombre reponse="74" unite="M€"
Exemple fictif, en M€. Une chaîne de salles de sport : EBITDA $135$, amortissements $35$, intérêts $20$, impôt de $25$ % du bénéfice, hausse du BFR $11$, investissements $30$. Quel est l'argent disponible pour la dette, en M€ ?
:::

## Ce qui reste, ce qu'on doit {#S2}

Deux sociétés finissent l'année avec $20$ M€ de plus (exemple fictif). L'une devait $200$, l'autre $20$. Une petite baisse suffit à mettre la première en difficulté, pas la seconde. La différence ne suffit pas : il faut un quotient.

:::definition id=def-couverture titre="La couverture de la dette"
**À payer aux prêteurs**, ou « le dû » : intérêts plus capital à rembourser dans l'année (*debt service*).

**Couverture de la dette** : disponible divisé par le dû, en nombre de fois. En anglais *debt service coverage ratio*, ou DSCR. À $1$, l'activité paie tout juste. En dessous, il faut puiser dans la caisse, emprunter ou appeler les actionnaires.
:::

:::exemple titre="Vivacorde passe, de peu"
Vivacorde (exemple fictif), en M€ : $58$ disponibles, intérêts $36$, capital à rembourser $20$. Quelle est sa couverture ?

--- solution ---

1. Le dû : $36 + 20 = 56$.
2. $58 / 56 \approx 1{,}04$ fois. Pour un euro promis, l'activité en apporte $1{,}04$.
3. Il reste $58 - 56 = 2$ M€, exactement ce que le compte a gagné.
:::

Les intérêts servent deux fois sans être payés deux fois : ils réduisent l'impôt, puis ils sortent du compte, avec le capital.

Un investissement payé par un nouvel emprunt ne se retire pas du disponible, puisque l'activité ne l'a pas payé. Il reviendra par l'autre côté : le dû grossira les années suivantes.

:::attention
D'autres ratios existent, et celui-ci n'a pas une définition unique. Certains partent d'un argent déjà amputé des intérêts et divisent par le capital seul. Demande la définition avant de comparer deux chiffres.
:::

:::point id=P2 type=nombre reponse="1.5" unite="fois"
Exemple fictif, en M€. Une société a $63$ disponibles pour sa dette. Cette année, elle doit $17$ d'intérêts et $25$ de capital. Quelle est sa couverture de la dette, en fois ?
:::

## Une mauvaise année {#S3}

:::propriete id=prop-choc titre="Un euro perdu ne coûte pas un euro"
Taux d'impôt $t$, société bénéficiaire avant et après la baisse. Si l'EBITDA baisse de $x$ et que rien d'autre ne bouge, le disponible baisse de $x(1 - t)$.
:::

:::demonstration de=prop-choc
**Idée.** Écrire l'impôt avant et après, puis soustraire.

1. Avant : $t(E - A - I)$, avec $E$ l'EBITDA, $A$ les amortissements, $I$ les intérêts.
2. Après : $t(E - x - A - I)$.
3. La différence est $tx$ : c'est l'impôt économisé. $E$, $A$ et $I$ ont disparu.
4. Le disponible perd $x$ et regagne $tx$. Il baisse de $x - tx = x(1 - t)$.

L'étape 2 suppose $x \le E - A - I$. Au-delà, le bénéfice est négatif et l'impôt vaut zéro, pas un nombre négatif.
:::

:::exemple titre="Vingt de moins chez Vivacorde"
Vivacorde (exemple fictif), en M€ : disponible $58$, dû $56$, bénéfice imposable $48$. L'EBITDA passe de $100$ à $80$. Que devient la couverture ?

--- solution ---

1. $20$ est plus petit que $48$ : la société reste bénéficiaire.
2. Le disponible baisse de $20 \times 0{,}75 = 15$. Il vaut $58 - 15 = 43$.
3. Couverture : $43 / 56 \approx 0{,}77$ fois. L'activité ne paie plus tout.
:::

:::propriete id=prop-sans-impot titre="Quand il n'y a plus d'impôt à économiser"
Impôt nul en cas de perte. Si la baisse $x$ dépasse le bénéfice imposable de départ, noté $B$ et positif, elle se coupe en deux : $B$ euros coûtent $1 - t$ chacun, les $x - B$ suivants coûtent $1$ chacun.
:::

:::exemple titre="L'année noire"
Même société (exemple fictif). L'EBITDA passe de $100$ à $40$. De combien baisse le disponible ?

--- solution ---

1. La baisse est de $60$, le bénéfice imposable de $48$. Premier morceau : $48 \times 0{,}75 = 36$.
2. Second morceau : $60 - 48 = 12$, sans économie.
3. Total : $36 + 12 = 48$ M€. Contrôle : $40 - 0 - 25 - 5 = 10$, et $58 - 48 = 10$.
:::

Selon le pays, une perte peut réduire l'impôt d'une autre année, et l'impôt se verse par **acomptes** calculés sur l'année d'avant. L'économie existe alors, mais elle arrive plus tard. Pour une société à court d'argent, la date compte autant que le montant.

:::finance faits="is_taux_normal_pct"
En France, le taux normal de l'impôt sur les sociétés est de $25$ % : c'est lui qui donne le $0{,}75$ de ce chapitre. Quand une société est en perte, ce coussin disparaît. Les plus endettées, dont les intérêts mangent déjà le bénéfice, sont donc souvent celles qui encaissent une mauvaise année sans amortisseur.
:::

:::point id=P3 type=nombre reponse="21" unite="M€"
Exemple fictif. L'EBITDA d'une société baisse de $28$ M€. L'impôt est de $25$ % et la société reste bénéficiaire. De combien baisse l'argent disponible pour la dette, en M€ ?
:::

:::point id=P4 type=nombre reponse="39" unite="M€"
Exemple fictif, en M€. Le bénéfice imposable d'une société est de $32$. L'impôt est de $25$ %, nul en cas de perte. Son EBITDA baisse de $47$. De combien baisse l'argent disponible pour la dette, en M€ ?
:::

## Jusqu'où peut-elle tomber ? {#S4}

:::definition id=def-chute titre="La baisse supportable"
C'est la baisse d'EBITDA qui ramène la couverture à $1$. L'**excédent** est le disponible moins le dû. Si le résultat ne dépasse pas le bénéfice imposable :

$$\text{baisse supportable} = \frac{\text{excédent}}{1 - t}$$

On la donne en pourcentage de l'EBITDA.
:::

:::exemple titre="À quelle distance du mur ?"
Vivacorde (exemple fictif), en M€ : EBITDA $100$, disponible $58$, dû $56$, bénéfice imposable $48$. Quelle baisse supporte-t-elle ?

--- solution ---

1. Excédent : $58 - 56 = 2$.
2. Chaque euro d'EBITDA perdu en consomme $0{,}75$ : $2 / 0{,}75 \approx 2{,}67$ M€.
3. $2{,}67$ est plus petit que $48$ : la formule est permise.
4. En pourcentage : $2{,}67 / 100 \approx 2{,}7$ %. Une couverture de $1{,}04$ ne protège presque de rien.
:::

Un ordinateur peut faire la même recherche sans formule : baisser l'EBITDA pas à pas, refaire la descente entière, s'arrêter dès que l'argent manque. C'est plus long, mais cela marche aussi quand l'impôt tombe à zéro en route.

:::python
```python
def disponible(ebitda):
    impot = max(0, 0.25 * (ebitda - 16 - 36))
    return ebitda - impot - 25 - 5

baisse = 0
while disponible(100 - baisse - 0.01) >= 56:
    baisse = baisse + 0.01
print(round(baisse, 2), disponible(80), disponible(40))
```

```sortie
2.66 43.0 10
```
:::

La boucle avance par pas de $0{,}01$ et s'arrête à $2{,}66$, le dernier pas où l'activité paie encore tout. La formule donne la frontière elle-même, environ $2{,}67$. Les deux autres nombres sont ceux de la mauvaise année et de l'année noire.

:::attention
Une couverture plus haute ne signifie pas une chute supportable plus grande. Le ratio compare l'excédent à la dette de l'année ; la baisse supportable le compare à l'EBITDA. Calcule les deux.
:::

:::point id=P5 type=nombre reponse="16" unite="%"
Exemple fictif, en M€. EBITDA $125$, argent disponible $88$, à payer aux prêteurs $73$, bénéfice imposable $60$, impôt de $25$ %. De quel pourcentage l'EBITDA peut-il baisser avant que l'activité ne paie plus toute la dette de l'année ?
:::

## Comme en entretien {#S5}

Quand on te donne un EBITDA et une dette, ne les compare pas tout de suite. Dis d'abord : « entre les deux, il y a l'impôt, le BFR et les investissements ».

:::exemple titre="Refaire le calcul des associés"
Verrelune (exemple fictif), petite verrerie, en $2025$ et en k€ : EBITDA $480$, impôt payé $65$, hausse du BFR $80$, investissements $55$, intérêts $40$, capital remboursé $100$. Que reste-t-il après les banques ?

--- solution ---

1. **Comment y penser.** Descendre depuis l'EBITDA, ligne par ligne, sans rien payer aux banques avant la fin.
2. Disponible : $480 - 65 - 80 - 55 = 280$. Dû : $40 + 100 = 140$.
3. Il reste $280 - 140 = 140$, et la couverture est de $280 / 140 = 2$ fois. (Dans ses comptes, Verrelune écrit « excédent brut d'exploitation », ou EBE. Comme elle n'a aucun loyer long, c'est ici le même nombre que l'EBITDA.)
4. **À voix haute.** « En 2025, l'activité a payé deux fois la dette de l'année. Il reste cent quarante mille euros, pas trois cent quarante mille. »
:::

:::exemple titre="Une société déjà en perte"
Exemple fictif, en M€ : EBITDA $55$, amortissements $40$, intérêts $25$. L'impôt est nul en cas de perte. Que coûte aux prêteurs une baisse d'EBITDA de $6$ ?

--- solution ---

1. **Comment y penser.** Chercher l'impôt avant la formule : $55 - 40 - 25 = -10$, une perte.
2. Pas d'impôt à économiser : la baisse coûte $6$ M€, pas $4{,}5$.
3. **À voix haute.** « Elle prend le choc en entier, parce qu'elle ne paie déjà plus d'impôt. »
:::

:::resume
- Disponible : EBITDA moins impôt payé, moins hausse du BFR, moins investissements payés par l'activité.
- L'amortissement sert à trouver l'impôt. Le capital remboursé ne réduit pas l'impôt. Les intérêts sont dans le dû, pas dans le disponible.
- Couverture de la dette : disponible divisé par intérêts plus capital de l'année.
- Une baisse $x$ de l'EBITDA coûte $x(1 - t)$ tant qu'il reste du bénéfice, puis un euro par euro.
- Baisse supportable : excédent divisé par $1 - t$, en pourcentage de l'EBITDA.
- Un ratio sans sa définition ne se compare à rien.
:::

:::references
- [vernimmen] couvre : l'analyse du remboursement d'une société et la notion de flux disponible, présentation française.
- [mi-corporate-banking] couvre : le métier et l'analyse de crédit dans une banque, en anglais, sur un site qui vend des formations.
- [openstax-finance] couvre : les flux de trésorerie et les ratios d'endettement, en anglais.
:::
