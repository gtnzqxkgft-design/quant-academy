## Le fonds gagne, tu perds {#S1}

:::presentation
Avant de dire qu'un gérant est bon, il faut mesurer deux choses : ce qu'il a fait de l'argent, et le risque qu'il a pris. Ce chapitre donne les mesures que tout le métier utilise.
:::

:::objectifs
- Calculer un rendement pondéré par le temps, puis par les capitaux.
- Choisir la bonne mesure selon la question.
- Calculer Sharpe, Sortino et Treynor.
- Calculer un alpha de Jensen et un M².
:::

## Juger le gérant {#S2}

:::definition id=def-temps titre="Rendement pondéré par le temps"
On coupe la durée à chaque versement ou retrait. Pour des périodes de rendements $r_1, \dots, r_n$ :

$$R = (1 + r_1)(1 + r_2) \cdots (1 + r_n) - 1$$

Sur $T$ années, le rendement annuel est $(1 + R)^{1/T} - 1$.
:::

:::point id=P1 type=nombre reponse="17" unite=%
Un fonds gagne 30 %, puis perd 10 %. Rendement total, en % ?
:::

## Juger l'argent du client {#S3}

:::definition id=def-capitaux titre="Rendement pondéré par les capitaux"
C'est le taux $r$ unique qui explique la valeur finale $V$ à partir des versements $F_0, F_1, \dots$ et de leurs dates :

$$V = F_0 (1 + r)^{T} + F_1 (1 + r)^{T - t_1} + \cdots$$

On l'appelle aussi taux de rendement interne. On le trouve par essais successifs.
:::

:::attention
Le premier juge le gérant, le second l'expérience du client. Sans aucun versement en cours de route, les deux sont égaux.
:::

:::point id=P2 type=nombre reponse="299"
100 € au départ, 100 € un an plus tard. Tout rapporte 30 % par an. Valeur après deux ans, en € ?
:::

## Le prix du risque {#S4}

:::definition id=def-ratios titre="Trois ratios"
Rendement $R$, taux sans risque $R_f$ :

- **Sharpe** : $(R - R_f) \div \sigma$, avec toute la volatilité ;
- **Sortino** : $(R - R_f) \div \sigma_b$, avec la volatilité des baisses seulement ;
- **Treynor** : $(R - R_f) \div \beta$, avec le risque de marché seulement.
:::

:::point id=P3 type=nombre reponse="0,4"
Rendement : 9 %. Taux sans risque : 3 %. Volatilité : 15 %. Ratio de Sharpe ?
:::

## Le marché ou le talent {#S5}

:::definition id=def-alpha titre="Alpha de Jensen"
C'est le rendement qui dépasse celui attendu par le MEDAF :

$$\alpha = R - \left( R_f + \beta (R_m - R_f) \right)$$
:::

:::propriete id=prop-m2 titre="M²"
On mélange le fonds avec des liquidités, ou de l'emprunt, pour obtenir la volatilité $\sigma_m$ du marché. Le rendement de ce mélange vaut

$$M^2 = R_f + \frac{R - R_f}{\sigma} \, \sigma_m$$

Il classe les fonds comme le ratio de Sharpe, mais il se lit en pourcentage.
:::

:::demonstration de=prop-m2
Avec une part $w$ dans le fonds, la volatilité vaut $w \sigma$ et le rendement $R_f + w (R - R_f)$. On choisit $w = \sigma_m \div \sigma$. Le rendement devient $R_f + \dfrac{\sigma_m}{\sigma} (R - R_f)$. Comme $\sigma_m > 0$, il grandit avec le ratio de Sharpe.
:::

:::point id=P4 type=nombre reponse="1" unite=%
Fonds : 11 %. Taux sans risque : 1 %. Marché : 7 %. Bêta : 1,5. Alpha de Jensen, en % ?
:::

## Comme en entretien {#S6}

Un même fonds, trois clients qui versent à des moments différents :

```python
r = [0.5, -0.2, 0.1]
clients = {
    'tôt': [1000, 0, 0],
    'régulier': [400, 300, 300],
    'tard': [100, 900, 0],
}
t = 1
for x in r:
    t *= 1 + x
print('gérant :', round(t - 1, 3))
for nom, f in clients.items():
    v = 0
    for x, y in zip(r, f):
        v = (v + y) * (1 + x)
    print(nom, ':', round(v - 1000), '€')
```

Le gérant a gagné 32 %. Selon les dates de versement, 1 000 € ont rapporté 320 €, ou fait perdre de l'argent.

:::exemple titre="Deux fonds à départager"
Taux sans risque : 2 %. Marché : 8 %, volatilité 15 %. Fonds E : 11 %, volatilité 18 %, bêta 1,1. Fonds F : 12 %, volatilité 25 %, bêta 1,6. Lequel recommander ?

--- solution ---

Sharpe : 0,5 pour E, 0,4 pour F. Alpha : $11 - 8{,}6 = 2{,}4$ % pour E, $12 - 11{,}6 = 0{,}4$ % pour F. M² : 9,5 % pour E, 8 % pour F. F rapporte plus, mais E est meilleur à risque égal. Il reste à vérifier que cet écart n'est pas dû au hasard.
:::

## Récapitulatif {#S7}

:::resume
- Gérant : couper à chaque versement, puis multiplier.
- Client : un seul taux, qui pèse les euros.
- Sharpe, Sortino, Treynor : un gain, trois risques.
- Alpha : ce que le bêta n'explique pas.
- M² : le rendement ramené au risque du marché.
:::

:::references
- [bkm-investments] couvre : mesures de performance, alpha et M² ; en anglais, ouvrage non ouvert.
- [cfa-programme] couvre : rendements pondérés et ratios ; en anglais.
- [python-tutoriel-fr] couvre : les boucles et les dictionnaires des programmes.
:::
