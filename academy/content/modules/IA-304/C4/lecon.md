## « C'est le score » {#S1}

:::presentation
Un score de crédit annonce la chance qu'un client ne rembourse pas. La banque en tire une décision, et le client une lettre. À chaque étape, on peut vérifier : la chance est-elle juste, la limite est-elle au bon endroit, la raison est-elle vraie ?
:::

:::objectifs
- Comparer le risque annoncé et le risque observé.
- Calculer le gain moyen d'un prêt, et la limite.
- Donner les vraies raisons d'un refus.
- Repérer ce que le score n'a jamais vu.
:::

## Un score, une chance {#S2}

:::definition id=def-regle titre="Un score bien réglé"
Quand il annonce 5 %, environ 5 clients sur 100 ne remboursent pas. On le vérifie par groupe de risque, sur beaucoup de prêts. On dit aussi qu'il est **calibré**.
:::

:::point id=P1 type=nombre reponse="10"
200 prêts, tous notés à 5 % de risque. Combien de défauts attend-on ?
:::

## Prêter, ou pas {#S3}

:::propriete id=prop-equilibre titre="Le point d'équilibre"
Avec une marge $m$ et une perte $l$, un prêt rapporte en moyenne tant que le risque reste sous $\dfrac{m}{m+l}$.
:::

:::demonstration de=prop-equilibre
Pour un risque $p$, le gain moyen vaut $(1-p)m - pl$. Il est nul quand $m = p(m+l)$, donc quand $p = \dfrac{m}{m+l}$.
:::

:::point id=P2 type=nombre reponse="5" unite="%"
Un prêt rapporte 300 € s'il est remboursé, et fait perdre 5 700 € sinon. Au-delà de quel risque perd-on de l'argent en moyenne ?
:::

## Expliquer un refus {#S4}

:::methode titre="Une lettre de refus honnête"
1. Calcule ce que chaque ligne du dossier ajoute ou enlève.
2. Garde les deux ou trois raisons qui pèsent le plus contre.
3. Écris-les avec des mots simples.
4. Dis ce qui peut changer, et quand.
5. Donne le nom d'une personne à qui parler.
:::

:::point id=P3 type=nombre reponse="45"
Un score part de 50 points. Le revenu ajoute 20, l'ancienneté 10, un incident enlève 35. Quel est le score ?
:::

:::python
```python
MARGE, PERTE = 400, 8000
# (risque annoncé, prêts accordés, prêts non remboursés)
groupes = [(0.01, 900, 10), (0.03, 700, 20), (0.05, 400, 21), (0.08, 300, 40)]

total = 0
for annonce, n, defauts in groupes:
    observe = defauts / n
    gain = (n - defauts) * MARGE - defauts * PERTE
    total += gain
    print(f'annoncé {annonce:.0%}  observé {observe:.1%}  gain {gain} €  cumul {total} €')

print(f"point d'équilibre : {MARGE / (MARGE + PERTE):.1%}")
```
:::

Les trois premiers groupes sont bien réglés. Le troisième perd déjà un peu d'argent : 5 % dépasse le point d'équilibre. Le dernier annonçait 8 %, et l'on observe 13 % : le cumul s'effondre.

## Ce qu'il ne voit pas {#S5}

:::attention
La banque ne connaît la fin de l'histoire que pour les prêts **accordés**. Le modèle devine pour les autres. Il n'a pas non plus vu les crises absentes de ses données. Et une donnée retirée peut se cacher dans une autre.
:::

:::point id=P4 type=nombre reponse="700"
Sur 1 000 demandes, 700 sont acceptées et 300 refusées. Pour combien la banque saura-t-elle un jour si le prêt est remboursé ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Parlez-moi d'un score de crédit. »"
Une chance, une limite, une raison, un angle mort.

--- solution ---

« Il annonce la chance qu'un client ne rembourse pas. Je vérifie par groupe : pour 3 % annoncés, combien d'observés ? Je fixe la limite avec la marge et la perte : ici, un peu moins de 5 %. Pour chaque refus, le programme sort les deux raisons qui ont pesé le plus, et une personne peut revoir le dossier. Le point faible, ce sont les refusés : on ne connaît jamais leur histoire. J'ai donc proposé un petit essai sur deux cents d'entre eux. »
:::

## Récapitulatif {#S7}

:::resume
- 5 % annoncés, 5 % observés : le score est réglé.
- Limite : la marge, sur la marge plus la perte.
- Expliquer : les vraies raisons, et ce qui peut changer.
- Les refusés, les crises et les données cachées : trois angles morts.
:::

:::references
- [cjue-c-203-22] couvre : le droit à une explication qui permet de comprendre et de contester une décision automatisée ; communiqué lu en extrait, version anglaise.
:::
