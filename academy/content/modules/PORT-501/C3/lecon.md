## Vendre avant ce soir {#S1}

:::presentation
Un portefeuille affiche une valeur. Mais que vaut-il s'il faut le vendre demain ? La réponse dépend du volume échangé, du coût de vente et des clients qui veulent sortir au même moment.
:::

:::objectifs
- Calculer le temps nécessaire pour vendre une position.
- Chiffrer fourchette et impact.
- Vérifier qu'un fonds peut tenir sa promesse de rachat.
- Refaire ces calculs avec des chiffres de crise.
:::

## Combien de jours ? {#S2}

:::definition id=def-duree titre="Durée de vente"
Position $Q$, volume quotidien $V$, part du volume que l'on s'autorise $\alpha$ :

$$\text{jours} = \frac{Q}{\alpha V}$$

Pour un portefeuille, on calcule ligne par ligne, puis on additionne ce qui est vendu à chaque date.
:::

:::point id=P1 type=nombre reponse="8"
Position : 24 M€. Volume quotidien : 12 M€. Part maximale : 25 %. Combien de jours ?
:::

## Ce que coûte une vente {#S3}

:::propriete id=prop-impact titre="Deux coûts"
- La moitié de la fourchette, payée sur chaque titre.
- L'impact : le prix recule sous l'effet de la vente. Règle pratique, avec $\sigma$ la volatilité d'un jour :

$$\text{impact} \approx \sigma \sqrt{\frac{Q}{V}}$$
:::

:::attention
La règle de la racine vient de l'observation des marchés. Elle donne un ordre de grandeur, avec un coefficient proche de 1 qui change selon les titres.
:::

:::point id=P2 type=nombre reponse="1,2" unite=%
Volatilité : 2 % par jour. Vente égale à 36 % du volume. Impact, en % ?
:::

## La promesse faite aux clients {#S4}

:::definition id=def-rachat titre="Conditions de rachat"
- **Fréquence** : quand un client peut sortir.
- **Préavis** : combien de temps avant il doit prévenir.
- **Plafond de retraits** : part maximale du fonds remboursée à chaque date.
- **Blocage initial** : aucune sortie au début.
- **Poche séparée** : un actif invendable est mis à part.
:::

:::point id=P3 type=nombre reponse="15"
Fonds de 200 M€, plafond de retraits de 15 % du fonds. Les clients demandent 45 M€. Combien de M€ attendront ?
:::

## Quand tout le monde vend {#S5}

:::propriete id=prop-crise titre="La liquidité disparaît par paliers"
En crise, les volumes baissent, les fourchettes s'élargissent, et beaucoup de fonds veulent vendre les mêmes titres. Les trois effets s'ajoutent. On teste donc un fonds avec des volumes réduits et des retraits élevés.
:::

:::point id=P4 type=nombre reponse="32"
Une position se vend en 8 jours. Une crise divise les volumes par 4. Combien de jours, à part du volume égale ?
:::

## Comme un quant {#S6}

Quelle part d'un fonds peut-on vendre, jour après jour ?

```python
fonds = {
    'grandes': (50, 25),
    'petites': (30, 2),
    'rares': (20, 0.25),
}
total = 100
for j in [1, 5, 10, 20, 60]:
    v = 0
    for q, c in fonds.values():
        v += min(q, c * j)
    print(j, 'jours :', v, '%')
```

Plus de la moitié part en cinq jours. Le dernier cinquième demande plusieurs mois.

:::exemple titre="La promesse tient-elle ?"
Ce fonds de 100 M€ rembourse chaque mois, soit 20 jours de bourse. En crise, les ventes vont trois fois moins vite, et 60 % des clients pourraient partir. Tient-il ?

--- solution ---

En 20 jours de crise : grandes, $\min(50 ; 167) = 50$ ; petites, $20 \times 2 \div 3 \approx 13$ ; rares, moins de 2. Total : environ 65 M€, pour 60 M€ de retraits. Il tient de justesse. Mais il ne lui reste presque que des actifs difficiles.
:::

## Récapitulatif {#S7}

:::resume
- Jours de vente : position ÷ (part × volume).
- Coût : demi-fourchette, plus un impact qui suit une racine.
- Accorder la vitesse des ventes et celle des rachats.
- Le premier sorti est le mieux servi : d'où les plafonds.
- Refaire les calculs avec des volumes de crise.
:::

:::references
- [cfa-programme] couvre : risque de liquidité et coûts de transaction ; en anglais.
- [brunnermeier-pedersen-2009] couvre : liens entre financement et liquidité des marchés ; en anglais, article non ouvert.
- [python-tutoriel-fr] couvre : les boucles et les dictionnaires des programmes.
:::
