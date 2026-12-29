## Plier jusqu'à la Lune {#S1}

:::presentation
Avec `for`, tu savais combien de tours faire. Souvent, tu ne le sais pas : tu attends que quelque chose arrive. La boucle `while` recommence **tant que** c'est nécessaire. En échange, c'est à toi de garantir qu'elle s'arrêtera.
:::

:::objectifs
- Écrire une boucle `while` et justifier son arrêt.
- Trouver le premier moment où une condition devient vraie.
- Choisir entre `for` et `while`.
- Combiner deux conditions d'arrêt.
:::

## Encore un tour ? {#S2}

:::definition id=def-while titre="La boucle while"
`while condition:` lit la condition. Si elle est vraie, le bloc décalé est exécuté, puis la condition est relue. Si elle est fausse, on passe à la suite du programme. Le bloc peut donc n'être jamais exécuté.
:::

:::python
```python
n = 100
while n > 20:
    print(n)
    n = n // 2
print('fin', n)
```
```sortie
100
50
25
fin 12
```
:::

:::point id=P1 type=nombre reponse="3"
`x` part de 1. Tant que `x < 10`, on lui ajoute 3. Combien de tours ?
:::

## La boucle qui ne finit pas {#S3}

:::propriete id=met-arret titre="Prouver qu'une boucle s'arrête"
Trouve une quantité qui avance à **chaque** tour vers la limite, d'un pas qui ne devient pas de plus en plus petit. Vérifie qu'elle ne peut pas sauter par-dessus la condition. Alors la boucle s'arrête.
:::

:::attention
Avec des nombres à virgule, n'écris jamais `while x != 1.0`. Les arrondis peuvent faire manquer la valeur exacte. Écris `while x < 1.0`.
:::

:::point id=P2 type=nombre reponse="-4"
`x` part de 20. Tant que `x > 0`, on lui retire 6. Que vaut `x` à la fin ?
:::

## Le premier moment {#S4}

:::methode titre="Chercher le premier moment"
1. Prépare la quantité, et un compteur à 0.
2. Écris la condition pour **continuer** : le but n'est pas encore atteint.
3. Dans le bloc : fais évoluer la quantité, puis ajoute 1 au compteur.
4. Après la boucle, affiche le compteur.
:::

:::python
```python
but = 384400000000
e = 0.1
n = 0
while e < but:
    e = e * 2
    n = n + 1
print(n)
```
```sortie
42
```
:::

Le but est la distance moyenne de la Terre à la Lune, 384 400 km, écrite en millimètres.

:::point id=P3 type=nombre reponse="64"
`x` part de 1. Tant que `x < 50`, on le double. Que vaut `x` à la fin ?
:::

## for ou while ? {#S5}

:::propriete id=prop-for-while titre="Traduire for en while"
`for i in range(a, b, p):` fait la même chose que trois lignes : `i = a` avant la boucle, `while i < b:` comme condition, et `i = i + p` à la fin du bloc, si le pas `p` est positif.
:::

:::demonstration de=prop-for-while
Les deux programmes donnent à `i` les valeurs `a`, `a + p`, `a + 2p`, et ainsi de suite, et s'arrêtent à la première qui atteint ou dépasse `b`. Attention : avec `continue`, la dernière ligne serait sautée dans la version `while`.
:::

:::point id=P4 type=nombre reponse="20"
`for i in range(4, 20, 4):` se réécrit avec `while i < b:`. Que vaut `b` ?
:::

## Défaire un nombre {#S6}

:::methode titre="Lire les chiffres d'un entier"
1. `n % 10` donne le dernier chiffre.
2. `n // 10` enlève ce chiffre.
3. Recommence tant que `n > 0`.
:::

:::point id=P5 type=nombre reponse="58"
Que vaut `583 // 10` ?
:::

## Deux raisons de s'arrêter {#S7}

:::methode titre="Deux conditions d'arrêt"
1. Écris les deux raisons de s'arrêter.
2. Prends le contraire de chacune.
3. Relie-les par `and`.
:::

« S'arrêter si le but est atteint **ou** si le temps est écoulé » devient « continuer tant que le but n'est pas atteint **et** qu'il reste du temps ».

:::point id=P6 type=nombre reponse="8"
`x` vaut 1 et `k` vaut 0. Tant que `x < 100 and k < 3`, on double `x` et on ajoute 1 à `k`. Que vaut `x` à la fin ?
:::

## Comme un quant {#S8}

:::exemple titre="Rembourser un prêt"
Tu dois 1 000 € (exemple fictif). Chaque mois, la dette grossit de 1 %, puis tu verses 200 €. Combien de mois ? Et pourquoi la boucle s'arrête-t-elle ?

--- solution ---

1. `d = 1000`, `m = 0`, puis `while d > 0:`.
2. Dans le bloc : `d = d * 1.01 - 200`, puis `m = m + 1`.
3. Les intérêts valent 10 € au plus, et tu verses 200 € : la dette baisse d'au moins 190 € par mois. La boucle s'arrête donc.
4. On trouve 6 mois. Le dernier versement est plus petit que les autres.
:::

**Ton tour.** Garde ce programme, et remplace 200 par 10. Que se passe-t-il ? Ajoute ensuite une limite de 600 mois.

## Récapitulatif {#S9}

:::resume
- `while` : tant que la condition est vraie.
- La condition est lue avant chaque tour.
- Quelque chose doit avancer vers l'arrêt.
- Nombre de tours connu : `for`. Sinon : `while`.
- S'arrêter sur « ou », c'est continuer sur `and`.
:::

:::references
- [mit-6-0001] couvre : les boucles `while` et leur arrêt ; en anglais.
- [python-tutoriel-fr] couvre : premiers pas avec `while`, puis `break` et `continue`, en français.
:::
