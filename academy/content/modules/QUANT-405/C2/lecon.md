## Un, ou deux et demi ? {#S1}

:::presentation
Tu as choisi une paire. Reste à savoir combien vendre de l'une pour chaque titre acheté de l'autre. Selon la façon de poser la question, les mêmes données donnent des réponses très différentes.
:::

:::objectifs
- Traduire un ratio en titres, puis en euros.
- Comprendre pourquoi les deux régressions ne donnent pas le même ratio.
- Calculer un ratio qui traite les deux actions à égalité.
- Vérifier que le ratio tient dans le temps.
:::

:::attention
Tous les prix de ce chapitre sont inventés.
:::

## Du ratio aux titres {#S2}

:::definition id=def-ratio titre="Ratio de couverture"
L'écart d'une paire s'écrit $e = A - h B$. Le **ratio** $h$ est le nombre de titres de B vendus pour chaque titre de A acheté. Avec $q$ titres de A, le gain vaut $q$ fois la variation de $e$.
:::

:::point id=P1 type=nombre reponse="300"
Écart : $A - 0{,}75 B$. Tu achètes 400 A. Combien de B vends-tu ?
:::

## Deux droites pour un nuage {#S3}

:::propriete id=prop-produit titre="Produit des deux pentes"
$h_{A \mid B} \times h_{B \mid A} = \rho^2$, où $\rho$ est la corrélation entre A et B.
:::

:::demonstration de=prop-produit
$h_{A \mid B} = \dfrac{\mathrm{Cov}(A, B)}{\mathrm{Var}(B)}$ et $h_{B \mid A} = \dfrac{\mathrm{Cov}(A, B)}{\mathrm{Var}(A)}$. Leur produit est $\dfrac{\mathrm{Cov}(A, B)^2}{\mathrm{Var}(A) \, \mathrm{Var}(B)}$, donc $\rho^2$. Comme $\rho^2 \leq 1$, le ratio direct ne dépasse jamais, en taille, le ratio retourné.
:::

:::python
```python
import random
import numpy as np

g = random.Random(5)
b = [50]
for _ in range(250):
    b.append(b[-1] + g.gauss(0, 1))
a = [2 * x + g.gauss(0, 6)
     for x in b]

c = np.cov(a, b)
h1 = c[0, 1] / c[1, 1]
h2 = c[0, 0] / c[0, 1]
d = c[0, 0] - c[1, 1]
r = np.sqrt(d**2 + 4 * c[0, 1]**2)
h = (d + r) / (2 * c[0, 1])
print('A sur B  ', round(h1, 2))
print('totaux   ', round(h, 2))
print('retourné ', round(h2, 2))
```
:::

Le vrai ratio vaut 2, et tout le bruit est sur A : la régression de A sur B est ici la plus proche. Remplace 6 par 1, puis relance : les trois ratios se rejoignent presque.

:::point id=P2 type=nombre reponse="0.6"
Pente de A sur B : 1,2. Pente de B sur A : 0,5. Corrélation au carré ?
:::

## À égalité {#S4}

:::definition id=def-totaux titre="Moindres carrés totaux"
On choisit la droite qui rend la plus petite possible la somme des carrés des distances **perpendiculaires**. Avec $D = \mathrm{Var}(A) - \mathrm{Var}(B)$ :
$$h = \frac{D + \sqrt{D^2 + 4 \, \mathrm{Cov}(A, B)^2}}{2 \, \mathrm{Cov}(A, B)}$$
:::

Cette droite dépend des unités. On travaille donc sur des prix mis à la même échelle, puis on revient aux titres.

:::point id=P3 type=nombre reponse="3"
$D = 8$, racine égale à 10, covariance 3. Ratio ?
:::

## Une promesse à vérifier {#S5}

:::propriete id=prop-erreur titre="Ce que coûte un mauvais ratio"
Avec $q$ titres de A, un ratio utilisé $h$ et un vrai ratio $v$, le résultat contient un terme $q (v - h)$ fois la variation de B, même quand l'écart $A - vB$ ne bouge pas.
:::

:::demonstration de=prop-erreur
Le gain vaut $q$ fois la variation de $A - hB$. On écrit $A - hB = (A - vB) + (v - h) B$. Le premier morceau est le vrai écart. Le second est un pari involontaire sur B.
:::

:::point id=P4 type=nombre reponse="300" unite=€
500 A couverts avec un ratio de 1, au lieu de 1,2. B monte de 3 €. Combien ce pari involontaire rapporte-t-il, en € ?
:::

## Comme un quant {#S6}

:::exemple titre="« Votre ratio est de 1,4. D'où vient-il ? »"
Une question d'entretien.

--- solution ---

Je l'ai estimé sur l'année qui précède la négociation. A sur B donne 1,3 ; B sur A, retourné, donne 1,5 : les deux sont proches, la paire est nette. Je l'ai suivi avec une fenêtre de trois mois, il est resté entre 1,3 et 1,5. Je le garde fixe pendant la négociation, et je sors s'il quitte cette zone.
:::

## Récapitulatif {#S7}

:::resume
- Ratio : titres de B vendus par titre de A acheté.
- Les deux pentes ont pour produit $\rho^2$.
- Moindres carrés totaux : A et B à égalité, après mise à l'échelle.
- Un ratio faux ajoute un pari sur B.
:::

:::references
- [gatev-2006] couvre : positions sur une paire de titres ; article non ouvert, en anglais.
- [mit-18-s096] couvre : régression et séries temporelles en finance ; en anglais.
- [pandas-10-minutes] couvre : séries et calculs glissants ; en anglais.
:::
