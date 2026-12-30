## Le temps d'un déjeuner {#S1}

:::presentation
Dernier projet : un robot d'entraînement qui passe des ordres simulés. Tu lui apprends à lire un carnet, à découper ses ordres, à respecter des limites et à tenir ses comptes. Le signal vient des projets précédents.
:::

:::objectifs
- Lire un carnet d'ordres et calculer l'écart.
- Calculer le prix moyen d'un gros ordre, et le découper.
- Imposer des limites de taille et de perte.
- Tenir un journal et le rapprocher des comptes du courtier.
:::

:::attention
Tout est simulé, avec des nombres inventés. N'utilise jamais ce robot avec de l'argent réel : il lui manque des mois de tests, et des règles que ton courtier impose.
:::

## Le carnet d'ordres {#S2}

:::definition id=def-carnet titre="Carnet d'ordres"
La liste des offres en attente. D'un côté les acheteurs, du plus offrant au moins offrant. De l'autre les vendeurs, du moins cher au plus cher. L'écart entre les deux premiers s'appelle le spread.
:::

:::point id=P1 type=nombre reponse="0.2" unite=€
Acheteur le plus offrant : 24,90 €. Vendeur le moins cher : 25,10 €. Écart, en € ?
:::

## Acheter sans se trahir {#S3}

:::definition id=def-impact titre="Impact"
La hausse du prix moyen provoquée par ton propre achat, quand il dépasse la quantité disponible au premier prix. Pour une vente, c'est une baisse.
:::

:::methode titre="Étaler un ordre"
1. Mesure le volume échangé d'habitude.
2. Choisis une petite part de ce volume.
3. Découpe l'ordre en tranches de cette taille.
4. Compare le prix obtenu au prix du départ.
:::

:::point id=P2 type=nombre reponse="30.2" unite=€
Vendeurs : 100 actions à 30 €, puis 500 à 30,40 €. Tu en achètes 200. Prix moyen, en € ?
:::

## Des freins d'abord {#S4}

:::definition id=def-limites titre="Trois limites au minimum"
- Une taille maximale par titre.
- Une perte maximale par jour, qui arrête tout.
- Un nombre maximal d'ordres par minute.
:::

:::point id=P3 type=nombre reponse="150"
Maximum : 400 actions. Tu en détiens 250. Le signal en demande 200. Combien le robot peut-il en acheter ?
:::

## Ce qui s'est vraiment passé {#S5}

:::definition id=def-tour titre="Un tour de robot"
1. Comparer ses comptes à ceux du courtier.
2. Recevoir les prix.
3. Calculer la position voulue.
4. Passer par les limites.
5. Envoyer.
6. Noter la réponse.
:::

Le robot assemblé, sur 300 prix fabriqués :

:::python
```python
import numpy as np

g = np.random.default_rng(1)
r = g.normal(0, 0.004, 300)
p = 50 * np.cumprod(1 + r)
MAXI, TRANCHE, STOP = 150, 25, 300
cash, n, journal = 10000.0, 0, []
for i in range(20, 300):
    v = cash + n * p[i]
    if v <= 10000 - STOP:
        journal.append([i, 'arrêt', n])
        break
    m = p[i - 20:i].mean()
    but = MAXI if p[i] > m else 0
    q = max(-TRANCHE, but - n)
    q = min(TRANCHE, q)
    if q != 0:
        prix = p[i] + 0.02 * np.sign(q)
        cash = cash - q * prix - 1
        n = n + q
        journal.append([i, q, n])
print('lignes  ', len(journal))
print('dernière', journal[-1])
print('valeur  ', round(cash + n * p[i]))
```
:::

Le robot s'arrête près de 9 700 €. Remplace `300` par `10**6` dans la ligne des limites : sans frein, il finit plus bas.

Essaie ensuite la graine 3. Cette fois, sans frein, il aurait tout regagné. Un frein ne rapporte pas toujours : il fixe d'avance ta pire journée. Remarque aussi que le robot arrêté garde ses actions. Faut-il les vendre ? Cette règle s'écrit avant, elle aussi.

:::point id=P4 type=nombre reponse="15"
Ton robot compte 80 actions, le courtier 95. Écart à expliquer, en actions ?
:::

## Comme un quant {#S6}

:::exemple titre="« Quelle est la première ligne que vous écrivez ? »"
Une question d'entretien sur les robots de trading.

--- solution ---

L'arrêt automatique. Avant tout signal, j'écris la perte maximale, la taille maximale et le nombre d'ordres maximal par minute. Je teste ces freins en envoyant exprès de mauvais ordres. Ensuite vient le rapprochement avec le courtier. Le signal arrive en dernier : c'est la partie la plus amusante, et la moins dangereuse à remplacer.
:::

## Récapitulatif {#S7}

:::resume
- On échange aux prix du carnet, pas au prix affiché.
- Un gros ordre se retourne contre toi : découpe.
- Limites fixées à froid, vérifiées avant chaque envoi.
- Le courtier a raison : rapproche tes comptes chaque jour.
:::

:::references
- [numpy-debutants] couvre : tableaux et tirages utilisés par le robot ; en anglais.
- [lo-2002] couvre : mesure du résultat ajusté du risque ; en anglais, article non ouvert.
:::
