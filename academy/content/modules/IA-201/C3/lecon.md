## Cent fois de suite {#S1}

:::presentation
Un service en ligne finit toujours par refuser, ralentir ou se taire. Tu vas trier les erreurs, attendre intelligemment, fixer des limites, et préparer une réponse de secours. C'est ce qui sépare une démonstration d'un produit.
:::

:::objectifs
- Distinguer une erreur passagère d'une erreur définitive.
- Attendre de plus en plus, avec un plafond et du hasard.
- Calculer le pire des cas avant de coder.
- Choisir un secours adapté à l'enjeu.
:::

## Passagère, ou définitive ? {#S2}

:::definition id=def-passagere titre="Erreur passagère"
Une erreur est passagère si la même demande peut réussir plus tard, sans rien changer : service débordé, panne courte, délai dépassé. Sinon elle est définitive : il faut corriger la demande, ou prévenir quelqu'un.
:::

Les services en ligne répondent avec un code. Ceux qui commencent par 4 accusent la demande, ceux qui commencent par 5 accusent le service. L'exception à retenir est `429`, « trop de demandes » : elle commence par 4, et elle est passagère. Chaque fournisseur ajoute ses détails : lis sa documentation.

:::point id=P1 type=nombre reponse="34" unite="erreurs"
Un journal contient 40 erreurs : 25 « trop de demandes », 9 pannes du service, 6 demandes mal formées. Combien méritent un nouvel essai ?
:::

## Attendre de mieux en mieux {#S3}

:::methode titre="Attendre avant de redemander"
1. Double l'attente à chaque échec : 1, 2, 4, 8 secondes.
2. Fixe un plafond.
3. Tire l'attente au hasard entre 0 et cette valeur, pour ne pas revenir avec tous les autres.
4. Si le service indique un délai, ne reviens jamais avant.
:::

:::point id=P2 type=nombre reponse="15" unite="secondes"
Tu attends 1, 2, 4, puis 8 secondes. Combien de temps as-tu attendu en tout ?
:::

## Savoir s'arrêter {#S4}

:::definition id=def-delai titre="Délai maximal"
Le délai maximal est le temps au bout duquel ton programme cesse d'attendre une réponse et considère l'appel comme un échec. Il se fixe pour chaque appel, et pour l'ensemble des essais.
:::

Voici l'appel solide complet. Le service est faux et répond ce qu'on lui a dicté ; l'attente est comptée, sans vraiment attendre :

:::python
```python
def appel_solide(service, essais, plafond):
    temps = 0
    for i in range(essais):
        code, texte = service.pop(0)
        if code == 200:
            return texte, temps
        print('essai', i + 1, ': code', code)
        if code != 429 and code < 500:
            return 'à corriger', temps
        if i < essais - 1:
            temps += min(2**i, plafond)
    return 'secours', temps

print(appel_solide([(503, ''), (429, ''), (200, 'Bonjour')], 3, 5))
print(appel_solide([(401, ''), (200, 'Bonjour')], 3, 5))
print(appel_solide([(503, ''), (503, ''), (503, '')], 3, 5))
```
:::

Trois histoires, trois issues : réussie après 3 secondes d'attente, arrêtée tout de suite, ou confiée au secours. Le hasard n'est pas dans ce programme, pour que le résultat soit toujours le même.

:::point id=P3 type=nombre reponse="33" unite="secondes"
Trois essais au plus, 10 secondes au plus chacun, et des attentes de 1 puis 2 secondes entre eux. Combien de secondes dans le pire des cas ?
:::

## Le plan B {#S5}

:::propriete id=prop-relais titre="Deux services sans lien"
Si deux services tombent sans lien entre eux, la part des demandes ratées par les deux est le produit des deux parts.
:::

:::demonstration de=prop-relais
Le second service ne reçoit que les demandes ratées par le premier : une part $p$ de toutes. Il en rate une part $q$, la même que d'habitude puisque les pannes sont sans lien. Il reste donc une part $p \times q$. Si les deux dépendent du même réseau ou du même centre de calcul, l'hypothèse est fausse, et le résultat bien moins bon.
:::

:::attention
Un délai dépassé ne veut pas dire que rien ne s'est passé. Pour une action qui engage (paiement, envoi, inscription), joins un numéro unique à la demande et vérifie avant de recommencer.
:::

:::point id=P4 type=nombre reponse="10" unite="demandes"
Un service échoue 2 % du temps. Le second, sans lien, échoue 5 % du temps. Sur 10 000 demandes, combien restent sans réponse ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Votre assistant est lent le lundi matin. Que faites-vous ? »"
On attend une méthode, pas une devinette.

--- solution ---

« Je regarde le journal du lundi : codes, durées, nombre d'essais. Si je vois des "trop de demandes", je lisse les envois et je décale les traitements qui peuvent attendre. Si les appels sont longs sans erreur, je regarde les jetons envoyés. Je fixe un délai total pour la personne, avec une réponse réduite au-delà. Et je mesure à nouveau le lundi suivant, pour savoir si j'ai vraiment amélioré quelque chose. »
:::

## Récapitulatif {#S7}

:::resume
- Passagère : attends. Définitive : corrige ou préviens.
- Double l'attente, plafonne, ajoute du hasard.
- Un délai par appel, une limite pour l'ensemble.
- Le secours dépend de l'enjeu.
- Provoque la panne pour vérifier le plan.
:::

:::references
- [mdn-http-429] couvre : code 429, délai indiqué par le service ; page vue en extrait.
- [aws-attente-hasard] couvre : délai maximal, attente croissante plafonnée, hasard, actions à ne pas répéter ; page vue en extrait.
:::
