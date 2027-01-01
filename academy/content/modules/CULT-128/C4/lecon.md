## Une petite pièce, avec un banc {#S1}

:::presentation
Une loi est votée, signée, publiée. Peut-elle encore tomber ? Ce chapitre suit des personnes gardées à vue qui ont attaqué la règle plutôt que leur propre dossier. Il regarde les neuf personnes qui leur ont répondu, le délai qu'elles ont laissé, et trente-deux articles tombés d'un coup en 2024. Ce n'est pas un conseil pour une affaire réelle.
:::

:::objectifs
- Distinguer attaquer un fait et attaquer une règle.
- Expliquer pourquoi un juge laisse un délai.
- Dire qui nomme les neuf, et ce que l'on en pense.
- Chercher la raison d'une censure.
:::

## Le fait, ou la règle {#S2}

:::definition id=def-question titre="La question prioritaire de constitutionnalité"
Une question posée **pendant un procès** : « La loi que l'on m'applique respecte-t-elle la Constitution ? » Le juge de l'affaire ne répond pas lui-même. Si elle est sérieuse, la question **monte** jusqu'au Conseil constitutionnel.
:::

:::methode titre="Deux défenses"
1. « Je ne l'ai pas fait » : on discute des **faits**, devant le juge de l'affaire.
2. « Cette règle n'a pas le droit d'exister » : on discute de la **règle**, devant le Conseil.
3. Si la règle tient, le procès reprend avec elle.
4. Si elle tombe, elle tombe **pour tous**, à la date fixée.
:::

:::exemple titre="Le 30 juillet 2010"
Plusieurs personnes gardées à vue contestent les articles de loi qui organisent la garde à vue. Qui envoie la question, et qui répond ?

--- solution ---

La Cour de cassation envoie la question. Le Conseil constitutionnel répond le 30 juillet 2010 : plusieurs articles sont contraires à la Constitution. Il ne dit pas si ces personnes étaient coupables. Cette question-là reste au juge de leur affaire.
:::

:::attention
Une personne peut avoir fait ce qu'on lui reproche, et avoir raison contre la règle. Les deux questions sont séparées.
:::

:::point id=P1 type=nombre unite="affaires" reponse="36"
Un tribunal fictif reçoit 240 affaires. Dans 15 % d'entre elles, quelqu'un attaque la règle. Combien d'affaires ?
:::

## Onze mois pour refaire {#S3}

:::definition id=def-differe titre="L'effacement différé"
Le juge dit que la règle est contraire à la Constitution, mais il **fixe une date plus tard** pour l'effacer. Le Parlement a ce temps pour en écrire une autre.
:::

:::exemple titre="Le prix d'un délai"
En 2010, le Conseil laisse jusqu'au 1er juillet 2011. La nouvelle loi paraît le 14 avril 2011. Était-ce une bonne idée d'attendre ?

--- solution ---

Pour : sans règle du tout, la police n'aurait plus su quoi faire, et des enquêtes se seraient arrêtées. Contre : pendant ces mois, des personnes ont encore été retenues selon des articles jugés contraires. La nouvelle règle a finalement été appliquée dès le 1er juin. Un délai a donc deux faces, et il faut montrer les deux.
:::

:::attention
« La loi a été censurée » ne veut pas dire « elle a disparu hier ». Cherche la date d'effet.
:::

:::point id=P2 type=nombre unite="mois" reponse="6"
Un juge fictif laisse 18 mois. Il faut refaire 4 articles, et chacun prend 3 mois. Combien de mois restera-t-il à la fin ?
:::

## Neuf noms, neuf ans {#S4}

:::definition id=def-membres titre="Le Conseil constitutionnel"
**Neuf membres nommés**, pour **neuf ans**, une seule fois. Trois sont choisis par le président de la République, trois par celui de l'Assemblée, trois par celui du Sénat. Un tiers change tous les trois ans. Les anciens présidents de la République peuvent aussi y siéger.
:::

:::propriete id=prop-tours titre="Le temps d'un renouvellement"
Un conseil de $n$ personnes, où l'on en change $k$ tous les $t$ ans, est entièrement renouvelé en $n \div k \times t$ ans.
:::

:::demonstration de=prop-tours
À chaque tour, $k$ personnes s'en vont. Après $m$ tours, $m \times k$ places ont changé. Toutes les places ont changé quand $m \times k = n$, donc quand $m = n \div k$. Un tour dure $t$ ans. Cela fait $n \div k \times t$ ans. Pour le Conseil : $9 \div 3 \times 3 = 9$ ans, la durée d'un mandat.
:::

:::exemple titre="Trop de pouvoir pour neuf personnes ?"
Des gens qui ne sont pas élus peuvent effacer une loi votée par des élus. Est-ce acceptable ?

--- solution ---

Ceux qui le défendent disent qu'une majorité pourrait sinon prendre les droits d'une minorité, et que quelqu'un doit garder le texte commun. Ceux qui le critiquent rappellent que ces neuf personnes sont choisies par des responsables politiques, et qu'aucune compétence n'est exigée par écrit. Certains proposent que les deux chambres approuvent chaque nom. Aux États-Unis, la Cour suprême a écarté une loi pour la première fois en 1803, sans que la Constitution lui donne clairement ce pouvoir. La discussion dure depuis.
:::

:::attention
« Nommé par un camp » ne prouve pas « obéit à ce camp ». Et cela ne prouve pas le contraire non plus. Regarde les décisions.
:::

:::point id=P3 type=nombre unite="ans" reponse="9"
Un conseil fictif compte 12 personnes. On en change 4 tous les 3 ans. En combien d'années est-il entièrement renouvelé ?
:::

## Tombé, mais pourquoi ? {#S5}

:::definition id=def-cavalier titre="Le cavalier législatif"
Un **article sans lien** avec le sujet du texte de départ. Le Conseil peut l'écarter pour cette seule raison, **sans dire** s'il est bon ou mauvais.
:::

:::exemple titre="Le 25 janvier 2024"
Une loi sur l'immigration compte 86 articles. Le Conseil en écarte 32 parce qu'ils n'avaient pas de lien avec le texte de départ. Que peut-on en conclure ?

--- solution ---

$32 \div 86$ fait environ 37 %. On peut conclure que plus d'un tiers des articles étaient mal placés. On ne peut pas conclure qu'ils étaient mauvais, ni qu'ils étaient bons : le Conseil ne l'a pas examiné. Deux ou trois autres articles, selon les sources, sont tombés pour leur contenu. Ceux-là, il faut les lire un par un.
:::

:::python
```python
articles = 86
hors_sujet = 32
part = hors_sujet * 100 / articles
print(round(part, 1))
```
```sortie
37.2
```
:::

:::attention
Un article écarté pour cette raison peut revenir dans une autre loi, s'il y a sa place.
:::

:::point id=P4 type=nombre unite="%" reponse="35"
Une loi fictive a 80 articles. Un juge en écarte 28, hors sujet. Quelle part tombe, en pour cent ?
:::

## Comme face à un proche {#S6}

:::exemple titre="La chambre bleue"
Chez ma grand-mère, il était interdit d'entrer dans la chambre bleue. Ma mère avait été punie pour cela, et mes oncles aussi. Nous avons tous été punis au moins une fois. Chacun disait : « Ce n'était pas moi », ou « j'ai juste ouvert la porte ». Un été, mon petit cousin s'est fait prendre. Il avait six ans. Il a dit : « Oui, c'était moi. Mais pourquoi c'est interdit ? » Que s'est-il passé ?

--- solution ---

Ma grand-mère a ouvert la bouche, et elle a cherché. « Parce que le plancher est pourri », a-t-elle dit. Puis elle a réfléchi. « Il l'était en 1974. Ton grand-père l'a refait en 1975. » Personne, en cinquante ans, n'avait posé la question. Elle a pris la clé. Nous sommes entrés sur la pointe des pieds, par habitude. Il y avait un lit, une chaise, et une fenêtre qui donnait sur toute la vallée. Elle s'est assise sur le lit. « C'est la plus belle vue de la maison », a-t-elle dit. « J'avais oublié. » C'est là qu'elle dort, maintenant. Elle laisse la porte ouverte.
:::

## Récapitulatif {#S7}

:::resume
On peut contester un fait, ou la règle elle-même. En France, la question monte depuis un vrai procès jusqu'au Conseil constitutionnel : neuf membres nommés, pour neuf ans. Il peut laisser un délai pour refaire la loi, comme en 2010. Un article censuré n'est pas toujours mauvais. Cherche la raison.
:::

:::references
- [garde-a-vue-2010] couvre : la question de 2010, la décision, le délai et la nouvelle loi.
- [conseil-composition] couvre : les neuf membres, leur nomination et leur mandat.
- [immigration-2024] couvre : les 32 articles écartés en janvier 2024, et la raison.
- [marbury-1803] couvre : la première loi écartée par la Cour suprême des États-Unis.
:::
