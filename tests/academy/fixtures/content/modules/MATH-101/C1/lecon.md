## Puissances d'exposant entier {#S1}

:::presentation
Une puissance écrit de façon compacte une multiplication répétée. En finance, c'est l'outil
de la capitalisation : un capital qui gagne $t$ par an pendant $n$ ans est multiplié par $(1+t)^n$.
:::

:::objectifs
- Calculer $a^n$ pour $n$ entier positif, nul ou négatif.
- Utiliser $a^m a^n = a^{m+n}$ et $(a^m)^n = a^{mn}$ sans les confondre.
:::

Multiplier plusieurs fois un nombre par lui-même revient à compter des facteurs. Toute la
leçon repose sur cette idée : les règles sur les exposants ne sont que des comptages.

:::definition id=def-puissance titre="Puissance d'exposant entier positif"
Pour un réel $a$ et un entier $n \geq 1$ : $a^n = \underbrace{a \times a \times \dots \times a}_{n \text{ facteurs}}$.
:::

:::propriete id=prop-produit titre="Produit de deux puissances"
Pour $a \neq 0$ et $m$, $n$ entiers positifs : $a^m \times a^n = a^{m+n}$.
:::

:::demonstration de=prop-produit
$a^m \times a^n$ est un produit de $m$ facteurs $a$ suivi de $n$ facteurs $a$.
Au total il y a $m+n$ facteurs égaux à $a$ : c'est $a^{m+n}$ par définition.
:::

:::point id=P1 type=nombre reponse="32"
Sans calculatrice : que vaut $2^2 \times 2^3$ ?
:::

:::exemple titre="Simplifier un quotient de puissances"
Simplifie $\dfrac{3^7 \times 3^2}{3^6}$ et donne le résultat sous forme d'un entier.

--- solution ---

Au numérateur : $3^7 \times 3^2 = 3^{9}$. Puis $\dfrac{3^9}{3^6} = 3^{9-6} = 3^3 = 27$.
:::

:::attention
$(a^3)^2 = a^6$ mais $a^3 \times a^2 = a^5$ : on multiplie les exposants dans le premier cas,
on les additionne dans le second.
:::

## Taux annuel moyen {#S2}

:::finance faits="spy_cagr_2015_2025_pct"
SPY (ETF sur le S&P 500, cours ajusté des dividendes) : 172,32 USD le 2015-12-31 et 680,06 USD
le 2025-12-31. Le taux annuel moyen $t$ vérifie $172{,}32 \times (1+t)^{10} = 680{,}06$, donc
$t = \left(\dfrac{680{,}06}{172{,}32}\right)^{1/10} - 1 \approx 14{,}72\,\%$.
Ce chiffre décrit le passé ; il ne dit rien du rendement futur.
:::

:::python
```python
v0, v1, n = 172.32, 680.06, 10
taux = (v1 / v0) ** (1 / n) - 1
print(round(taux * 100, 2))
```
```sortie
14.72
```
:::

:::point id=P2 type=texte reponse="capitalisation|capitalisation composée"
Comment appelle-t-on le mécanisme qui multiplie un capital par $(1+t)$ chaque année ?
:::

:::exemple
Un capital de 100 EUR placé à 10 % pendant 2 ans devient combien ?

--- solution ---

$100 \times 1{,}1^2 = 121$ EUR.
:::

:::resume
Une puissance compte des facteurs ; les règles sur les exposants en découlent.
:::

:::references
- [openstax-college-algebra] couvre : les rappels sur les exposants et les radicaux, en anglais ; à lire après ce chapitre, pas à sa place.
:::
