## Le rétroviseur {#S1}

:::presentation
Un régime change, et tes indicateurs mettent des semaines à s'en apercevoir. Tu apprends à calculer ce retard, à le mettre en balance avec les fausses alertes, puis à utiliser deux outils plus fins : la somme cumulée et le test de Chow.
:::

:::objectifs
- Calculer une moyenne glissante et son retard après un saut.
- Choisir une fenêtre selon le coût du retard et des fausses alertes.
- Surveiller une série avec une somme cumulée.
- Tester une date de rupture, et dire quand le test ne vaut rien.
:::

## La fenêtre qui glisse {#S2}

:::definition id=def-fenetre titre="Moyenne glissante"
La moyenne des $n$ derniers jours, recalculée chaque jour. Après un saut de $a$ à $b$, il y a $k$ jours, elle vaut $a + \frac{k}{n}(b - a)$ tant que $k$ ne dépasse pas $n$.
:::

:::point id=P1 type=nombre reponse="14"
Quatre derniers jours : 12, 12, 12, 20. Moyenne ?
:::

## Vite, ou sûr ? {#S3}

:::propriete id=prop-retard titre="Retard d'une fenêtre"
Après un saut de $a$ à $b$, la moyenne sur $n$ jours atteint la ligne $h$ au bout de $n \times \frac{h - a}{b - a}$ jours.
:::

:::demonstration de=prop-retard
Après $k$ jours, la fenêtre contient $k$ jours à $b$ et $n - k$ jours à $a$. Sa moyenne vaut donc $a + \frac{k}{n}(b - a)$. On veut qu'elle vaille $h$ : il faut $\frac{k}{n}(b - a) = h - a$, d'où $k = n \times \frac{h - a}{b - a}$. Doubler la fenêtre double le retard.
:::

Une tempête fabriquée commence au jour 200. Trois fenêtres la cherchent :

:::python
```python
import numpy as np

g = np.random.default_rng(8)
s = [0.6] * 200 + [1.8] * 200
r = g.normal(0, s)
for n in [10, 20, 60]:
    v = []
    for i in range(n, 400):
        v.append(16 * r[i-n:i].std())
    v = np.array(v)
    calme = v[:200 - n]
    agite = v[200 - n:]
    print('fenêtre', n)
    print('  fausses', (calme > 13).sum())
    print('  retard ', np.argmax(agite > 13))
```
:::

La fenêtre de 10 jours réagit en un jour, mais sonne 7 fois pour rien. Celle de 60 jours ne sonne jamais pour rien, et réagit en 5 jours. Celle de 20 est entre les deux.

Le retard est plus court que celui d'une simple moyenne. L'écart type met les mouvements au carré : quelques gros jours y pèsent très lourd. Essaie la graine 9 : la tempête commence doucement, et tout le monde est en retard.

:::point id=P2 type=nombre reponse="5"
Saut de 10 à 30. Fenêtre de 20 jours. Ligne à 15. Retard, en jours ?
:::

## Le seau {#S4}

:::definition id=def-cumul titre="Somme cumulée"
Chaque jour, on ajoute au total l'écart à la normale, moins une tolérance. Le total ne descend jamais sous zéro. L'alarme sonne quand il dépasse un niveau fixé d'avance. En anglais : CUSUM.
:::

:::definition id=def-surveiller titre="Surveiller une stratégie"
1. Mesurer sa moyenne et son écart type en temps normal.
2. Fixer la tolérance et le niveau d'alarme.
3. Remplir le seau chaque soir.
4. S'il déborde, chercher depuis quand.
5. Décider : réduire, arrêter ou garder.
:::

:::point id=P3 type=nombre reponse="5"
Seau à 2, écart du jour 4, tolérance 1. Nouveau niveau ?
:::

## Une moyenne, ou deux ? {#S5}

:::definition id=def-chow titre="Test de Chow"
On compare l'erreur $R$ d'un modèle unique à l'erreur $U$ de deux modèles, avant et après une date choisie d'avance. Avec $p$ nombres estimés par période et $n$ jours, le score vaut $\frac{(R - U) \div p}{U \div (n - 2p)}$.
:::

Avec une simple moyenne, $p = 1$. Avec une droite de régression, $p = 2$.

:::attention
Le test demande une date connue avant de regarder les données, et la même agitation des deux côtés. S'il manque l'une des deux, le seuil de la table ne vaut plus.
:::

:::point id=P4 type=nombre reponse="10"
42 jours. Erreur avec une moyenne : 25. Avec deux : 20. Score de Chow ?
:::

## Comme un quant {#S6}

:::exemple titre="« Votre indicateur a vu venir la crise ? »"
Un recruteur montre un graphique où l'alarme sonne la veille de la chute.

--- solution ---

Je demande trois choses. Le calcul utilise-t-il seulement les jours passés ? Combien de fois l'alarme a-t-elle sonné pour rien ? Le réglage a-t-il été choisi avant, ou après avoir vu cette crise ? Un indicateur qui voit venir toutes les crises du passé a souvent été réglé sur elles.
:::

## Récapitulatif {#S7}

:::resume
- Une fenêtre glissante transforme un saut en pente.
- Retard et fausses alertes : on échange l'un contre l'autre.
- La somme cumulée repère les petits écarts qui durent.
- Chow : date fixée d'avance, même agitation des deux côtés.
:::

:::references
- [pandas-10-minutes] couvre : opérations de base de pandas ; en anglais.
- [numpy-debutants] couvre : tableaux et tirages utilisés dans le programme ; en anglais.
:::
