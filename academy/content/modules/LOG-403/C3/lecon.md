## Six mois aux commandes {#S1}

:::presentation
Diriger, c'est surtout décider avant de savoir. Ce chapitre te met aux commandes pendant six mois. Chaque mois apporte un imprévu : un fournisseur muet, une machine trop belle, un lancement fragile, des ventes folles. Tu apprends à calculer jusqu'à quand attendre, à essayer petit, à imaginer l'échec avant qu'il arrive, et à tenir le carnet qui te dira, à la fin, si tu te connais. L'entreprise est fictive. Les faits réels portent leur source.
:::

:::objectifs
- Trouver la date où il sera trop tard, et décider avant.
- Chiffrer ce que vaut un essai.
- Transformer des inquiétudes en une liste courte, avec des noms.
- Noter ce que l'on attend, et mesurer si l'on se connaît.
:::

## Décider avant de savoir {#S2}

:::definition id=def-attendre titre="Le prix de l'attente"
Ce que coûtent les jours qui passent, moins ce que l'information rapporte. Une information ne vaut d'être attendue que si elle peut **changer le choix** et **arriver à temps**.
:::

:::methode titre="Trouver la date limite"
1. Écrire le jour où tout doit être prêt.
2. Retirer les délais : fabriquer, livrer, installer.
3. Retirer une marge.
4. Écrire la date obtenue là où tout le monde la voit.
5. Jusqu'à cette date, chercher à savoir. Ce jour-là, choisir.
:::

:::exemple titre="Le premier mois"
Le fournisseur de moteurs ne répond plus. Il reste douze jours, et un autre livre en neuf. Que fais-tu pendant les trois jours ?

--- solution ---

Le premier jour, tu comptes les moteurs et tu appelles l'autre fournisseur, sans commander. Le deuxième, tu demandes à quelqu'un de passer chez l'ancien, s'il n'est pas loin. Le troisième, tu choisis, avec ce que tu as. Ces trois jours ne sont pas de l'attente. Ils sont pleins. Une bonne attente a un programme et une fin.
:::

:::attention
Ne rien décider est aussi une décision. Elle a un prix, et personne ne la signe.
:::

:::point id=P1 type=nombre unite="€" reponse="500"
Attendre dix jours coûte 200 € par jour. L'information que l'on attend fera gagner 1 500 €. Combien perd-on à attendre ?
:::

## Essayer petit {#S3}

:::definition id=def-essai titre="Une porte qui s'ouvre dans les deux sens"
Certaines décisions se défont : on revient en arrière pour pas cher. D'autres non. On prend les premières vite. Pour les secondes, on cherche un **essai** : une petite version, courte, que l'on peut défaire.
:::

:::propriete id=prop-essai titre="Ce que vaut un essai"
Une idée est mauvaise avec une probabilité $p$, et elle ferait alors perdre $L$. Un essai de prix $c$ donne la bonne réponse. En moyenne, il fait gagner $p L - c$ par rapport à « foncer ». Il vaut donc la peine dès que $c < p L$.
:::

:::demonstration de=prop-essai
Sans essai, on perd $L$ avec la probabilité $p$, et rien sinon : la perte moyenne vaut $p L$. Avec l'essai, on paie $c$ à chaque fois, et l'on ne perd plus $L$, puisque l'on renonce quand la réponse est mauvaise. La différence vaut $p L - c$. Ce calcul suppose trois choses : l'essai dit vrai, on écoute sa réponse, et attendre ne coûte rien. Dans la vraie vie, vérifie les trois.
:::

:::attention
Un essai dans le meilleur magasin mesure le meilleur magasin.
:::

:::point id=P2 type=nombre unite="€" reponse="1100"
Un essai coûte 400 €. Une fois sur quatre, il évite une erreur à 6 000 €. Combien fait-il gagner en moyenne ?
:::

## Imaginer l'échec {#S4}

:::definition id=def-echec titre="L'échec raconté d'avance"
Avant de commencer, on imagine que le projet a échoué, et chacun écrit pourquoi. Gary Klein, qui a proposé cette méthode, l'appelle *premortem* en anglais : l'examen que l'on fait **avant**, et non après.
:::

:::exemple titre="Pourquoi cela marche"
Dans une réunion, une personne sait que l'étiquette est mauvaise. Elle se tait. Pourquoi se tait-elle, et que change la méthode ?

--- solution ---

Elle se tait parce que tout le monde a l'air content. Dire « ça va rater », c'est gâcher la fête. Quand la consigne est « c'est raté, trouvez pourquoi », se taire devient la mauvaise réponse. Celui qui trouve le meilleur ennui a bien travaillé. On n'a pas changé les gens. On a changé ce qu'on leur demandait, et c'est tout le sujet de ce module.
:::

:::attention
Un risque moyen de 1 500 € ne coûtera jamais 1 500 €. Il coûtera zéro, ou beaucoup plus. Vérifie que tu peux payer le « beaucoup plus ».
:::

:::point id=P3 type=nombre unite="€" reponse="1400"
Un premier risque a 10 % de chances d'arriver et coûte 8 000 €. Un second a 30 % de chances et coûte 2 000 €. Combien coûtent-ils ensemble, en moyenne ?
:::

## Tenir son carnet {#S5}

:::definition id=def-carnet titre="Carnet de décisions"
Un cahier où l'on écrit, **avant de connaître la fin** : le choix, les autres choix possibles, ce que l'on attend, avec un pourcentage, et l'état dans lequel on est. On le relit plus tard, sans rien corriger.
:::

:::python
```python
v = [900, 1050, 1200, 700, 1000]

def jouer(regle):
    s, n, m = 100, 1000, 0
    for x in v:
        s = s + n - x
        if s < 0:
            m = m - s
            s = 0
        n = regle(x)
    return m, s

print(jouer(lambda x: x))
print(jouer(lambda x: 1000))
```
```sortie
(100, 200)
(50, 300)
```
:::

:::exemple titre="Courir après le mois d'avant"
Ce programme joue cinq mois deux fois. La première règle fabrique ce que l'on a vendu le mois d'avant. La seconde fabrique 1 000, toujours. Il affiche les ventes manquées, puis le stock final. Que dit-il ?

--- solution ---

Sur ces cinq mois, la règle qui réagit à tout manque deux fois plus de ventes : 100, contre 50. La règle fixe finit avec un peu plus de stock. Pourquoi cet écart ? La première règle fabrique beaucoup juste après un gros mois, et peu juste après un petit. Elle arrive à chaque fois en retard. Ce n'est qu'un exemple, avec cinq nombres choisis : si les ventes montaient vraiment, la règle fixe perdrait. C'est pour cela que l'on tient un carnet : pour voir, après coup, si l'on a réagi à un changement ou à un hasard.
:::

:::attention
Ne corrige jamais une vieille page. Écris à côté, avec une autre date.
:::

:::point id=P4 type=nombre unite="décisions" reponse="12"
Tu as écrit « sûr à 80 % » sous 15 décisions. Si tu te connais bien, combien doivent bien tourner ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le carnet de la météo"
Mon grand-père notait, chaque soir, le temps qu'il ferait le lendemain. « Pluie, je crois. » Le lendemain, il ajoutait « raison », ou « tort ». Quarante ans de cahiers. Qu'y avait-il, à la dernière page ?

--- solution ---

On les a trouvés dans l'armoire, rangés par année. Il avait raison six fois sur dix. Il le savait : il l'avait calculé, au dos. À la dernière page, l'écriture tremblait. Ce n'était plus la météo. « Demain : les petits viennent déjeuner. Certain. » Nous étions venus. Ma grand-mère avait pris son stylo, et elle avait écrit, dessous, bien droit : « Raison. »
:::

## Récapitulatif {#S7}

:::resume
Cherche d'abord la date où il sera trop tard. N'attends une information que si elle peut changer ton choix. Essaie petit, dans un endroit ordinaire, avec une date de fin. Raconte l'échec avant de commencer, et donne un nom aux trois plus gros risques. Écris ce que tu attends, avec un pourcentage. Relis, et corrige tes certitudes.
:::

:::references
- [premortem-klein] couvre : raconter l'échec avant de commencer.
- [fischhoff-1975] couvre : connaître la fin change le souvenir de ce que l'on croyait.
- [carnet-kahneman] couvre : le conseil du cahier, rapporté de seconde main.
- [mit-15-762j] couvre : stocks et décisions quand la suite est incertaine.
:::
