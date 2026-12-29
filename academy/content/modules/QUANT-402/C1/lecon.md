## Un test trop beau {#S1}

:::presentation
Un backtest rejoue une stratégie sur des cours passés, comme si tu l'avais suivie. C'est facile à écrire, et facile à fausser : le programme a tout l'historique sous les yeux, alors que toi, chaque soir, tu ne connaissais pas la suite. Ce chapitre construit un moteur simple et honnête.
:::

:::objectifs
- Séparer données, signal, portefeuille, exécution et comptes.
- Décaler le signal d'un jour par rapport au rendement.
- Tenir les comptes : argent, titres et frais.
- Rendre un test reproductible.
:::

## Séparer les étapes {#S2}

:::definition id=def-backtest titre="Les cinq étapes d'un backtest"
1. **Données** : des cours datés, vérifiés, figés.
2. **Signal** : une décision, calculée avec ce qui est connu à cette date.
3. **Portefeuille** : la décision devient un nombre de titres.
4. **Exécution** : les ordres passent au cours suivant, avec des frais et une quantité limitée.
5. **Comptes** : l'argent, les titres, la fortune, les mesures.
:::

Chaque étape est une fonction courte. On la teste seule, sur un exemple de trois ou quatre jours calculé à la main.

:::exemple titre="Une moyenne mobile"
Cours : 10, 12, 11, 14 €. Moyenne sur deux jours. Acheter si le cours dépasse la moyenne.

--- solution ---

Premier jour : pas assez de cours, aucune position. Puis $12 > 11$ : acheter. $11 < 11{,}5$ : rien. $14 > 12{,}5$ : acheter. Les positions sont 0, 1, 0, 1.
:::

:::point id=P1 type=nombre reponse="22"
Budget 900 €, cours 40 €. Combien de titres entiers peux-tu acheter ?
:::

## Décaler le signal {#S3}

:::propriete id=prop-decalage titre="Règle du décalage"
La position choisie le soir du jour $t-1$ prend le rendement du jour $t$ :
$$R_t = \text{pos}_{t-1} \times r_t, \qquad r_t = \frac{C_t}{C_{t-1}} - 1.$$
La fortune se multiplie chaque jour par $1 + R_t$, avant les frais.
:::

Cette règle suppose d'acheter à la clôture du jour $t-1$, juste après avoir calculé le signal. En pratique, on achète plutôt à l'ouverture suivante : l'écart de la nuit est alors perdu, en bien ou en mal. Une position négative est une vente à découvert.

:::attention
Un test qui multiplie la position du jour $t$ par le rendement du jour $t$ lit l'avenir. Il gagne souvent beaucoup, même sur des cours tirés au hasard.
:::

:::exemple titre="Le moteur, écrit en Python"
Écris la boucle qui applique la règle.

--- solution ---

```python
def backtest(c, pos):
    v = 100
    for t in range(1, len(c)):
        r = c[t]/c[t-1] - 1
        v *= 1 + pos[t-1] * r
    return round(v, 2)

cours = [100, 110, 99, 108.9]
print(backtest(cours, [1, 0, 1, 0]))
```

Le programme affiche 121.0 : il évite la baisse du troisième cours.
:::

:::point id=P2 type=nombre reponse="3" unite=%
Hier soir, tu as investi la moitié de ta fortune. L'action fait 6 % aujourd'hui. Quel est le rendement de ta stratégie, en % ?
:::

## Tenir les comptes {#S4}

:::definition id=def-fortune titre="Fortune"
$$V_t = \text{compte}_t + \sum_i q_{i,t} \, C_{i,t}.$$
Un achat de $\Delta q$ titres retire $\Delta q \times C$ et les frais du compte. Une vente correspond à $\Delta q < 0$.
:::

Deux contrôles à faire à chaque test :
- la somme des gains quotidiens redonne $V_{\text{fin}} - V_{\text{début}}$ ;
- sans aucun ordre, la fortune ne bouge pas.

:::attention
Un cours historique vaut pour de petites quantités. Limite chaque ordre à une petite part du volume échangé ce jour-là.
:::

:::point id=P3 type=nombre reponse="600" unite=€
Il y a 300 € sur ton compte. Tu détiens 12 titres à 25 €. Combien vaut ton portefeuille, en euros ?
:::

## Refaire le même test {#S5}

:::definition id=met-refaire titre="Test reproductible"
Un test est reproductible si une autre personne retrouve exactement le même résultat. Il faut garder ensemble :
- une copie datée des données ;
- le code, avec sa version (un commit Git) ;
- les paramètres et la graine du hasard ;
- un journal de **tous** les essais, y compris les échecs.
:::

Reproductible ne veut pas dire vrai. Une graine fixe redonne le même nombre, bon ou mauvais. Si la stratégie contient du hasard, lance-la avec beaucoup de graines et garde la moyenne et la dispersion.

:::point id=P4 type=nombre reponse="5"
Sans talent, un essai sur 20 semble bon par hasard. Sur 100 essais, combien sembleront bons, en moyenne ?
:::

## Comme un quant {#S6}

:::exemple titre="Relire le code d'un autre"
On te montre un test qui gagne 45 % par an. Que vérifies-tu en premier ?

--- solution ---

1. Le décalage : retarder le signal d'un jour, et relancer.
2. Les comptes : la somme des gains quotidiens donne-t-elle le gain total ?
3. Les quantités : les ordres tiennent-ils dans le volume du marché ?
4. Le journal : combien d'essais avant celui-ci ?
:::

## Récapitulatif {#S7}

:::resume
- Cinq étapes : données, signal, portefeuille, exécution, comptes.
- Position d'hier soir, rendement d'aujourd'hui.
- Fortune : le compte, plus les titres.
- Données figées, code, graine, journal.
- Un test trop beau se vérifie d'abord.
:::

:::references
- [bailey-2014] couvre : l'effet du nombre d'essais sur les résultats d'un backtest ; notice et résumé lus, article non ouvert.
- [python-tutoriel-fr] couvre : les listes, les tranches et les fonctions utilisées dans les programmes.
:::
