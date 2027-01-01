## Huit cases, deux mains {#S1}

:::presentation
Un rythme s'écrit dans des cases : une frappe, un silence, une frappe. Ce chapitre part de trois coups dans huit cases, et va jusqu'à deux personnes qui se décalent sur une scène. L'app ne joue pas de musique : tes mains suffisent.
:::

:::objectifs
- Lire et taper un rythme écrit en cases.
- Répartir des frappes le plus régulièrement possible.
- Trouver quand deux cycles se retrouvent.
- Dire ce que l'oreille range, et ce qui change d'un groupe à l'autre.
:::

## Des cases et des mains {#S2}

:::definition id=def-cases titre="Le rythme, le tempo"
Le **rythme** dit quelles cases sont frappées. Le **tempo** dit à quelle vitesse les cases défilent. On écrit `X` pour une frappe et `.` pour un silence. Un silence se compte comme une frappe.
:::

:::exemple titre="La durée d'un tour"
Huit cases, à 240 cases par minute. Combien dure le tour ?

--- solution ---

Une case dure $60 \div 240 = 0{,}25$ s. Le tour dure $8 \times 0{,}25 = 2$ s.
:::

:::attention
Même nombre de frappes ne veut pas dire même rythme. C'est la place qui compte.
:::

:::point id=P1 type=nombre reponse="4" unite="s"
Un tour compte 8 cases. On joue 120 cases par minute. Combien de secondes dure le tour ?
:::

## Le plus régulier possible {#S3}

:::definition id=def-regulier titre="Répartir au mieux"
On place $k$ frappes dans $n$ cases. On divise $n$ par $k$. Chaque écart reçoit le **quotient**, et le **reste** dit combien d'écarts prennent une case de plus. On mélange ensuite les longs et les courts. Trois dans huit : 3, 3, 2, le **tresillo**. Cinq dans huit : 2, 1, 2, 1, 2, le **cinquillo**.
:::

Voici les places de `k` frappes dans `n` cases, en comptant à partir de zéro.

:::python
```python
def frappes(k, n):
    s = []
    for i in range(k):
        s.append(i * n // k)
    return s

print(frappes(3, 8))
print(frappes(7, 12))
```

```sortie
[0, 2, 5]
[0, 1, 3, 5, 6, 8, 10]
```
:::

:::attention
Cette règle **décrit** des rythmes connus. Elle ne dit pas comment ils sont nés.
:::

:::point id=P2 type=nombre reponse="3" unite="cases"
Trois frappes dans sept cases, le plus régulièrement possible. Combien de cases compte l'écart le plus long ?
:::

## La main qui glisse {#S4}

:::definition id=def-cycle titre="Un cycle"
Un **cycle** est un tour qui revient toujours pareil. Le **tintal**, en Inde du Nord, compte 16 temps : on frappe aux temps 1, 5 et 13, et la main fait un geste muet au temps 9. Deux cycles différents se retrouvent au bout de leur **plus petit multiple commun**.
:::

:::exemple titre="Clapping Music"
Deux personnes tapent un motif de 12 cases. L'une se décale d'une case à chaque étape. Quand se retrouvent-elles ?

--- solution ---

Après 12 étapes : le motif a fait un tour complet sur lui-même. Steve Reich a écrit cette pièce en 1972, pour quatre mains et aucun instrument.
:::

:::attention
Le produit de deux cycles marche toujours. Mais il existe souvent un rendez-vous plus proche.
:::

:::point id=P3 type=nombre reponse="12" unite="temps"
Un cycle de 4 temps et un cycle de 6 temps partent ensemble. Après combien de temps se retrouvent-ils ?
:::

## Ce que l'oreille range {#S5}

:::definition id=def-oreille titre="Des durées aux rapports"
L'oreille ramène les durées vers des **rapports simples**, comme 1-1-2 ou 3-3-2. Une étude de 2024 l'a vu dans 39 groupes de 15 pays. Mais les rapports **préférés** changent d'un groupe à l'autre, et ressemblent souvent aux musiques du lieu.
:::

:::exemple titre="Fond commun ou habitude ?"
« Tout le monde entend le rythme pareil. » « Chacun l'entend selon sa culture. » Qui a raison ?

--- solution ---

L'étude donne une part à chacun. Tous vont vers des rapports simples. Tous n'ont pas les mêmes favoris. Garde les deux moitiés.
:::

:::attention
L'étude décrit des habitudes. Elle ne classe pas les pays, et ne parle pas de talent.
:::

:::point id=P4 type=nombre reponse="2" unite="s"
Trois durées suivent le rapport 1-1-2. La boucle dure 4 secondes. Combien de secondes dure la plus longue ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Les mains de la tante"
À un mariage, ta tante tape dans ses mains, un peu à côté. Ta cousine rit. Ta tante arrête. Que fais-tu ?

--- solution ---

Tu te mets à côté d'elle, et tu tapes les temps, bien droits, bien simples. « Ne t'arrête pas, tu fais le reste. » Elle recommence. Ce qui boitait tout seul balance, maintenant qu'il y a un sol. Au bout d'une minute, trois personnes la suivent, dont ta cousine.
:::

## Récapitulatif {#S7}

:::resume
- Le rythme : quelles cases. Le tempo : à quelle vitesse.
- Un silence se compte.
- Le reste de la division fait boiter le rythme.
- Deux cycles se retrouvent au plus petit multiple commun.
- L'oreille range, avec des goûts appris.
:::

:::references
- [toussaint-2005] couvre : la règle de répartition, le tresillo, le cinquillo et la cloche.
- [rythmes-euclide-wiki] couvre : la même règle, expliquée.
- [reich-clapping-ue] couvre : la pièce de Steve Reich.
- [wikipedia-clapping] couvre : le décalage et la date.
- [reich-puget] couvre : le principe du décalage.
- [nios-tala] couvre : le tintal, ses frappes et son geste muet.
- [jacoby-rythme-2024] couvre : l'étude des 39 groupes.
- [rythme-mit-2024] couvre : la présentation de cette étude.
:::
