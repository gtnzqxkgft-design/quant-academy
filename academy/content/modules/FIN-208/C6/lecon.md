## « Réponse avant ce soir » {#S1}

:::presentation
Un client lointain demande un prix, dans sa monnaie, pour un blé livré chez lui. Ce chapitre assemble tout le module : les coûts, le contrat, le change, les règles d'importation, le choix d'une origine. Il se termine par une note de deux pages, celle que lit un responsable avant de signer.
:::

:::objectifs
- Dire ce que comprend un prix FOB ou CFR.
- Convertir un prix, et protéger une marge contre le change.
- Tenir compte de la qualité exigée, des droits et des contingents.
- Comparer plusieurs origines dans un tableau.
- Écrire une note courte, avec des sources et des limites.
:::

Les prix, les droits et les pays de ce chapitre sont fictifs.

## Où s'arrête ton prix ? {#S2}

:::definition id=def-incoterms titre="Trois contrats de livraison"
Les **Incoterms** sont des règles internationales, en trois lettres, qui disent qui paie quoi, et quand le risque change de mains.

- **EXW** (départ silo) : l'acheteur vient chercher la marchandise.
- **FOB** : le vendeur paie tout, jusqu'à la marchandise chargée à bord au port de départ.
- **CFR** : le vendeur paie aussi la traversée, jusqu'au port du client.
:::

En FOB comme en CFR, le risque passe à l'acheteur quand la marchandise est à bord, au départ.

| Étape | € par tonne | Total |
|---|---|---|
| Silo | 200 | 200 (EXW) |
| Train | 12 | 212 |
| Port et chargement | 8 | 220 (FOB) |
| Bateau | 25 | 245 (CFR) |

:::point id=P1 type=nombre reponse="230" unite="€" tolerance="0.5"
Silo 210 €, train 14 €, port 6 €, bateau 30 €. Quel est le coût en FOB ?
:::

## Des euros aux dollars {#S3}

:::propriete id=prop-change titre="Convertir"
Si 1 € vaut $c$ dollars, alors un prix de $p$ euros vaut $p \times c$ dollars, et un prix de $d$ dollars vaut $\frac{d}{c}$ euros.
:::

Entre la signature et le paiement, le cours bouge. Vendre les dollars **à terme** le jour de la signature fixe le cours, donc la marge.

:::point id=P2 type=nombre reponse="220"
1 € vaut 1,10 dollar. Combien de dollars font 200 € ?
:::

## Les règles du pays {#S4}

Avant d'annoncer un prix, trois questions :

1. Quelle **qualité** est exigée ? Humidité, protéines, analyses, documents sanitaires.
2. Quel **droit de douane** s'applique, et sur quelle valeur ?
3. Y a-t-il un **contingent**, c'est-à-dire une quantité maximale à droit réduit ?

La réponse se lit sur le site officiel des douanes, et l'on note la date de lecture.

:::point id=P3 type=nombre reponse="275" unite="€" tolerance="0.5"
Un blé est rendu à 250 €. Le droit de douane est de 10 % de cette valeur. Que paie l'acheteur, droit compris ?
:::

## Choisir une origine {#S5}

:::methode titre="Comparer des origines"
1. Un même lieu d'arrivée, une même monnaie, une même qualité.
2. Une ligne par coût, une colonne par origine.
3. Le bilan du pays : pourra-t-il encore exporter ?
4. Un écart avec la deuxième, et un plan de secours.
:::

:::propriete id=prop-surestaries titre="Surestaries"
Quand un navire attend plus longtemps que prévu, l'affréteur paie une somme par jour. Par tonne, elle vaut
$$\frac{\text{coût par jour} \times \text{jours}}{\text{tonnes à bord}}$$
:::

:::point id=P4 type=nombre reponse="7" unite="€" tolerance="0.05"
Deux origines sont rendues à 249 € et 256 €. Quelle avance la moins chère a-t-elle ?
:::

## Écrire deux pages {#S6}

:::propriete id=met-note titre="Plan de la note"
1. **La décision**, en une phrase, avec un nombre et un seuil.
2. **Le tableau** des coûts, par origine.
3. **Trois risques**, et ce que l'on fait pour chacun.
4. **Les sources**, avec leur date.
5. **Ce que l'on ne sait pas** encore.
:::

Pour te relire, donne-toi un point par ligne :

| Critère | Question |
|---|---|
| Décision | Est-elle dans la première phrase ? |
| Calcul | Un lecteur peut-il refaire chaque addition ? |
| Sources | Chaque nombre a-t-il une origine et une date ? |
| Risques | Le change, la qualité et le retard sont-ils traités ? |
| Limites | Est-il écrit ce qui ferait changer d'avis ? |

:::point id=P5 type=nombre reponse="5" unite="€" tolerance="0.05"
Tu recommandes A, rendue à 246 €. B est rendue à 251 €. De combien le fret de A peut-il monter avant que tu changes d'avis ?
:::

## Comme en entretien {#S7}

:::exemple titre="« Racontez-moi une affaire, du début à la fin »"
La question classique d'un entretien de négoce. (exemple fictif)

--- solution ---

1. **Le besoin.** Un client veut 3 000 tonnes, livrées à son port, en dollars.
2. **Le coût.** 245 € en CFR : silo, train, port, bateau.
3. **La vente.** 280 dollars, vendus à terme à 0,92 € : 257,60 €.
4. **Le reste.** 1,50 € de financement, 0,60 € de contrôles : il reste 10,50 € par tonne.
5. **Le risque.** Deux jours d'attente au port coûtent 8 € par tonne. Je prévois donc une date de chargement avec de la marge.
:::

**Ton tour.** Écris la note de deux pages de l'exercice 9. Puis relis-la avec les cinq questions du tableau.

## Récapitulatif {#S8}

:::resume
- FOB : à bord, au départ. CFR : traversée comprise.
- Le risque passe au chargement.
- Dollars à recevoir : les vendre à terme.
- Règles du pays : avant le prix, avec une date.
- Note : décision, tableau, risques, sources, limites.
:::

:::references
- [douane-incoterms] couvre : les Incoterms, avec la répartition des coûts et des risques.
- [trade-gov-paiement] couvre : les moyens de paiement à l'export ; en anglais.
- [trafigura-demystified] couvre : le parcours d'une cargaison, de l'achat à la livraison ; en anglais.
:::
