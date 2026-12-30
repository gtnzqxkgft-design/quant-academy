## Une maison pour qui ? {#S1}

:::presentation
« Concevez-moi un système. » Quarante-cinq minutes, un tableau, et quelqu'un qui t'écoute penser. Cet exercice n'a pas une bonne réponse, mais il a une bonne méthode : demander, chiffrer, dessiner simple, chercher ce qui casse, et dire ce que l'on mesurerait. Les prix de ce chapitre sont inventés.
:::

:::objectifs
- Poser les questions qui changent le système.
- Passer du nombre d'utilisateurs au nombre de places.
- Chiffrer un mois de service de tête.
- Placer une personne là où une erreur coûte cher.
:::

## Demander avant de dessiner {#S2}

:::methode titre="L'exercice, en cinq temps"
1. **Demander** : qui s'en sert, comment fait-il aujourd'hui, que coûte une erreur ?
2. **Chiffrer** : le trafic, la pointe, le prix du mois.
3. **Dessiner** : la version la plus simple qui tienne ces chiffres.
4. **Attaquer** : ce qui casse en premier, et ce que l'on ferait.
5. **Mesurer** : les cent questions qui diraient si cela marche.
:::

:::point id=P1 type=nombre reponse="28"
L'exercice dure 50 minutes. Tu prévois 5 minutes de questions, 5 de chiffres et 12 de dessin. Combien de minutes reste-t-il pour creuser ?
:::

## Combien en même temps ? {#S3}

:::propriete id=prop-places titre="Les places occupées"
Si $a$ questions arrivent par seconde, et si chacune occupe une place pendant $v$ secondes, alors, en moyenne et à la longue, $a \times v$ places sont occupées en même temps.
:::

:::demonstration de=prop-places
Observe le service pendant un long moment de $T$ secondes. Il arrive environ $aT$ questions, et chacune occupe une place pendant $v$ secondes : au total, $aTv$ secondes d'occupation. Réparties sur $T$ secondes, cela fait $aTv / T = av$ places occupées en moyenne. Le résultat ne demande pas que les arrivées soient régulières. Il demande seulement que la file ne grandisse pas sans fin.
:::

:::point id=P2 type=nombre reponse="28"
À la pointe, il arrive 4 questions par seconde, et chacune occupe une place pendant 7 secondes. Combien de places sont occupées en moyenne ?
:::

## Le prix et l'attente {#S4}

Un calcul au dos d'une enveloppe repose sur des hypothèses. Lesquelles méritent une question ? Le programme les change une par une, de moitié et du double, et regarde ce que devient le total du mois.

:::python
```python
HYPOTHESES = {                             # tout est inventé : remplace par tes chiffres
    'personnes': 2000,
    'questions par jour': 4,
    'tokens lus': 4000,
    'tokens écrits': 500,
    'erreurs, %': 2,
    "prix d'une erreur, €": 5,
}
JOURS, PRIX_LU, PRIX_ECRIT = 20, 1, 4      # euros par million de tokens

def mois(h):
    n, q, lu, ecrit, erreurs, prix = h.values()
    questions = n * q * JOURS
    modele = questions * (lu * PRIX_LU + ecrit * PRIX_ECRIT) / 10**6
    fautes = questions * erreurs / 100 * prix
    return modele, fautes

modele, fautes = mois(HYPOTHESES)
total = modele + fautes
for nom, x in [('le modèle', modele), ('les erreurs', fautes), ('total', total)]:
    print(f'{nom:12} {x:8,.0f} €'.replace(',', ' '))
print()
print('si on se trompe...       moitié     double')
for nom in HYPOTHESES:
    ligne = []
    for facteur in (0.5, 2):
        h = dict(HYPOTHESES)
        h[nom] *= facteur
        ligne.append(100 * (sum(mois(h)) / total - 1))
    print(f'{nom:22} {ligne[0]:+7.0f} % {ligne[1]:+8.0f} %')
```
:::

Le modèle coûte 960 € par mois, les erreurs 16 000 €. Le tableau du bas dit où porter tes questions. Se tromper du double sur les tokens change le total de 2 à 4 % : inutile d'y passer du temps. Se tromper du double sur le nombre de personnes, ou sur le taux d'erreur, change presque tout.

Deux leçons pour l'exercice. Demande d'abord le nombre d'utilisateurs, et ce que coûte une erreur. Et si l'on te propose un modèle deux fois plus cher qui divise les erreurs par deux, accepte : il ajoute 960 € et en économise 8 000.

:::point id=P3 type=nombre reponse="8" unite="€"
Pour chaque question, le modèle lit 5 000 tokens à 1 € le million, et en écrit 500 à 6 € le million. Combien coûtent mille questions, en € ?
:::

## Où mettre une personne {#S5}

:::definition id=def-controle titre="Une personne dans la boucle"
On dit qu'une personne est dans la boucle quand elle voit la proposition du système avant qu'elle ait un effet, qu'elle a le temps et les moyens de la juger, et qu'elle peut la changer.
:::

:::attention
Une personne qui valide cent propositions à la minute ne contrôle rien. Compte le temps de relecture dans ton calcul, comme tu comptes les tokens.
:::

:::point id=P4 type=nombre reponse="3" unite="€"
Un moteur se trompe 4 fois sur cent, et une erreur coûte 75 €. Combien les erreurs coûtent-elles par réponse, en moyenne, en € ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Un assistant pour nos conseillers »"
Une banque a 3 000 conseillers. Ils veulent interroger les conditions de 500 produits. Tu as deux minutes pour lancer l'exercice.

--- solution ---

« Avant de dessiner : le conseiller répète-t-il la réponse au client ? Oui : une erreur l'engage, donc chaque réponse cite sa page, et le moteur refuse quand il ne trouve pas. Les documents peuvent-ils sortir ? Je suppose que non, je l'écris ici.

Trois mille personnes, dix questions par jour : trente mille questions, sur trente mille secondes de travail, donc une par seconde. Disons cinq à la pointe, six secondes par réponse : trente places.

Je commence simple : lire, découper, chercher, rédiger, vérifier la page citée, avec un modèle installé chez vous. Ce qui cassera en premier, ce sont les trente places à neuf heures. Et avant de l'ouvrir à tous, je voudrais cent questions écrites par vos conseillers, et une agence pour l'essayer. »
:::

## Récapitulatif {#S7}

:::resume
- Demander, chiffrer, dessiner, attaquer, mesurer.
- Places : arrivées par seconde, fois la durée.
- Le prix se compte par mille questions.
- Le prix d'une erreur dépasse souvent celui du modèle.
- Une personne là où l'erreur coûte cher.
:::

:::references
- [google-regles-ml] couvre : commencer par une version simple et mesurable, puis l'améliorer. En anglais.
- [owasp-llm] couvre : les principaux risques de sécurité d'une application bâtie sur un modèle de langage. En anglais.
:::
