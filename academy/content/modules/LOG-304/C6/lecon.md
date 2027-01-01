## Le catalogue est imprimé {#S1}

:::presentation
Entre la fin de 2019 et la fin de 2021, le prix du transport par conteneur a été multiplié par plus de cinq, puis il est retombé. Ce chapitre apprend à s'y préparer : partager ses achats entre contrat et prix du jour, savoir quels produits peuvent encore voyager, et écrire la règle avant la crise. L'indice cité est réel ; les prix en euros sont fictifs.
:::

:::objectifs
- Calculer une facture partagée entre contrat et prix du jour.
- Mesurer l'effet d'une flambée sur le coût moyen.
- Trouver le prix de transport à partir duquel un produit doit attendre.
- Juger une décision sur ce que l'on savait, pas sur la suite.
:::

## Contrat, ou prix du jour {#S2}

:::definition id=def-contrat titre="Contrat et comptant"
Un **contrat** fixe à l'avance un prix, et souvent un volume, pour une durée. Le prix **au comptant**, ou prix du jour, est celui du marché pour un départ proche. Le contrat protège l'acheteur quand les prix montent, et la compagnie quand ils baissent.
:::

Un indice très suivi, le SCFI, mesure le prix au comptant du conteneur au départ d'un grand port d'Asie. D'après la CNUCED, il valait 898 points en décembre 2019, 2 455 en décembre 2020, et près de 5 000 en décembre 2021. Un an plus tard, en décembre 2022, il était revenu à 1 129 points en moyenne.

:::exemple titre="Deux cents conteneurs"
150 conteneurs en contrat à 2 000 €, 50 au prix du jour à 6 000 €. Combien coûte l'année, et qu'a évité le contrat ?

--- solution ---

$150 \times 2\,000 + 50 \times 6\,000 = 600\,000$ €. Tout au prix du jour : 1 200 000 €. Le contrat a évité 600 000 €, à condition que la compagnie ait vraiment pris les conteneurs.
:::

:::attention
Un contrat peut garantir un prix sans garantir une place. Cherche le volume promis par la compagnie, et ce qu'elle paie si elle refuse. Cherche aussi ce que tu paies, toi, si tu n'as rien à charger.
:::

:::point id=P1 type=nombre unite="€" reponse="3200"
60 conteneurs sont en contrat à 2 000 €, et 40 sont achetés au prix du jour, à 5 000 €. Combien coûte un conteneur, en moyenne ?
:::

## Partager entre les deux {#S3}

:::propriete id=prop-part titre="La part, fois la hausse"
Si une part $s$ des conteneurs est achetée au prix du jour, et que ce prix monte de $h$, le coût moyen monte de $s \times h$.
:::

:::demonstration de=prop-part
Soit $c$ le prix du contrat et $p$ le prix du jour. Le coût moyen est $(1 - s) \times c + s \times p$. Après la hausse, il vaut $(1 - s) \times c + s \times (p + h)$. La différence est $s \times h$ : le prix du contrat a disparu du calcul.
:::

:::exemple titre="Une bonne année, une mauvaise"
75 % en contrat à 2 500 €. Le prix du jour vaut 2 000 ou 8 000 €. Quel est l'écart entre les deux années ?

--- solution ---

$0{,}25 \times 6\,000 = 1\,500$ €. Sans contrat, l'écart serait de 6 000 €. Le prix de cette tranquillité : les bonnes années, on paie en moyenne 2 375 € au lieu de 2 000.
:::

:::python
```python
# indice de la CNUCED, fin 2019 a fin 2022
prix = [898, 2455, 5000, 1129]
contrat = 1500   # fictif, tenu quatre ans

for s in (0, 0.25, 0.5, 1):
    c = [(1 - s) * contrat + s * p for p in prix]
    print(s, round(sum(c) / 4), round(max(c)))
```
```sortie
0 1500 1500
0.25 1718 2375
0.5 1935 3250
1 2370 5000
```
:::

:::attention
Ce tableau donne l'avantage au contrat parce que l'on connaît la suite, et que l'on suppose le contrat respecté quatre ans. Avec des prix qui baissent, l'ordre s'inverse. Le partage ne cherche pas le meilleur résultat : il évite le pire.
:::

:::point id=P2 type=nombre unite="€" reponse="1500"
Tu achètes 25 % de tes conteneurs au prix du jour. Il passe de 2 000 à 8 000 €. De combien monte ton coût moyen par conteneur ?
:::

## La règle écrite avant {#S4}

:::definition id=def-regle titre="Règle de crise"
Une **règle de crise** contient un **seuil** mesurable, une **action**, et le **nom** de la personne qui décide. Exemple : « Au-delà de 6 000 € le conteneur pendant deux semaines, les chaises de jardin attendent. Claire décide. »
:::

:::methode titre="Trouver le seuil d'un produit"
1. Compter les produits dans un conteneur, et la marge de chacun avant transport.
2. Multiplier : c'est le prix de transport qui mange toute la marge.
3. Retirer la part que l'on veut garder.
4. Écrire ce seuil à côté du produit, avec l'action prévue.
5. Chiffrer aussi l'autre choix, comme l'avion, avant d'en avoir besoin.
:::

:::exemple titre="Des lampes et des seaux"
Le conteneur coûte 9 000 €. 500 lampes laissent 24 € chacune, 2 000 seaux laissent 2 € chacun, avant transport. Qui part ?

--- solution ---

Lampes : 12 000 €, il reste 3 000 €. Seaux : 4 000 €, on perdrait 5 000 €. Les lampes partent, les seaux attendent. Mais si un client important attend les seaux, la règle peut le dire aussi : une perte choisie n'est pas une surprise.
:::

:::attention
Une règle sans nombre ne se suit pas. « Rester vigilant » ne dit pas quoi faire un jeudi soir.
:::

:::point id=P3 type=nombre unite="€" reponse="6000"
Un conteneur contient 400 produits. Chacun laisse 15 € de marge avant transport. À partir de quel prix de transport ne reste-t-il plus rien ?
:::

## Décider sans connaître la suite {#S5}

:::definition id=def-indexe titre="Contrat indexé"
Dans un **contrat indexé**, le prix suit un indice public, souvent entre un **plancher** et un **plafond**. Le plafond protège l'acheteur, le plancher protège la compagnie.
:::

:::exemple titre="Signé au sommet"
Une entreprise signe 100 conteneurs à 6 000 €. Le prix du jour tombe à 2 000 €. Elle paie 400 000 € de trop. A-t-elle mal décidé ?

--- solution ---

Le résultat ne suffit pas pour le dire. Si l'on pensait, avec de bonnes raisons, que le prix avait une chance sur deux de doubler, et si l'entreprise ne pouvait pas le supporter, signer une partie était raisonnable. Tout signer, pour deux ans, l'était moins : elle a mis tous ses conteneurs sur un seul futur.
:::

Et cela recommence. En 2024, d'après la CNUCED, le même indice valait 2 496 points en moyenne, 149 % de plus qu'en 2023.

:::attention
Après coup, tout paraît évident. Note au moment de signer ce que tu sais, ce que tu crois, et pourquoi. C'est la seule façon d'apprendre quelque chose de la suite.
:::

:::point id=P4 type=nombre unite="€" reponse="300000"
Une entreprise signe 100 conteneurs à 5 000 €. Le prix du jour tombe ensuite à 2 000 €. Combien paie-t-elle en trop, par rapport au prix du jour ?
:::

## Comme face à un proche {#S6}

:::exemple titre="La valise derrière la porte"
Quand ma sœur attendait son bébé, mon père a préparé une feuille. Quel chemin, quel chemin si le pont est fermé, qui garde le chien. Il l'a plastifiée. On s'est beaucoup moqué. À quoi a-t-elle servi ?

--- solution ---

C'est arrivé un mois trop tôt, un soir de neige. Le pont était fermé. Mon père est devenu blanc, et il s'est assis. C'est ma mère qui a pris la feuille et qui l'a lue, ligne par ligne, d'une voix de maîtresse d'école. « Étape trois : Gérard met ses chaussures. » Il a mis ses chaussures. Ma nièce a six ans. Elle sait que le chien est allé chez Mme Petit. C'était l'étape cinq.
:::

## Récapitulatif {#S7}

:::resume
Le contrat protège du prix, pas toujours du manque de place. Une flambée touche ton coût moyen selon la part achetée au prix du jour. Écris au calme, pour chaque produit, le prix de transport qui l'arrête, l'action, et qui décide. Puis juge tes choix sur ce que tu savais.
:::

:::references
- [cnuced-rmt-2022-fret] couvre : l'indice du conteneur, de la fin de 2019 à la fin de 2021.
- [cnuced-rmt-2023-fret] couvre : le sommet de 2022 et la chute qui a suivi.
- [cnuced-rmt-2025-fret] couvre : la nouvelle hausse de 2024.
:::
