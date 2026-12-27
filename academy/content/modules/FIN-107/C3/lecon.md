## Trois mains, un seul navire {#S1}

:::presentation
Une société s'arrête, ses biens sont vendus, et il n'y a pas assez pour tout le monde. Qui repart avec quoi ? L'ordre a été écrit des années plus tôt, dans des contrats que peu de gens ont relus. Ce chapitre te donne le geste qui rend cet ordre visible : verser l'argent rang par rang, et s'arrêter quand il n'y en a plus. Il te dira aussi pourquoi, autour d'une même table, l'un veut vendre ce soir et l'autre attendre un an.
:::

:::objectifs
- Partager une valeur trop petite entre des créances de rangs différents, sans oublier personne.
- Calculer la part récupérée par chaque créance, y compris quand plusieurs ont le même rang.
- Chiffrer une garantie qui ne couvre qu'une partie du prêt.
- Dire qui veut vendre, qui veut attendre, et avec qui négocier.
:::

Brumelane (exemple fictif) exploitait des ferries. Elle devait $250$ M€ à une banque, garantie par toute la flotte, et $200$ M€ à un fonds. Le contrat du fonds disait : « payé après la banque ». La flotte est vendue. Frais et salaires payés, il reste $V$ : la **valeur à partager**.

:::definition id=def-cascade titre="La cascade"
Les créances sont rangées, de la première servie à la dernière. Une **créance** est une somme que l'on attend ; un **rang** est une place dans la file. On paie le premier rang en entier, si l'on peut. Ce qui reste passe au rang suivant. Les actionnaires reçoivent le solde. En anglais : *waterfall*.
:::

:::exemple titre="Corvane : 430 à verser"
Corvane (exemple fictif) laisse $430$ M€. Elle doit $310$ à une banque, puis $160$ à un fonds. Qui reçoit quoi ?

--- solution ---

1. La banque attend $310$ et il y a $430$ : elle reçoit $310$.
2. Il reste $120$ pour un fonds qui attend $160$ : il reçoit $120$, il lui manque $40$.
3. Les actionnaires ne reçoivent rien. Contrôle : $310 + 120 = 430$.
:::

:::propriete id=prop-partage titre="Ce que reçoit une créance"
Une créance de montant $C$, seule à son rang, attend derrière un total $B$ de créances mieux placées. Elle reçoit $V - B$, avec deux limites : jamais moins que zéro, jamais plus que $C$.
:::

:::demonstration de=prop-partage
**Idée.** Regarder où $V$ s'arrête.

1. Si $V \leq B$, tout est parti avant elle : elle reçoit $0$.
2. Si $V$ est compris entre $B$ et $B + C$, les autres sont payés et il reste $V - B$, moins que son dû : tout est pour elle.
3. Si $V \geq B + C$, il reste au moins $C$. Elle reçoit $C$, et le surplus descend.
:::

La même règle, en Python, pour trois ventes de la flotte de Brumelane :

:::python
```python
def cascade(valeur, creances):
    recu = []
    for due in creances:
        # ce qu'il y a, ou le dû
        verse = min(valeur, due)
        recu.append(verse)
        valeur -= verse
    # le reste est aux actionnaires
    return recu, valeur

dettes = [250, 200]
for v in (180, 300, 520):
    recu, reste = cascade(v, dettes)
    print(v, recu, reste)
```

```sortie
180 [180, 0] 0
300 [250, 50] 0
520 [250, 200] 70
```
:::

:::attention
Un prêteur ne reçoit jamais plus que son dû. Partager une belle vente « selon la taille des prêts » lui donnerait un argent qui revient aux actionnaires.
:::

:::point id=P1 type=nombre reponse="55" unite="M€"
Exemple fictif. Une flotte de bacs se vend $345$ M€. La société doit $260$ M€ à une banque, servie la première, puis $140$ M€ à un fonds. Combien manque-t-il au fonds, en M€ ?
:::

## L'ordre de passage {#S2}

:::definition id=def-rangs titre="Quatre rangs"
- Dette **garantie** (*secured*) : un bien précis lui est réservé.
- Dette **senior** : elle n'a cédé sa place à personne. Une dette garantie peut l'être aussi (*senior secured*) ; dans ce chapitre, « senior » tout court veut dire : sans bien réservé.
- Dette **subordonnée** (*subordinated*) : le prêteur a signé qu'il passerait après d'autres. Le contrat dit lesquels ; ici, tous les autres prêteurs.
- **Actionnaires** : on ne leur doit pas une somme fixée. Ils prennent ce qui reste.
:::

Cet ordre est celui des contrats. La loi ajoute le sien : selon le pays, les salaires, certains impôts et les frais de la procédure passent souvent avant une partie de ces créances. Dans ce chapitre, ils sont déjà payés, sauf mention contraire.

Le prêteur subordonné n'est pas distrait. Il accepte une moins bonne place, en général contre un taux plus élevé.

:::definition id=def-part titre="La part récupérée"
Ce qu'une créance reçoit, divisé par ce qu'elle attendait, en pourcentage. En anglais : *recovery*. Pour Brumelane vendue $300$ M€ : $250 / 250 = 100$ % pour la banque, $50 / 200 = 25$ % pour le fonds.
:::

:::attention
« Les prêteurs ont récupéré $67$ % » : c'est $300 / 450$, la moyenne de Brumelane. Aucun des deux prêteurs n'a récupéré $67$ %. Donne une part récupérée **par créance**.
:::

:::definition id=def-meme-rang titre="Même rang, même pourcentage"
Quand plusieurs créances ont le même rang, chacune récupère le même pourcentage : ce qui reste pour le rang, divisé par le total que le rang attend. Les contrats disent *pari passu*, « d'un même pas ».
:::

La taille du prêt et le métier du prêteur ne donnent aucune priorité. Une banque sans garantie partage avec l'imprimeur des billets.

:::point id=P2 type=nombre reponse="78" unite="M€"
Exemple fictif. Au même rang, une banque attend $120$ M€, un fournisseur $50$ M€ et un assureur $30$ M€. Il reste $130$ M€ pour ce rang. Combien la banque reçoit-elle, en M€ ?
:::

## Une garantie a une taille {#S3}

:::definition id=def-garantie titre="Couvert et découvert"
Le prix du bien donné en garantie coupe la créance en deux. Le morceau **couvert** est payé par le bien. Le morceau **découvert** devient, en général, une dette senior comme les autres. Si le bien vaut plus que la créance, le surplus rejoint l'argent à partager.
:::

« En général », parce qu'un contrat peut en décider autrement. Dans un prêt dit sans recours (*non-recourse*), le prêteur n'a droit qu'au bien : son découvert est perdu.

:::exemple titre="La Sarcelle : 585 pour trois prêteurs"
Exemple fictif, en M€. Un ferry se vend $240$, les autres biens $345$. Dus : $300$ à une banque garantie par le ferry, $400$ à des prêteurs senior, $200$ à un fonds subordonné. Que récupère chacun ?

--- solution ---

1. La banque prend le ferry : $240$. Découvert : $60$.
2. File senior : $60 + 400 = 460$ attendus pour $345$, soit $75$ %.
3. Banque : $240 + 45 = 285$, soit $95$ %. Autres prêteurs : $300$, soit $75$ %. Fonds : rien.
4. Contrôle : $285 + 300 = 585$.
:::

:::propriete id=prop-deplace titre="Une garantie déplace, elle ne crée pas"
Quand il n'y a pas assez pour payer la file senior, garantir l'un de ses prêteurs avec un bien de la société augmente ce qu'il reçoit, et diminue du même montant ce que reçoivent les autres prêteurs de la file.
:::

:::demonstration de=prop-deplace
**Idée.** Compter le total.

1. La valeur des biens ne dépend pas des contrats : le total à partager est le même, avec ou sans garantie.
2. La file senior n'est pas payée en entier : tout ce total va à ses prêteurs, et rien ne descend plus bas.
3. Le bien paie d'abord le prêteur garanti. La même somme quitte donc l'argent à partager et le total des créances qui attendent. Quand une fraction est plus petite que $1$, retirer la même somme en haut et en bas la fait baisser : $750 / 1\,500 = 50$ %, mais $375 / 1\,125 \approx 33$ %.
4. Les autres prêteurs attendent autant qu'avant, à un pourcentage plus bas : ils reçoivent moins. Le total est fixe : ce qu'ils perdent, le prêteur garanti le gagne.
:::

:::attention
Ne remets pas la créance entière dans la file senior. Le bien en a déjà payé une partie : seul le découvert y entre.
:::

:::finance sans_donnees="règles de contrats, aucune donnée de marché"
Une banque demande une garantie avant le prêt, quand elle peut encore dire non. Les autres prêteurs surveillent cela. Beaucoup de contrats de prêt interdisent à la société de donner ses biens en garantie à quelqu'un d'autre : une garantie nouvelle ferait reculer tous ceux qui n'en ont pas. Cette clause s'appelle *negative pledge*.
:::

:::point id=P3 type=nombre reponse="187" unite="M€"
Exemple fictif. Un navire se vend $160$ M€, les autres biens $180$ M€. Une banque garantie par le navire attend $220$ M€ ; des prêteurs senior attendent $340$ M€. Combien la banque récupère-t-elle au total, en M€ ?
:::

## Vendre, attendre ou négocier {#S4}

:::definition id=def-pivot titre="La créance pivot"
La créance où l'argent s'arrête : payée en partie, mais pas en entier. Un euro de plus va à elle, un euro de moins aussi. En anglais : *fulcrum security*, du nom du point d'appui d'un levier.
:::

Pour Brumelane, l'euro suivant va à la banque tant que la flotte vaut moins de $250$ M€. De $250$ à $450$, il va au fonds. Au-dessus, il va aux actionnaires.

Voilà pourquoi une même offre divise la table. La banque, déjà payée, craint que le prix baisse. Les actionnaires, qui n'ont rien, espèrent qu'il monte. Le prêteur pivot, lui, gagne et perd à chaque euro.

:::exemple titre="Vendre 300, ou attendre"
Brumelane peut être vendue $300$ M€ ce soir. Si l'on attend, une chance sur deux d'obtenir $400$, une chance sur deux d'obtenir $200$. On ignore les intérêts de l'attente. Que reçoit chacun en moyenne ?

--- solution ---

1. À $400$ : banque $250$, fonds $150$. À $200$ : banque $200$, fonds $0$.
2. Banque : $(250 + 200) / 2 = 225$, contre $250$ ce soir. Fonds : $(150 + 0) / 2 = 75$, contre $50$.
3. La moyenne totale reste $300$. Les $25$ M€ gagnés par le fonds sont perdus par la banque.
:::

:::attention
Partage chaque issue d'abord, fais la moyenne ensuite. Partager la moyenne donnerait $50$ au fonds, et cacherait tout ce qui les oppose.
:::

:::point id=P4 type=nombre reponse="60" unite="M€"
Exemple fictif. Une banque garantie par toute une flotte attend $200$ M€, puis un fonds $120$ M€. La flotte vaudra $360$ M€ ou $180$ M€, une chance sur deux chaque fois. Combien le fonds reçoit-il en moyenne, en M€ ?
:::

## Comme en entretien {#S5}

Devant un partage, écris trois colonnes : ce que chacun attend, ce qu'il reçoit, ce qui reste. Termine par un contrôle : la somme des parts redonne la valeur de départ.

:::exemple titre="Une garantie trop petite"
Une compagnie de bacs (exemple fictif) laisse un bac, vendu $30$ M€, et $90$ M€ d'autres biens. Dus : $80$ à une banque garantie par le bac, $100$ à des prêteurs senior, $40$ à un prêteur subordonné. Partage.

--- solution ---

1. **Comment y penser.** Le bien d'abord, une seule file ensuite, un contrôle à la fin.
2. Découvert : $80 - 30 = 50$. File senior : $50 + 100 = 150$ pour $90$, soit $60$ %.
3. Banque : $30 + 30 = 60$. Autres prêteurs : $60$. Subordonné : $0$. Contrôle : $120$.
4. **À voix haute.** « La banque garantie retrouve soixante-quinze pour cent, les autres prêteurs senior soixante, le subordonné rien. Quinze points d'écart : la garantie aide, elle n'efface pas la perte. »
:::

:::exemple titre="Pourquoi parler au pivot"
Une société (exemple fictif) vaut $70$ M€. Dus : $45$ garantis par tous les biens, $50$ senior. Un repreneur propose un plan. Avec qui commence-t-il ?

--- solution ---

1. **Comment y penser.** Cherche où l'argent s'arrête : $70 - 45 = 25$, sur les $50$ de la dette senior.
2. La banque est payée en entier, même si la valeur baisse un peu ; les actionnaires sont à $25$ M€ de leur premier euro.
3. **À voix haute.** « Je commence par les prêteurs senior. Ils sont payés à moitié : ils ont à gagner et à perdre, et c'est souvent leur accord qui débloque le plan. »
:::

:::resume
- Cascade : on remplit un rang, ce qui déborde passe au suivant. Personne ne reçoit plus que son dû.
- Ordre des contrats : garantie sur son bien, senior, subordonnée, actionnaires. Selon le pays, des salaires, impôts et frais passent avant.
- Part récupérée : reçu divisé par attendu, créance par créance.
- Même rang : même pourcentage, pas même somme.
- Garantie : couverte jusqu'au prix du bien ; le découvert rejoint la file senior.
- Créance pivot : là où l'argent s'arrête. C'est elle qui gagne ou perd l'euro suivant.
:::

:::references
- [mi-corporate-banking] couvre : le métier de la banque de financement et l'analyse d'un dossier de crédit ; site qui vend des formations, en anglais. Le partage entre créanciers est construit ici sur des exemples fictifs.
- [openstax-finance] couvre : les dettes et les capitaux propres d'une entreprise, en anglais.
:::
