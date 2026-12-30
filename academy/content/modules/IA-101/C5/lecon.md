## Un fichier sans nom {#S1}

:::presentation
Un outil en ligne reçoit tout ce que tu colles, et tu ne peux pas le reprendre. Tu vas apprendre à reconnaître une donnée qui mène à quelqu'un, à repérer un secret sans tampon, à masquer un document sans le rendre inutile, puis à décider : envoyer, masquer, ou garder.
:::

:::objectifs
- Calculer combien de personnes correspondent à quelques détails.
- Ranger un document : public, interne ou secret.
- Préparer une copie masquée qui reste utile.
- Décider, avant l'envoi, avec trois questions.
:::

## Reconnaître une donnée personnelle {#S2}

:::definition id=def-personnelle titre="Donnée personnelle"
Une donnée est personnelle si elle permet d'identifier une personne, directement (un nom) ou en la croisant avec d'autres (une date de naissance, une plaque, une voix).
:::

:::definition id=def-pseudo titre="Pseudonymiser, anonymiser"
**Pseudonymiser** : remplacer les noms par des repères. On peut revenir en arrière, donc ce sont toujours des données personnelles. **Anonymiser** : rendre impossible de retrouver qui que ce soit, même en croisant. C'est beaucoup plus difficile.
:::

Voici le village de la mission. Le programme donne à 2 000 habitants une date de naissance et un sexe au hasard, puis compte ceux qui sont seuls avec leur combinaison. Remplace ensuite `365` par `12`, comme si le fichier ne donnait que le mois :

:::python
```python
import random
from collections import Counter

h = random.Random(8)
habitants = []
for i in range(2000):
    jour = h.randrange(365)
    annee = h.randrange(80)
    sexe = h.choice('FH')
    habitants.append((jour, annee, sexe))

nombre = Counter(habitants)
seuls = 0
for personne in habitants:
    if nombre[personne] == 1:
        seuls = seuls + 1

print('habitants :', len(habitants))
print('seuls avec leur combinaison :', seuls)
print('en % :', round(100 * seuls / 2000, 1))
```
:::

1 938 habitants sur 2 000 sont seuls avec leur combinaison, soit 96,9 %. Avec le mois à la place du jour, il en reste 728, soit 36,4 %. Rendre une donnée moins précise protège donc beaucoup, sans protéger tout le monde.

:::point id=P1 type=nombre reponse="5"
1 200 salariés. Un sur 20 est au service juridique. Parmi eux, un sur 12 vient à vélo. Combien de personnes restent possibles ?
:::

## Reconnaître une donnée confidentielle {#S3}

:::methode titre="Trois niveaux"
1. **Public** : tout le monde peut déjà le lire.
2. **Interne** : écrit pour l'entreprise, sans gravité s'il circule un peu.
3. **Secret** : une perte, un litige ou un délit s'il sort. Un prix d'achat, un rachat, un dossier médical.
:::

Dans une société cotée, une information précise, pas encore publique, et capable de faire bouger le cours s'appelle une **information privilégiée**. S'en servir ou la transmettre sans raison valable est puni.

:::point id=P2 type=nombre reponse="21"
Tu envoies un document à 3 personnes. Chacune le transmet à 6 autres. Combien de personnes l'ont reçu ?
:::

## Masquer sans casser {#S4}

:::methode titre="La copie masquée"
1. Copier le document, ne jamais toucher à l'original.
2. N'envoyer que ce qui sert à la question.
3. Un repère par personne ou entreprise, toujours le même.
4. Garder la liste des repères ailleurs.
5. Relire, chercher les noms, faire deviner quelqu'un.
:::

:::point id=P3 type=nombre reponse="8"
Un logiciel repère 90 % des 80 noms d'un dossier. Combien de noms lui échappent ?
:::

## Décider avant d'envoyer {#S5}

:::methode titre="Trois questions"
1. Ai-je le droit d'envoyer ce document à cet outil ?
2. Que puis-je retirer ou masquer sans gêner la réponse ?
3. Pourrais-je l'expliquer à la personne concernée ?
:::

Un « non » à la première ou à la troisième question arrête tout. Le reste du travail se fait alors à la main, ou avec un outil installé dans l'entreprise.

:::point id=P4 type=nombre reponse="70"
10 documents. Masquer prend 5 minutes, puis l'IA fait gagner 12 minutes. Gain total, en minutes ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Pouvez-vous mettre nos contrats dans une IA ? »"
La question teste ton réflexe, pas ton enthousiasme.

--- solution ---

« Peut-être. D'abord : quel outil votre entreprise a-t-elle validé, et pour quels documents ? Ensuite, je trierais. Les modèles de contrats sans client peuvent servir tout de suite. Les contrats signés passent par une copie masquée. Ceux qui touchent une opération pas encore annoncée restent dehors. Je commencerais par dix modèles publics, pour montrer ce que cela apporte sans prendre de risque. » Droit, tri, masquage, petit essai.
:::

:::attention
Ce chapitre donne des réflexes, pas un avis juridique. Les règles exactes dépendent du pays, du contrat et du métier. Le module *Droit et risques* y revient ; en entreprise, la personne chargée de la protection des données a le dernier mot.
:::

## Récapitulatif {#S7}

:::resume
- Personnelle : elle mène à quelqu'un, même par recoupement.
- Un numéro à la place du nom ne rend pas anonyme.
- Pas de tampon : on demande.
- Copie, repères constants, relecture, puis envoi.
- Le plus sûr est de ne pas envoyer ce qui ne sert pas.
:::

:::references
- [cnil-donnees-personnelles] couvre : une personne peut être identifiée directement ou par recoupement ; page lue en extrait.
- [cnil-anonymisation] couvre : différence entre pseudonymisation, réversible, et anonymisation, irréversible ; page lue en extrait.
- [cnil-ia-generative-qr] couvre : prudence avec les données envoyées à un système d'IA générative ; page lue en extrait.
:::
