## Une erreur en cinq secondes {#S1}

:::presentation
Tout vérifier ferait perdre le temps gagné. Ne rien vérifier finit par coûter cher. Entre les deux, il y a une méthode : repérer ce qui peut être faux, mettre l'effort là où l'erreur coûte, recalculer par un autre chemin, puis contrôler un échantillon tiré au hasard.
:::

:::objectifs
- Séparer les calculs, les faits et les avis dans un texte.
- Choisir quoi vérifier avec la chance et le prix d'une erreur.
- Retrouver une erreur de calcul sans refaire tout le travail.
- Estimer le nombre d'erreurs d'un grand fichier à partir de quelques lignes.
:::

## Repérer ce qui peut être faux {#S2}

:::definition id=def-verifiable titre="Affirmation vérifiable"
Une affirmation est vérifiable si un document, une mesure ou un calcul peut la contredire. Une date, un effectif, un pourcentage le sont. « Moderne » ou « prometteur » ne le sont pas.
:::

Méfie-toi surtout des références : un titre, un auteur et une page forment une suite de mots très facile à écrire. Une source ne compte que si tu l'as **ouverte**, et si elle dit bien la même chose.

:::point id=P1 type=nombre reponse="75" unite="%"
8 affirmations vérifiables dans un texte. Tu as ouvert une source pour 2 d'entre elles. Quelle part reste sans preuve, en % ?
:::

## Vérifier au moindre coût {#S3}

:::definition id=def-cout titre="Coût moyen d'une erreur"
Le coût moyen d'une erreur est sa chance d'arriver, multipliée par ce qu'elle coûte. Vérifier est rentable, en moyenne, quand la vérification coûte moins que cela.
:::

Ce calcul a une limite. Certaines erreurs coûtent plus que de l'argent : une personne mal soignée, un contrat perdu, une réputation. Pour celles-là, on vérifie toujours.

:::point id=P2 type=nombre reponse="100" unite="€"
Une erreur arrive 5 fois sur 100 et coûte 2 000 €. Coût moyen, en euros ?
:::

## Recalculer autrement {#S4}

:::methode titre="Cinq contrôles sans rien ouvrir"
1. Défaire l'opération : multiplier pour contrôler une division.
2. Ajouter les parts : le total doit faire 100 %.
3. Rapporter un écart au point de départ.
4. Comparer à un ordre de grandeur connu.
5. Relire l'hypothèse : le calcul répond-il à ta question ?
:::

:::point id=P3 type=nombre reponse="60" unite="€"
Un article à 80 €, avec une remise de 25 %. Prix à payer, en euros ?
:::

## Contrôler un échantillon {#S5}

Un fichier de 1 000 lignes contient 60 erreurs, mais tu ne le sais pas. Tu en relis 50 au hasard. Le programme recommence l'expérience cinq fois, puis deux mille fois :

:::python
```python
import random

fichier = [1] * 60 + [0] * 940   # 1 = erreur
h = random.Random(1)

for essai in range(5):
    lu = h.sample(fichier, 50)
    erreurs = sum(lu)
    print('trouvées :', erreurs,
          '-> estimation :', erreurs * 20)

rien = 0
for essai in range(2000):
    if sum(h.sample(fichier, 50)) == 0:
        rien = rien + 1
print('aucune erreur vue :', rien, 'fois sur 2000')
```
:::

Le même fichier donne 6, 2, 3, 3 puis 5 erreurs, donc des estimations de 40 à 120, pour 60 en vérité. L'ordre de grandeur est bon, le chiffre exact ne l'est pas. Et 85 fois sur 2 000, un lecteur malchanceux n'a vu aucune erreur du tout.

:::point id=P4 type=nombre reponse="20"
50 lignes relues au hasard, 2 erreurs. Le fichier compte 500 lignes. Combien d'erreurs attendues ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Comment vérifiez-vous le travail d'une IA ? »"
La question cherche une méthode, pas une opinion sur la technologie.

--- solution ---

« Je pars de l'enjeu. Ce qui engage une signature ou un paiement est contrôlé en entier, à la source. Le reste est contrôlé par échantillon : je tire cinquante lignes au hasard, je compte les erreurs, et je calcule combien il doit en rester. Au-dessus de 2 %, je ne corrige pas les lignes une à une : je cherche la cause et je relance. Ce seuil se fixe avec le responsable, avant de commencer. » Enjeu, échantillon, seuil, cause.
:::

:::attention
Une estimation par échantillon a une marge. Trois erreurs sur cinquante peuvent venir d'un fichier à 2 % comme d'un fichier à 12 %. Pour serrer cette marge, on relit davantage de lignes : le module *Statistiques* montre combien.
:::

## Récapitulatif {#S7}

:::resume
- Calcul, fait ou avis : trois types, trois contrôles.
- Priorité : chance de l'erreur fois son prix.
- Une source compte si elle est ouverte et dit la même chose.
- Défaire le calcul, puis relire l'hypothèse.
- Échantillon au hasard : la part trouvée, appliquée au tout.
:::

:::references
- [cnil-ia-generative-qr] couvre : des résultats inexacts peuvent paraître plausibles, d'où le besoin de vérifier ; page lue en extrait.
:::
