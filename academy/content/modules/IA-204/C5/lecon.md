## Dix étapes à quatre-vingt-quinze pour cent {#S1}

:::presentation
Un agent enchaîne des étapes, et chacune peut échouer. Tu vas mesurer ce que coûte la longueur, poser des contrôles, confier au code ce qui a une règle, puis préparer la reprise après une panne.
:::

:::objectifs
- Calculer la réussite d'une chaîne.
- Mesurer l'effet d'un contrôle et d'un second essai.
- Séparer le travail du code et celui du modèle.
- Reprendre après une panne sans refaire une action.
:::

## Les étapes se multiplient {#S2}

:::propriete id=prop-chaine titre="La réussite d'une chaîne"
Si toutes les étapes doivent réussir, et si leurs échecs sont indépendants, la réussite de la chaîne est le **produit** des réussites. Avec $n$ étapes de même réussite $p$, elle vaut $p^n$.
:::

:::attention
En vrai, les échecs ne sont pas tout à fait indépendants : une question difficile gêne plusieurs étapes. Le produit donne un ordre de grandeur. Le vrai taux se mesure sur des tâches entières.
:::

:::point id=P1 type=nombre reponse="81" unite="%"
Deux étapes de suite réussissent chacune 90 % du temps. Quelle chance d'aller au bout, en % ?
:::

## Contrôler et reprendre {#S3}

Ce programme simule dix mille tâches de dix étapes : sans contrôle, puis avec un contrôle qui permet un second essai.

:::python
```python
import random

random.seed(4)


def etape(p):
    return random.random() < p


def tache(n, p, controle):
    for _ in range(n):
        ok = etape(p)
        if not ok and controle:
            ok = etape(p)
        if not ok:
            return False
    return True


for controle in (False, True):
    bon = sum(tache(10, 0.95, controle) for _ in range(10000))
    print('avec contrôle :' if controle else 'sans contrôle :', round(100 * bon / 10000), '%')

print('calcul :', round(100 * 0.95 ** 10), '% puis', round(100 * (1 - 0.05 ** 2) ** 10), '%')
```
:::

Le contrôle est supposé voir tous les échecs. Change cette hypothèse, et regarde le gain fondre.

:::point id=P2 type=nombre reponse="98" unite="%"
Une étape réussit 90 fois sur cent. Un contrôle rattrape 8 des 10 échecs. Quelle réussite obtient-on, en % ?
:::

## Moins d'étapes au modèle {#S4}

:::methode titre="Découper un agent"
1. Écris toutes les étapes, une par ligne.
2. Confie au code chaque étape qui a une règle.
3. Fixe le chemin s'il ne change jamais.
4. Laisse au modèle le jugement et le langage.
5. Mesure la réussite des tâches entières, avant et après.
:::

:::point id=P3 type=nombre reponse="2"
Une tâche a 6 étapes. Quatre sont faites par du code qui ne se trompe pas. Combien d'étapes peuvent encore échouer à cause du modèle ?
:::

## S'arrêter sans tout perdre {#S5}

:::definition id=def-arret titre="Point d'arrêt et numéro d'action"
Un point d'arrêt range le résultat de chaque étape réussie, pour repartir de là. Un numéro d'action, unique, permet à un outil de reconnaître une demande déjà faite et de ne pas la refaire.
:::

:::attention
Toute boucle a une limite : un nombre de tours, un budget, et un arrêt quand la même demande revient trois fois.
:::

:::point id=P4 type=nombre reponse="4"
Un agent range chaque étape réussie. Il plante pendant l'étape 7 d'une tâche de 10. Combien d'étapes lui reste-t-il à faire au redémarrage ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Votre agent est-il fiable ? »"
Un taux par tâche, une cause, une reprise.

--- solution ---

« Sur cent tâches de test, 78 arrivent au bout. Au début, c'était 55. J'ai confié au code quatre étapes sur dix, et posé un contrôle après la lecture des montants, qui causait la moitié des échecs. S'il échoue trois fois, il s'arrête et demande de l'aide. S'il plante, il repart de la dernière étape rangée, et chaque paiement a un numéro unique : il ne part jamais deux fois. »
:::

## Récapitulatif {#S7}

:::resume
- Les réussites se multiplient : $p^n$.
- Un contrôle par du code après chaque étape importante.
- Le code pour les règles, le modèle pour le jugement.
- Ranger, numéroter, reprendre.
- Trois échecs : demander à quelqu'un.
:::

:::references
- [arxiv-react] couvre : des agents qui enchaînent raisonnements et actions, et leur taux de réussite par tâche ; résumé de l'article vu en extrait. En anglais.
:::
