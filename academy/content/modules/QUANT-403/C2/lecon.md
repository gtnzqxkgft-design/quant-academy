## Les gagnantes d'hier {#S1}

:::presentation
Acheter les actions qui ont le plus monté, vendre celles qui ont le plus baissé : l'idée paraît naïve. C'est pourtant l'une des régularités les plus étudiées en finance. On apprend ici à la construire proprement, à compter ses frais, et à voir le pari caché sur le marché.
:::

:::objectifs
- Former les deux groupes sans utiliser le futur.
- Gérer des portefeuilles décalés.
- Passer du gain brut au gain net.
- Mesurer et retirer l'exposition au marché.
:::

## Classer sans tricher {#S2}

:::definition id=def-momentum titre="Momentum transversal"
1. **Formation** : rendement de chaque action sur les derniers mois, le plus récent exclu.
2. **Classement** : on achète le haut, on vend le bas, à montants égaux.
3. **Détention** : on garde un à douze mois.

« Transversal » : on compare les actions entre elles, à une même date.
:::

Jegadeesh et Titman (1993) trouvent que le premier groupe devance le second pour des détentions de 3 à 12 mois, sur des actions américaines. C'est un résultat passé, à vérifier sur d'autres périodes.

:::point id=P1 type=nombre reponse="-2" unite=%
Gagnantes : +1 %. Perdantes : +3 %. Gain de la stratégie ce mois-ci, en % ?
:::

## Garder plusieurs mois {#S3}

:::definition id=def-decales titre="Portefeuilles décalés"
Pour une détention de $K$ mois, on tient $K$ portefeuilles formés à un mois d'écart, chacun avec $1/K$ du capital. Le gain du mois est la moyenne de leurs gains. Chaque mois, on remplace le plus ancien.
:::

:::point id=P2 type=nombre reponse="20" unite=%
Détention : cinq mois. Part du capital renouvelée chaque mois, en % ?
:::

## Payer la rotation {#S4}

:::definition id=def-rotation titre="Rotation et gain net"
Rotation : somme des achats et des ventes du mois, rapportée au capital. Avec un coût $c$ par montant échangé :

$$\text{gain net} = \text{gain brut} - \text{rotation} \times c$$
:::

:::attention
Il faut encore ajouter le coût d'emprunt des actions vendues, et l'effet de tes propres ordres sur les prix. Les plus gros gains sur le papier viennent souvent des titres les plus chers à échanger.
:::

:::point id=P3 type=nombre reponse="0,5" unite=%
Gain brut : 0,8 % par mois. Rotation : 150 %. Frais : 0,2 %. Gain net, en % ?
:::

## Ce qui se cache derrière {#S5}

:::propriete id=prop-beta titre="Bêta de la stratégie"
Si les gagnantes ont un bêta $\beta_G$ et les perdantes $\beta_P$, la stratégie a un bêta $\beta_G - \beta_P$.
:::

:::demonstration de=prop-beta
Son rendement est $r_G - r_P$. La covariance avec le marché est linéaire : $\mathrm{Cov}(r_G - r_P, r_M) = \mathrm{Cov}(r_G, r_M) - \mathrm{Cov}(r_P, r_M)$. On divise par $\mathrm{Var}(r_M)$.
:::

Après une hausse du marché, les gagnantes sont surtout des actions sensibles : le bêta est positif. Après une chute, c'est l'inverse, et un rebond fait très mal. Le chapitre 5 y revient.

:::point id=P4 type=nombre reponse="0,4"
Bêta des gagnantes : 1,2. Des perdantes : 0,8. Bêta de la stratégie ?
:::

## Comme en entretien {#S6}

Un marché simulé où chaque action a une petite tendance qui change lentement :

```python
import numpy as np
g = np.random.default_rng(1)
T, N = 240, 300
m = np.zeros((T, N))
for t in range(1, T):
    m[t] = 0.9 * m[t - 1]
    m[t] += g.normal(0, 0.5, N)
r = m + g.normal(0, 9, (T, N))
w = []
for t in range(12, T):
    f = r[t - 12:t - 1].sum(0)
    o = np.argsort(f)
    h = r[t, o[-30:]].mean()
    b = r[t, o[:30]].mean()
    w.append(h - b)
w = np.array(w)
e = w.std() / len(w) ** 0.5
print('gain moyen :',
      round(float(w.mean()), 2))
print('t =', round(float(w.mean() / e), 1))
print('part de mois perdants :',
      round(float((w < 0).mean()), 2))
```

La tendance est invisible sur une action seule : son bruit est huit fois plus grand. Sur 60 actions et 228 mois, elle apparaît nettement. Et pourtant, près de quatre mois sur dix sont perdants.

:::exemple titre="« Que vaut ce backtest ? »"
Momentum sur 500 actions, 1,1 % brut par mois, rotation 180 %, frais 0,25 %. Bêta moyen 0,3 ; le marché a pris 0,8 % par mois.

--- solution ---

Frais : $1{,}8 \times 0{,}25 = 0{,}45$ %. Net : 0,65 %. Part du marché : $0{,}3 \times 0{,}8 = 0{,}24$ %. Il reste 0,41 % par mois, un peu plus du tiers du chiffre annoncé. Je demanderais ensuite la perte la plus forte, et le résultat sur les années après 1993.
:::

## Récapitulatif {#S7}

:::resume
- Formation sans le dernier mois, puis classement.
- Des portefeuilles décalés pour garder plusieurs mois.
- Gain net = brut − rotation × coût.
- Le bêta de la stratégie dépend du passé du marché.
- Un résultat publié se vérifie sur les années suivantes.
:::

:::references
- [jegadeesh-titman-1993] couvre : le momentum sur actions ; en anglais, article non ouvert.
- [bkm-investments] couvre : les anomalies, dont le momentum et le retournement ; en anglais, ouvrage non ouvert.
- [mit-18-s096] couvre : les séries temporelles et les facteurs ; en anglais, cours avancé.
- [numpy-debutants] couvre : les tableaux du programme ; en anglais.
:::
