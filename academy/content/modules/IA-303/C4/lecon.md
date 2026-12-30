## Deux cents utilisateurs {#S1}

:::presentation
Beaucoup de bons outils meurent fermés. La raison est rarement technique : l'outil est trop loin du travail, il a menti une fois, ou il ne sert à rien à cette personne-là. On le découvre en regardant, pas en insistant.
:::

:::objectifs
- Mesurer l'usage réel, trois mois après.
- Trouver ce qui arrête les gens.
- Former avec leurs propres dossiers.
- Garder une confiance bien réglée.
:::

## Qui s'en sert vraiment ? {#S2}

:::definition id=def-actif titre="Utilisateur actif"
Une personne qui a ouvert l'outil d'elle-même dans les sept derniers jours. On compare les actifs à **tous ceux qui ont l'outil**, et on suit cette part chaque semaine.
:::

:::point id=P1 type=nombre reponse="25" unite="%"
120 personnes ont l'outil. 30 l'ont ouvert cette semaine. Quelle est la part d'utilisateurs actifs ?
:::

## Pourquoi il reste fermé {#S3}

:::definition id=def-obstacles titre="Quatre obstacles"
**Trop loin** : il faut quitter son travail pour l'ouvrir. **Trop lent** : on va plus vite sans lui. **Pas utile** : il répond à une question que la personne n'a pas. **Pas de confiance** : il s'est trompé une fois, au mauvais moment.
:::

:::point id=P2 type=nombre reponse="10" unite="minutes"
Recopier une réponse prend 40 secondes. Une personne le fait 15 fois par jour. Combien de minutes y passe-t-elle ?
:::

:::python
```python
visites = {
    'ana': [1, 3, 8, 15, 22, 29, 36],
    'ben': [1],
    'cleo': [2, 9, 16],
    'dan': [1, 4],
    'eli': [5, 12, 19, 26, 33, 40],
}


def actifs(jour):
    return sorted(p for p, jours in visites.items()
                  if any(jour - 7 < j <= jour for j in jours))


for semaine in range(1, 7):
    presents = actifs(7 * semaine)
    print('semaine', semaine, ':', len(presents), presents)

partis = sorted(set(visites) - set(actifs(42)))
print('à aller voir :', partis)

raisons = ['recopier', 'erreur', 'recopier', 'pas utile', 'recopier']
for r in sorted(set(raisons), key=lambda k: (-raisons.count(k), k)):
    print(raisons.count(r), r)
```
:::

Cinq personnes au début, deux à la fin. Le programme donne la liste de celles à aller voir, puis la première chose à corriger.

## Apprendre à s'en servir {#S4}

:::methode titre="Une heure de formation"
1. Chacun apporte trois de ses dossiers.
2. On en fait un ensemble, deux seul.
3. On cherche une erreur cachée dans trois réponses.
4. On note ce que l'outil ne doit pas faire.
5. On nomme un relais dans l'équipe.
:::

:::point id=P3 type=nombre reponse="10" unite="heures"
40 personnes, par groupes de 8, pendant 2 heures par groupe. Combien d'heures la personne qui forme y passe-t-elle ?
:::

## Ni trop, ni trop peu {#S5}

:::attention
Plus un outil a raison, moins on le relit. Glisse de temps en temps des erreurs connues, dis à l'équipe que tu le fais, et regarde ensemble celles qui passent.
:::

:::point id=P4 type=nombre reponse="3"
Sur 20 réponses, 10 sont fausses exprès. L'équipe en repère 7. Combien de réponses fausses a-t-elle acceptées ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Pourquoi votre outil est-il utilisé ? »"
Un échec au départ, une visite, un changement, un nombre.

--- solution ---

« Le premier mois, douze personnes sur soixante l'ouvraient. J'ai passé deux matinées avec elles et avec les autres. Il fallait changer d'écran et recopier : quarante secondes à chaque fois. Nous avons mis l'outil dans leur logiciel. Trois mois après, trente-huit personnes l'ouvraient chaque semaine. Et chaque mois, nous glissons dix erreurs connues : l'équipe en trouve huit. »
:::

## Récapitulatif {#S7}

:::resume
- Installé n'est pas utilisé : compte ceux qui reviennent.
- Trop loin, trop lent, pas utile, pas de confiance.
- On regarde les gens travailler avant de corriger.
- Une heure, leurs dossiers, des erreurs à trouver.
- L'habitude endort : on glisse des erreurs connues.
:::

:::references
- [brynjolfsson-ia-travail] couvre : ceux qui suivent davantage les suggestions gagnent davantage ; article lu en extrait. En anglais.
:::
