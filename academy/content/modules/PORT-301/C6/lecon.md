## Tu n'as rien fait {#S1}

:::presentation
Un portefeuille bien construit se déforme dès le lendemain, parce que ses actifs ne montent pas ensemble. Le ramener à la cible coûte de l'argent, l'abandonner change son risque. Ce chapitre compare les règles de rééquilibrage, compte ce qu'un échange coûte vraiment, puis met ce coût dans la décision elle-même.
:::

:::objectifs
- Calculer la dérive d'un portefeuille et l'échange qui la corrige.
- Comparer un calendrier et un seuil.
- Compter la rotation et ses coûts.
- Trouver l'échange qui rapporte plus qu'il ne coûte.
:::

Les portefeuilles, les coûts et les rendements de ce chapitre sont inventés.

## Revenir à la cible {#S2}

:::definition id=def-reequilibrer titre="Rééquilibrer"
C'est vendre une partie de ce qui dépasse sa cible, et acheter ce qui est en dessous. Le but est de garder le risque choisi.
:::

Après des variations $r_i$, la part de l'actif $i$ devient $\frac{w_i(1 + r_i)}{\sum_j w_j(1 + r_j)}$.

:::attention
Dans une longue hausse, rééquilibrer fait gagner moins que ne rien faire. Dans un marché qui monte et redescend, c'est l'inverse. Aucune règle ne gagne à tous les coups.
:::

:::point id=P1 type=nombre reponse="60" unite="%"
Tu avais 100 € d'actions et 100 € d'obligations. Les actions gagnent 50 %. Quelle est leur part aujourd'hui, en % ?
:::

## Une date, ou un écart ? {#S3}

| Règle | Avantage | Défaut |
|---|---|---|
| Calendrier | simple, prévisible | échange pour rien, ou réagit trop tard |
| Seuil | n'échange que si l'écart compte | demande une surveillance |
| Les deux | regarde à date fixe, agit au-delà du seuil | deux réglages à choisir |

Quand le coût est proportionnel à la somme échangée, revenir au **bord** de la zone suffit. Quand chaque échange a un coût fixe, mieux vaut revenir plus près de la cible, pour ne pas recommencer trop vite.

:::point id=P2 type=nombre reponse="7"
La cible est de 50 %, la part actuelle de 57 %. Quel est l'écart, en points ?
:::

## Ce que coûte un échange {#S4}

:::definition id=def-cout titre="Trois coûts"
- **Commissions et taxes** : écrites sur la facture.
- **Écart entre achat et vente** : on achète un peu plus cher que l'on ne vend.
- **Impact** : un gros ordre pousse le prix contre celui qui le passe. C'est le plus discret.
:::

:::definition id=def-rotation titre="Rotation"
La rotation est la somme vendue sur une période, divisée par la valeur du portefeuille. Une rotation de 100 % par an signifie que l'on a remplacé l'équivalent de tout le portefeuille.
:::

Rendement net = rendement brut − rotation × coût d'un aller-retour.

:::exemple titre="Une bonne idée trop chère"
Une stratégie rapporte 5 % brut, avec une rotation de 800 % par an. Un aller-retour coûte 0,5 %. Que reste-t-il ?

--- solution ---

Huit allers-retours coûtent $8 \times 0{,}5 = 4$ %. Il reste 1 %, avant les frais de gestion.
:::

:::point id=P3 type=nombre reponse="100" unite="€"
Tu échanges 50 000 €. Le coût est de 0,2 %. Combien paies-tu, en € ?
:::

## Le coût dans la décision {#S5}

On cherche les nouvelles parts $w$ à partir des parts actuelles $w_0$ :

$$\text{maximiser } \mu^{T}w - \frac{\gamma}{2}w^{T}\Sigma w - \text{coût}(w - w_0)$$

:::propriete id=prop-arret titre="S'arrêter avant la cible"
Avec un coût de $c$ par point échangé, on échange tant que le point suivant rapporte plus que $c$. Si même le premier point rapporte moins, on ne fait rien : c'est la **zone sans échange**.
:::

:::demonstration de=prop-arret
Soit $G(x)$ le gain pour $x$ points échangés, avec une dérivée décroissante. Le gain net est $G(x) - cx$. Sa dérivée, $G'(x) - c$, s'annule quand $G'(x) = c$. Si $G'(0) \leq c$, elle est négative dès le départ, et le meilleur choix est $x = 0$.
:::

:::attention
Un test sur le passé sans coûts flatte les stratégies qui échangent beaucoup. Ajoute des coûts avant de comparer.
:::

:::point id=P4 type=nombre reponse="-15" unite="€"
Un échange améliorerait ton portefeuille de 30 €, et coûte 45 €. Quel est son gain net, en € ?
:::

## Comme un quant {#S6}

:::methode titre="Rééquilibrer sans gaspiller"
1. Utilise d'abord les entrées et les sorties d'argent.
2. N'agis qu'au-delà d'un seuil.
3. Élargis le seuil des actifs chers à échanger.
4. Coupe les gros ordres en morceaux.
5. Compare le coût prévu au coût payé, et corrige ton modèle.
:::

**Ton tour.** Avec NumPy, simule 10 ans de mois pour deux actifs. Compare un retour mensuel et un seuil de 5 points : calcule la rotation de chaque règle, puis le rendement net avec un aller-retour à 0,3 %.

## Récapitulatif {#S7}

:::resume
- Sans rien faire, les parts et le risque dérivent.
- Un seuil évite de payer pour du bruit.
- Net = brut − rotation × coût.
- Un gros ordre pousse son propre prix.
- Le coût entre dans l'objectif : zone sans échange.
:::

:::references
- [mit-18-s096] couvre : la gestion de portefeuille ; en anglais. Les règles de rééquilibrage n'y sont pas détaillées.
:::
