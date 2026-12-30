## Deux minutes d'un inconnu {#S1}

:::presentation
Le projet marche, et il redonne le même résultat partout. Reste à ce que d'autres le comprennent, le croient et te questionnent. Ce chapitre s'occupe de quatre choses : la page d'accueil du dépôt, le journal des choix, les figures, et les quinze minutes de présentation. Les exemples et les chiffres sont inventés.
:::

:::objectifs
- Écrire un README qui permet à un inconnu de lancer le projet.
- Tenir un journal des choix, des essais et des limites.
- Dessiner des figures que l'œil ne peut pas mal lire.
- Présenter un travail en quinze minutes, et répondre aux questions.
:::

## Le README, pour un inconnu {#S2}

Un README tient en une page. En voici le squelette :

```text
# Risque de trente titres
Chaque matin, ce projet lit des prix bruts et calcule le risque
de trente titres, avec la liste des données rejetées.

![Le rapport](docs/rapport.png)

## Lancer
pip install -r requirements.txt
python lancer.py

## Organisation
brut/ reçu   code/ écrit   tests/ vérifie   sorties/ fabriqué

## Limites
Les titres disparus manquent : les rendements sont trop beaux.
```

:::point id=P1 type=nombre reponse="512"
Un README demande 3 étapes, et 20 % des lecteurs abandonnent à chacune. Sur 1 000 lecteurs, combien arrivent au bout ?
:::

## Décisions et limites {#S3}

:::definition id=def-journal titre="Le journal des décisions"
C'est un fichier daté. Chaque entrée a quatre lignes : le choix, les autres options, la raison, et ce qui le ferait changer. Les essais ratés y restent.
:::

:::point id=P2 type=nombre reponse="75"
Tu as fait 24 essais, et ton rapport en montre 6. Quelle part est passée sous silence, en % ?
:::

## Une figure honnête {#S4}

Une période bien choisie trompe autant qu'un axe coupé. Voici vingt ans de rendements tirés au hasard, avec une moyenne de 0,5 % par mois. Cherchons les trois plus belles années.

:::python
```python
import random

h = random.Random(11)
mois = [h.gauss(0.005, 0.045) for _ in range(240)]

def par_an(r):
    """Rendement annuel moyen d'une suite de rendements mensuels, en %."""
    total = 1.0
    for x in r:
        total *= 1 + x
    return 100 * (total ** (12 / len(r)) - 1)

n = 36
fenetres = [(par_an(mois[i:i + n]), i) for i in range(len(mois) - n + 1)]
haut, i_haut = max(fenetres)
bas, i_bas = min(fenetres)

print(f'vingt ans        {par_an(mois):6.1f} % par an')
print(f'meilleurs 3 ans  {haut:6.1f} % par an, dès le mois {i_haut + 1}')
print(f'pires 3 ans      {bas:6.1f} % par an, dès le mois {i_bas + 1}')
print(f'{len(fenetres)} périodes de 3 ans, dont '
      f'{sum(f > 0 for f, _ in fenetres)} positives')

print()
a, b = 100, 104
for depart in (0, 80, 96, 99):
    vu = (b - depart) / (a - depart)
    print(f'axe depuis {depart:2d} : la barre de {b} paraît {vu:.2f} fois celle de {a}')
```
:::

Le même placement, deux affiches : « 39 % par an », ou « 10,7 % par an ». Les deux nombres sont exacts. Le premier a seulement choisi ses trois années après les avoir vues.

L'axe joue le même tour. Depuis zéro, la seconde barre dépasse à peine la première. Depuis 99, elle paraît cinq fois plus haute, pour la même hausse de 4 %.

:::point id=P3 type=nombre reponse="2"
Deux barres valent 100 et 104. L'axe part de 96. Combien de fois la seconde paraît-elle plus haute que la première ?
:::

:::attention
Une figure doit pouvoir sortir du rapport sans mentir. Écris dessus les unités, la période, la source, et le nombre d'essais s'il y en a eu plusieurs.
:::

## Quinze minutes, puis les questions {#S5}

:::methode titre="Le plan de quinze minutes"
1. **La question, puis la réponse** : 2 minutes. On n'attend pas la fin.
2. **Les données**, et ce qui leur manque : 2 minutes.
3. **Trois résultats**, une figure chacun : 9 minutes.
4. **Les limites et la suite** : 2 minutes.
:::

:::point id=P4 type=nombre reponse="2.5"
Tu as 15 minutes. Le début en prend 3, la fin 2. Il reste 4 résultats à présenter. Combien de minutes chacun ?
:::

## Comme un quant {#S6}

:::exemple titre="Cinq questions de soutenance"
Voici cinq questions que l'on pose souvent sur un projet de données. Réponds à chacune en deux phrases, à voix haute, avant de lire.

--- solution ---

**« Pourquoi cette base ? »** « Une ligne par titre et par jour, avec cette clé. Je peux relancer sans rien doubler. »

**« Montrez-moi un test qui échouerait si les rendements étaient faux. »** « Celui-ci : de 100 à 110, puis à 99, il attend +10 % et −10 %. Avec une soustraction à la place du rapport, il tombe. »

**« Que faites-vous d'un jour sans prix ? »** « Je ne l'invente pas. Je compte le rendement comme un rendement de deux jours, et je l'écarte de l'écart type. »

**« Et avec dix fois plus de titres ? »** « Les corrélations souffriraient les premières : dix fois plus de titres font cent fois plus de couples. »

**« La principale limite ? »** « Les titres disparus. Mes rendements sont trop beaux, et je ne sais pas encore de combien. »
:::

## Récapitulatif {#S7}

:::resume
- Une phrase, une image, une commande.
- Le commentaire dit pourquoi.
- Tous les essais dans le journal, et leur nombre dans le rapport.
- Une limite dit le sens de l'erreur.
- Des barres partent de zéro.
- La réponse d'abord, les preuves ensuite.
- « Je ne sais pas, je chercherais ainsi. »
:::

:::references
- [git-pro-fr] couvre : le fichier README et l'organisation d'un dépôt partagé.
- [python-tutoriel-fr] couvre : les textes d'aide des fonctions.
:::
