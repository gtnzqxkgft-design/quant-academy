## Une opération, trois états {#S1}

:::presentation
« Explique-moi comment les trois états sont liés. » Cette question revient dans beaucoup d'entretiens de finance, et bien des candidats récitent. Toi, tu vas la jouer avec des jetons : une opération, trois tableaux, et des jetons à poser au bon endroit. Celui qui sait les poser trouve aussi une erreur dans un dossier, à 22 heures, quand le total de l'actif refuse d'égaler celui du passif.
:::

:::objectifs
- Suivre une opération dans le compte de résultat, le bilan et le tableau des flux.
- Recalculer une immobilisation, une dette ou des capitaux propres d'une clôture à la suivante.
- Raccorder la caisse du bilan et la somme des trois flux.
- Localiser une case fausse avec cinq contrôles, sans jamais inventer une ligne « divers ».
:::

:::definition id=def-jetons titre="Trois états, trois fils"
- Le **bénéfice** du compte de résultat va dans les capitaux propres.
- Le même **bénéfice** ouvre le tableau des flux.
- La **variation de la caisse**, en bas du tableau des flux, relie la trésorerie de deux bilans.
:::

À chaque opération, pose deux questions. Le bénéfice change-t-il ? La caisse change-t-elle ? Les autres jetons suivent, car le bilan doit rester équilibré : ce qui change à l'actif change d'autant au passif.

:::exemple titre="Une usure de dix millions"
Une machine perd $10$ M€ de valeur dans l'année (exemple fictif, impôt négligé). Quels jetons poses-tu ?

--- solution ---

1. Résultat : $-10$, l'usure est une charge.
2. Actif : $-10$, la machine vaut moins. Capitaux propres : $-10$, le bénéfice a baissé.
3. Flux : le bénéfice baisse de $10$, la correction rajoute $10$. Total : $0$. Personne n'a payé.
:::

:::point id=P1 type=nombre reponse="5" unite="M€"
Exemple fictif. Une société vend $34$ M€, payés comptant, des marchandises inscrites pour $21$ M€ à son bilan. Le même jour, elle rembourse $8$ M€ d'emprunt. De combien le total de son actif change-t-il, en M€ ? Écris le signe si c'est une baisse.
:::

## D'une clôture à l'autre {#S2}

:::definition id=def-suivi titre="Suivre une ligne"
Ouverture, plus ce qui entre, moins ce qui sort, égale clôture. L'ouverture d'une année est la clôture de la précédente.
:::

Pour les machines, ce qui entre s'appelle achats, ou machines apportées par une société achetée. Ce qui sort s'appelle usure, ou machine vendue. On retire une machine vendue pour sa **valeur au bilan**, pas pour son prix : la différence est un gain ou une perte.

:::exemple titre="Les machines d'Halverine en 2025"
Halverine (exemple fictif), un groupe qui fabrique des instruments de mesure. Au bilan, ses immobilisations corporelles valent $147$ M€, puis $160$ M€ un an plus tard. Dans l'année : $34$ d'achats, $21$ d'usure. Est-ce cohérent ?

--- solution ---

$147 + 34 - 21 = 160$ M€. La ligne se tient.
:::

:::definition id=def-suivi-dette titre="Suivre une dette"
Une dette monte quand on emprunte, elle baisse quand on **rembourse**. Payer des intérêts ne rembourse rien : c'est le loyer de l'argent. Une dette de location monte aussi le jour où l'on signe un nouveau contrat, sans qu'un euro circule.
:::

:::point id=P2 type=nombre reponse="26" unite="M€"
Exemple fictif, en M€. Les machines d'une société valent $214$ à l'ouverture et $229$ à la clôture. Elle en a acheté pour $48$. Elle a vendu une machine inscrite pour $7$. Combien vaut l'usure de l'année, en M€ ?
:::

## Les capitaux propres et la caisse {#S3}

:::definition id=def-suivi-capitaux titre="Suivre les capitaux propres"
Part du groupe : ouverture, plus le bénéfice **du groupe**, plus l'argent des actions nouvelles, moins les dividendes versés à ses actionnaires. Les minoritaires ont leur propre ligne, avec leur bénéfice et leurs dividendes.
:::

Le résultat net additionne les deux parts. Le verser en entier dans la ligne du groupe est l'erreur la plus courante.

:::exemple titre="Pourquoi 231, et pas 234 ?"
Halverine (exemple fictif) : capitaux propres du groupe $223$ M€ à l'ouverture de 2025. Résultat net $24$, dont $3$ pour les minoritaires. Dividendes versés à ses actionnaires : $13$. Quelle clôture ?

--- solution ---

1. Bénéfice du groupe : $24 - 3 = 21$.
2. $223 + 21 - 13 = 231$ M€.
:::

:::definition id=def-raccord titre="Raccorder la caisse"
Trésorerie d'ouverture, plus la somme des trois flux, égale trésorerie de clôture. S'il reste un petit écart, le document l'explique sur une ligne : l'effet des monnaies étrangères, ou un découvert compté avec la caisse.
:::

:::propriete id=prop-caisse titre="La caisse se lit aussi dans le bilan"
Variation de la caisse $=$ hausse des dettes $+$ hausse des capitaux propres $-$ hausse des autres actifs.
:::

:::demonstration de=prop-caisse
**Idée.** Isoler la caisse dans l'égalité du bilan.

1. À chaque clôture : caisse $+$ autres actifs $=$ dettes $+$ capitaux propres.
2. Donc : caisse $=$ dettes $+$ capitaux propres $-$ autres actifs.
3. Écris cette ligne pour deux clôtures, puis soustrais la première de la seconde. Chaque terme devient une hausse.
4. C'est l'égalité annoncée. Elle explique aussi pourquoi un stock qui monte vide la caisse : il est du côté qui se retire.
:::

:::exemple titre="La réponse en trente secondes"
« Comment les trois états sont-ils liés ? »

--- solution ---

« Je pars du bénéfice. Il rejoint les capitaux propres et ouvre le tableau des flux. J'y corrige ce qui n'est pas de l'argent, puis le BFR. J'ajoute les investissements et le financement. Le total est la variation de la caisse, et la nouvelle caisse rejoint l'actif. Le bilan s'équilibre. »
:::

:::point id=P3 type=nombre reponse="21" unite="M€"
Exemple fictif, en M€. Les capitaux propres, part du groupe, passent de $187$ à $203$. Le bénéfice du groupe est de $31$. Des actions nouvelles ont rapporté $6$. Combien de dividendes ont été versés aux actionnaires du groupe, en M€ ?
:::

## La case fausse {#S4}

:::definition id=def-controles titre="Cinq contrôles, dans l'ordre"
1. Total de l'actif et total du passif, à **chaque** clôture : l'année fausse apparaît.
2. Caisse du bilan et caisse des flux.
3. Capitaux propres, d'une clôture à l'autre.
4. Immobilisations et droits d'utilisation.
5. Dettes.
:::

:::definition id=def-ecart titre="Lire un écart"
Un écart est un indice. Cherche d'abord une ligne de ce montant : elle a été oubliée, ou changée d'un seul côté. Cherche ensuite sa **moitié** : une ligne rangée du mauvais côté compte double, car elle manque d'un côté et s'ajoute de l'autre.
:::

:::attention
Un bilan équilibré n'est pas forcément juste. Une facture oubliée manque à la fois dans les charges et dans les dettes : les deux totaux restent égaux.
:::

:::python
```python
ouverture = 40          # droits d'utilisation à la clôture de 2022
entrees = [9]           # nouveaux contrats de 2023
sorties = [8]           # usure de 2023
lu = 44
attendu = ouverture + sum(entrees) - sum(sorties)
if attendu != lu:
    print(attendu, "attendu,", lu, "lu")
```

```sortie
41 attendu, 44 lu
```
:::

:::finance sans_donnees="comptes publiés de L'Oréal, recopiés et contrôlés par un test"
Les capitaux propres de L'Oréal passent de 33 137,8 M€ à 35 003,8 M€ en 2025. Un tableau du document explique ce trajet ligne par ligne : résultat global de l'année, actions nouvelles, dividendes, actions rachetées, monnaies. Tu le referas dans les exercices. Quand un document publie ce tableau, commence par lui : c'est le contrôle le plus rapide.
:::

:::point id=P4 type=nombre reponse="139" unite="M€"
Exemple fictif, en M€. Dans un bilan, le total de l'actif dépasse celui du passif de $9$. Capitaux propres à l'ouverture : $120$. Bénéfice : $26$. Dividendes : $7$. Aucune action nouvelle. La ligne « capitaux propres » de la clôture affiche $130$. Quelle est sa valeur juste, en M€ ?
:::

## Comme en entretien {#S5}

Commence toujours par la caisse : a-t-elle bougé ? Puis termine par l'équilibre du bilan : c'est ton filet.

:::exemple titre="Une dépréciation, trois états"
Un groupe (exemple fictif) déprécie un écart d'acquisition de $6$ M€, sans effet sur l'impôt. Raconte.

--- solution ---

1. **Comment y penser.** Personne n'a payé : la caisse vaut $0$. Le reste suit.
2. Résultat $-6$. Actif $-6$. Capitaux propres $-6$ : le bilan reste équilibré.
3. Flux : bénéfice $-6$, correction $+6$, total $0$.
4. **À voix haute.** « Le bénéfice baisse de six, l'actif et les capitaux propres aussi. La caisse ne bouge pas : on reconnaît aujourd'hui que l'achat valait moins que son prix. »
:::

:::exemple titre="Un écart de trente-six"
Dans un bilan (exemple fictif), l'actif dépasse le passif de $36$ M€. Aucune ligne ne vaut $36$. Une dette vaut $18$. Ton hypothèse ?

--- solution ---

1. **Comment y penser.** Rien ne vaut l'écart : je cherche la moitié.
2. La dette de $18$ est rangée à l'actif. Elle manque au passif et gonfle l'actif : $18 + 18 = 36$.
3. **À voix haute.** « Je soupçonne une dette de dix-huit rangée du mauvais côté. Je la déplace, puis je vérifie que les deux totaux se rejoignent. »
:::

:::resume
- Trois fils : bénéfice vers les capitaux propres, bénéfice vers les flux, variation de caisse vers la trésorerie.
- Ouverture plus entrées moins sorties égale clôture : cela marche pour toute ligne du bilan.
- Capitaux propres du groupe : le bénéfice **du groupe**, pas le résultat net.
- Intérêts payés : aucun effet sur le montant dû. Nouveau bail : une dette de plus, sans argent.
- Un écart se lit : lui-même, puis sa moitié. Jamais de ligne « divers ».
- Un bilan équilibré peut être faux : refais aussi les suivis.
:::

:::references
- [vernimmen] couvre : les liens entre compte de résultat, bilan et tableau des flux, présentation française.
- [loreal-urd-2025] couvre : le tableau de variation des capitaux propres et les comptes consolidés 2025.
- [cfa-programme] couvre : l'analyse des états financiers et leurs liens, programme officiel en anglais.
- [openstax-finance] couvre : la construction des états financiers et leurs relations, en anglais.
:::
