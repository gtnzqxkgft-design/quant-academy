## Une action, deux époques {#S1}

:::presentation
Un bêta calculé sur dix ans mélange plusieurs vies de l'entreprise. Tu vas le suivre mois après mois, choisir la bonne fenêtre, et voir ce qu'une erreur coûte à celui qui se protège.
:::

:::objectifs
- Calculer un bêta sur une fenêtre glissante et le tracer.
- Choisir une largeur en connaissant ses défauts.
- Dire si deux périodes diffèrent vraiment.
- Mesurer ce qu'un bêta instable coûte à une couverture.
:::

:::attention
Toutes les séries de ce chapitre sont inventées.
:::

## Faire glisser la fenêtre {#S2}

:::definition id=def-glissant titre="Bêta glissant"
On choisit une largeur $n$. À chaque date, on calcule le bêta sur les $n$ derniers rendements. Avec $N$ rendements, on obtient $N - n + 1$ bêtas.
:::

:::python
```python
import random
import pandas as pd
import matplotlib.pyplot as plt

g = random.Random(4)
m = [g.gauss(0.5, 4)
     for _ in range(120)]
a = [(0.7 if i < 60 else 1.5) * x
     + g.gauss(0, 3)
     for i, x in enumerate(m)]
a, m = pd.Series(a), pd.Series(m)

for n in 12, 48:
    c = a.rolling(n).cov(m)
    b = c / m.rolling(n).var()
    b = b.dropna()
    plt.plot(b.index, b, label=str(n))
plt.legend()
plt.xlabel('mois')
plt.ylabel('bêta')
plt.show()
```
:::

Le vrai bêta passe de 0,7 à 1,5 au mois 60. La fenêtre de 12 mois le voit vite et tremble. Celle de 48 mois monte lentement. Change la graine 4 et relance.

:::point id=P1 type=nombre reponse="13"
24 mois de rendements, fenêtre de 12 mois. Combien de bêtas ?
:::

## Courte ou longue ? {#S3}

:::propriete id=prop-largeur titre="Ce que coûte chaque largeur"
Quand le bêta ne change pas, l'erreur type du bêta mesuré diminue à peu près comme $\dfrac{1}{\sqrt{n}}$. Quand il saute d'un coup, une fenêtre de $n$ mois met $n$ mois à oublier l'ancien.
:::

| Fenêtre | Qualité | Défaut |
|---|---|---|
| courte | voit vite un changement | tremble |
| longue | calme et précise | retarde |

:::point id=P2 type=nombre reponse="0.15"
Erreur type : 0,3 avec 12 mois. Avec 48 mois ?
:::

## Avant et après {#S4}

:::methode titre="Comparer deux périodes"
1. Choisis la date avec un événement connu, avant de regarder les bêtas.
2. Calcule un bêta et une erreur type de chaque côté.
3. Combine les erreurs : racine de la somme des carrés.
4. Divise la différence par cette erreur. Au-delà de 2 environ, le changement devient crédible.
:::

:::point id=P3 type=nombre reponse="3"
Différence de bêtas : 0,6. Erreur type de cette différence : 0,2. À combien d'erreurs types de zéro ?
:::

## Ce que cela coûte {#S5}

:::definition id=def-reste titre="Exposition restante"
Un portefeuille de montant $M$, couvert avec un bêta $b$ alors que le vrai vaut $\beta$, garde une exposition $M (\beta - b)$ à l'indice.
:::

:::exemple titre="Une couverture en retard"
600 k€ d'actions, couverts à 1. Le vrai bêta vaut 1,3. L'indice perd 10 %.

--- solution ---

Exposition restante : $600 \times 0{,}3 = 180$ k€. Perte : 10 % de 180, soit 18 k€. Sans aucune couverture, elle aurait été de 78 k€.
:::

:::point id=P4 type=nombre reponse="60" unite=k€
300 k€ d'actions, couverts à 1. Le vrai bêta vaut 1,2. Exposition restante, en k€ ?
:::

## Comme un quant {#S6}

:::exemple titre="« Quelle fenêtre utilisez-vous pour vos bêtas ? »"
Une question d'entretien.

--- solution ---

Deux fenêtres, une courte et une longue, choisies d'avance. Si elles sont d'accord, je garde la longue, plus précise. Si elles s'écartent, je cherche ce qui a changé : dettes, activité, crise. Je rapproche un peu le résultat de 1. Et je vérifie la couverture sur les mois suivants, jamais sur ceux du calcul.
:::

## Récapitulatif {#S7}

:::resume
- Bêta glissant : un bêta par fenêtre, $N - n + 1$ en tout.
- Courte, elle tremble ; longue, elle retarde.
- Une différence se juge en erreurs types.
- Erreur de bêta × montant = exposition restante.
:::

:::references
- [bkm-investments] couvre : bêtas estimés et leur évolution ; ouvrage non ouvert.
- [pandas-10-minutes] couvre : séries et calculs sur tableaux ; en anglais.
- [matplotlib-debut] couvre : tracer deux courbes et leur légende ; en anglais.
:::
