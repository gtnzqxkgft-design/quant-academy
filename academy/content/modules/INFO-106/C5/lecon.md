## Le même fichier, deux résultats {#S1}

:::presentation
Ce chapitre est un projet : tu construis, morceau par morceau, un outil qui prend les cours d'une action et rend un rapport. Il doit marcher pour n'importe quelle action, et donner le même résultat chez n'importe qui.
:::

:::objectifs
- Préparer un fichier de cours avant tout calcul.
- Écrire des fonctions que l'on peut tester et réutiliser.
- Rendre un résultat reproductible.
- Présenter une conclusion honnête.
:::

## Des données propres {#S2}

:::methode titre="La liste avant de calculer"
1. Les dates sont dans l'ordre, sans doublon.
2. Les jours vides sont repérés.
3. Les valeurs étranges sont vérifiées ailleurs.
4. Les divisions d'actions et les dividendes sont pris en compte.
5. Chaque correction est écrite.
:::

Le rendement total d'une période compte ce que l'action a versé : $\dfrac{P_1 + D}{P_0} - 1$.

:::point id=P1 type=nombre reponse="1.5" unite=%
Un cours passe de 100 € à 98 €. L'action a versé 3,50 € de dividende. Rendement total, en % ?
:::

## Une fonction pour toutes les actions {#S3}

:::definition id=def-perte titre="Perte depuis le plus haut"
Au jour $t$, on note $M_t$ le plus haut cours atteint jusque-là. La perte vaut $P_t \div M_t - 1$. La **pire perte** est la plus basse de ces valeurs.
:::

:::propriete id=prop-retour titre="Remonter est plus dur que descendre"
Après une perte de part $d$, il faut une hausse de $\dfrac{1}{1 - d} - 1$ pour revenir au plus haut.
:::

:::demonstration de=prop-retour
Il reste $M(1 - d)$. On cherche la hausse $h$ telle que $M(1 - d)(1 + h) = M$. On divise par $M(1 - d)$ : $1 + h = \dfrac{1}{1 - d}$.
:::

:::point id=P2 type=nombre reponse="-15" unite=%
Plus haut 160 €, cours du jour 136 €. Perte depuis le plus haut, en % ?
:::

## Le même résultat, chez tout le monde {#S4}

:::definition id=def-reproductible titre="Reproductible"
Une analyse est reproductible si une autre personne, avec les mêmes données et le même programme, obtient exactement le même résultat.
:::

:::methode titre="Quatre habitudes"
1. Redémarre le carnet, et relance tout de haut en bas.
2. Fixe la graine de chaque tirage, et écris-la.
3. Donne aux fonctions tout ce dont elles ont besoin en paramètres.
4. Ne modifie jamais les données d'origine : crée une copie.
:::

:::point id=P3 type=nombre reponse="9"
Cellule 1 : `x = 1`. Cellule 2 : `x = x + 4`. Tu lances la première une fois, la deuxième deux fois. Que vaut `x` ?
:::

## Un rapport qui se lit {#S5}

:::definition id=def-outil titre="Un outil d'analyse"
Une suite de fonctions : lire, nettoyer, calculer, résumer, tracer. Chacune fait une seule chose. La dernière rend le rapport.
:::

Un bon rapport tient en cinq lignes : la conclusion, le rendement par an, la pire perte, la comparaison avec un indice, et ce que l'analyse ne dit pas.

:::point id=P4 type=nombre reponse="25" unite=%
En deux ans, un placement passe de 100 à 156,25. Rendement par an, en % ?
:::

## Comme un quant {#S6}

L'outil complet, sur deux actions imaginaires. Change les graines, ajoute une troisième action, ou trace la courbe des pertes :

```python
import random
import statistics as st
import matplotlib.pyplot as plt

def cours(graine, n=500):
    g = random.Random(graine)
    p = [100]
    for _ in range(n):
        r = g.gauss(0.0005, 0.013)
        p.append(p[-1] * (1 + r))
    return p

def resume(p):
    r = [b / a - 1
         for a, b in zip(p, p[1:])]
    haut, bas = p[0], 0
    for c in p:
        haut = max(haut, c)
        bas = min(bas, c / haut - 1)
    s = st.stdev(r) * 252 ** 0.5
    return [round(100 * v) for v in
            (p[-1] / p[0] - 1, s, bas)]

print('total, écart type, perte (%)')
for nom, k in ('Alba', 3), ('Boréal', 5):
    p = cours(k)
    print(nom, resume(p))
    plt.plot(p, label=nom)
plt.legend()
plt.show()
```

:::exemple titre="« Montre-moi un projet que tu as fait »"
La question revient dans presque tous les entretiens techniques.

--- solution ---

Je présente cet outil. Je dis la question posée, puis la réponse, avec un chiffre. Je montre un seul graphique. J'explique une erreur trouvée dans les données et comment je l'ai corrigée. Je termine par une limite, et par ce que je ferais ensuite.
:::

## Récapitulatif {#S7}

:::resume
- Avant tout : dates, doublons, trous, valeurs étranges.
- Une fonction : un seul endroit à corriger, un cas de test connu.
- Reproductible : graine fixée, tout relancé de haut en bas.
- Rapport : la réponse, la pire perte, l'indice, les limites.
:::

:::references
- [python-tutoriel-fr] couvre : écrire des fonctions.
- [pandas-10-minutes] couvre : ranger et nettoyer un tableau ; en anglais.
- [matplotlib-debut] couvre : courbes et légendes ; en anglais.
:::
