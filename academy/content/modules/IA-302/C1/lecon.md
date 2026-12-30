## La même machine, deux vies {#S1}

:::presentation
Le règlement européen ne juge pas les modèles. Il juge ce que l'on en fait. Tu apprendras à ranger un usage, à dire ce qu'il demande et à lire une date. Ce cours donne une méthode, pas un avis juridique.
:::

:::objectifs
- Ranger un usage parmi quatre niveaux.
- Voir quand un usage change de niveau.
- Dire les devoirs de celui qui utilise.
- Lire un calendrier d'application.
:::

## Quatre niveaux {#S2}

:::definition id=def-niveaux titre="Les quatre niveaux"
**Interdit** : noter les citoyens, lire les émotions des salariés. **Haut risque** : décider pour l'emploi, l'école, le crédit ; permis sous conditions. **Transparence** : une personne parle à une machine, ou voit une image fabriquée ; il faut le dire. **Minimal** : le reste.
:::

:::point id=P1 type=nombre reponse="1"
Voici quatre usages : trier des CV, filtrer le spam, noter les citoyens, répondre sur le site d'une boutique. Combien sont à **haut risque** ?
:::

## L'usage décide {#S3}

:::attention
Un même outil peut changer de niveau sans changer de code. Tenir la liste des usages compte autant que tenir la liste des outils.
:::

:::point id=P2 type=nombre reponse="2"
Un outil de texte sert à résumer des articles, trier des candidats, corriger des fautes et accorder des crédits. Combien de ces usages sont à haut risque ?
:::

## Ce que la règle demande {#S4}

:::definition id=def-roles titre="Fournisseur et déployeur"
Le **fournisseur** construit le système et le met sur le marché. Le **déployeur** s'en sert dans son métier. Pour un usage à haut risque, le déployeur fait surveiller le système par une personne formée, garde les journaux au moins six mois et prévient les personnes concernées.
:::

Les amendes ont un plafond : jusqu'à 35 millions d'euros ou 7 % du chiffre d'affaires mondial pour une pratique interdite, jusqu'à 15 millions ou 3 % pour d'autres manquements, le plus élevé des deux. Des règles à part existent pour les petites entreprises.

:::point id=P3 type=nombre reponse="70" unite="M€"
Une grande entreprise a un chiffre d'affaires mondial de 1 000 M€. Plafond pour une pratique interdite : le plus élevé entre 35 M€ et 7 %. Combien, en M€ ?
:::

## Lire le calendrier {#S5}

:::methode titre="Avant de citer une date"
1. Ouvrir le texte officiel dans sa version à jour.
2. Trouver l'article qui fixe la date.
3. Regarder à quoi elle s'applique, et à qui.
4. Noter le jour où tu l'as lue.
:::

Le règlement a été modifié en juillet 2026. D'après les pages de la Commission lues fin décembre 2026, les interdictions s'appliquent depuis février 2025, l'obligation de prévenir depuis août 2026, le haut risque pour l'emploi et le crédit s'appliquera le 2 décembre 2027, et celui des produits le 2 août 2028.

:::python
```python
regles = {
    'pratiques interdites': (2025, 2, 2),
    "prévenir qu'on parle à une IA": (2026, 8, 2),
    'haut risque : emploi, crédit': (2027, 12, 2),
    'haut risque : dans un produit': (2028, 8, 2),
}


def etat(jour):
    print('au', '/'.join(str(x) for x in reversed(jour)))
    for nom, debut in regles.items():
        if debut <= jour:
            print('  en vigueur :', nom)
        else:
            mois = (debut[0] - jour[0]) * 12 + debut[1] - jour[1]
            print(f'  dans {mois} mois :', nom)


def plafond(ca, fixe, part):
    return max(fixe, part * ca / 100)


etat((2027, 3, 15))
for ca in (100, 500, 2000):
    print(ca, 'M€ ->', round(plafond(ca, 35, 7), 1), 'M€ au plus')
```
:::

:::point id=P4 type=nombre reponse="11" unite="mois"
Nous sommes le 2 janvier 2027. Les règles du recrutement s'appliquent le 2 décembre 2027. Combien de mois reste-t-il ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Votre projet est-il concerné ? »"
L'usage, la conséquence, la limite de ce que tu sais.

--- solution ---

« Mon moteur aide un élève à réviser. Il ne donne aucune note officielle, et personne n'est admis ou refusé à cause de lui. Je le range donc du côté de la transparence : l'élève sait qu'il parle à une machine. Si une école voulait s'en servir pour décider d'un passage, ce serait un autre projet, à haut risque. Je ferais confirmer les deux points par un juriste. »
:::

## Récapitulatif {#S7}

:::resume
- Quatre niveaux : interdit, haut risque, transparence, minimal.
- L'usage décide, pas l'outil.
- Celui qui utilise a ses propres devoirs.
- Le plafond : le plus élevé entre un montant et une part.
- Une date se cite avec son article et le jour de lecture.
:::

:::references
- [reglement-ia] couvre : règlement de 2024 modifié en 2026 ; annonce de la Commission lue en extrait.
- [commission-ia-calendrier] couvre : interdictions appliquées depuis le 2 février 2025 ; page lue en extrait. En anglais.
- [commission-ia-questions] couvre : dates d'application du haut risque, crédit et assurance ; page lue en extrait. En anglais.
- [commission-ia-transparence] couvre : prévenir la personne qui parle à une IA ; page lue en extrait. En anglais.
- [reglement-ia-deployeurs] couvre : surveillance humaine, journaux gardés au moins six mois, information ; article lu en extrait. En anglais.
- [reglement-ia-sanctions] couvre : plafonds des amendes ; article lu en extrait. En anglais.
:::
