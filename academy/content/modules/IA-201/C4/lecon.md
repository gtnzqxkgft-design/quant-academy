## Deux centimes {#S1}

:::presentation
Une fonctionnalité d'IA coûte à chaque usage, et fait attendre à chaque usage. Tu vas calculer le prix d'un appel, d'un mois et d'un client, trouver le poste qui pèse le plus, et raccourcir l'attente là où elle se sent. Tous les prix de ce chapitre sont inventés : les vrais changent souvent, regarde la page du fournisseur.
:::

:::objectifs
- Calculer le coût d'un appel dans les deux sens.
- Passer d'un appel à un budget mensuel, et à un coût par client.
- Trouver le poste le plus cher avant de réduire quoi que ce soit.
- Mesurer l'attente, premier mot et dernier mot.
:::

## Le prix d'un appel {#S2}

:::definition id=def-prix titre="Prix au million de jetons"
Beaucoup de services affichent deux prix, pour un million de jetons envoyés et pour un million de jetons reçus. Le coût d'un appel est la somme des deux parties.
:::

Avec $e$ jetons envoyés au prix $p$, et $s$ jetons reçus au prix $q$, en euros le million :

$$C = \frac{e \times p + s \times q}{1\,000\,000}$$

:::point id=P1 type=nombre reponse="1" unite="€"
Un million de jetons envoyés coûte 2 €. Tu en envoies 500 000. Combien paies-tu ?
:::

## Du centime au budget {#S3}

:::methode titre="Estimer un budget"
1. Compte les jetons d'un appel ordinaire, dans les deux sens.
2. Calcule le coût de mille appels.
3. Estime le nombre d'appels par mois : combien de gens, combien de fois.
4. Refais le calcul avec un client très bavard, et fixe un plafond.
:::

Voici ce calcul pour trois longueurs de discussion, avec des prix inventés :

:::python
```python
PRIX_ENVOI, PRIX_RECU = 2, 10      # euros par million de jetons

def cout_discussion(questions, consigne=500, echange=400, reponse=300):
    envoyes = 0
    for i in range(questions):
        envoyes += consigne + i * echange   # tout l'historique repart
    recus = questions * reponse
    return (envoyes * PRIX_ENVOI + recus * PRIX_RECU) / 1000000

for n in [1, 10, 40]:
    c = cout_discussion(n)
    print(n, 'questions :', round(100 * c, 2), 'centimes, soit', round(100 * c / n, 2), 'par question')
```
:::

La question isolée coûte 0,4 centime. Dans une discussion de quarante questions, chacune en coûte près de cinq fois plus : l'historique est devenu le vrai prix.

:::point id=P2 type=nombre reponse="60" unite="€"
Un appel coûte 0,01 €. Tu en fais 200 par jour. Combien paies-tu pour 30 jours ?
:::

## Le plus gros poste {#S4}

:::propriete id=prop-poste titre="Gain maximal d'un poste"
Si un poste représente une part $p$ de la facture, le réduire d'une part $q$ fait baisser la facture de $p \times q$. Même supprimé, il ne fait pas gagner plus que $p$.
:::

:::demonstration de=prop-poste
La facture vaut $F$, et le poste $p \times F$. Après réduction, il vaut $p \times F \times (1 - q)$ : on a gagné $p \times q \times F$. Comme $q$ ne dépasse pas 1, le gain ne dépasse pas $p \times F$.
:::

:::point id=P3 type=nombre reponse="6.5" unite="€"
Une facture de 10 € contient 7 € d'envoi et 3 € de réponses. Tu envoies deux fois moins de jetons. Quelle est la nouvelle facture ?
:::

## Le temps d'attendre {#S5}

:::definition id=def-latence titre="Attente"
L'attente d'une réponse a deux parties : le temps avant le premier mot, puis l'écriture, qui dépend de la longueur de la réponse et de la vitesse du modèle.
:::

:::point id=P4 type=nombre reponse="5" unite="secondes"
Le premier mot arrive après 1 seconde, puis le modèle écrit 50 jetons par seconde. Combien de temps pour une réponse de 200 jetons ?
:::

:::attention
Afficher mot à mot, c'est montrer un texte avant de l'avoir contrôlé. Pour une réponse qui engage (un prix, un conseil de santé, un droit), attends la vérification et montre plutôt où tu en es.
:::

## Comme en entretien {#S6}

:::exemple titre="« Estimez le coût d'un assistant pour 200 vendeurs »"
Personne n'attend le bon chiffre. On regarde comment tu le construis.

--- solution ---

« Je suppose 10 questions par vendeur et par jour, 20 jours par mois : 40 000 questions. Je suppose 3 000 jetons envoyés et 300 reçus, à 2 et 10 € le million. Mille questions coûtent 6 + 3 = 9 €, donc 360 € par mois. L'historique peut doubler ce chiffre : j'annonce entre 400 et 800 €. J'ajoute un plafond par vendeur, et je compare au temps gagné avant de décider. »
:::

## Récapitulatif {#S7}

:::resume
- Deux sens, deux prix, au million de jetons.
- Parle en coût pour mille appels.
- Mesure chaque poste, attaque le plus gros.
- Le vrai coût comprend les erreurs à réparer.
- Attente : le premier mot, puis la longueur.
:::

:::references
- [python-tutoriel-fr] couvre : calculs, boucles et dictionnaires ; page vue en extrait.
:::
