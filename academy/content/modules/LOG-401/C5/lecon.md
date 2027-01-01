## Il n'y en aura pas pour tous {#S1}

:::presentation
Il manque des pièces. Qui en reçoit ? Sans règle, c'est celui qui crie, ou celui qui se lève tôt. Ce chapitre apprend quatre façons de partager, montre pourquoi certaines font mentir tout le monde, chiffre ce que chaque choix protège, et s'occupe du plus difficile : l'annoncer. Les données sont fictives, sauf celles qui portent une source.
:::

:::objectifs
- Partager une pénurie selon plusieurs règles.
- Repérer des commandes gonflées.
- Chiffrer ce que coûte la protection d'un client.
- Annoncer une règle, et tenir sa promesse.
:::

## Les règles de partage {#S2}

:::definition id=def-regles titre="Quatre règles courantes"
**En proportion des commandes** : chacun reçoit la même part de ce qu'il demande. **Selon les achats passés** : chacun reçoit selon ce qu'il achetait avant. **À parts égales** : la même quantité pour tous, sans dépasser le besoin de personne. **Par priorité** : on classe les clients, puis on sert dans l'ordre.
:::

:::python
```python
def egales(c, besoins):
    p = [0] * len(besoins)
    encore = True
    while c > 0 and encore:
        encore = False
        for i, b in enumerate(besoins):
            if p[i] < b and c > 0:
                p[i] += 1
                c -= 1
                encore = True
    return p

b = [400, 300, 200, 100]
t = sum(b)
print([700 * x // t for x in b])
print(egales(700, b))
```
```sortie
[280, 210, 140, 70]
[200, 200, 200, 100]
```
:::

:::exemple titre="Lire les deux lignes"
Quatre clients veulent 400, 300, 200 et 100 pièces. Il y en a 700. La première ligne partage en proportion, la seconde à parts égales. Qui préfère quoi ?

--- solution ---

Le plus grand passe de 280 à 200 : il préfère la proportion. Les deux plus petits passent de 140 à 200, et de 70 à 100 : ils sont servis en entier avec les parts égales. Aucune des deux règles n'est « la » règle juste. Chacune choisit qui souffre.
:::

:::attention
« Premier arrivé, premier servi » est aussi une règle. Elle avantage ceux qui surveillent leur écran, et non ceux qui ont le plus besoin.
:::

:::point id=P1 type=nombre unite="pièces" reponse="180"
Il y a 600 pièces pour 1 000 commandées. On partage en proportion. Un client en a commandé 300. Combien en reçoit-il ?
:::

## Les commandes gonflées {#S3}

:::definition id=def-gonflee titre="Une commande gonflée"
Une commande plus grande que le besoin, passée pour recevoir une plus grande part. Quand la même commande est passée chez plusieurs fournisseurs, on parle de commande **en double**.
:::

:::propriete id=prop-gonfler titre="Avec la proportion, gonfler paie"
Il y a $c$ pièces. Les autres commandent $T$ en tout. Si je commande $o$, et que les commandes dépassent $c$, je reçois $\frac{c \times o}{o + T}$. Plus $o$ est grand, plus je reçois.
:::

:::demonstration de=prop-gonfler
On écrit $\frac{o}{o + T} = 1 - \frac{T}{o + T}$. Quand $o$ augmente, $o + T$ augmente, donc $\frac{T}{o + T}$ diminue, et ma part grandit. Avec des parts égales, c'est différent. Si mon besoin est plus petit que la part commune, je le reçois en entier sans mentir. S'il est plus grand, je reçois la part commune, que je demande un peu trop ou beaucoup trop. Gonfler ne m'apporte rien d'utile.
:::

:::exemple titre="Deux histoires de doubles"
En 2001, Cisco déprécie environ 2,2 milliards de dollars de stock. En 2021, le président du fabricant de puces TSMC dit qu'une partie de la pénurie vient de commandes passées en double. Que faut-il en retenir ?

--- solution ---

Dans les deux cas, on a lu des commandes comme des besoins. Chez Cisco, des clients commandaient à plusieurs fournisseurs et gardaient le premier livré. Ce n'est pas la seule cause : l'économie ralentissait, et des chercheurs ont montré des erreurs d'estimation. Et le second cas est raconté par un vendeur, qui a ses raisons de le dire. L'effet, lui, est bien connu : il fait partie du coup de fouet.
:::

:::attention
N'investis pas sur des commandes de pénurie. Compare-les d'abord aux achats d'avant, client par client, et demande un engagement que l'on ne peut pas annuler gratuitement.
:::

:::point id=P2 type=nombre unite="pièces" reponse="200"
A et B ont chacun besoin de 300 pièces. Il y en a 300, partagées en proportion des commandes. A en commande 600, et B 300. Combien A en reçoit-il ?
:::

## Ce que la règle protège {#S4}

:::definition id=def-minimum titre="Le minimum garanti"
Une quantité que chaque client reçoit d'abord, quoi qu'il arrive. Le reste suit une autre règle : les achats passés, la marge, ou l'urgence. C'est un mélange, et la plupart des règles réelles en sont un.
:::

:::exemple titre="Le prix d'un client gardé"
Il y a 400 pièces. Un client en veut 400, à 35 € de marge. Un autre en veut 200, à 15 €. Combien coûte une garantie de 100 pièces au second ?

--- solution ---

Sans garantie, tout va au premier : $400 \times 35 = 14\,000$ €. Avec, le premier en reçoit 300 : $300 \times 35 + 100 \times 15 = 12\,000$ €. Garder le second coûte 2 000 € ce mois-ci. Le calcul s'arrête là. Savoir s'il les vaut demande de le connaître.
:::

:::attention
Quand une pièce manquante met des gens en danger, l'ordre ne se discute pas à la marge. Écris-le dans la règle, avant la crise.
:::

:::point id=P3 type=nombre unite="€" reponse="17000"
Il y a 500 pièces. A en veut 300, à 40 € de marge. B en veut 400, à 25 €. Quelle est la plus grande marge possible ?
:::

## L'annoncer, et tenir {#S5}

:::definition id=def-message titre="Un message utile"
Quatre choses : **combien** ce client recevra, **quand**, **selon quelle règle**, et **qui** appeler. Et la date du prochain message.
:::

:::methode titre="Le premier matin d'une pénurie"
1. Compter ce qui est là, et ce qui arrivera encore.
2. Estimer le besoin réel de chaque client.
3. Choisir ce que l'on protège, et écrire la règle.
4. Garder une réserve, et promettre un peu moins que ce que l'on attend.
5. L'annoncer à tous, le même jour, avec la même explication.
6. Faire le point chaque semaine, à heure fixe.
:::

:::exemple titre="La date que personne ne tient"
Il y a 840 pièces de retard. L'usine en fait 300 par semaine, et il s'en vend 240. Un collègue annonce « trois semaines ». D'où vient son erreur ?

--- solution ---

Il a divisé 840 par 300, et il a arrondi. Mais 240 pièces partent chaque semaine vers les ventes normales. Il n'en reste que 60 pour rattraper : $840 \div 60 = 14$ semaines. Annoncer trois semaines, c'est promettre onze semaines de mauvaises nouvelles.
:::

:::point id=P4 type=nombre unite="pièces" reponse="120"
Tu attends 800 pièces. Tu n'en promets que 90 %, à six clients, à parts égales. Combien en promets-tu à chacun ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Les œufs"
Mon arrière-grand-mère avait quatre enfants, et certains soirs, pendant la guerre, quatre œufs. Elle les posait dans les quatre assiettes. Elle disait : « Moi, je n'aime pas les œufs. » Tout le monde l'a cru, et cela a duré quarante ans. Comment l'a-t-on su ?

--- solution ---

Une nuit de 1983, ma mère s'est levée pour boire. Il y avait de la lumière dans la cuisine. Mon arrière-grand-mère était assise, en robe de chambre, devant un œuf à la coque. Elle trempait une mouillette, les yeux fermés. Ma mère n'a rien dit. Elle a pris une chaise, et un deuxième coquetier. Elles ont mangé en silence. À la fin, la vieille dame a dit : « Tu ne le diras pas aux autres. » Ma mère l'a dit à tout le monde. Depuis ce jour-là, à table, on la servait en premier.
:::

## Récapitulatif {#S7}

:::resume
Choisis la règle de partage avant la pénurie. En proportion des commandes, elle pousse chacun à gonfler. Dégonfle les commandes avant de produire ou d'investir. Décide ce que tu protèges, puis calcule ce que cela coûte. Annonce tôt combien, quand et pourquoi, en promettant un peu moins que ce que tu attends.
:::

:::references
- [cachon-lariviere-1999] couvre : les règles de partage qui font gonfler les commandes.
- [lee-coup-de-fouet] couvre : la peur de manquer parmi les causes du coup de fouet.
- [cisco-stocks-2001] couvre : des commandes en double, et un stock déprécié.
- [tsmc-doubles-2021] couvre : le point de vue d'un fabricant de puces en 2021.
:::
