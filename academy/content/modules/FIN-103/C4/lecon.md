## Trois robinets {#S1}

:::presentation
Une société gagne $24$ millions et verse $14$ millions à ses actionnaires. Cela paraît prudent. Pourtant, l'argent de ce dividende vient peut-être de la banque. Le bénéfice est une opinion bien argumentée ; la caisse, elle, se compte. Le tableau des flux raconte par où l'argent est entré, par où il est sorti, et qui a payé quoi. C'est le plus honnête des trois états, et le moins lu.
:::

:::objectifs
- Ranger un mouvement d'argent dans le bon robinet : exploitation, investissement, financement.
- Passer du bénéfice au flux d'exploitation, sans se tromper de signe.
- Expliquer pourquoi le tableau et le bilan ne donnent pas toujours la même hausse du BFR.
- Calculer un flux disponible, avant et après loyers, et dire qui a payé le dividende.
:::

Halverine (exemple fictif), un groupe qui fabrique des instruments de mesure, avait $29$ M€ en banque au début de 2025 et $16$ M€ à la fin. Le bilan montre le niveau, deux fois par an. Il ne dit rien de ce qui a coulé entre les deux.

:::definition id=def-trois-flux titre="Trois flux, une caisse"
- **Exploitation** : ce que l'activité encaisse et dépense. Clients, fournisseurs, salaires, impôt.
- **Investissement** : ce qui servira des années. Machines, sociétés achetées ou vendues.
- **Financement** : les banques et les propriétaires. Emprunts, remboursements, dividendes, actions nouvelles.
:::

Chaque ligne porte son signe : $+$ quand l'argent entre, $-$ quand il sort. La somme des trois flux est la variation de la caisse.

:::exemple titre="Halverine en 2025"
Exemple fictif, en M€ : exploitation $+43$, investissement $-42$, financement $-14$. Que devient la caisse, partie de $29$ ?

--- solution ---

1. Variation : $43 - 42 - 14 = -13$.
2. Clôture : $29 - 13 = 16$ M€. C'est la trésorerie du bilan : les deux états se tiennent.
:::

:::attention
Une caisse qui monte n'est pas une bonne nouvelle en soi. Une société qui perd de l'argent et qui emprunte beaucoup voit sa caisse monter aussi.
:::

Rembourser une dette de location, c'est rembourser un financeur : cette sortie est rangée en financement. Le loyer long a donc quitté l'exploitation, comme il avait quitté l'EBITDA.

:::point id=P1 type=nombre reponse="23" unite="M€"
Exemple fictif, en M€. Flux d'exploitation $+37$, flux d'investissement $-52$. La trésorerie passe de $18$ à $26$. Combien vaut le flux de financement, en M€ ?
:::

## Du bénéfice à l'argent {#S2}

:::definition id=def-sans-argent titre="Les lignes sans argent"
Certaines lignes du compte de résultat ne passent jamais par la banque cette année : l'**usure** des machines, une **provision**, la **dépréciation** d'un écart d'acquisition, la **quote-part** d'une société influencée.
:::

Une provision est une charge pour une dépense probable, un procès par exemple. L'argent sortira peut-être, plus tard. Pas maintenant.

:::definition id=def-caf titre="La capacité d'autofinancement"
Le résultat net, corrigé des lignes sans argent. Une **charge** sans argent s'**ajoute** : elle avait fait baisser le bénéfice sans rien coûter. Un **gain** sans argent se **retire**.
:::

:::exemple titre="De 24 à 71"
Halverine en 2025 (exemple fictif), en M€. Résultat net $24$. Usure des machines $30$, usure des droits d'utilisation $11$, provisions $1$, dépréciation de l'écart $6$, quote-part de Sondelune $3$, dividende reçu de Sondelune $2$. Quelle capacité d'autofinancement ?

--- solution ---

1. Charges sans argent : $30 + 11 + 1 + 6 = 48$, à ajouter.
2. Quote-part : $3$ à retirer, c'est un bénéfice sur le papier. Mais $2$ M€ ont vraiment été versés : à ajouter.
3. $24 + 48 - 3 + 2 = 71$ M€.
:::

:::definition id=def-plus-value titre="Une vente, deux robinets"
Un terrain inscrit pour $4$ M€ est vendu $10$ M€. La plus-value est de $6$ M€. Dans le tableau : $-6$ en exploitation, pour effacer un gain qui n'est pas de l'activité ; $+10$ en investissement, l'argent vraiment reçu.
:::

:::attention
Laisser la plus-value dans l'exploitation **et** inscrire le prix de vente en investissement compte le même argent deux fois.
:::

:::point id=P2 type=nombre reponse="35" unite="M€"
Exemple fictif, en M€. Résultat net $27$, amortissements $15$, provision nouvelle $4$, plus-value $8$, quote-part d'une société influencée $5$, dividende reçu de cette société $2$. Quelle est la capacité d'autofinancement, en M€ ?
:::

## Le stock qui avale la caisse {#S3}

:::definition id=def-ligne-bfr titre="La ligne du BFR"
Le BFR est l'argent que l'activité immobilise : stocks et créances, moins dettes de l'activité. S'il **monte**, l'argent est parti dans les rayons ou chez les clients : la ligne est **négative**. S'il baisse, elle est positive.
:::

:::propriete id=prop-indirecte titre="Du résultat au flux d'exploitation"
Pour une activité sans autre ligne particulière : flux d'exploitation $=$ résultat $+$ usure des machines $-$ hausse du BFR.
:::

:::demonstration de=prop-indirecte
**Idée.** Suivre l'argent, pas les factures.

1. Résultat : ventes, moins ce qui a été consommé, moins l'usure.
2. L'argent reçu des clients, c'est les ventes moins la **hausse des créances** : ce qui n'est pas encore payé.
3. L'argent versé aux fournisseurs, c'est ce qui a été consommé, plus la **hausse des stocks**, moins la **hausse des dettes** envers eux.
4. Argent reçu moins argent versé : ventes moins consommé, moins (hausse des créances $+$ hausse des stocks $-$ hausse des dettes). La parenthèse est la hausse du BFR.
5. Ventes moins consommé, c'est le résultat plus l'usure. D'où l'égalité.
:::

:::python
```python
lignes = [24, 30, 11, 1, 6, -3, 2]   # résultat, usures, provision, dépréciation, quote-part, dividende reçu
autofinancement = sum(lignes)
hausse_bfr = 28
print(autofinancement, autofinancement - hausse_bfr)
```

```sortie
71 43
```
:::

:::definition id=def-bfr-achete titre="Quand le bilan et le tableau ne sont pas d'accord"
Le BFR du bilan peut monter sans que l'activité ait dépensé un euro : une société achetée arrive avec ses stocks et ses créances. Le tableau ne garde que la hausse due à l'**activité**. Le reste est déjà payé, dans le prix de la société.
:::

Pour Halverine (exemple fictif), le BFR du bilan monte de $27$ M€ en 2024, et le tableau n'en montre que $5$. Les $22$ autres sont arrivés avec Lentivoire. Les monnaies étrangères créent le même genre d'écart.

:::point id=P3 type=nombre reponse="49" unite="M€"
Exemple fictif. La capacité d'autofinancement d'un groupe est de $58$ M€. Entre deux bilans, son BFR passe de $70$ à $96$ M€, dont $17$ M€ arrivés avec une société achetée. Quel est le flux d'exploitation, en M€ ?
:::

## Ce qui reste vraiment {#S4}

:::definition id=def-disponible titre="Le flux disponible"
Flux d'exploitation, moins achats d'immobilisations. **Après loyers**, on retire aussi le remboursement des dettes de location. C'est ce que l'on peut distribuer ou rembourser sans rien demander à personne. Les Anglais disent *free cash flow*.
:::

:::exemple titre="Une année équilibrée : Halverine en 2023"
Exemple fictif, en M€ : exploitation $44$, machines $28$, loyers remboursés $7$, dividendes $9$. Le dividende était-il payé par l'activité ?

--- solution ---

1. Flux disponible : $44 - 28 = 16$. Après loyers : $16 - 7 = 9$.
2. Dividendes : $9$. Il ne reste rien, et il ne manque rien : l'activité a tout payé.
:::

Un flux disponible négatif n'est pas toujours un mauvais signe. Une société qui construit une usine dépense aujourd'hui ce qu'elle encaissera pendant vingt ans. La question suivante est : qui paie en attendant ?

:::definition id=def-2027-flux titre="Les étiquettes changent en 2027"
Pour les exercices ouverts dès le 1er janvier 2027, sauf pour les banques, les intérêts et dividendes **versés** vont tous en financement ; les intérêts et dividendes **reçus**, en investissement. L'argent est le même : la variation de la caisse ne change pas.
:::

:::finance sans_donnees="comptes publiés de L'Oréal, recopiés et contrôlés par un test"
En 2025, l'activité de L'Oréal dégage 8 656,9 M€. Le groupe achète pour 1 495,3 M€ d'immobilisations et rembourse 453,6 M€ de dettes de location. Il verse 3 917,0 M€ de dividendes. Trois soustractions suffisent pour savoir si l'activité a payé le dividende : tu les feras dans les exercices. Ce sont des chiffres pour apprendre à lire, pas un avis sur l'action.
:::

:::point id=P4 type=nombre reponse="5" unite="M€"
Exemple fictif, en M€. Flux d'exploitation $83$, machines $47$, loyers remboursés $11$. La société veut verser $30$ de dividendes sans emprunter ni toucher à sa caisse. Combien lui manque-t-il, en M€ ?
:::

## Comme en entretien {#S5}

À chaque bénéfice que l'on t'annonce, ajoute quatre mots : « et la caisse ? ».

:::exemple titre="Qui a payé le dividende ?"
Halverine en 2025 (exemple fictif), en M€ : exploitation $43$, machines $42$, loyers $10$, dividendes $14$, emprunts nouveaux $30$, emprunts remboursés $20$. D'où vient l'argent du dividende ?

--- solution ---

1. **Comment y penser.** D'un côté ce qu'il fallait payer, de l'autre ceux qui ont payé. Les deux totaux sont égaux.
2. Après machines et loyers : $43 - 42 - 10 = -9$. Avec le dividende, il manque $9 + 14 = 23$.
3. Emprunts : $30 - 20 = 10$. Le reste, $13$, vient de la caisse.
4. **À voix haute.** « L'activité n'a rien laissé pour le dividende. Il a été payé par dix millions de dettes en plus et treize millions pris en caisse. Une année d'investissement, cela se défend ; trois années, non. »
:::

:::exemple titre="Une perte, et pourtant de l'argent"
Une société (exemple fictif) perd $6$ M€. Usure des machines : $14$ M€. Son BFR monte de $3$ M€. Son activité encaisse-t-elle ou dépense-t-elle ?

--- solution ---

1. **Comment y penser.** Une perte n'est pas une sortie d'argent. Corrige d'abord, juge ensuite.
2. $-6 + 14 - 3 = +5$ M€.
3. **À voix haute.** « Elle perd de l'argent sur le papier et en encaisse cinq millions. Cela tient tant qu'elle n'a pas à remplacer ses machines. »
:::

:::resume
- Trois robinets : exploitation, investissement, financement. Leur somme est la variation de la caisse.
- Charge sans argent : on l'ajoute. Gain sans argent : on le retire.
- Une vente de terrain : on efface la plus-value en exploitation, on inscrit le prix en investissement.
- BFR qui monte : ligne négative. On ne garde que la hausse due à l'activité.
- Flux disponible : exploitation moins machines, puis moins loyers. Le dividende se sert en dernier.
- En 2027, des étiquettes changent de place. La caisse, non.
:::

:::references
- [vernimmen] couvre : le tableau des flux, la capacité d'autofinancement et le flux disponible, présentation française.
- [loreal-urd-2025] couvre : le tableau des flux consolidé 2023 à 2025 et le détail de la variation du BFR.
- [reglement-ue-2026-338] couvre : le classement des intérêts et des dividendes dans le tableau des flux à partir de 2027.
- [openstax-finance] couvre : les flux de trésorerie et la méthode indirecte, en anglais.
:::
