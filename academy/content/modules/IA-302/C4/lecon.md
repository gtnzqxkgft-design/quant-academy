## « C'est la machine » {#S1}

:::presentation
En 2024, au Canada, une compagnie aérienne a expliqué que l'assistant de son site était seul responsable de ses réponses. Le tribunal n'a pas suivi : l'assistant fait partie du site. Une machine ne répond de rien, quelqu'un répond pour elle.
:::

:::objectifs
- Distinguer celui qui construit et celui qui déploie.
- Garder de quoi raconter ce qui s'est passé.
- Signaler et vérifier ce qu'une machine a produit.
- Préparer de bonnes questions pour un juriste.
:::

## Trois rôles {#S2}

:::definition id=def-chaine titre="La chaîne"
Le **fournisseur** construit le système et le vend sous son nom. Le **déployeur** s'en sert dans son métier. La **personne concernée** reçoit le résultat. Un déployeur peut devenir fournisseur : s'il met son nom sur le système, s'il le modifie beaucoup, ou s'il en change l'usage vers un usage à haut risque.
:::

:::point id=P1 type=nombre reponse="1"
Une société vend un système de crédit. Une banque l'achète et l'utilise. Un client demande un prêt. Parmi ces trois acteurs, combien sont **déployeurs** ?
:::

## Pouvoir raconter {#S3}

:::methode titre="Une trace utile"
1. Un numéro et une heure.
2. La version du modèle et des instructions.
3. Les numéros des documents montrés.
4. La réponse, et la décision d'une personne s'il y en a une.
5. Une durée de garde, écrite et respectée.
:::

:::point id=P2 type=nombre reponse="180" unite="jours"
Les traces sont gardées six mois. En comptant 30 jours par mois, combien de jours cela fait-il ?
:::

:::python
```python
mises = [(1, 'v1'), (30, 'v2'), (60, 'v3')]
traces = {
    812: {'jour': 41, 'documents': ['tarifs-2024'], 'relu': False},
    907: {'jour': 63, 'documents': ['tarifs-2026'], 'relu': True},
}


def version(jour):
    return [nom for debut, nom in mises if debut <= jour][-1]


def raconter(numero):
    t = traces.get(numero)
    if t is None:
        return f'n° {numero} : trace effacée ou inconnue'
    relu = 'relue par une personne' if t['relu'] else 'sans relecture'
    docs = ', '.join(t['documents'])
    return f"n° {numero} : jour {t['jour']}, {version(t['jour'])}, {docs}, {relu}"


for numero in (812, 907, 15):
    print(raconter(numero))

fiche = {'usage': 'réponses aux clients', 'données': 'questions, 30 jours', 'recours': ''}
print('à compléter :', [k for k, v in fiche.items() if not v])
```
:::

La trace 812 explique l'erreur : le modèle a lu les tarifs de 2024.

## Ce que la machine écrit {#S4}

:::attention
Celui qui publie répond de ce qu'il publie. Une image ou une vidéo réaliste et fausse doit être signalée. Pour les droits sur un contenu produit par une machine, la réponse dépend de ce qu'une personne a vraiment créé : c'est une question pour un juriste.
:::

:::point id=P3 type=nombre reponse="2"
Une fausse vidéo réaliste, un assistant qui répond aux clients, un correcteur d'orthographe. Pour combien de ces usages faut-il prévenir le public ?
:::

## Une heure avec un juriste {#S5}

:::methode titre="La page à préparer"
1. L'usage, en une phrase.
2. Les personnes concernées, et ce qu'elles risquent.
3. Les données : but, source, durée.
4. Qui construit, qui déploie.
5. Trois questions, avec la décision qui en dépend.
:::

:::point id=P4 type=nombre reponse="400" unite="€"
Un rendez-vous mal préparé prend 4 heures, à 200 € l'heure. Avec une page prête, il prend deux fois moins de temps. Combien coûte-t-il alors ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Racontez une erreur de votre système. »"
Répondre, retrouver, corriger, prévenir.

--- solution ---

« Un client nous a écrit que l'assistant lui avait donné un prix trop bas. Nous avons d'abord respecté ce prix. Puis j'ai cherché le numéro de la réponse : la version 2 avait lu un tarif de 2024, resté dans la base. J'ai retiré ce document, ajouté un contrôle sur les dates, et relu les réponses de la semaine. Onze clients étaient concernés : nous leur avons écrit. Le juriste a eu une page, avec les faits et la question à trancher. »
:::

## Récapitulatif {#S7}

:::resume
- Construire, déployer, subir : trois places.
- Changer l'usage ou mettre son nom change de rôle.
- Une trace : numéro, version, documents, décision.
- Celui qui publie répond.
- Au juriste : une page et trois questions, avant de construire.
:::

:::references
- [moffatt-air-canada] couvre : une entreprise répond de ce que dit l'assistant de son site ; décision canadienne de 2024, lue en extrait. En anglais.
- [reglement-ia-chaine] couvre : quand un déployeur devient fournisseur ; article lu en extrait. En anglais.
- [reglement-ia-deployeurs] couvre : devoirs du déployeur, journaux ; article lu en extrait. En anglais.
- [commission-ia-transparence] couvre : assistants et images truquées ; page lue en extrait. En anglais.
:::
