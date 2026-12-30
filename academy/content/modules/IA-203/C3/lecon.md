## Dix minutes, trois mille notes {#S1}

:::presentation
Une personne note trente réponses à l'heure, un modèle des milliers. Encore faut-il savoir s'il note bien. Tu vas lui donner une bonne consigne, débusquer ses trois biais, mesurer son accord avec des personnes en retirant la part du hasard, puis le surveiller.
:::

:::objectifs
- Écrire la consigne d'un correcteur automatique.
- Repérer trois biais et leur parade.
- Mesurer un accord au-delà du hasard.
- Organiser le contrôle dans la durée.
:::

## Un modèle correcteur {#S2}

:::definition id=def-juge titre="Correcteur automatique"
Un correcteur automatique est un modèle de langage à qui l'on donne la question, le corrigé, la réponse et une règle, et qui rend un verdict court.
:::

:::attention
Sans le corrigé, il note l'assurance du ton. Sans preuve demandée avant le verdict, il décide d'abord et justifie ensuite.
:::

:::point id=P1 type=nombre reponse="10" unite="h"
Une personne met 2 minutes par réponse. Combien d'heures lui faut-il pour 300 réponses ?
:::

## Ses trois biais {#S3}

:::definition id=def-biais titre="Biais d'un correcteur"
Un biais est une erreur qui va toujours dans le même sens. Les trois plus connus : préférer la réponse montrée en premier, préférer la plus longue, préférer son propre style.
:::

:::methode titre="Trois parades"
1. Position : montre chaque paire dans les deux ordres ; deux avis différents comptent comme une égalité.
2. Longueur : fais vérifier des faits, un par un, au lieu de demander une préférence.
3. Style : fais noter par un autre modèle que celui qui répond.
:::

:::point id=P2 type=nombre reponse="18" unite="%"
Sur 50 paires montrées dans les deux ordres, le correcteur change d'avis 9 fois. Quelle part cela fait-il ?
:::

## D'accord, ou par hasard ? {#S4}

:::definition id=def-kappa titre="Kappa"
Si $p_o$ est l'accord observé et $p_e$ l'accord dû au hasard, le kappa vaut $\frac{p_o - p_e}{1 - p_e}$. Il vaut 0 quand on ne fait pas mieux que le hasard, et 1 quand l'accord est total.
:::

Deux correcteurs notent les cent mêmes réponses, dont quatre-vingt-dix justes. Le premier est paresseux, le second se trompe parfois. Les notes sont inventées.

:::python
```python
personne = [1] * 90 + [0] * 10
paresseux = [1] * 100
attentif = [1] * 84 + [0] * 6 + [0] * 8 + [1] * 2

def kappa(u, v):
    n = len(u)
    po = sum(a == b for a, b in zip(u, v)) / n
    p, q = sum(u) / n, sum(v) / n
    pe = p * q + (1 - p) * (1 - q)
    return po, (po - pe) / (1 - pe)

for nom, notes in (('paresseux', paresseux), ('attentif', attentif)):
    accord, k = kappa(personne, notes)
    vus = sum(a == 0 and b == 0 for a, b in zip(personne, notes))
    print(f'{nom:9} accord {accord:.2f}  kappa {abs(k):.2f}  erreurs vues {vus} sur 10')
```
:::

Les accords sont presque égaux : 0,90 et 0,92. Le kappa, lui, passe de 0 à 0,62, et le second repère huit mauvaises réponses sur dix.

:::point id=P3 type=nombre reponse="0,6"
L'accord observé vaut 0,8 et l'accord dû au hasard 0,5. Combien vaut le kappa ?
:::

## Le garder sous contrôle {#S5}

:::methode titre="Mettre un correcteur en service"
1. Fais noter cent réponses par deux personnes, et règle leurs désaccords.
2. Fais noter les mêmes réponses par le modèle.
3. Mesure l'accord, le kappa et les mauvaises réponses repérées.
4. Confie-lui le reste, et relis les doutes, les cas graves et un échantillon.
5. Recommence dès que le modèle ou sa consigne change.
:::

:::attention
Ne change jamais l'assistant et le correcteur le même jour : tu ne saurais plus lequel a fait bouger le score.
:::

:::point id=P4 type=nombre reponse="100"
Sur 40 notes contrôlées, 4 sont fausses. Le modèle a noté 1 000 réponses. Combien de notes fausses faut-il attendre ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Comment notez-vous trois mille réponses par semaine ? »"
On attend une organisation, pas un nom de produit.

--- solution ---

« Un modèle les note toutes, avec le corrigé sous les yeux et une seule question fermée. Avant de lui faire confiance, je l'ai comparé à deux personnes sur cent réponses : il est d'accord avec elles presque aussi souvent qu'elles entre elles. Chaque semaine, une personne relit les cas douteux et un échantillon tiré au hasard. Si le modèle ou sa consigne change, je refais la comparaison avant de regarder le score. »
:::

## Récapitulatif {#S7}

:::resume
- Question, corrigé, réponse, règle : toujours les quatre.
- Trois biais : position, longueur, propre style.
- Le kappa retire la part du hasard.
- Le repère, c'est l'accord entre deux personnes.
- Modèle ou consigne changés : on recontrôle.
:::

:::references
- [arxiv-juge-llm] couvre : accord d'un modèle correcteur avec des personnes, biais de position, de longueur et de préférence pour soi ; résumé lu. En anglais.
:::
