## Le plan du métro {#S1}

:::presentation
On te demandera de dessiner ton moteur, puis de défendre chaque boîte. Tu apprends à faire tenir le système sur une page, à écrire tes choix avec leurs défauts, à poser un chiffre sur chaque boîte, et à dire ce que voit l'utilisateur quand l'une d'elles tombe.
:::

:::objectifs
- Dessiner le système en suivant la question.
- Écrire trois décisions, avec le prix de chacune.
- Calculer l'attente et le débit à partir du dessin.
- Prévoir l'écran de chaque panne.
:::

## Un dessin, une page {#S2}

:::methode titre="La page, en cinq gestes"
1. Une phrase : ce que le système fait, et pour qui.
2. L'utilisateur, et la boîte à qui il parle.
3. Les boîtes que celle-ci appelle.
4. Sur chaque flèche, le nom de ce qui passe.
5. Un cadre autour de ce qui reste chez toi.
:::

:::point id=P1 type=nombre reponse="36"
Un moteur a 9 boîtes, et chacune parle à toutes les autres. Combien de liens faut-il dessiner ?
:::

## Des choix et leurs défauts {#S3}

:::definition id=def-decision titre="Décision d'architecture"
Une décision d'architecture s'écrit en quelques lignes : le choix, sa raison, l'autre option sérieuse, le défaut que l'on accepte, et la condition qui ferait changer d'avis.
:::

:::exemple titre="Une décision complète"
Écris la décision « louer ou héberger le modèle », pour 5 000 questions par mois (exemple fictif).

--- solution ---

**Choix** : louer. **Raison** : 5 000 questions à 2 centimes coûtent 100 € par mois, et rien n'est à installer. **Autre option** : héberger, 600 € de machine et un jour de travail par mois. **Défaut accepté** : la version du modèle peut changer sans nous, et les passages cités sortent de chez nous. **Condition** : au-delà de 45 000 questions par mois, ou si un document interdit de sortir, on rouvre la décision.
:::

:::point id=P2 type=nombre reponse="25000"
Héberger coûte 750 € par mois. Louer coûte 3 centimes par question. À combien de questions par mois les deux se valent-ils ?
:::

## Les chiffres du dessin {#S4}

:::propriete id=prop-debit titre="Le débit d'une chaîne"
Une boîte qui a $k$ places et met $v$ secondes par question en traite au plus $60k/v$ par minute. Une chaîne de boîtes ne traite jamais plus que la plus lente d'entre elles.
:::

:::demonstration de=prop-debit
Une place libère une question toutes les $v$ secondes, donc $60/v$ par minute, et $k$ places en libèrent $k$ fois plus. Toute question qui sort de la chaîne est passée par chaque boîte. En une minute, il n'en sort donc pas plus, à la longue, que n'en laisse passer la boîte la plus lente.
:::

Dix minutes de service, sans rien installer. Les questions arrivent au hasard, environ une toutes les deux secondes et demie. Chaque ligne agrandit une boîte différente.

:::python
```python
import random
from statistics import median

random.seed(5)
arrivees, t = [], 0
while t < 600:                             # dix minutes d'arrivées au hasard
    t += random.expovariate(1 / 2.5)
    arrivees.append(t)

def traverser(entrees, duree, places):     # une boîte : quand sort chaque question ?
    libre, sorties = [0] * places, []
    for t in entrees:
        k = libre.index(min(libre))        # la première place qui se libère
        libre[k] = max(t, libre[k]) + duree
        sorties.append(libre[k])
    return sorties

def attente(places):                       # lire, chercher, rédiger
    x = arrivees
    for duree, p in zip([0.2, 0.8, 3.0], places):
        x = traverser(x, duree, p)
    total = sorted(b - a for a, b in zip(arrivees, x))
    return median(total), total[int(0.95 * len(total))]

print(len(arrivees), 'questions en dix minutes')
print('places            une sur deux    une sur vingt')
for nom, places in [('1, 1, 1', (1, 1, 1)), ('chercher : 2', (1, 2, 1)),
                    ('chercher : 9', (1, 9, 1)), ('rédiger : 2', (1, 1, 2)), ('rédiger : 3', (1, 1, 3))]:
    m, lent = attente(places)
    print(f'{nom:16} {m:9.1f} s {lent:12.1f} s')
```
:::

Il arrive un peu plus de 22 questions par minute. Avec une place, la rédaction en passe 20 : la file grandit pendant dix minutes, et une question sur deux attend plus de 36 secondes. Neuf places pour la recherche ne changent rien, pas même un dixième de seconde.

Une seconde place pour la rédaction, et l'attente tombe à 4 secondes : c'est le temps de travail lui-même, sans file. La troisième place ne change plus la question ordinaire, mais elle aide encore les plus malchanceuses, de 9,8 à 5,9 secondes. C'est pour elles que l'on regarde une question sur vingt, et pas la moyenne.

:::point id=P3 type=nombre reponse="2500" unite="ms"
Deux recherches partent en même temps : 250 ms et 600 ms. La rédaction prend ensuite 1 900 ms. Combien de ms attend-on en tout ?
:::

## Si une boîte tombe {#S5}

:::definition id=def-degrade titre="Mode dégradé"
En mode dégradé, le système rend un service réduit parce qu'une pièce manque, et il le dit à l'utilisateur.
:::

:::attention
Un secours chez le même fournisseur tombe en même temps que le premier. Le calcul des chances suppose des pannes sans lien : il faut vraiment les séparer.
:::

:::point id=P4 type=nombre reponse="0.99" forme=probabilite
Le modèle principal répond avec une chance de 0,96. Le secours, sans lien avec lui, avec une chance de 0,75. Quelle est la chance d'avoir une réponse ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Qu'est-ce que vous referiez autrement ? »"
On montre ton dessin, et on te pose cette question. Que réponds-tu ?

--- solution ---

« J'ai branché la recherche par sens dès le premier jour, parce que tout le monde en parle. Mesurée seule, elle apportait trois questions sur cent. La recherche par mots en trouvait déjà la plupart. Je commencerais donc par la plus simple, et j'ajouterais l'autre quand le banc d'essai la demande. » Une vraie réponse cite une boîte précise, une mesure, et ce que l'on a appris. Prends la tienne dans ton projet : celle-ci est inventée.
:::

## Récapitulatif {#S7}

:::resume
- Une page, qui suit la question.
- Un nom sur chaque flèche, un cadre autour de chez toi.
- Chaque choix a un défaut et une condition.
- La boîte la plus lente fait le débit.
- Chaque panne a son écran, prévu d'avance.
:::

:::references
- [sre-surveillance] couvre : ce que l'on mesure sur un service, dont l'attente, le trafic, les erreurs et la saturation. En anglais.
:::
