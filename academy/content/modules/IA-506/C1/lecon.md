## Une clé et un code {#S1}

:::presentation
Un modèle donne une note à un client, et quelqu'un demande : « À cause de quoi ? » Une réponse possible vient du partage d'un gain entre des équipiers. Tu apprends à faire ce partage à la main, à l'appliquer à un modèle, puis à voir ce qu'il devient quand deux variables racontent la même chose.
:::

:::objectifs
- Mesurer l'apport de quelqu'un dans un ordre donné.
- Calculer trois valeurs de Shapley à la main.
- Lire la part d'une variable, avec sa référence.
- Dire ce que devient le partage quand deux variables sont liées.
:::

## Ce que chacun ajoute {#S2}

:::definition id=def-apport titre="Valeur d'une équipe, apport"
On note $v(S)$ ce que rapporte l'équipe $S$. Une équipe s'appelle aussi une coalition. Quand le joueur $i$ rejoint $S$, son apport est ce qu'il ajoute : $v(S \text{ avec } i) - v(S)$.
:::

L'apport dépend de ceux qui sont déjà là. Une clé ne vaut rien sans le code, et tout avec lui. Un apport peut aussi être négatif, si le nouveau venu gêne les autres.

:::attention
Deux pertes mesurées séparément ne s'additionnent pas. Pour connaître l'apport de deux personnes ensemble, il faut mesurer l'équipe sans les deux.
:::

:::point id=P1 type=nombre reponse="30"
Ana seule rapporte 20. Ana et Bob rapportent 50 à deux. Bob arrive après Ana. Quel est son apport ?
:::

## La moyenne des ordres {#S3}

:::definition id=def-shapley titre="Valeur de Shapley"
La valeur de Shapley d'un joueur est la moyenne de ses apports sur tous les ordres d'arrivée, chaque ordre ayant le même poids.
:::

:::methode titre="Trois joueurs, à la main"
1. Pour un joueur, note quatre apports : en premier, juste après l'un, juste après l'autre, en dernier.
2. Compte deux fois le premier et le dernier, car chacun revient dans deux ordres.
3. Divise la somme par 6.
4. Vérifie que les trois parts s'additionnent jusqu'au total.
:::

:::propriete id=prop-somme titre="Rien ne se perd"
Les parts de tous les joueurs s'additionnent jusqu'à la valeur de l'équipe complète, moins celle de l'équipe vide.
:::

:::demonstration de=prop-somme
Prends un ordre : A, puis B, puis C. Les apports sont $v(A) - v(\text{vide})$, puis $v(AB) - v(A)$, puis $v(ABC) - v(AB)$. Dans la somme, $v(A)$ et $v(AB)$ apparaissent une fois avec un plus, une fois avec un moins. Il reste $v(ABC) - v(\text{vide})$. C'est vrai pour chaque ordre, donc aussi pour la moyenne des ordres. Le même effacement se produit avec davantage de joueurs.
:::

:::propriete id=prop-regles titre="Quatre règles, un seul partage"
La valeur de Shapley respecte quatre règles, et c'est le seul partage qui les respecte toutes.

1. **Total distribué** : les parts s'additionnent jusqu'à $v(\text{tous}) - v(\text{vide})$.
2. **Symétrie** : deux joueurs qui apportent la même chose à chaque équipe où aucun des deux n'est encore ont la même part.
3. **Joueur nul** : celui qui n'apporte rien à aucune équipe reçoit zéro.
4. **Additivité** : si l'on additionne les valeurs de deux jeux, les parts s'additionnent aussi.
:::

La première règle vient d'être démontrée. Les trois autres se lisent sur la définition. Deux joueurs symétriques échangent leurs apports quand on échange leurs places dans chaque ordre. La moyenne d'apports nuls est nulle. Et la moyenne d'une somme est la somme des moyennes. L'unicité est un théorème : on l'admet ici.

Dire que ce partage est « juste » veut donc dire « conforme à ces quatre règles », rien de plus. Leur choix se discute. L'additivité, par exemple, est commode pour calculer, mais elle est moins évidente que les autres comme idée de la justice.

:::attention
La part de quelqu'un n'est pas ce que l'on perd s'il part. La perte ne regarde que les ordres où il arrive le dernier.
:::

Le calcul exact coûte cher : avec $n$ variables, il y a $2^n$ équipes. À 30 variables, cela fait environ un milliard de réponses à demander au modèle. En pratique, on tire donc souvent quelques ordres au hasard, et on obtient une valeur approchée.

:::point id=P2 type=nombre reponse="20"
Ana seule rapporte 10. Bob seul rapporte 30. Ensemble, ils rapportent 60. Quelle est la part d'Ana ?
:::

## D'une équipe à un modèle {#S4}

:::definition id=def-absence titre="Une variable absente"
Pour expliquer la réponse donnée à un client, les joueurs sont ses variables. La valeur d'une équipe est ce que répond le modèle quand on ne lui montre que ces variables. Les autres sont cachées, et il faut choisir comment les remplacer. La réponse obtenue quand tout est caché s'appelle la réponse de référence : c'est la valeur de l'équipe vide.
:::

La référence dépend du remplacement choisi.

- **Un client de référence** : on prend ses valeurs. La référence est la réponse donnée à ce client.
- **Les valeurs de chaque client, tour à tour**, puis la moyenne des réponses : la référence est la réponse moyenne.
- **La valeur moyenne de chaque variable** : la référence est la réponse donnée à un client moyen, qui n'existe peut-être pas.

Les deux derniers choix donnent la même référence quand le modèle est une somme. Sinon, ils diffèrent en général. Prends un modèle qui calcule $x^2$, et deux clients, $x = 0$ et $x = 2$. La moyenne des réponses est $(0 + 4) / 2 = 2$. La réponse à la moyenne est $1^2 = 1$.

Les parts expliquent donc un écart : pourquoi cette note plutôt que la note de référence.

:::propriete id=prop-somme-ponderee titre="Quand le modèle est une somme"
Si la réponse est une somme de termes $w_i x_i$, et si une donnée cachée prend sa valeur moyenne $m_i$, la part de la variable $i$ vaut $w_i (x_i - m_i)$.
:::

:::demonstration de=prop-somme-ponderee
Découvrir la variable $i$ remplace $w_i m_i$ par $w_i x_i$ dans la somme. Les autres termes ne bougent pas, qu'ils soient déjà connus ou encore cachés. L'apport vaut donc $w_i x_i - w_i m_i$ dans chaque ordre. La moyenne de nombres égaux est ce nombre.
:::

Avec un produit de variables, l'apport change selon l'ordre : il faut vraiment faire la moyenne.

:::attention
Une part se lit avec sa référence. Le même revenu peut avoir une part positive face au client moyen, et négative face à un client accepté.
:::

:::point id=P3 type=nombre reponse="6"
Une note est une somme. Une variable y a le coefficient 3. Elle vaut 7 pour ce client, et 5 en moyenne. Une donnée cachée prend sa valeur moyenne. Quelle est la part de cette variable ?
:::

## Quand deux variables sont liées {#S5}

Pour cacher une variable, on peut puiser chez les autres clients de deux façons.

- **Au hasard, sans regarder le reste.** Une variable que le modèle ne lit pas reçoit zéro. Mais on interroge le modèle sur des cas impossibles, comme six pièces dans 20 m².
- **D'après les variables connues.** Les cas sont réalistes. Mais une variable que le modèle ne lit pas peut recevoir une part, parce qu'elle renseigne sur une autre.

La règle du joueur nul n'est pas violée dans le second cas. Une variable non lue y change la valeur de certaines équipes : dans ce jeu-là, elle n'est pas un joueur nul.

:::propriete id=prop-copie titre="Une copie prend la moitié"
Un modèle ne lit que $x$. La variable $y$ est une copie exacte de $x$. Si l'on remplit les données cachées d'après celles que l'on connaît, $x$ et $y$ reçoivent chacune la moitié de l'écart.
:::

:::demonstration de=prop-copie
Connaître $y$, c'est connaître $x$. Les équipes « $x$ seul », « $y$ seul » et « les deux » ont donc la même valeur. La première variable découverte apporte tout l'écart, la seconde n'apporte rien. Chacune est première dans un ordre sur deux.
:::

Voici les deux remplissages sur six clients inventés. Le modèle ne lit que $x$, et $y$ lui ressemble sans être une copie.

:::python
```python
clients = [(0, 0), (0, 0), (0, 1), (1, 0), (1, 1), (1, 1)]
c = (1, 1)                                  # le client à expliquer

def modele(x, y):
    return 12 * x                           # y n'est pas lu

def moyenne(liste):
    return sum(liste) / len(liste)

def au_hasard(connu):
    notes = []
    for d in clients:
        x = c[0] if 0 in connu else d[0]
        y = c[1] if 1 in connu else d[1]
        notes.append(modele(x, y))
    return moyenne(notes)

def d_apres(connu):
    gardes = [d for d in clients if all(d[i] == c[i] for i in connu)]
    return moyenne([modele(x, y) for x, y in gardes])

for nom, v in (('au hasard', au_hasard), ("d'après le reste", d_apres)):
    vide, x, y, tous = v([]), v([0]), v([1]), v([0, 1])
    part_x = ((x - vide) + (tous - y)) / 2
    part_y = ((y - vide) + (tous - x)) / 2
    print(f'{nom} : x {part_x:.1f}, y {part_y:.1f}')
```
:::

Au hasard, $x$ reçoit 6 et $y$ reçoit 0. D'après le reste, $x$ reçoit 5 et $y$ reçoit 1. Le total est le même, 6 : c'est l'écart entre la réponse de ce client, 12, et la réponse moyenne, 6. Le modèle n'a pas changé. Seule la question posée a changé.

En 2020, quatre chercheurs ont jugé que ces parts mesurent mal l'importance d'une variable. Selon eux, réparer leurs défauts mathématiques oblige à ajouter de la complexité, par exemple un raisonnement sur les causes. Le calcul du partage n'est pas faux pour autant. C'est son usage comme mesure d'importance qui pose problème, dans les mathématiques comme dans l'interprétation.

:::point id=P4 type=nombre reponse="7"
Un modèle ne lit que x, dont la part est de 14. On ajoute y, une copie exacte de x que le modèle ne lit pas, et on remplit les données cachées d'après celles que l'on connaît. Quelle est la nouvelle part de x ?
:::

## Comme en entretien {#S6}

:::exemple titre="« L'ancienneté ne compte presque pas »"
Un rapport inventé donne une part de 2 à l'ancienneté et de 3 à l'âge, sur un écart de 40. Peut-on retirer les deux variables du modèle ?

--- solution ---

« Pas sur cette seule base. D'abord, ces parts concernent un client : je regarde ce qu'elles deviennent sur beaucoup d'autres. Ensuite, l'âge et l'ancienneté sont liés : je demande comment les données cachées ont été remplies, car deux variables liées peuvent se partager le mérite. Enfin, une part n'est pas une perte. Pour décider, j'entraîne un modèle sans les deux, et je compare les erreurs sur des clients neufs. »

En deux phrases : « Une petite part peut cacher une variable remplacée par une autre. Je retire les deux ensemble, je réentraîne, et je mesure. »
:::

## Récapitulatif {#S7}

:::resume
- Un apport dépend de ceux qui sont déjà là.
- Valeur de Shapley : la moyenne des apports sur tous les ordres.
- Les parts s'additionnent jusqu'à l'écart avec la référence.
- Une variable non lue peut recevoir une part, si elle est liée à une autre.
- Respecter des règles de partage ne suffit pas à expliquer.
:::

:::references
- [kumar-2020] couvre : la critique des valeurs de Shapley comme mesure d'importance des variables. En anglais.
:::
