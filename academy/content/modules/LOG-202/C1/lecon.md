## Lancer n'est pas finir {#S1}

:::presentation
Un atelier en retard lance souvent plus de commandes, et prend encore plus de retard. Ce chapitre explique pourquoi, avec une relation à trois nombres. Il montre comment trouver le poste qui donne le rythme, comment limiter ce qui est en cours avec de simples cartes, et comment décider ce qui se fabrique avant la commande, et ce qui attend le client.
:::

:::objectifs
- Relier l'en-cours, le rythme et le délai.
- Trouver le goulot, et l'en-cours qui suffit.
- Calculer un nombre de cartes.
- Placer la frontière entre prévision et commande.
:::

## Ce qui attend dedans {#S2}

:::definition id=def-little titre="Loi de Little"
Dans un système qui ne se remplit pas sans fin, l'**en-cours** moyen est égal au **rythme** de sortie multiplié par le **délai** moyen. Les trois sont mesurés sur la même période, avec les mêmes unités.
:::

Elle ne suppose rien sur l'ordre de passage ni sur la régularité. John Little l'a démontrée en 1961, sous la forme $L = \lambda W$. Dans un atelier, on la lit surtout à l'envers : délai = en-cours ÷ rythme.

:::exemple titre="Quarante commandes de plus"
Un atelier sort 20 commandes par jour. L'en-cours passe de 100 à 140. Que devient le délai ?

--- solution ---

Avant : $100 \div 20 = 5$ jours. Après : $140 \div 20 = 7$ jours. Le rythme n'a pas changé, donc chaque nouvelle commande attend deux jours de plus.
:::

L'en-cours a deux autres coûts. Il immobilise de l'argent. Et il cache les défauts : une erreur du premier poste n'est vue qu'après que tout l'en-cours a défilé.

:::point id=P1 type=nombre reponse="5" unite="heures"
60 pièces sont en cours. L'atelier en sort 12 par heure. Quel est le délai moyen ?
:::

## Le poste qui commande {#S3}

:::definition id=def-goulot titre="Goulot et en-cours critique"
Le **goulot** est le poste le plus lent : il fixe le rythme maximal de la ligne. L'**en-cours critique** est le produit de ce rythme par le temps de travail d'une pièce seule. C'est le plus petit en-cours qui peut donner le rythme maximal, quand rien ne varie.
:::

:::exemple titre="Trois postes"
Une ligne a trois postes : 3, 6 et 3 minutes. Rythme maximal, délai d'une pièce seule, en-cours critique ?

--- solution ---

1. Le poste à 6 minutes laisse passer $60 \div 6 = 10$ pièces par heure.
2. Une pièce seule met $3 + 6 + 3 = 12$ minutes.
3. En 12 minutes, le goulot en termine $12 \div 6 = 2$. L'en-cours critique est de 2 pièces.

Avec 10 pièces en cours, le rythme est le même, et le délai passe à 60 minutes.
:::

:::attention
Ces calculs supposent une ligne sans panne et sans variation. Dans une ligne réelle, il faut un peu plus d'en-cours, surtout devant le goulot, pour qu'il ne s'arrête jamais.
:::

:::point id=P2 type=nombre reponse="10" unite="pièces"
Une ligne a trois postes : 4, 6 et 2 minutes par pièce. Combien de pièces par heure, au mieux ?
:::

## Tirer avec des cartes {#S4}

:::definition id=def-carte titre="Pousser, tirer, carte"
On **pousse** quand le travail est lancé selon un plan, sans regarder ce qui est déjà en cours. On **tire** quand l'en-cours a une limite, et que rien n'entre tant qu'une place ne s'est pas libérée. Une **carte** (*kanban*, en japonais) est une façon de tenir cette limite : une carte par boîte, et pas de fabrication sans carte.
:::

:::methode titre="Calculer le nombre de cartes"
1. Compte les pièces consommées pendant une boucle : consommation par heure × durée de la boucle.
2. Ajoute une marge pour les retards.
3. Divise par le nombre de pièces d'une boîte, et arrondis au-dessus.
:::

Toyota raconte avoir introduit la « méthode du supermarché » dans ses usines en 1954 : le poste suivant est le client, et le poste d'avant est le rayon. D'autres récits placent l'idée un peu plus tôt.

:::exemple titre="Dix cartes"
Un poste consomme 80 pièces par heure. La boucle dure 3 heures, une boîte contient 30 pièces, et l'on veut 25 % de marge.

--- solution ---

$80 \times 3 = 240$ pièces, puis $240 \times 1{,}25 = 300$, puis $300 \div 30 = 10$ cartes. Pour travailler avec moins de cartes, il faut raccourcir la boucle.
:::

:::point id=P3 type=nombre reponse="6" unite="cartes"
Un poste consomme 40 pièces par heure. Une carte met 3 heures à revenir, avec une boîte de 20 pièces. Combien de cartes, sans marge ?
:::

## Avant ou après la commande {#S5}

:::definition id=def-decouplage titre="Point de découplage"
Le **point de découplage** est l'endroit de la chaîne où l'on cesse de travailler sur prévision pour travailler à la commande. Ce qui est après lui doit tenir dans le temps que le client accepte d'attendre.
:::

:::methode titre="Placer la frontière"
1. Écris la durée de chaque étape, jusqu'à la livraison.
2. Pars de la fin, et ajoute les étapes tant que le total reste sous l'attente acceptée.
3. Tout ce qui précède se fait d'avance.
4. Cherche s'il est possible de repousser après la frontière ce qui rend les produits différents.
:::

:::exemple titre="Le pari et l'assurance"
Un sac fictif se vend 45 €. Il coûte 20 € d'avance, 23 € à la commande. On en fabrique 1 000 d'avance, on en vend 700, et le reste part à 8 €. Quelle solution était la meilleure ?

--- solution ---

D'avance : $700 \times 25 - 300 \times 12 = 13\,900$ €. À la commande : $700 \times 22 = 15\,400$ €. Avec 700 clients, attendre valait mieux. Avec 1 000 clients, fabriquer d'avance rapportait 25 000 € contre 22 000 €. Le choix dépend de la qualité de la prévision.
:::

:::point id=P4 type=nombre reponse="12" unite="jours"
Pièces : 12 jours. Assemblage : 3 jours. Livraison : 2 jours. Le client accepte d'attendre 5 jours. Combien de jours de travail se font avant la commande ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Nos délais ont doublé »"
On te dit : « 400 commandes en cours, 20 par jour. Nous promettons 10 jours. » Que réponds-tu ?

--- solution ---

« Avec 400 en cours et 20 par jour, le délai réel est de 20 jours. Pour en promettre 10, il faut 200 commandes en cours. Je proposerais de ne plus lancer que ce qui sort, jusqu'à ce niveau, puis d'aller voir le goulot. » Deux nombres, une décision, et la suite.
:::

## Récapitulatif {#S7}

:::resume
- Délai = en-cours ÷ rythme.
- Le goulot fixe le rythme.
- Au-dessus de l'en-cours critique, on n'ajoute que de l'attente.
- Tirer, c'est limiter l'en-cours.
- Cartes = consommation × boucle × marge ÷ boîte.
- L'attente du client place la frontière.
:::

:::references
- [little-50-ans] couvre : la loi, son histoire et son usage.
- [hopp-spearman-2004] couvre : ce que tirer veut dire.
- [toyota-75-ans-supermarche] couvre : la méthode du supermarché.
- [mit-2-854] couvre : flux, goulots et tampons.
:::
