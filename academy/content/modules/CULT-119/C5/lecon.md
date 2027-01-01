## Une case vide {#S1}

:::presentation
En Inde, des femmes sans patron créent un syndicat, puis une banque, dix roupies à la fois. Ce chapitre suit Ela Bhatt et celles qui ont payé leur part. Puis il pose la question que l'on évite : est-ce que cela marche, et comment le savoir ?
:::

:::objectifs
- Mesurer le poids d'un groupe face à une demande.
- Réunir une somme avec de petites parts, et dire qui décide.
- Calculer le vrai prix d'un emprunt.
- Séparer un effet de ce qui serait arrivé de toute façon.
:::

## Un syndicat sans patron {#S2}

:::definition id=def-syndicat titre="S'unir sans patron"
Un **syndicat** réunit des travailleurs pour peser ensemble. En **1972**, à Ahmedabad, le bureau du travail refuse celui d'**Ela Bhatt** : ses membres n'ont **pas de patron**. Elle répond qu'un syndicat sert à **unir**, pas seulement à s'opposer. Il est enregistré le **12 avril 1972** : c'est SEWA.
:::

:::exemple titre="Une sur quatre-vingts"
Une porteuse s'arrête, puis soixante. Qu'est-ce qui change ?

--- solution ---

La demande est la même. Le poids passe de 1,25 % à 75 % du travail. On ne remplace pas soixante personnes avant midi.
:::

:::attention
« Vous êtes votre propre patron » : demande qui fixe le prix.
:::

:::point id=P1 type=nombre reponse="75" unite="%"
Un groupe compte 60 livreurs. 45 s'arrêtent. Quel pourcentage cela fait-il ?
:::

## Quatre mille fois dix roupies {#S3}

:::definition id=def-banque titre="Une banque à soi"
En **1974**, environ **4 000 femmes** apportent **10 roupies** chacune. Dans une **coopérative**, la règle habituelle est : **une personne, une voix**. Beaucoup ne savent pas écrire : une **photo** sur le carnet remplace la signature, et certaines apprennent à écrire leur nom.
:::

:::exemple titre="La plus riche"
Une femme apporte 1 000 roupies au lieu de 10. Combien de voix a-t-elle ?

--- solution ---

Une seule. L'argent et la décision sont séparés. C'est le contraire de la société du chapitre sur le parfum.
:::

:::attention
Un riche donateur va plus vite. Demande à qui sera la banque.
:::

:::point id=P2 type=nombre reponse="15000" unite="euros"
600 personnes apportent 25 euros chacune. Combien d'euros réunissent-elles ?
:::

## Le prix d'un emprunt {#S4}

:::definition id=def-emprunt titre="Le prix d'un emprunt"
C'est ce que l'on rend **en plus**, comparé à ce que l'on a **reçu**. Un prix énorme s'accepte quand **aucune autre porte** n'est ouverte. La banque de SEWA demande d'abord d'**épargner**. Un compte **à son seul nom** compte autant que le prêt : personne d'autre ne peut le vider.
:::

:::exemple titre="Dix roupies par soir"
Emprunter 100 le matin, rendre 110 le soir. Combien cela coûte-t-il en 25 jours ?

--- solution ---

$25 \times 10 = 250$ roupies, pour en avoir eu 100. Et le lendemain matin, il faut recommencer.
:::

:::attention
« Ils ne rendront jamais » : demande si quelqu'un a essayé.
:::

:::point id=P3 type=nombre reponse="15" unite="%"
Tu reçois 200 roupies. Tu en rends 230. Quel est le prix du prêt, en pourcentage ?
:::

## Est-ce que cela marche ? {#S5}

:::definition id=def-effet titre="L'effet d'un prêt"
Une hausse ne suffit pas : il faut **comparer** à des gens semblables, sans prêt. Sur cette banque, une étude de **2001** voit des revenus en hausse ; une autre, en **2010**, juge cet effet sans doute **gonflé**. Ailleurs, **six études** avec tirage au sort trouvent **un petit mieux**, sans vie transformée.
:::

:::python
```python
def effet(m1, m2, t1, t2):
    membres = m2 - m1
    autres = t2 - t1
    return membres - autres

print(effet(100, 130, 100, 120))
```
```sortie
10
```
:::

:::attention
Rembourser à temps ne prouve pas que l'on vit mieux.
:::

:::point id=P4 type=nombre reponse="13" unite="euros"
Avec un prêt, 35 euros de plus. Sans prêt, 22 euros de plus. Combien peuvent venir du prêt ?
:::

## Comme face à un proche {#S6}

:::exemple titre="La liste de courses"
Dans ton immeuble, il y a trois étudiants, un veuf et une dame qui ne sort plus. Chacun fait livrer ses courses, et paie **six euros** de livraison. Que proposes-tu ?

--- solution ---

Une feuille, dans l'ascenseur, le lundi. Une seule livraison, un euro vingt chacun. La première semaine, il y a trois noms. Le livreur pose tout dans le hall, alors il faut trier. On se met à cinq autour des sacs. Le veuf a commandé deux gâteaux : « Je me suis trompé », dit-il. Il se trompe maintenant tous les lundis. On a descendu une table.
:::

## Récapitulatif {#S7}

:::resume
- Un syndicat sert d'abord à unir.
- Une grosse somme : une petite, répétée.
- Une personne, une voix : l'argent ne décide pas.
- Un prêt cher cache une porte fermée.
- Un effet se compare.
- Ni miracle, ni inutile.
:::

:::references
- [sewa-histoire] couvre : le refus de 1972 et l'enregistrement.
- [sewa-banque-1974] couvre : la question, les quatre mille parts et les noms à écrire.
- [sewa-photo] couvre : la signature des hommes et la photo sur le carnet.
- [sewa-banque-histoire] couvre : l'enregistrement de la banque.
- [sewa-epargne] couvre : l'épargne d'abord, la boîte, les prêts rendus.
- [sewa-comptes-femmes] couvre : qui contrôle l'argent, dans une famille.
- [sewa-rupture-1981] couvre : la rupture avec le syndicat du textile.
- [sewa-chen-2001] couvre : l'étude de 2001.
- [sewa-duvendack-2010] couvre : la critique de cette étude.
- [microcredit-2015] couvre : les six études avec tirage au sort.
:::
