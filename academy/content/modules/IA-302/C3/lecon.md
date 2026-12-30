## Neuf fois sur dix {#S1}

:::presentation
Un système peut être bon en moyenne et mauvais pour quelques-uns, toujours les mêmes. On le voit avec des divisions très simples. Le plus difficile vient après : choisir ce que l'on appelle « juste ».
:::

:::objectifs
- Comparer des taux entre groupes.
- Trouver les bons candidats écartés.
- Montrer que deux mesures peuvent se contredire.
- Chercher une cause avant de corriger.
:::

## Un taux par groupe {#S2}

:::definition id=def-taux-groupe titre="Taux de retenus"
C'est la part des personnes d'un groupe que le système retient. On compare les taux de deux groupes par leur écart, en points, ou par leur rapport.
:::

:::attention
Avec trois personnes, un taux ne prouve rien. Avec trois cents, un écart de dix points demande une explication.
:::

:::point id=P1 type=nombre reponse="15" unite="points"
Groupe A : 40 retenus sur 100. Groupe B : 10 retenus sur 40. Quel est l'écart entre les deux taux ?
:::

## Les bons candidats écartés {#S3}

:::definition id=def-egalite-chances titre="Part des bons candidats retenus"
Parmi ceux qui convenaient, combien ont été retenus ? C'est le rappel, calculé pour un groupe. Deux groupes peuvent avoir le même taux de retenus et des chances très différentes pour un bon candidat.
:::

:::point id=P2 type=nombre reponse="80" unite="%"
Dans un groupe, 30 candidats convenaient et 24 ont été retenus. Quelle part des bons candidats est retenue, en % ?
:::

## Deux mesures qui se contredisent {#S4}

:::propriete id=prop-conflit titre="On ne peut pas toujours tout avoir"
Si la part de personnes qui conviennent diffère entre deux groupes, un système sans erreur donne des taux de retenus différents. Exiger le même taux oblige alors à faire des erreurs.
:::

:::demonstration de=prop-conflit
Sans erreur, on retient exactement ceux qui conviennent. Le taux de retenus d'un groupe est donc sa part de personnes qui conviennent. Si ces parts diffèrent, les taux diffèrent. Pour les rendre égaux, il faut retenir quelqu'un qui ne convient pas, ou écarter quelqu'un qui convient.
:::

:::python
```python
def groupe(taille, conviennent, retenus_bons, retenus_autres):
    return {
        'retenus': 100 * (retenus_bons + retenus_autres) / taille,
        'bons retenus': 100 * retenus_bons / conviennent,
        'erreurs': conviennent - retenus_bons + retenus_autres,
    }


choix = {
    'sans erreur': (groupe(100, 60, 60, 0), groupe(100, 30, 30, 0)),
    'même taux, on monte B': (groupe(100, 60, 60, 0), groupe(100, 30, 30, 30)),
    'même taux, on baisse A': (groupe(100, 60, 30, 0), groupe(100, 30, 30, 0)),
}
for nom, (a, b) in choix.items():
    print(nom)
    for mesure in ('retenus', 'bons retenus'):
        print(f'  {mesure} : A {a[mesure]:.0f} %, B {b[mesure]:.0f} %')
    print('  erreurs :', a['erreurs'] + b['erreurs'])
```
:::

:::point id=P3 type=nombre reponse="60"
Dans A, 30 % des candidats sont retenus. B compte 200 candidats. Combien faut-il en retenir dans B pour avoir le même taux ?
:::

## Trouver la cause, puis agir {#S5}

:::methode titre="Devant un écart"
1. Vérifier qu'il y a assez de personnes.
2. Lire des dossiers écartés à tort.
3. Chercher la cause : exemples du passé, groupe trop rare, mot qui trahit, règle qui pénalise.
4. Corriger, et mesurer à nouveau dans chaque groupe.
5. Continuer à mesurer, avec une alerte.
:::

:::attention
Mesurer demande parfois une donnée sensible. Un juriste dit comment faire sans créer un fichier dangereux.
:::

:::point id=P4 type=nombre reponse="12"
Dans A, 50 % des candidats sont retenus. B compte 80 candidats, dont 28 retenus. Combien de personnes de plus faut-il retenir dans B pour atteindre le même taux ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Comment vérifiez-vous qu'un système est équitable ? »"
Les groupes, les deux mesures, la cause, la décision.

--- solution ---

« Je calcule deux nombres par groupe : la part des retenus, et la part des bons candidats retenus. Pour le second, je fais relire des refus au hasard. Un jour, l'écart était de quinze points. En lisant les dossiers, j'ai vu qu'un an sans emploi faisait perdre des places : cela touchait surtout les parents. On a retiré cette règle, et l'écart est tombé à quatre points. Le responsable a validé par écrit la mesure que nous suivons. »
:::

## Récapitulatif {#S7}

:::resume
- Une moyenne cache des groupes : un taux pour chacun.
- Les bons candidats écartés ne se plaignent pas : on les cherche.
- Deux mesures d'équité peuvent se contredire.
- Le choix revient à un responsable, par écrit.
- La cause d'abord, la correction ensuite.
:::

:::references
- [arxiv-equite-compromis] couvre : quand les groupes diffèrent au départ, plusieurs mesures d'équité ne peuvent pas être vraies ensemble ; page lue en extrait. En anglais.
- [cnil-ia-conformite] couvre : des données fidèles au monde peuvent reproduire une discrimination, d'où la vérification des biais ; page lue en extrait.
:::
