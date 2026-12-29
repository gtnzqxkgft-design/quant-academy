## Ce que coûte le mouvement {#S1}

:::presentation
L'arbitrage statistique vit de tout petits gains répétés. Les coûts se répètent aussi. Ce chapitre calcule ce que coûte la rotation, apprend à bouger moins, puis cherche le capital et le délai au-delà desquels une stratégie cesse de gagner.
:::

:::objectifs
- Calculer le coût annuel d'une rotation.
- Utiliser une bande sans échange.
- Trouver la capacité d'une stratégie.
- Compter le retard et la durée d'une position.
:::

## La rotation {#S2}

:::definition id=def-rotation titre="Rotation"
Montant échangé $\div$ taille du portefeuille, par jour ou par an. Le coût annuel vaut
$$250 \times \text{rotation du jour} \times \text{coût par euro échangé}.$$
Une demi-vie deux fois plus courte demande environ deux fois plus d'échanges.
:::

:::exemple titre="Rapide, donc cher"
Rotation de 80 % par jour, coût de 0,05 % par euro. Combien par an ?

--- solution ---

$250 \times 0{,}8 \times 0{,}05 = 10$ %. La stratégie doit gagner plus de 10 % par an avant de rapporter le premier euro.
:::

:::point id=P1 type=nombre reponse="5" unite=%
On échange 20 % du portefeuille chaque jour, à 0,1 % par euro échangé. Quel est le coût sur 250 jours, en % ?
:::

## Bouger moins {#S3}

:::definition id=met-bande titre="Bande sans échange"
Autour de la cible $c$, on fixe une demi-largeur $b$.
- Position entre $c - b$ et $c + b$ : on ne fait rien.
- Position trop basse : on monte jusqu'à $c - b$.
- Position trop haute : on descend jusqu'à $c + b$.
:::

:::exemple titre="Deux façons de bouger moins"
Position 20, cible 60. Bande de 15, ou un quart du chemin : quelles positions ?

--- solution ---

Bande : on s'arrête à $60 - 15 = 45$. Un quart du chemin : $20 + 10 = 30$. Les deux acceptent un retard sur la cible, pour payer moins.
:::

:::point id=P2 type=nombre reponse="45"
Position 40, cible 55, bande de demi-largeur 10. Quelle est la nouvelle position ?
:::

## La capacité {#S4}

:::definition id=def-capacite titre="Capacité"
Le capital $C$ au-delà duquel le gain net en euros n'augmente plus. Si le rendement net vaut $a - bC$, le gain vaut $C(a - bC)$ : il est maximal pour $C = \dfrac{a}{2b}$.
:::

:::exemple titre="Trois tailles"
Rendement net : $10 - 0{,}2\,C$, en %, avec $C$ en M€. Que donnent 10, 25 et 40 M€ ?

--- solution ---

8 % de 10 : 0,8 M€. 5 % de 25 : 1,25 M€. 2 % de 40 : 0,8 M€. Le sommet est à 25 M€, là où le rendement a baissé de moitié.
:::

:::attention
Le meilleur rendement en % est celui d'un tout petit capital. Compare toujours deux stratégies au montant que tu veux vraiment investir.
:::

:::point id=P3 type=nombre reponse="3"
Le gain vaut $C \times (12 - 2C)$. Pour quel nombre entier $C$ est-il le plus grand ?
:::

## Le temps qui passe {#S5}

:::propriete id=prop-retard titre="Gain après un retard"
Un signal de valeur $e$, dont on garde une part $f$ chaque jour, rapporte après $d$ jours de retard :
$$e\,f^{\,d} - \text{coût}.$$
:::

:::methode titre="Vérifier qu'un gain est réel"
1. Noter l'heure du prix utilisé pour le calcul.
2. Noter l'heure du premier prix que tu peux obtenir.
3. Refaire tout le calcul avec un jour de retard.
4. Si le gain disparaît, il venait du prix, pas du signal.
:::

:::point id=P4 type=nombre reponse="2" unite=€
Un signal vaut 8 € et perd la moitié de sa valeur chaque jour. Tu agis deux jours plus tard. Combien vaut-il encore, en € ?
:::

## Comme un quant {#S6}

:::exemple titre="Le coût limite"
Gain brut de 12 % par an, rotation de 40 % par jour. À quel coût par euro le gain s'annule-t-il ?

--- solution ---

On échange $250 \times 0{,}4 = 100$ fois le portefeuille. Coût limite : $12 \div 100 = 0{,}12$ %. Si le vrai coût est de 0,10 %, la marge est mince.
:::

## Récapitulatif {#S7}

:::resume
- Le coût suit la rotation, la rotation suit la vitesse du signal.
- Une bande évite les petits échanges inutiles.
- Au-delà de la capacité, plus de capital rapporte moins.
- Un retard fait fondre le signal, jamais le coût.
- Toujours refaire le calcul un jour plus tard.
:::

:::references
- [bkm-investments] couvre : les coûts de transaction et la gestion active ; ouvrage non vérifié en ligne.
- [mit-18-s096] couvre : les modèles quantitatifs de portefeuille ; en anglais.
- [python-tutoriel-fr] couvre : les fonctions, les boucles et les conditions utilisées dans les programmes.
:::
