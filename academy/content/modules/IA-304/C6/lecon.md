## Une phrase qui rassure {#S1}

:::presentation
Un modèle écrit une note de crédit en une minute. Elle est claire, bien rangée, et contient parfois une phrase que rien ne prouve. Le travail de l'analyste commence là : relier, vérifier, juger, signer.
:::

:::objectifs
- Relier chaque phrase à une page qui la prouve.
- Repérer la phrase qui ne repose sur rien.
- Dire ce que fait la machine, et ce que fait la personne.
- Relire d'abord ce qui décide.
:::

## Une phrase, une page {#S2}

:::definition id=def-appui titre="Une phrase appuyée"
La page citée dit la **même chose** que la phrase, pas moins. Une hausse demande deux années. Une cause demande que la page parle de la cause. L'avis de la société se cite comme un avis.
:::

:::point id=P1 type=nombre reponse="75" unite="%"
Une note contient 24 phrases. 18 sont vraiment prouvées par leur page. Quelle part de la note est appuyée ?
:::

## La phrase sans appui {#S3}

:::methode titre="Trois sortes de phrases"
1. **Fait** : on ouvre la page, on lit.
2. **Calcul** : on le refait en Python.
3. **Avis** : on le présente comme un avis, avec les faits qui le portent.
4. Tout le reste est à prouver, ou à retirer.
:::

:::point id=P2 type=nombre reponse="2"
Laquelle de ces phrases ne peut pas être vérifiée ? 1. « Ventes : 500 M€ [p. 41]. » 2. « La société est très solide. » 3. « Dette : 90 M€ [p. 61]. »
:::

:::python
```python
import re

pages = {
    41: 'Ventes : 500 millions. Exercice précédent : 463.',
    58: 'Trésorerie : 70 millions. Dépenses mensuelles : 5.',
    61: 'Dettes financières : 90 millions.',
}
note = [
    'Les ventes passent de 463 à 500 M€ [p. 41].',
    'La société est solide.',
    'La dette vaut 900 M€ [p. 61].',
    'La trésorerie vaut 70 M€ [p. 58].',
]

for i, phrase in enumerate(note, 1):
    lien = re.search(r'\[p\. (\d+)\]', phrase)
    if lien is None:
        print(i, 'À PROUVER :', phrase)
        continue
    texte = phrase[:lien.start()]
    connus = re.findall(r'\d+', pages[int(lien.group(1))])
    absents = [n for n in re.findall(r'\d+', texte) if n not in connus]
    print(i, f'nombre absent de la page : {absents}' if absents else 'nombres retrouvés')
```
:::

Le programme arrête deux phrases sur quatre. Il ne dit pas si les deux autres sont bien comprises : cela reste ton travail.

## Qui écrit, qui signe ? {#S4}

:::attention
Le modèle trouve et rédige. Python calcule. La personne choisit les questions, vérifie, recommande et **signe**. Elle dit aussi que l'IA a servi, et n'y met que des documents autorisés.
:::

:::point id=P3 type=nombre reponse="3"
Une note signée contient une erreur. Qui en répond devant le comité ? 1. le modèle ; 2. l'éditeur du modèle ; 3. la personne qui a signé.
:::

## Relire vite et bien {#S5}

:::definition id=def-relecture titre="Une relecture en trois couches"
**Programme** : tous les nombres, toutes les pages présentes. **Personne** : toutes les phrases qui portent la décision. **Hasard** : une phrase sur cinq parmi les autres. Si l'échantillon est mauvais, on reprend tout.
:::

:::point id=P4 type=nombre reponse="60" unite="minutes"
30 phrases à vérifier, 2 minutes chacune. Combien de temps faut-il ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Montrez-moi votre note. »"
La page, la preuve, la limite.

--- solution ---

« Une page, vingt-deux phrases. Chaque fait porte sa page, chaque ratio se recalcule avec mon programme. Le modèle a trouvé les passages et proposé un texte. J'ai ouvert les pages des neuf phrases qui décident, et tiré au sort trois des autres. J'ai retiré deux phrases que rien ne prouvait. La recommandation est la mienne. Ce que je n'ai pas pu vérifier : la valeur des stocks, et je l'écris. »
:::

## Récapitulatif {#S7}

:::resume
- Une phrase, une page qui dit la même chose.
- Fait, calcul, avis : trois vérifications.
- « Rien trouvé » ne veut pas dire « rien ».
- La machine prépare, la personne signe.
- On relit d'abord ce qui décide.
:::

:::references
- [loreal-urd-2025] couvre : un vrai rapport annuel, pour écrire ta première note vérifiable.
- [stanford-ir-livre] couvre : retrouver le passage qui répond à une question. En anglais.
:::
