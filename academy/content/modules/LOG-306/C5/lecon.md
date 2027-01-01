## Un colis sur trois revient {#S1}

:::presentation
Acheter en ligne, c'est acheter sans essayer. Une partie des colis revient. Ce chapitre calcule ce qu'il reste après les retours, ce que vaut un article rendu, d'où viennent les retours, et comment changer une règle sans perdre ses clients. Les données sont fictives, sauf les études et les lois citées.
:::

:::objectifs
- Calculer la marge après retours, et le taux où elle s'annule.
- Estimer la valeur d'un article rendu.
- Trouver la raison de retour à traiter d'abord.
- Changer une règle et mesurer son effet.
:::

## La marge après retours {#S2}

:::definition id=def-marge titre="La marge après retours"
Une commande gardée laisse une marge $m$. Une commande rendue coûte $c$ : le transport, le contrôle, et la valeur perdue. Si une part $t$ revient, il reste en moyenne $(1 - t)\, m - t\, c$ par commande.
:::

:::propriete id=prop-seuil titre="Le taux qui annule tout"
La marge après retours est nulle quand $t = \frac{m}{m + c}$. Au-delà, chaque commande fait perdre de l'argent en moyenne.
:::

:::demonstration de=prop-seuil
On cherche $t$ tel que $(1 - t)\, m - t\, c = 0$. En développant, $m - t\, m - t\, c = 0$, donc $m = t\,(m + c)$, et $t = \frac{m}{m + c}$. La marge moyenne est une droite qui descend quand $t$ augmente : elle est donc négative au-delà.
:::

:::exemple titre="Le tee-shirt et le manteau"
Un tee-shirt laisse 4 € et son retour coûte 8 €. Un manteau laisse 40 € et son retour coûte 20 €. Quel taux chacun supporte-t-il ?

--- solution ---

Le tee-shirt : $\frac{4}{12}$, soit un tiers. Le manteau : $\frac{40}{60}$, soit deux tiers. Un petit prix supporte mal les voyages. On ne peut pas offrir le même retour gratuit aux deux sans y penser.
:::

:::attention
Un grand nombre de ventes peut cacher une perte. Regarde la marge après retours de chaque article, pas le nombre de commandes.
:::

:::point id=P1 type=nombre unite="€" reponse="6"
Une commande gardée laisse 12 €. Une commande rendue coûte 8 €. Le taux de retour est de 30 %. Combien reste-t-il en moyenne par commande ?
:::

## Ce que devient un retour {#S3}

:::definition id=def-tas titre="Trois tas"
Un article rendu est contrôlé, puis il va dans l'un de trois tas : remis en vente au prix normal, vendu moins cher, ou perdu pour la vente. Plus on attend, plus il glisse vers un tas qui vaut moins.
:::

:::methode titre="Trier un retour"
1. Ouvrir le carton dans les deux jours.
2. Contrôler l'état, avec une règle écrite.
3. Choisir le tas.
4. Noter la raison donnée par le client, et l'article.
5. Remettre en vente aussitôt.
:::

:::exemple titre="Ce que coûtent vingt jours"
Une robe de 50 € perd environ 1 € par jour en fin de saison. 400 robes attendent vingt jours au lieu de deux. Combien perd-on ?

--- solution ---

Dix-huit jours de plus, à 1 € par jour, pour 400 robes : 7 200 €. C'est bien plus que le salaire de la personne qui les aurait triées en deux jours.
:::

:::attention
En France, la loi interdit de détruire les invendus non alimentaires neufs. Un article abîmé se répare, se vend en disant la vérité, se donne ou se recycle. Pour un cas précis, lis le texte et demande à un juriste.
:::

:::point id=P2 type=nombre unite="€" reponse="30"
Sur 100 retours, 60 repartent à 40 €, 30 sont soldés à 20 € et 10 sont perdus. Quelle est la valeur moyenne d'un retour ?
:::

## Pourquoi il revient {#S4}

:::definition id=def-taux titre="Le taux de retour d'un article"
C'est le nombre de retours divisé par le nombre de ventes, article par article. Le nombre de retours dit où est le travail. Le taux dit où est le problème.
:::

:::python
```python
ventes  = {'robe':200, 'jean':900,
           'bas':1500, 'veste':150}
retours = {'robe':90, 'jean':180,
           'bas':150, 'veste':54}
m = {'robe':30, 'jean':20,
     'bas':4, 'veste':45}
c = 12

for a in ventes:
    t = retours[a] / ventes[a]
    reste = (1-t)*m[a] - t*c
    print(a, round(100*t), '%',
          round(reste, 2))
```
```sortie
robe 45 % 11.1
jean 20 % 13.6
bas 10 % 2.4
veste 36 % 24.48
```
:::

:::exemple titre="Lire le tableau"
Dans ce programme, quel article faut-il regarder en premier ?

--- solution ---

Le jean a le plus de retours, 180, mais un taux ordinaire. La robe a le taux le plus haut, 45 % : elle a sans doute un défaut précis. La veste revient souvent, et elle laisse pourtant le plus d'argent. Les bas ne reviennent presque pas, et ils laissent le moins. On examine la robe, et on n'arrête pas la veste.
:::

:::attention
En Europe, un particulier qui achète en ligne a quatorze jours pour changer d'avis, sans donner de raison, avec quelques exceptions. Les frais de renvoi peuvent être à sa charge s'il a été prévenu. On ne peut pas réduire les retours en les interdisant.
:::

:::point id=P3 type=nombre unite="€" reponse="1080"
Un site reçoit 2 000 commandes par mois. Un guide des tailles fait passer le taux de retour de 32 % à 26 %. Un retour coûte 9 €. Combien économise-t-on par mois ?
:::

## Changer une règle {#S5}

:::definition id=def-essai titre="L'essai sur deux groupes"
Pour connaître l'effet d'une règle, on tire au hasard deux groupes de clients. L'un a la nouvelle règle, l'autre garde l'ancienne, pendant le même temps. La saison agit sur les deux. La différence entre eux vient de la règle.
:::

:::exemple titre="Une petite différence qui compte"
Sur 4 000 commandes à 5 € de marge, une règle fait perdre 10 % des commandes et porte la marge à 6 €. Une autre en fait perdre 2 % et porte la marge à 5,80 €. Laquelle choisir ?

--- solution ---

La première : $3\,600 \times 6 = 21\,600$ €. La seconde : $3\,920 \times 5{,}80 = 22\,736$ €. La règle la plus sévère rapporte moins, et elle éloigne plus de monde.
:::

:::attention
Une étude de 2012 a suivi des clients de deux sites pendant quatre ans. Ceux qui avaient payé leur retour ont réduit leurs achats de 75 à 100 % en deux ans. Ceux dont le retour était gratuit ont acheté davantage. Deux sites ne font pas une loi, mais le risque mérite d'être mesuré chez soi, longtemps.
:::

:::point id=P4 type=nombre unite="€" reponse="580"
Avant, 1 000 commandes laissaient 6 € chacune. Après une nouvelle règle, il y en a 940, à 7 € chacune. De combien le gain total augmente-t-il ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Le livre rendu"
J'avais prêté un roman à mon père. Il me l'a rendu quinze ans plus tard, dans un sac en papier. Je l'ai remis sur l'étagère sans l'ouvrir. Que valait ce retour ?

--- solution ---

Je l'ai ouvert un dimanche de pluie. Il avait écrit dans les marges, au crayon, tout petit. « Elle a raison. » « Il exagère. » Page 112 : « Demander à ma fille ce qu'elle en pense. » Je l'ai appelé. Il a dit : « Enfin. » Nous avons parlé deux heures de la page 112.
:::

## Récapitulatif {#S7}

:::resume
Une commande gardée paie aussi les commandes rendues. La marge s'annule quand le taux de retour atteint la marge divisée par la marge plus le coût d'un retour. Trie vite : l'article perd de la valeur. Cherche la raison par article, avec des taux. Essaie une règle sur deux groupes, et suis les clients longtemps.
:::

:::references
- [nrf-retours-2024] couvre : l'enquête américaine de 2024 sur les retours et les achats en plusieurs tailles.
- [bower-maxham-2012] couvre : l'effet d'un retour payant ou gratuit sur les achats suivants.
- [europa-retours] couvre : les quatorze jours, les exceptions et les frais de renvoi en Europe.
- [service-public-retractation] couvre : le droit de rétractation en France.
- [ademe-invendus] couvre : l'interdiction de détruire les invendus non alimentaires.
:::
