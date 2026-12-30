## Sans téléphone {#S1}

:::presentation
Combien d'accordeurs de piano dans une ville ? Comment trouver une bille trop lourde ? Ces questions n'attendent pas une réponse apprise. Elles montrent comment tu découpes un problème, comment tu doutes et comment tu parles pendant que tu cherches.
:::

:::objectifs
- Estimer une quantité inconnue avec trois ou quatre facteurs.
- Donner un intervalle, et vérifier que tu es honnête avec toi-même.
- Chercher ce que cache une énigme : des cas à compter, ou quelque chose qui ne change pas.
- Mener un problème à voix haute et te servir d'une piste.
:::

## Découper l'impossible {#S2}

:::methode titre="Une estimation en quatre gestes"
1. Découper en facteurs que tu peux imaginer.
2. Donner une valeur ronde à chacun, à voix haute.
3. Multiplier, puis arrondir le résultat.
4. Contrôler par un autre chemin.
:::

:::point id=P1 type=nombre reponse="60000"
Un salon de thé : 20 clients par heure, 10 heures par jour, 300 jours par an. Combien de clients par an ?
:::

## Un intervalle honnête {#S3}

:::definition id=def-milieu titre="Milieu en multiplication"
Le milieu en multiplication de $a$ et $b$ est $\sqrt{ab}$. Il contient $a$ autant de fois que $b$ le contient.
:::

Les erreurs s'additionnent-elles toujours ? Tirons chaque facteur au hasard dans son intervalle, dix mille fois :

:::python
```python
import math
import random

h = random.Random(1)
F = [[10, 40],    # clients par heure
     [8, 14],     # heures par jour
     [3, 12],     # euros par client
     [250, 350]]  # jours par an

def tirage(a, b):
    x = h.uniform(math.log(a),
                  math.log(b))
    return math.exp(x)

R = []
for i in range(10000):
    r = 1
    for a, b in F:
        r = r * tirage(a, b)
    R.append(r)
R.sort()
print('9 fois sur 10, entre')
print(round(R[500], -3))
print('et', round(R[9500], -3))
print('milieu', round(R[5000], -3))
```
:::

En prenant le pire partout, on irait de 60 000 € à plus de 2,3 millions. Au hasard, neuf fois sur dix, on reste entre 139 000 € et 1 026 000 €, autour de 377 000 €. Un facteur trop haut est souvent compensé par un autre trop bas. C'est pour cela que découper en trois ou quatre facteurs marche si bien.

:::point id=P2 type=nombre reponse="40"
Tu hésites entre 20 et 80. Ton milieu en multiplication ?
:::

## Démonter une énigme {#S4}

:::methode titre="Quatre portes d'entrée"
1. Essayer un tout petit cas.
2. Compter les réponses possibles.
3. Chercher ce qui ne change jamais.
4. Partir de la fin.
:::

:::point id=P3 type=nombre reponse="63"
Tournoi à élimination directe, 64 joueurs. Combien de matchs en tout ?
:::

## Penser à voix haute {#S5}

:::definition id=def-voix titre="Le fil d'un problème"
1. Reformuler la question.
2. Dire ses hypothèses.
3. Donner une première estimation.
4. Résoudre, étape par étape.
5. Contrôler sur un petit cas.
:::

:::point id=P4 type=nombre reponse="12"
45 minutes d'entretien, 9 minutes pour tes questions, 3 problèmes. Minutes par problème ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Combien de taxis dans cette ville ? »"
Tu n'en sais rien, et ce n'est pas grave.

--- solution ---

« Je pars des trajets. Je suppose 500 000 habitants, et un trajet en taxi par personne tous les 50 jours : 10 000 trajets par jour. Un taxi en fait peut-être 20 par jour. Cela donne 500 taxis. Le nombre dont je doute le plus, c'est un trajet tous les 50 jours : s'il était deux fois plus fréquent, on aurait mille taxis. Je dirais entre 250 et 1 000. » Tout est là : des facteurs, une réponse ronde, le point faible, un intervalle.
:::

:::attention
Entraîne-toi en t'enregistrant avec ton téléphone. On ne se rend pas compte de ses silences avant de les avoir entendus.
:::

## Récapitulatif {#S7}

:::resume
- Découper, arrondir, multiplier, contrôler autrement.
- Milieu en multiplication : $\sqrt{ab}$.
- Énigme : petit cas, réponses possibles, invariant.
- Parler, supposer à voix haute, accepter une piste.
:::

:::references
- [jane-street-guide] couvre : style des problèmes et attentes pendant l'échange ; guide non relu en détail, en anglais.
- [python-tutoriel-fr] couvre : boucles, tris et tirages utilisés dans le programme.
:::
