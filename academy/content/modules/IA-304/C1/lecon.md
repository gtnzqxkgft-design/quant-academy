## Quatre mille deux cent dix-huit {#S1}

:::presentation
Un modèle peut lire un rapport annuel en quelques secondes. Il peut aussi rendre un nombre de la mauvaise année, dans la mauvaise unité, sans le dire. Les comptes ont une chance rare : ils sont pleins d'égalités. On s'en sert pour le contrôler.
:::

:::objectifs
- Extraire un chiffre avec son unité, son année et son périmètre.
- Lire les signes d'un tableau comptable.
- Contrôler par une égalité.
- Suivre un écart jusqu'à son erreur.
:::

## Un chiffre complet {#S2}

:::definition id=def-etiquettes titre="Quatre étiquettes et une preuve"
**Valeur** : le nombre. **Unité** : €, k€ ou M€. **Année** : celle de l'en-tête. **Périmètre** : tout le groupe, ou une partie. **Preuve** : la ligne recopiée et la page.
:::

:::point id=P1 type=nombre reponse="8.45" unite="M€"
Un tableau « en milliers d'euros » affiche 8 450. Combien cela fait-il en millions d'euros ?
:::

## Lire un tableau {#S3}

:::attention
Des parenthèses veulent dire « moins ». Un tiret veut dire zéro. L'année la plus récente est souvent à gauche. L'unité est écrite une seule fois, en haut : si le tableau est coupé, envoie l'en-tête avec la suite.
:::

:::point id=P2 type=nombre reponse="850" unite="M€"
Un tableau, en M€ : « Marge 1 200 » puis « Salaires (350) ». Que reste-t-il ?
:::

## Contrôler par une égalité {#S4}

:::propriete id=prop-egalites titre="Trois égalités"
Actif = capitaux propres + dettes. Résultat = produits − charges. Trésorerie de fin = trésorerie de début + variation.
:::

:::point id=P3 type=nombre reponse="75"
Un modèle a lu : produits 940, charges 865, résultat 70. D'après les deux premiers nombres, quel devrait être le résultat ?
:::

:::python
```python
TEXTE = """Ventes|1 940|1 802
Charges|(1 865)|(1 733)
Autres produits|12|-
Résultat|78|69"""


def lire(case):
    t = case.replace(' ', '')
    if t == '-':
        return 0
    return -int(t[1:-1]) if t.startswith('(') else int(t)


lignes = {}
for ligne in TEXTE.split('\n'):
    nom, *cases = ligne.split('|')
    lignes[nom] = [lire(c) for c in cases]

for k, annee in enumerate((2026, 2025)):
    calcule = sum(v[k] for nom, v in lignes.items() if nom != 'Résultat')
    lu = lignes['Résultat'][k]
    ecart = calcule - lu
    piste = 'deux chiffres échangés ?' if ecart and ecart % 9 == 0 else ''
    print(annee, 'calculé', calcule, 'lu', lu, 'écart', ecart, piste)
```
:::

En 2025, tout tombe juste. En 2026, l'écart vaut 9 : le modèle a lu 78, le rapport disait 87.

## Quand ça ne tombe pas juste {#S5}

:::methode titre="Suivre un écart"
1. L'écart est-il un simple arrondi ?
2. Est-il égal à une ligne ? Elle a été oubliée.
3. Se divise-t-il par 9 ? Deux chiffres ont pu être échangés.
4. Sinon, rouvre la page et compare la ligne recopiée.
5. Corrige à la main, et garde le cas pour tes tests.
:::

:::point id=P4 type=nombre reponse="90"
Le rapport dit 540. Le modèle a lu 450. Quel est l'écart ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Une IA peut-elle lire nos comptes ? »"
Lire, contrôler, signaler.

--- solution ---

« Oui, si on la contrôle. Je lui demande chaque chiffre avec son unité, son année et sa ligne recopiée. Python fait tous les calculs. Puis trois égalités vérifient l'ensemble : le bilan, le résultat, la trésorerie. Sur vingt rapports, elles ont signalé 5 % des nombres. Une personne les a relus en deux heures. Un nombre illisible reste marqué comme tel : je n'en invente jamais un. »
:::

## Récapitulatif {#S7}

:::resume
- Valeur, unité, année, périmètre, preuve.
- Parenthèses : moins. Tiret : zéro.
- Le modèle lit, Python calcule.
- Trois égalités, une petite tolérance, un échantillon relu.
- Un écart a souvent une signature.
:::

:::references
- [loreal-urd-2025] couvre : un vrai rapport annuel, pour s'entraîner à trouver l'unité, l'année et le périmètre.
:::
