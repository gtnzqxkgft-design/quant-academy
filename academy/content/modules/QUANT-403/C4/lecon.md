## Le prix de la hâte {#S1}

:::presentation
Sur quelques jours, une hausse ou une baisse sans nouvelle est souvent rendue en partie. C'est l'inverse du momentum, et les deux coexistent, car ils n'ont pas la même durée. On apprend ici à chiffrer ce retour, à compter ses frais, et à ne pas le voir là où il n'y a que du hasard.
:::

:::objectifs
- Prévoir un écart avec un modèle AR(1).
- Calculer une demi-vie.
- Choisir un seuil d'entrée qui paie les frais.
- Distinguer un vrai retour d'une marche au hasard.
:::

## Prévoir le retour {#S2}

:::definition id=def-retour titre="Retour à la moyenne"
$x_{t+1} - \mu = \varphi (x_t - \mu) + \varepsilon_{t+1}$, avec $0 < \varphi < 1$. Chaque jour, l'écart garde en moyenne une part $\varphi$ de sa taille.
:::

:::propriete id=prop-prevision titre="Prévision à k jours"
$$E_t[x_{t+k}] = \mu + \varphi^k (x_t - \mu)$$
:::

:::demonstration de=prop-prevision
Pour $k = 1$, c'est la définition : le hasard $\varepsilon$ vaut zéro en moyenne. Si la formule est vraie pour $k$, l'écart attendu au jour $k + 1$ vaut $\varphi$ fois celui du jour $k$, donc $\varphi^{k+1} (x_t - \mu)$.
:::

:::point id=P1 type=nombre reponse="13" unite=€
Moyenne : 10 €. Prix du jour : 16 €. $\varphi = 0{,}5$. Prix attendu demain, en € ?
:::

## La vitesse du retour {#S3}

:::definition id=def-demivie titre="Demi-vie"
Le temps nécessaire pour que l'écart attendu soit divisé par deux :

$$h = \frac{\ln 0{,}5}{\ln \varphi}$$
:::

:::point id=P2 type=nombre reponse="2"
Demi-vie : 3 jours. Écart : 8. Écart attendu dans 6 jours ?
:::

## Entrer et sortir {#S4}

:::methode titre="Écrire la règle avant d'entrer"
1. Écart minimal : la part capturée doit dépasser les frais.
2. Sortie normale : près de la moyenne.
3. Limite de perte : le modèle est peut-être cassé.
4. Délai maximal : quelques demi-vies.
:::

:::point id=P3 type=nombre reponse="1,1" unite=€
Écart : 3 €. Part capturée : 50 %. Frais : 0,40 €. Gain net attendu, en € ?
:::

## Vrai retour, ou hasard ? {#S5}

On mesure $\varphi$ par la covariance entre un jour et le suivant, divisée par la variance.

:::attention
Même une marche au hasard donne un $\varphi$ mesuré sous 1. C'est pourquoi le test de racine unitaire exige un seuil plus sévère que 1,96 : environ 2,9 quand la moyenne est estimée.
:::

Autre fausse piste : les derniers prix d'un titre peu échangé alternent entre le prix d'achat et le prix de vente. Ce retour-là ne se capture pas, c'est lui que l'on paie.

:::point id=P4 type=nombre reponse="0,9"
Variance de l'écart : 2. Covariance avec la veille : 1,8. $\varphi$ mesuré ?
:::

## Comme en entretien {#S6}

Des marches au hasard, sans aucun retour. Que mesure-t-on ?

```python
import numpy as np
g = np.random.default_rng(3)
def phi(x):
    e = x - x.mean()
    a, b = e[:-1], e[1:]
    return (a @ b) / (a @ a)
for n in (60, 250, 2500):
    t = []
    for i in range(1000):
        x = g.normal(0, 1, n).cumsum()
        t.append(phi(x))
    f = float(np.mean(t))
    h = np.log(0.5) / np.log(f)
    print(n, 'jours : phi', round(f, 3),
          ', demi-vie', round(float(h)))
```

Sur 60 jours, le hasard pur imite un retour dont la demi-vie serait de sept jours environ. Sur 250 jours, la demi-vie apparente dépasse un mois. Elle grandit avec la durée regardée : c'est à cela qu'on reconnaît un faux retour.

:::exemple titre="« J'ai trouvé une demi-vie de 6 jours »"
Un collègue a mesuré $\varphi = 0{,}89$ sur 50 jours, pour un écart type de 1,20 €. L'aller-retour coûte 0,70 €. Il entre à 1 écart type et sort après une demi-vie.

--- solution ---

Le gain attendu est la moitié de 1,20 €, soit 0,60 € : moins que les frais. Même si le retour était réel, la règle perdrait de l'argent. Et 50 jours ne prouvent rien : une marche au hasard donnerait à peu près la même mesure. Je demanderais plusieurs années de données et un seuil d'entrée d'au moins 2 écarts types.
:::

## Récapitulatif {#S7}

:::resume
- Écart de demain = $\varphi$ × écart du jour, en moyenne.
- Demi-vie : $\ln 0{,}5 \div \ln \varphi$.
- L'écart d'entrée doit payer les frais.
- Trois sorties écrites d'avance : retour, limite, délai.
- Peu de jours : le hasard ressemble à un retour.
:::

:::references
- [mit-18-s096] couvre : les séries temporelles et le modèle AR(1) ; en anglais, cours avancé.
- [bkm-investments] couvre : les retournements à court et à long terme ; en anglais, ouvrage non ouvert.
- [numpy-debutants] couvre : les tableaux du programme ; en anglais.
- [python-tutoriel-fr] couvre : les boucles et les fonctions utilisées ici.
:::
