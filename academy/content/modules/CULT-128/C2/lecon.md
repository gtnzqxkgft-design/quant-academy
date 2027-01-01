## Un village, et de l'eau un peu salée {#S1}

:::presentation
Une loi est votée, et rien ne change dans ta rue. Où est-elle passée ? Ce chapitre suit une phrase, de la première lecture au Journal officiel, puis au décret qui la rend utile. Il raconte une loi sur le bord de mer qui a attendu dix-huit ans. Et il regarde qui tient le stylo. Ce n'est pas un conseil juridique.
:::

:::objectifs
- Suivre un texte du dépôt au décret.
- Expliquer ce qu'attend une loi votée.
- Mesurer une attente et une part.
- Dire qui écrit la loi, et qui écrit les détails.
:::

## La phrase qui fait la navette {#S2}

:::definition id=def-navette titre="La navette"
Le texte passe d'une chambre à l'autre, **jusqu'à ce que les deux votent les mêmes mots**. En cas de désaccord, une **commission mixte** de 7 députés et 7 sénateurs cherche une phrase commune.
:::

:::methode titre="Le trajet d'une loi"
1. Un texte est déposé, puis étudié en commission.
2. Une chambre vote, puis l'autre : c'est la navette.
3. En cas de désaccord, la commission mixte se réunit.
4. Si elle échoue, le gouvernement peut demander le **dernier mot** à l'Assemblée.
5. Le président signe dans les **15 jours**.
6. La loi paraît au **Journal officiel**.
:::

:::exemple titre="Deux lumières ou une ?"
L'Assemblée vote qu'un vélo porte une lumière. Le Sénat vote qu'il en porte deux. Y a-t-il une loi ?

--- solution ---

Non. Les deux phrases sont différentes. Le texte repart à l'Assemblée. Elle peut accepter les deux lumières, ou garder la sienne. Si cela dure, la commission mixte se réunit. Le Conseil constitutionnel peut aussi être saisi avant la signature : c'est le sujet d'un autre chapitre.
:::

:::attention
« L'Assemblée a voté » ne veut pas dire « c'est la loi ». Demande quelle étape vient de finir.
:::

:::point id=P1 type=nombre unite="jours" reponse="112"
Une loi fictive demande 4 lectures de 25 jours chacune, puis 12 jours pour la signature. Combien de jours, en tout ?
:::

## Une loi attend ses détails {#S3}

:::definition id=def-decret titre="Le décret d'application"
Un texte **du gouvernement** qui donne les **détails** d'une loi : combien, qui, quand, comment. Il est **au-dessous** de la loi, et ne peut pas la contredire.
:::

:::exemple titre="Ce que le Sénat a compté"
Pour les lois de la session 2024-2025, 394 textes d'application étaient attendus. Au 31 mars 2026, 262 étaient parus. Est-ce bien ?

--- solution ---

$262 \div 394$ fait environ 66 %, et il en manque 132. Pour les lois nées au Parlement, la part n'est que de 50 %. Pour le défendre : une assemblée ne peut pas régler chaque détail, et il faut des calculs et des avis. Pour le critiquer : un gouvernement peut laisser dormir une loi qu'il n'aime pas. Le compte ne dit pas lequel des deux arrive, tiroir par tiroir.
:::

:::attention
Certaines lois s'appliquent tout de suite : 22 sur 56 dans cette session, soit environ 39 %.
:::

:::point id=P2 type=nombre unite="%" reponse="60"
Pour des lois fictives, on attend 75 décrets. 45 sont parus. Quelle part, en pour cent ?
:::

## Dix-huit ans pour une plage {#S4}

:::definition id=def-astreinte titre="L'astreinte"
Une **somme à payer pour chaque jour de retard**, décidée par un juge. Elle sert à faire **agir**, plus qu'à punir.
:::

:::exemple titre="La loi sur le bord de mer"
Le 3 janvier 1986, une loi protège le littoral. Elle ne dit pas quelles communes d'estuaires sont concernées. Comment la question est-elle réglée ?

--- solution ---

Par des décrets qui ont attendu dix-huit ans. Un juge a ordonné de publier les textes manquants, avec une somme à payer en cas de retard. Un décret du 29 mars 2004 donne une liste de communes d'estuaires et de deltas. Pendant tout ce temps, des maires et des habitants ont décidé sans savoir de quel côté de la ligne ils étaient.
:::

:::propriete id=prop-reste titre="Le temps qu'il reste"
S'il faut $n$ textes, que $a$ sont parus et qu'il en paraît $k$ par mois, il reste $(n - a) \div k$ mois.
:::

:::demonstration de=prop-reste
Il manque $n - a$ textes. Chaque mois en retire $k$. Après $m$ mois, il en manque $n - a - m \times k$. Ce nombre est nul quand $m \times k = n - a$, donc quand $m = (n - a) \div k$. Le calcul suppose un rythme constant. Les derniers textes étant souvent les plus difficiles, c'est plutôt un minimum.
:::

:::python
```python
manque = 394 - 262
mois = 0
while manque > 0:
    manque = manque - 11
    mois = mois + 1
print(mois, "mois")
```
```sortie
12 mois
```
:::

:::attention
Le rythme de 11 textes par mois est inventé pour l'exercice. Le vrai rythme change d'une loi à l'autre.
:::

:::point id=P3 type=nombre unite="mois" reponse="9"
On attend 120 textes. 48 sont déjà parus. Il en paraît 8 par mois. Dans combien de mois seront-ils tous parus ?
:::

## Qui tient le stylo ? {#S5}

:::definition id=def-projet titre="Projet, proposition"
Un **projet** de loi vient du **gouvernement**. Une **proposition** de loi vient d'un **député** ou d'un **sénateur**. Ensuite, le trajet est presque le même.
:::

:::exemple titre="« Presque toutes du gouvernement »"
On entend souvent que les lois viennent presque toutes du gouvernement. Que dit le compte du Sénat ?

--- solution ---

Dans la session 2024-2025, plus de 80 % des lois comptées étaient nées d'une idée de parlementaires. Un an plus tôt, c'était 58 %. La part bouge donc beaucoup d'une année à l'autre. Et elle ne dit pas ce que pèse chaque loi, ni qui a soufflé l'idée. Un chiffre sans date ne répond pas à la question.
:::

:::attention
De 58 % à 80 %, c'est 22 **points** de plus. En pour cent, c'est $22 \div 58$, environ 38 % de plus.
:::

:::point id=P4 type=nombre unite="lois" reponse="28"
Un pays fictif vote 80 lois dans l'année. 35 % sont nées d'une idée de parlementaires. Combien de lois ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Bon pour un voyage à Venise"
À sept ans, j'ai offert à ma grand-mère un bon, dessiné au feutre. « Bon pour un voyage à Venise avec moi. » Il y avait une gondole, et un soleil avec des cils. Elle l'a mis sur son frigo. J'ai eu quinze ans, puis trente. Elle a changé trois fois de frigo. À chaque visite, je voyais le bon, un peu plus pâle, et je disais : « Il faudra qu'on le fasse. » Elle a eu quatre-vingt-quatre ans. Qu'est-ce qui manquait ?

--- solution ---

Une ligne. J'ai décroché le bon, je l'ai retourné, et j'ai écrit : « Mardi 12 mai, 8 h 10, quai 3. » Elle a lu le dos, puis elle a relu le devant. « Je croyais que tu avais oublié », a-t-elle dit. Là-bas, elle a marché lentement, elle a trouvé que cela sentait la vase, et elle a voulu une gondole. Au moment de payer, elle a ouvert son sac. Elle a tendu le bon au gondolier, très droite, par-dessus l'eau. Il l'a regardé, devant, derrière. Il a regardé ma grand-mère. Il l'a tamponné.
:::

## Récapitulatif {#S7}

:::resume
Un texte va d'une chambre à l'autre jusqu'aux mêmes mots, puis il est signé et publié. Souvent, il attend encore un décret du gouvernement. En mars 2026, deux textes attendus sur trois étaient parus. La loi sur le bord de mer a attendu dix-huit ans, et un juge. Demande qui écrit, et quand.
:::

:::references
- [etapes-loi] couvre : le trajet d'une loi, la commission mixte et la signature.
- [senat-application-2026] couvre : les textes attendus, les textes parus et l'origine des lois.
- [senat-littoral-2014] couvre : la loi de 1986 et l'attente de ses décrets.
:::
