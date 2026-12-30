## Deux minutes {#S1}

:::presentation
Un bon projet mal présenté est refusé. Une direction ne veut pas tout comprendre : elle veut décider. Donne-lui la décision, un chiffre, un risque et une demande. Le reste attend dans l'annexe.
:::

:::objectifs
- Commencer par la décision.
- Choisir un seul chiffre, avec sa condition.
- Répondre à « et si ça se trompe ? ».
- Écrire un dossier de trois pages.
:::

## La décision d'abord {#S2}

:::methode titre="Cinq phrases"
1. **Décision** : ce que tu proposes.
2. **Problème** : ce qui coûte aujourd'hui.
3. **Preuve** : ce que l'essai a montré.
4. **Risque** : ce qui peut mal tourner, et la protection.
5. **Demande** : l'accord, la somme, la date.
:::

:::point id=P1 type=nombre reponse="260" unite="mots"
Tu parles à 130 mots par minute. Combien de mots tiennent en deux minutes ?
:::

## Un seul chiffre {#S3}

:::definition id=def-chiffre titre="Le bon chiffre"
Il parle du travail de ceux qui écoutent. Il est arrondi. Il se vérifie. Et il voyage avec sa condition : « 18 000 € par an, **tant que** l'on relit les prix ».
:::

:::point id=P2 type=nombre reponse="24000" unite="€"
Un projet rapporte 3 000 € net par mois et coûte 12 000 € au départ. Combien rapporte-t-il la première année ?
:::

:::python
```python
discours = {
    'décision': "Je propose de lancer l'assistant dans une équipe de douze personnes.",
    'problème': "Aujourd'hui, préparer une réponse prend six minutes, quarante fois par jour.",
    'preuve': "L'essai l'a ramenée à quatre minutes, erreurs comprises, avec deux groupes tirés au sort.",
    'risque': "Une date peut être fausse : une personne relit, et nous pouvons couper en une minute.",
    'demande': "J'ai besoin de votre accord avant le 15 mars, et de 12 000 euros.",
}

total = 0
for partie, texte in discours.items():
    n = len(texte.split())
    total += n
    print(f'{partie:<9} {n:>3} mots  {round(n / 130 * 60):>3} s')
print('total', total, 'mots,', round(total / 130 * 60), 's')
print('il reste', 120 - round(total / 130 * 60), 's pour un exemple')
```
:::

Cinq phrases suffisent. Le temps qui reste sert à raconter une seule histoire vraie.

## Et si ça se trompe ? {#S4}

:::methode titre="Répondre à la crainte"
1. Un nombre : combien de fois.
2. Une protection : qui le voit, et comment.
3. Un arrêt : en combien de temps on coupe.
4. Si tu ne sais pas : « je vous réponds avant jeudi », et tu tiens la date.
:::

:::point id=P3 type=nombre reponse="3"
Un outil fait 30 erreurs par mois. La relecture en trouve 90 %. Combien d'erreurs arrivent au client chaque mois ?
:::

## Trois pages, pas trente {#S5}

:::definition id=def-dossier titre="Le dossier de décision"
**Page 1** : la décision, le chiffre, la demande. **Page 2** : le problème et la preuve. **Page 3** : les risques, les options, dont « ne rien faire », et ce que l'on ne sait pas. **Annexe** : tout le reste.
:::

:::point id=P4 type=nombre reponse="90" unite="%"
Un directeur lit 3 pages d'un dossier de 30 pages. Quelle part du dossier n'a-t-il pas lue ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Convainquez-moi en deux minutes. »"
Les cinq phrases, puis une histoire.

--- solution ---

« Je propose de lancer un assistant dans une équipe du service client. Aujourd'hui, préparer une réponse prend six minutes. Notre essai, avec deux groupes tirés au sort, l'a ramenée à quatre, erreurs comprises : environ 18 000 € par an. Le risque, c'est une date fausse. Une personne relit, et nous pouvons couper en une minute. J'ai besoin de 12 000 € et de votre accord avant le 15 mars. Une conseillère m'a dit : je finis à l'heure, maintenant. »
:::

## Récapitulatif {#S7}

:::resume
- Décision, problème, preuve, risque, demande.
- Un chiffre rond, avec sa condition.
- Un taux, une protection, un arrêt.
- Trois pages, le reste en annexe.
- « Ne rien faire » est toujours une option.
:::

:::references
- [google-regles-ml] couvre : garder le premier projet simple, et mesurer avant d'aller plus loin ; guide lu en extrait.
:::
