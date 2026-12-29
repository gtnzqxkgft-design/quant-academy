## Dix variantes, une question {#S1}

:::presentation
« Passez-moi de la valeur d'entreprise au prix d'une action » : la question revient dans presque tous les entretiens de fusions-acquisitions. Ce chapitre ne répète pas le cours de valorisation. Il t'entraîne à répondre vite, à expliquer chaque signe et à tenir quand le recruteur change un chiffre.
:::

:::objectifs
- Passer de la valeur d'entreprise à celle des actions, et revenir.
- Donner la raison de chaque signe, sans réciter.
- Mesurer l'effet de la dette sur les actions.
- Compter les actions quand il y a des options.
- Reconnaître les opérations qui ne créent aucune valeur.
:::

Toutes les sociétés de ce chapitre sont fictives. Celle qui sert de fil vaut $1\,000$ M€, avec $300$ de dette, $50$ de trésorerie, $40$ d'intérêts minoritaires et $20$ de participations.

## Qui passe avant toi ? {#S2}

:::definition id=def-pont titre="De l'entreprise aux actions"
La valeur d'entreprise est la valeur de l'activité, pour tous ceux qui la financent. La valeur des actions est ce qui revient aux actionnaires :
$$\text{actions} = \text{entreprise} - \text{dette} + \text{trésorerie} - \text{minoritaires} + \text{participations}$$
:::

La raison des signes tient en trois questions.

- **Quelqu'un passe-t-il avant l'actionnaire ?** On retire : dette, retraites promises, part des autres associés.
- **La société possède-t-elle autre chose que son activité ?** On ajoute : trésorerie disponible, participations.
- **Est-ce déjà compté ?** On n'y touche pas : fournisseurs, stocks, écart d'acquisition, capitaux propres du bilan.

:::exemple titre="Les cinq chiffres"
Combien valent les actions de la société qui sert de fil ?

--- solution ---

1. Dette nette : $300 - 50 = 250$.
2. Moins la dette nette et les minoritaires : $1\,000 - 250 - 40 = 710$.
3. Plus les participations : $710 + 20 = 730$ M€.
:::

:::attention
« C'est la formule » n'est pas une réponse. La question suivante sera : « et pourquoi ? »
:::

:::point id=P1 type=nombre reponse="360" unite="M€"
Une entreprise vaut $500$ M€. Elle a $200$ M€ de dette et $60$ M€ de trésorerie. Combien valent ses actions ?
:::

## Ce qui est à d'autres {#S3}

:::propriete id=prop-perimetre titre="Corriger l'EBITDA trop large ou trop étroit"
Une filiale contrôlée est comptée à $100$ % : on **retire** la valeur de la part des autres associés. Une société que l'on ne contrôle pas n'est pas dans l'EBITDA : on **ajoute** la valeur de la part qu'on en possède.
:::

:::propriete id=prop-retraites titre="Retraites non financées"
Si $D$ manque pour payer les retraites promises, et si le verser réduit l'impôt au taux $t$, on retire $D \times (1 - t)$.
:::

:::exemple titre="Une filiale et des retraites"
Un groupe possède $80$ % d'une filiale qui vaut $200$ M€. Il lui manque aussi $80$ M€ pour les retraites ; l'impôt est à $25$ %. Combien retirer ?

--- solution ---

1. Part des autres : $20$ % de $200$, soit $40$ M€.
2. Retraites après impôt : $80 \times 0{,}75 = 60$ M€.
3. En tout, $100$ M€.
:::

:::attention
Pour les loyers de longue durée, tout dépend de l'EBITDA choisi. S'il est mesuré avant les loyers, la dette de location se retire. S'il est mesuré après, elle est déjà payée : la retirer la compterait deux fois.
:::

:::point id=P2 type=nombre reponse="30" unite="M€"
Un groupe possède $70$ % d'une filiale qui vaut $100$ M€, comptée en entier dans son EBITDA. Combien retirer pour les minoritaires ?
:::

## La dette amplifie {#S4}

:::propriete id=prop-levier titre="Tout le changement va aux actionnaires"
Si la dette ne change pas, une variation de $x$ % de la valeur d'entreprise fait varier la valeur des actions de $x \times \frac{\text{entreprise}}{\text{actions}}$ %.
:::

:::demonstration de=prop-levier
Notons $V$ la valeur d'entreprise et $E$ celle des actions. L'écart $V - E$ est fixe. Si $V$ change de $xV$, alors $E$ change du même montant $xV$. Rapporté à $E$, cela fait $\frac{xV}{E}$.
:::

:::exemple titre="Dix pour cent de mieux"
L'entreprise qui sert de fil passe de $1\,000$ à $1\,100$ M€.

--- solution ---

1. Les actions passent de $730$ à $830$ M€.
2. $\frac{100}{730} \approx 13{,}7$ %, au lieu de $10$ %.
3. Une baisse de $10$ % leur ferait perdre $13{,}7$ % : cela marche dans les deux sens.
:::

:::point id=P3 type=nombre reponse="20" unite="%"
Une entreprise vaut $800$ M€, ses actions $400$ M€. La valeur d'entreprise monte de $10$ %. De combien de pour cent montent les actions ?
:::

## Compter les actions {#S5}

:::definition id=def-dilution titre="Valeur d'une action, options comprises"
Avec $Q$ actions, $N$ options au prix fixé $X$, et une valeur $E$ pour toutes les actions :
$$\frac{E + N \times X}{Q + N} \quad \text{si ce résultat dépasse } X, \qquad \text{sinon } \frac{E}{Q}.$$
:::

:::propriete id=prop-rachat titre="La méthode du rachat"
Au prix $P$ de l'action, l'argent reçu permet de racheter $\frac{NX}{P}$ actions. Il en reste $N - \frac{NX}{P}$ de plus. Le prix obtenu est le même que par la première méthode.
:::

:::demonstration de=prop-rachat
On cherche $P$ tel que $P \times \left(Q + N - \frac{NX}{P}\right) = E$. En développant : $P(Q + N) - NX = E$, donc $P = \frac{E + NX}{Q + N}$.
:::

:::exemple titre="Des options à cinq euros"
$730$ M€, $70$ millions d'actions, $10$ millions d'options à $5$ €.

--- solution ---

1. $\frac{730 + 50}{80} = 9{,}75$ €, plus que $5$ € : elles servent.
2. Par le rachat : $50 / 9{,}75 \approx 5{,}13$ millions d'actions rachetées, $4{,}87$ de plus.
3. $730 / 74{,}87 \approx 9{,}75$ €. Même prix.
:::

:::attention
Une obligation convertible est une dette **ou** des actions. Si l'échange rapporte plus que le remboursement, on compte les actions et on ne retire plus la dette.
:::

:::point id=P5 type=nombre reponse="10" unite="€"
Toutes les actions valent $360$ M€, pour $35$ millions d'actions. Il y a $5$ millions d'options à $8$ €. Combien vaut une action, options comprises ?
:::

## Ce qui ne crée rien {#S6}

:::propriete id=prop-neutre titre="Déplacer l'argent ne change pas l'activité"
Au juste prix, lever des actions, emprunter, rembourser ou verser un dividende ne change pas la valeur d'entreprise. Lever des actions au prix du jour ne change pas non plus la valeur d'**une** action.
:::

:::demonstration de=prop-neutre
Pour une levée de $M$ au prix $P = \frac{E}{Q}$, on vend $\frac{M}{P}$ actions. Le nouveau prix est $\frac{E + M}{Q + M/P} = \frac{PQ + M}{(PQ + M)/P} = P$.
:::

| Opération | Entreprise | Toutes les actions |
|---|---|---|
| Lever $100$ en actions | inchangée | $+100$ |
| Emprunter $100$, gardés en caisse | inchangée | inchangées |
| Verser $100$ de dividendes | inchangée | $-100$ |
| Acheter une usine $100$, au juste prix, avec la caisse | $+100$ | inchangées |

:::attention
« Au juste prix » compte. Une usine payée trop cher détruit de la valeur, et le marché peut lire un signal dans une annonce. À l'entretien, donne d'abord la mécanique, puis cette nuance.
:::

:::point id=P4 type=nombre reponse="60" unite="M€"
Il manque $80$ M€ pour les retraites promises. Les verser réduira l'impôt, au taux de $25$ %. Combien retirer du pont ?
:::

:::point id=P6 type=nombre reponse="900" unite="M€"
Une entreprise vaut $900$ M€. La société vend pour $100$ M€ d'actions neuves et garde l'argent. Combien vaut l'entreprise après ?
:::

## Comme en entretien {#S7}

:::propriete id=prop-envers titre="Des actions vers l'entreprise"
$$\text{entreprise} = \text{actions} + \text{dette} - \text{trésorerie} + \text{minoritaires} - \text{participations}$$
On s'en sert avec le prix en Bourse, pour calculer un multiple.
:::

:::methode titre="Répondre en trente secondes"
1. Dire ce qu'on a : « la valeur d'entreprise, c'est l'activité, pour tous ceux qui la financent ».
2. Retirer la dette nette, avec la raison.
3. Corriger ce qui est à d'autres et ce qu'on possède ailleurs.
4. Diviser par le nombre d'actions, options utiles comprises.
5. S'arrêter, et attendre la relance.
:::

:::exemple titre="Une caisse trop belle"
Un magasin de jouets affiche $50$ M€ de trésorerie au $31$ décembre, et environ $10$ M€ le reste de l'année. Que retenir ?

--- solution ---

1. Après Noël, la caisse est pleine et les fournisseurs ne sont pas encore payés.
2. On retient le niveau habituel, environ $10$ M€.
3. On le dit : « je prends un niveau normal, pas celui du jour des comptes ».
:::

## Récapitulatif {#S8}

:::resume
- Actions = entreprise $-$ dette $+$ trésorerie $-$ minoritaires $+$ participations.
- Chaque signe a une raison : qui passe avant, ce qu'on possède ailleurs, ce qui est déjà compté.
- Les actionnaires prennent tout le changement : la dette amplifie, dans les deux sens.
- Options : l'argent en haut, les actions en bas, puis le contrôle du prix fixé.
- Lever, emprunter, rembourser, distribuer : l'activité ne change pas.
- Même traitement en haut et en bas, pour les loyers comme pour le reste.
:::

:::references
- [mi-ib-questions] couvre : les questions sur la valeur d'entreprise et la valeur des actions, telles qu'elles sont posées ; en anglais, sur un site qui vend des formations.
- [vernimmen-quiz] couvre : des questions corrigées sur la valorisation ; en français.
:::
