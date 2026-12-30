## Le calcul du vendeur {#S1}

:::presentation
Un outil d'IA fait gagner des minutes. Pour savoir s'il rapporte, il faut payer l'outil, compter la vérification, et mettre un prix sur les erreurs. Le reste est de la multiplication.
:::

:::objectifs
- Calculer un gain net.
- Donner un prix aux erreurs et à la relecture.
- Trouver le taux d'erreur à partir duquel on perd.
- Dire en combien de mois un projet se rembourse.
:::

## Le gain net {#S2}

:::definition id=def-net titre="Gain net"
Le temps vraiment gagné, multiplié par son prix, moins **tout** ce que l'outil coûte : abonnement, installation, formation, vérification, entretien.
:::

:::point id=P1 type=nombre reponse="2200" unite="€"
Un outil fait gagner 100 heures par mois, vérification comprise. L'heure vaut 30 €. L'outil coûte 800 € par mois. Quel est le gain net du mois ?
:::

## Le prix des erreurs {#S3}

:::definition id=def-erreurs titre="Coût des erreurs"
Le nombre de dossiers, multiplié par le taux d'erreur, multiplié par le prix d'une erreur. Une relecture en enlève une partie, jamais tout, et elle a son propre prix.
:::

:::point id=P2 type=nombre reponse="1000" unite="€"
Un outil traite 1 000 dossiers et se trompe sur 2 % d'entre eux. Une erreur coûte 50 €. Combien coûtent les erreurs ?
:::

:::python
```python
def bilan(n, minutes, prix_heure, outil, erreurs, prix_erreur):
    gain = n * minutes / 60 * prix_heure
    perte = n * erreurs / 100 * prix_erreur
    return round(gain - outil - perte)


def seuil(n, minutes, prix_heure, outil, prix_erreur):
    reste = n * minutes / 60 * prix_heure - outil
    return round(100 * reste / (n * prix_erreur), 1)


for taux in (0, 2, 4, 6):
    print(f'{taux} % d\'erreurs : {bilan(1000, 10, 30, 1000, taux, 100)} €')
print('seuil :', seuil(1000, 10, 30, 1000, 100), '%')

depart, caisse, mois = 9000, -9000, 0
while caisse < 0:
    mois += 1
    caisse += bilan(1000, 10, 30, 1000, 2, 100)
print('remboursé au mois', mois, ':', caisse, '€')
```
:::

Le vendeur annonçait 5 000 €. Avec l'outil à payer et 4 % d'erreurs, il ne reste rien.

## Le point où l'on perd {#S4}

:::propriete id=prop-seuil titre="Le seuil"
Si un dossier rapporte $g$ et qu'une erreur coûte $c$, le projet ne gagne plus rien quand le taux d'erreur atteint $\dfrac{g}{c}$.
:::

:::demonstration de=prop-seuil
Avec $n$ dossiers, on gagne $n \times g$. Avec un taux d'erreur $t$, on perd $n \times t \times c$. Les deux sont égaux quand $t \times c = g$, donc quand $t = \dfrac{g}{c}$.
:::

:::point id=P3 type=nombre reponse="5" unite="%"
Un dossier rapporte 2 €. Une erreur coûte 40 €. À partir de quel taux d'erreur ne gagne-t-on plus rien ?
:::

## Combien de temps pour se rembourser {#S5}

:::methode titre="Trois scénarios"
1. Prévu : tes meilleures estimations.
2. Prudent : deux fois moins de gains, un départ plus cher.
3. Arrêt : ce que l'on perd si l'on s'arrête après l'essai.
4. On décide avec les trois, et l'on montre les trois.
:::

:::point id=P4 type=nombre reponse="8" unite="mois"
Un projet coûte 24 000 € au départ. Il rapporte ensuite 3 000 € net par mois. En combien de mois est-il remboursé ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Votre projet est-il rentable ? »"
Le net, le seuil, le mauvais cas.

--- solution ---

« Il fait gagner 80 heures par mois, soit 2 400 €. L'outil en coûte 900. Il reste 1 500 €, tant que les erreurs restent rares : chaque erreur coûte 40 €. Au-delà de 37 erreurs par mois, on perd. Nous en comptons douze. Si les gains étaient deux fois plus petits, le projet serait remboursé en dix mois au lieu de quatre. Nous avons décidé que c'était acceptable. »
:::

## Récapitulatif {#S7}

:::resume
- Net : temps gagné, moins outil, vérification et erreurs.
- Coût des erreurs : nombre, taux, prix.
- Seuil : gain d'un dossier, divisé par le prix d'une erreur.
- Trois scénarios : prévu, prudent, arrêt.
- L'argent déjà dépensé ne décide de rien.
:::

:::references
- [metr-developpeurs-ia] couvre : un gain de temps ressenti peut être faux ; il se mesure. En anglais.
:::
