## Une dame sous la pluie {#S1}

:::presentation
Une usine fabrique un parapluie, un magasin le vend. Chacun calcule bien, et pourtant le rayon est trop souvent vide. Ce chapitre montre pourquoi, mesure l'argent qui disparaît entre les deux, et prépare le contrat qui le fera revenir. L'exemple est fictif.
:::

:::objectifs
- Séparer la marge du magasin, celle de l'usine et celle de la chaîne.
- Calculer la commande qui arrange le magasin.
- Calculer la commande qui arrange la chaîne entière.
- Mesurer l'argent perdu entre les deux.
:::

## Deux marges, un seul client {#S2}

:::definition id=def-double titre="La double marge"
Quand deux entreprises se suivent et que chacune ajoute sa marge, celle qui commande décide avec **son** prix d'achat, plus élevé que le coût de fabrication. Elle commande moins que ce qui serait bon pour les deux ensemble. On appelle cet effet la **double marge**.
:::

:::methode titre="Suivre l'argent de la chaîne"
1. Noter les trois prix : fabrication, gros, client.
2. Calculer la marge de chacun sur une vente.
3. Noter ce que chacun perd sur un invendu.
4. Pour la chaîne entière, garder le prix du client et le coût de fabrication, et oublier le prix de gros.
:::

:::exemple titre="Trente vendus, dix jetés"
Un parapluie coûte 4 € à fabriquer et se vend 20 €. La chaîne en vend 30 et en jette 10. Que gagne-t-elle ?

--- solution ---

$30 \times 20 - 40 \times 4 = 440$ €. Le prix de gros n'apparaît pas : ce que le magasin paie, l'usine le reçoit.
:::

:::attention
L'usine encourage souvent le magasin à commander plus. Elle a raison pour la chaîne, mais c'est le magasin qui paie les invendus.
:::

:::point id=P1 type=nombre unite="€" reponse="24"
Un objet coûte 6 € à fabriquer. L'usine le cède à 18 €, et le client le paie 30 €. Quelle est la marge de la chaîne entière sur une vente ?
:::

## La commande du magasin {#S3}

:::definition id=def-critique titre="La part des cas à couvrir"
Le magasin achète à $g$, vend à $p$, et jette ses invendus. Une vente manquée lui coûte $p - g$, un invendu lui coûte $g$. Il couvre la demande dans une proportion $\frac{p - g}{p}$ des cas.
:::

:::propriete id=prop-uniforme titre="Une demande entre 0 et m"
Si la demande peut prendre toutes les valeurs entre $0$ et $m$ avec les mêmes chances, la meilleure commande du magasin est $q = \frac{p - g}{p} \times m$.
:::

:::demonstration de=prop-uniforme
Une unité de plus, la $q$-ième, se vend si la demande dépasse $q$, donc avec la probabilité $1 - \frac{q}{m}$. Elle rapporte alors $p$ ; elle coûte $g$ dans tous les cas. On l'ajoute tant que $p \left(1 - \frac{q}{m}\right) > g$. On s'arrête à l'égalité : $1 - \frac{q}{m} = \frac{g}{p}$, donc $q = m \times \frac{p - g}{p}$.
:::

:::python
```python
def ventes(q, m):
    return q - q*q/(2*m)

p, g, c, m = 20, 12, 4, 100
print('q mag usine total')
for q in (20, 40, 60, 80, 100):
    v = ventes(q, m)
    mag = p*v - g*q
    usine = (g - c)*q
    print(q, round(mag), usine,
          round(mag + usine))
```
```sortie
q mag usine total
20 120 160 280
40 160 320 480
60 120 480 600
80 0 640 640
100 -200 800 600
```
:::

:::attention
La demande moyenne n'est la bonne commande que si les deux erreurs coûtent pareil. Ici, elle est de 50, et le magasin en commande 40.
:::

:::point id=P2 type=nombre reponse="80"
Un magasin paie 18 € et vend 30 €. La demande va de 0 à 200, chaque nombre ayant autant de chances. Combien commande-t-il ?
:::

## La commande de la chaîne {#S4}

:::definition id=def-chaine titre="La commande de la chaîne"
C'est la quantité que choisirait une seule personne, propriétaire de l'usine et du magasin. Elle décide avec le coût de fabrication $c$ : $q = \frac{p - c}{p} \times m$. Personne ne prend vraiment cette décision ; elle sert de **point de comparaison**.
:::

:::exemple titre="Deux fois plus"
Fabrication 4 €, prix de gros 12 €, prix client 20 €, demande entre 0 et 100. Compare les deux commandes.

--- solution ---

Magasin : $\frac{20 - 12}{20} \times 100 = 40$. Chaîne : $\frac{20 - 4}{20} \times 100 = 80$. Le magasin craint un invendu à 12 €, alors qu'il n'en coûte que 4 à la chaîne.
:::

:::attention
Forcer le magasin à commander 80 ne règle rien : il vendrait 48 pièces en moyenne, encaisserait 960 € et paierait 960 €. Il ne gagnerait plus rien.
:::

:::point id=P3 type=nombre reponse="160"
Un objet coûte 6 € à fabriquer et se vend 30 €. La demande va de 0 à 200, chaque nombre ayant autant de chances. Combien la chaîne entière devrait-elle en faire ?
:::

## L'argent perdu entre les deux {#S5}

:::definition id=def-perte titre="La perte de coordination"
C'est l'écart entre le profit que la chaîne **pourrait** faire et celui qu'elle fait quand chacun décide seul. Elle n'apparaît dans les comptes de personne.
:::

:::exemple titre="Cent soixante euros"
Avec 40 parapluies, on en vend 32 en moyenne ; avec 80, on en vend 48. Combien la chaîne perd-elle ?

--- solution ---

Avec 40 : $32 \times 20 - 40 \times 4 = 480$ €. Avec 80 : $48 \times 20 - 80 \times 4 = 640$ €. L'écart est de 160 €, un quart du possible. C'est la somme qu'un meilleur contrat peut partager.
:::

:::attention
Baisser le prix de gros jusqu'au coût de fabrication donnerait la bonne commande, mais l'usine ne gagnerait plus rien. Il faut un contrat qui règle la quantité **et** le partage.
:::

:::point id=P4 type=nombre unite="€" reponse="640"
Une chaîne gagne 1 920 € quand chacun décide seul. Elle pourrait gagner 2 560 €. Combien se perd entre les deux ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Deux cadeaux"
Mes parents se sont promis de ne rien s'offrir cette année : il fallait réparer le toit. Chacun m'a pris à part, en cachette, pour me dire : « Je ne dis rien à l'autre, mais cela me fait un peu de peine. » Que faire ?

--- solution ---

Je leur ai dit que je gardais un secret, et qu'il était double. Ils se sont regardés longtemps. Le soir, mon père a posé sur la table une orange, avec un nœud. Ma mère est allée chercher la sienne. Elle l'avait cachée dans le four. Le toit fuit encore un peu, au-dessus de l'escalier. Ils y ont mis un seau, et ils l'appellent « la fontaine ».
:::

## Récapitulatif {#S7}

:::resume
Le magasin décide avec le prix qu'il paie, pas avec ce que coûte la fabrication. Il craint donc trop les invendus et commande trop peu. Calcule sa commande, puis celle d'une seule maison : l'écart de profit est l'argent perdu entre les deux. Un meilleur contrat peut le partager.
:::

:::references
- [cachon-contrats-2003] couvre : le modèle de la vente unique entre un fournisseur et un magasin, et les contrats qui les accordent.
- [spengler-1950] couvre : la double marge entre deux entreprises qui se suivent.
:::
