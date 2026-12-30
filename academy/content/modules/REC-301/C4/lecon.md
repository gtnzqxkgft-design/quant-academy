## « Fais-moi un marché » {#S1}

:::presentation
On te demande deux prix sur une quantité que personne ne connaît : un prix où tu achètes, un prix où tu vends. Puis on échange avec toi, encore et encore. Ce jeu montre en cinq minutes comment tu estimes, comment tu apprends et comment tu gères le risque.
:::

:::objectifs
- Donner un prix d'achat et un prix de vente, et justifier l'écart.
- Réviser ton estimation après chaque échange.
- Décaler tes prix pour réduire ton stock.
- Calculer ton résultat à tout moment.
:::

## Deux prix, pas un {#S2}

:::definition id=def-cotation titre="Cotation"
Une cotation donne un prix d'achat et un prix de vente autour d'une estimation. La différence entre les deux est l'écart.
:::

:::point id=P1 type=nombre reponse="50"
Tu achètes à 47 et tu vends à 53. Quelle est ton estimation, si elle est au milieu ?
:::

## Il en sait plus que toi {#S3}

:::propriete id=prop-adverse titre="L'écart qui vient des clients informés"
La valeur est $m + d$ ou $m - d$, à égalité. Une part $i$ des clients connaît la valeur, les autres achètent ou vendent au hasard. Le prix de vente qui ne fait ni gagner ni perdre en moyenne est $m + id$.
:::

:::demonstration de=prop-adverse
Quand la valeur est haute, un client achète avec la probabilité $i + \frac{1 - i}{2} = \frac{1 + i}{2}$. Quand elle est basse, seuls les clients au hasard achètent : $\frac{1 - i}{2}$. Les deux valeurs sont à égalité, et ces deux nombres ont pour somme 1. Sachant qu'on t'achète, la valeur est donc haute avec la probabilité $\frac{1 + i}{2}$. La moyenne vaut $\frac{1 + i}{2}(m + d) + \frac{1 - i}{2}(m - d) = m + id$.
:::

Faut-il coter serré ou large ? Mille cinq cents clients, dont 30 % savent. Plus l'écart est grand, plus les autres hésitent :

:::python
```python
import random

def essai(e):
    h = random.Random(1)
    g, n = 0, 0
    for i in range(1500):
        v = h.gauss(100, 10)
        if h.random() < 0.3:
            if abs(v - 100) < e:
                continue
            s = 1 if v > 100 else -1
        else:
            if h.random() < e / 20:
                continue
            s = h.choice([1, -1])
        n = n + 1
        g = g + e - s * (v - 100)
    return n, g / 1500

for e in [1, 3, 6, 10, 15, 19]:
    n, g = essai(e)
    print('de chaque côté', e)
    print('  échanges', n,
          ' gain', round(g, 2))
```
:::

À 1 de chaque côté, tout le monde vient, et tu perds : ceux qui savent te vident les poches. À 19, presque personne ne vient. Le meilleur gain se trouve entre les deux, autour de 10 ici. Il n'existe pas de bon écart valable pour toujours : tout dépend de la part de clients qui savent et de l'incertitude sur la valeur.

:::point id=P2 type=nombre reponse="7.5"
Somme de deux dés. On te montre un 4. Nouvelle estimation ?
:::

## Trop dans les mains {#S4}

:::methode titre="Décaler sans élargir"
1. Compte ton stock, avec son signe.
2. Stock positif : baisse les deux prix. Stock négatif : monte-les.
3. Garde le même écart.
4. À ta limite, retire le prix qui ferait grossir ton stock.
:::

:::point id=P3 type=nombre reponse="36" unite=€
Tu détiens 12 unités. Le prix baisse de 3 €. Ta perte, en € ?
:::

## Tenir les comptes {#S5}

:::point id=P4 type=nombre reponse="-3"
Tu vends une fois à 8. La valeur finale est 11. Ton résultat, avec son signe ?
:::

## Comme en entretien {#S6}

:::definition id=def-gestes titre="Cinq gestes après un échange"
1. Noter l'échange et le nouveau stock.
2. Se demander ce que l'autre sait.
3. Revoir l'estimation.
4. Décaler les prix selon le stock.
5. Annoncer la nouvelle cotation.
:::

:::exemple titre="« J'achète à 8. Nouveau marché ? »"
Tu avais annoncé 6 et 8 sur la somme de deux dés.

--- solution ---

« Vous m'avez acheté à 8 sans hésiter. J'ai vendu une unité, mon stock est de moins un. Vous avez peut-être vu un dé élevé, donc je monte mon estimation vers 8. Mon nouveau marché : 7 et 9. » S'il achète encore à 9, tu montes de nouveau. Il n'y a pas de bonne réponse unique. Ce qui compte : bouger dans le bon sens, et dire pourquoi.
:::

## Récapitulatif {#S7}

:::resume
- Acheter en dessous, vendre au-dessus.
- L'écart te protège de ceux qui en savent plus.
- On t'achète : monte. On te vend : baisse.
- Résultat : l'argent, plus le stock à sa vraie valeur.
:::

:::references
- [jane-street-guide] couvre : jeu de cotation, écart et mise à jour ; guide non relu en détail, en anglais.
- [mit-6-041] couvre : révision d'une probabilité après une observation ; en anglais.
:::
