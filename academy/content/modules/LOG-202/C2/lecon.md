## Une machine, trois clients {#S1}

:::presentation
Une machine, plusieurs tâches, et une seule liberté : l'ordre. Ce chapitre donne deux règles simples, l'une pour la moyenne, l'autre pour le pire retard, et il les démontre toutes les deux avec le même geste : échanger deux voisines. Il montre ensuite ce qui change avec deux machines, et pourquoi on renonce souvent au meilleur ordre.
:::

:::objectifs
- Ranger des tâches selon deux règles, et comparer.
- Choisir la règle d'après ce que l'on veut réduire.
- Prouver une règle par échange.
- Dire où ces règles s'arrêtent.
:::

## La plus courte d'abord {#S2}

:::definition id=def-fin titre="Heure de fin"
Sur une seule machine qui ne s'arrête pas, l'**heure de fin** d'une tâche est la somme des durées de toutes celles qui passent avant elle, plus la sienne.
:::

:::propriete id=prop-courte titre="La plus courte d'abord"
Sur une machine, quand toutes les tâches sont là dès le départ, les faire de la plus courte à la plus longue donne la plus petite heure de fin **moyenne**.
:::

:::exemple titre="Quatre tâches"
Durées : 4, 1, 3 et 2 heures. Compare l'ordre d'arrivée et la plus courte d'abord.

--- solution ---

- Ordre d'arrivée : fins à 4, 5, 8 et 10. Moyenne : $27 \div 4 = 6{,}75$ heures.
- La plus courte d'abord : fins à 1, 3, 6 et 10. Moyenne : $20 \div 4 = 5$ heures.

La dernière fin ne change pas : elle vaut toujours la somme des durées.
:::

:::attention
Si de nouvelles tâches courtes arrivent sans arrêt, une tâche longue peut ne jamais passer. On fixe donc une attente maximale.
:::

:::point id=P1 type=nombre reponse="4" unite="heures"
Trois tâches : 5, 1 et 2 heures. La plus courte d'abord. Quelle est l'heure de fin moyenne ?
:::

## La date promise d'abord {#S3}

:::definition id=def-retard titre="Retard et pire retard"
Le **retard** d'une tâche est son heure de fin moins l'heure promise, et 0 si elle est en avance. Le **pire retard** est le plus grand de tous.
:::

:::propriete id=prop-date titre="La date promise d'abord"
Sur une machine, quand toutes les tâches sont là dès le départ, les ranger par date promise donne le plus petit **pire retard** possible. Les durées ne servent pas à ranger.
:::

:::python
```python
def pire(taches):
    t = 0
    m = 0
    for date, duree in sorted(taches):
        t = t + duree
        m = max(m, t - date)
    return m

print(pire([(8, 4), (4, 2), (15, 5), (9, 3)]))
print(pire([(9, 5), (4, 3), (20, 6), (10, 4)]))
```
```sortie
0
2
```
:::

:::attention
Cette règle ne réduit pas le **nombre** de retards. Une très longue commande promise pour demain passera en tête, et mettra toutes les autres en retard derrière elle.
:::

:::point id=P2 type=nombre reponse="2" unite="heures"
A dure 4 h, promise à 10. B dure 3 h, promise à 5. C dure 5 h, promise à 9. On range par date promise. Quel est le pire retard ?
:::

## Échanger deux voisines {#S4}

:::demonstration de=prop-courte
Prends un ordre qui n'est pas rangé du court au long. Il contient deux tâches voisines, une longue de durée $a$ juste devant une courte de durée $b$, avec $a > b$. Soit $t$ l'heure où la première commence.

- Avant l'échange, elles finissent à $t + a$ et $t + a + b$.
- Après l'échange, la courte finit à $t + b$, la longue à $t + a + b$.

Toutes les autres tâches gardent leur heure de fin. La somme baisse donc de $a - b$, qui est positif. Cet ordre n'était pas le meilleur. Le seul qui résiste est l'ordre du court au long.
:::

:::demonstration de=prop-date
Prends deux voisines dont la date la plus lointaine est devant. Échange-les. Celle qui finit maintenant en second finit à la même heure que la seconde d'avant, avec une date plus lointaine : son retard est donc plus petit, ou égal. L'autre finit plus tôt. Le pire retard ne monte pas. En répétant ces échanges, on arrive à l'ordre des dates sans jamais avoir fait pire.
:::

Quand l'attente coûte plus ou moins cher selon les clients, le même échange donne la règle de Smith : on range par **coût d'attente divisé par durée**, du plus grand au plus petit.

:::exemple titre="Dix heures ou une heure"
A dure 10 h et son attente coûte 100 € par heure. B dure 1 h, et 40 € par heure. Qui passe d'abord ?

--- solution ---

A : $100 \div 10 = 10$. B : $40 \div 1 = 40$. B passe d'abord. Coût : $1 \times 40 + 11 \times 100 = 1\,140$ €, contre $10 \times 100 + 11 \times 40 = 1\,440$ € dans l'autre ordre.
:::

:::point id=P3 type=nombre reponse="3" unite="heures"
Une tâche de 7 h est juste devant une tâche de 4 h. On les échange. De combien baisse la somme des heures de fin ?
:::

## Deux machines à la suite {#S5}

:::definition id=def-suite titre="Deux machines à la suite"
Chaque pièce passe sur la machine 1, puis sur la machine 2. La machine 2 commence une pièce quand la pièce est sortie de la machine 1 **et** que la machine 2 est libre : on prend le plus tard des deux moments.
:::

:::propriete id=met-johnson titre="Règle de Johnson"
Pour finir au plus tôt sur deux machines à la suite, cherche la plus petite de toutes les durées restantes. Si elle est sur la machine 1, la pièce prend la première place libre. Si elle est sur la machine 2, la pièce prend la dernière place libre. Raye la pièce, et recommence.
:::

:::exemple titre="Trois pièces"
A : 2 h puis 7 h. B : 6 h puis 3 h. C : 4 h puis 5 h. Quel ordre, et quelle heure de fin ?

--- solution ---

1. La plus petite durée est 2, sur la machine 1 : A en tête.
2. Parmi B et C, la plus petite est 3, sur la machine 2 : B en dernier. L'ordre est A, C, B.
3. Machine 1 : A finit à 2, C à 6, B à 12.
4. Machine 2 : A de 2 à 9, C de 9 à 14, B de 14 à 17.

Tout est fini à 17 heures. Dans l'ordre B, C, A, il faudrait 22 heures.
:::

:::attention
Avec beaucoup de machines et des trajets différents, on ne connaît pas de règle à la fois rapide et toujours exacte. Essayer tous les ordres est impossible : 20 tâches en ont plus de deux milliards de milliards. On cherche alors un bon ordre, en commençant par le goulot.
:::

:::point id=P4 type=nombre reponse="11" unite="heures"
Deux machines à la suite. A : 3 h puis 6 h. B : 5 h puis 2 h. On fait A puis B. À quelle heure tout est-il fini ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Comment rangez-vous la file ? »"
On te demande : « Une machine, trente commandes. Par quoi commencez-vous ? »

--- solution ---

« Par une question : que voulez-vous réduire ? Pour l'attente moyenne, les plus courtes d'abord, avec une limite pour les longues. Pour le pire retard, la date promise d'abord. Si certains clients coûtent plus cher, le coût divisé par la durée. Les trois se démontrent sur une machine. Avec plusieurs, je m'en sers comme point de départ, au goulot. »
:::

## Récapitulatif {#S7}

:::resume
- La plus courte d'abord : meilleure moyenne.
- La date promise d'abord : plus petit pire retard.
- Coût divisé par durée : quand attendre coûte cher.
- Preuve : échanger deux voisines.
- Deux machines : la règle de Johnson.
- Au-delà : un bon ordre, sans garantie.
:::

:::references
- [ordonnancement-bonn] couvre : les règles sur une machine et leurs preuves.
- [smith-1956] couvre : le coût divisé par la durée.
- [mit-2-854] couvre : l'ordonnancement en usine.
:::
