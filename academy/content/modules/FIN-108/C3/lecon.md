## Un million, mais quand ? {#S1}

:::presentation
Un chantier naval vend un catamaran à un loueur américain, pour un million de dollars payable dans trois mois. Le patron a compté sa marge au cours du jour. Mais il ne sera pas payé aujourd'hui. Dans ce chapitre, tu apprends à dire depuis quand il court un risque, qui perd quand l'euro monte, combien coûte un cent, et à quel cours la vente ne rapporte plus rien.
:::

:::objectifs
- Choisir le cours qui donne les euros reçus, et convertir dans le bon sens.
- Dire de quand à quand une société est exposée au change, et de combien.
- Dire qui perd et qui gagne quand l'euro monte.
- Chiffrer l'effet d'un cent, et trouver le cours où la marge disparaît.
- Calculer une exposition nette, à une date donnée.
:::

Partout, $S$ est le nombre de dollars pour **un** euro. « L'euro monte » veut dire que $S$ augmente. Morvane, le chantier, vend en dollars ; Hélistra, l'importateur de moteurs, achète en dollars. Les deux sociétés sont fictives, comme leurs cours, sauf dans l'encadré qui porte des dates réelles. On ne compte ni impôt, ni frais autres que l'écart de cours de la banque.

:::definition id=def-exposition titre="Exposition au change"
Le **risque de change** : ne pas savoir combien d'euros feront des dollars que l'on recevra, ou que l'on devra.

L'**exposition** est la somme concernée, en dollars. Elle commence le jour où le prix en dollars est promis, donc dès l'offre ferme. Elle finit le jour où la banque a changé l'argent.
:::

Ni la signature, ni la facture, ni la livraison ne font commencer le risque. Une offre ferme de trois semaines laisse déjà trois semaines au cours pour bouger, avec un client libre de dire oui au même prix.

On suit ici le risque **d'un contrat**. Une société qui vit de ses ventes aux États-Unis dépend aussi du cours pour ses contrats de demain, ceux qui n'ont pas encore de prix : c'est un autre risque, plus long et plus difficile à chiffrer.

:::exemple titre="La vie d'un contrat"
Offre ferme le 1er mars, signature le 20 mars, livraison le 20 juin, virement le 5 juillet, dollars changés le 12 juillet. Le chantier était-il exposé le 10 mars ? Le 1er juillet ? Le 10 juillet ?

--- solution ---

1. Le 10 mars : oui. Le prix est promis, même si rien n'est signé.
2. Le 1er juillet : oui. Le bateau est parti, les dollars ne sont pas arrivés.
3. Le 10 juillet : oui encore. Les dollars sont sur le compte, mais on ne sait pas combien d'euros ils feront.
4. À partir du 12 juillet : non. Ce sont des euros.
:::

:::attention
Un client américain ne crée pas un risque de change à lui seul. Une facture en euros envoyée à Boston n'expose pas celui qui l'envoie. C'est la monnaie du contrat qui compte, pas le passeport du client.
:::

:::point id=P1 type=nombre reponse="700000" unite="dollars"
Exemple fictif. Ce soir, un chantier a : une offre ferme à $240\,000$ dollars, sans réponse ; un contrat signé de $310\,000$ dollars, pas encore payé ; $150\,000$ dollars reçus hier, encore en dollars sur son compte ; $90\,000$ dollars changés en euros ce matin. Si le client de l'offre dit oui, combien de dollars sont exposés en tout ?
:::

## Le bon jour, le bon côté du guichet {#S2}

:::definition id=def-cours-client titre="Cours publié, cours client"
Le **cours au comptant** (*spot*) est celui d'un échange conclu maintenant et réglé aussitôt, d'ordinaire sous deux jours ouvrés.

- La Banque centrale européenne (BCE) publie un cours de référence vers 16 h, chaque jour ouvré. Il est donné **pour information** : ce n'est pas un prix proposé à qui veut changer de l'argent.
- Le **cours client** est celui que ta banque t'applique. Il est décalé en sa faveur, et cet écart la paie.

À qui apporte des dollars, elle demande un peu plus de dollars par euro. À qui apporte des euros, elle donne un peu moins de dollars par euro.
:::

Pour passer d'une somme en dollars à des euros, on divise par le cours client du jour où l'argent est changé :

$$\text{euros} = \dfrac{\text{dollars}}{S}$$

Contrôle immédiat : quand un euro vaut plus d'un dollar, il y a moins d'euros que de dollars.

:::exemple titre="Quatre cours, un seul utile"
Exemple fictif. Un chantier reçoit et change $414\,000$ dollars. Devis à $1{,}08$ ; facture à $1{,}12$ ; ce jour-là, la BCE publie $1{,}1450$ et la banque applique $1{,}1500$. Combien d'euros arrivent ? Combien la banque a-t-elle gardé ?

--- solution ---

1. Le seul cours qui a changé de l'argent est $1{,}1500$.
2. $414\,000 / 1{,}1500 = 360\,000$ €.
3. Au cours publié : $414\,000 / 1{,}1450 = 361\,572$ €.
4. La banque a gardé $1\,572$ €.
:::

:::point id=P2 type=nombre reponse="240000" unite="€" tolerance=1
Exemple fictif. Une facture de $258\,000$ dollars est émise un jour où le cours est de $1{,}02$. Le client paie deux mois plus tard. Ce jour-là, la BCE publie $1{,}0700$ et la banque change les dollars à $1{,}0750$. Combien d'euros arrivent sur le compte ?
:::

## Qui perd quand l'euro monte ? {#S3}

:::propriete id=prop-sens titre="Le sens du virement décide"
Quand l'euro monte face au dollar :

- qui **attend** des dollars perd : l'exportateur payé en dollars ;
- qui **doit** des dollars gagne : l'importateur, ou celui qui a emprunté en dollars.

Quand l'euro baisse, c'est l'inverse.
:::

:::demonstration de=prop-sens
**Idée.** Une somme fixe, divisée par un nombre plus grand, donne moins.

1. Une somme de $M$ dollars vaut $M / S$ euros.
2. L'euro monte : $S$ augmente, donc $M / S$ diminue.
3. Si ces euros entrent, il en entre moins : c'est une perte. S'ils sortent, il en sort moins : c'est un gain.
:::

Facturer en euros ne supprime pas ce risque : c'est alors le client qui doit acheter des euros avec ses dollars. Si l'euro monte, le bateau devient plus cher pour lui, sans que personne n'ait changé l'étiquette. Il peut l'accepter, demander une baisse, ou acheter ailleurs.

:::definition id=def-un-cent titre="L'effet d'un cent"
Ce que l'on gagne ou perd quand le cours passe de $S$ à $S + 0{,}01$ ou à $S - 0{,}01$. On le calcule par différence entre deux sommes en euros, jamais en multipliant les dollars par $0{,}01$ : ce produit est encore en dollars.
:::

:::exemple titre="Un cent de plus, un cent de moins"
Morvane attend $1\,000\,000$ dollars. Le cours est de $1{,}10$.

--- solution ---

1. À $1{,}10$ : $909\,091$ €.
2. À $1{,}11$ : $900\,901$ €, soit $-8\,190$ €.
3. À $1{,}09$ : $917\,431$ €, soit $+8\,340$ €.
4. Les deux nombres sont proches, mais pas égaux : on ne divise pas par le même cours.
:::

:::propriete id=prop-asymetrie titre="Des pourcentages qui ne se répondent pas"
Si $S$ varie de $x$ (écrit en décimal, avec $x > -1$), la valeur en euros d'une somme en dollars varie de

$$\dfrac{1}{1 + x} - 1.$$

L'euro prend $10$ % : les dollars perdent $9{,}09$ %, pas $10$. L'euro perd $10$ % : les dollars gagnent $11{,}11$ %.
:::

:::demonstration de=prop-asymetrie
**Idée.** Quand le diviseur est multiplié par un nombre, le résultat est divisé par ce même nombre.

1. Avant : $M / S$ euros. Après : $M / (S (1 + x))$ euros.
2. Le rapport des deux est $1 / (1 + x)$.
3. La variation est ce rapport moins un.
:::

:::finance faits="eurusd_fin_2024,eurusd_fin_2025,eurusd_var_2025_pct"
Le 31 décembre 2024, il fallait 1,0406 dollar pour un euro ; le 31 décembre 2025, 1,1747. L'euro a pris 12,89 % en un an. Une créance d'un million de dollars valait $1\,000\,000 / 1{,}0406 = 960\,984$ € au premier cours, et $1\,000\,000 / 1{,}1747 = 851\,281$ € au second : $109\,703$ € de moins, soit $-11{,}42$ %. Personne n'avait touché au contrat. (Cours de marché relevés en fin d'année : le cours de référence de la BCE, publié à une autre heure, diffère un peu.) Ces nombres décrivent une année passée ; ils ne disent rien de la suivante.
:::

:::point id=P3 type=nombre reponse="-20000" unite="€" tolerance=1
Exemple fictif. Une société a emprunté $583\,000$ dollars, à rendre en une fois, et les a changés en euros le jour même, au cours de $1{,}10$. Le jour du remboursement, il est de $1{,}06$. Combien d'euros gagne-t-elle ou perd-elle à cause du change ? Écris le nombre avec son signe.
:::

:::point id=P4 type=nombre reponse="-3.85" unite="%" tolerance=0.01
L'euro monte de $4$ % face au dollar. De combien de pour-cent varie la valeur en euros d'une facture en dollars ? Écris le nombre avec son signe, au centième.
:::

## Le cours qui tue la marge {#S4}

:::definition id=def-cours-mort titre="Cours mort"
Le **cours mort**, ou cours au point mort (*break-even rate*), est le cours auquel une vente en dollars ne rapporte plus rien et ne coûte rien :

$$S_{\text{mort}} = \dfrac{\text{prix en dollars}}{\text{coût en euros}}$$

- Pour qui attend des dollars, la perte commence **au-dessus**.
- Pour qui doit des dollars et encaisse des euros, c'est le même rapport, dollars à payer sur euros encaissés, et la perte commence **en dessous**.
:::

:::propriete id=prop-cours-mort titre="Le cours du jour n'y change rien"
Tant que le prix en dollars et le coût en euros sont fixes, le cours mort est fixe. Quand le cours du marché bouge, c'est la distance au cours mort qui change.
:::

:::demonstration de=prop-cours-mort
**Idée.** On compare prix et coût dans la même monnaie, le dollar.

1. Prix : $P$ dollars. Coût : $C$ euros, donc $C \times S$ dollars au cours $S$.
2. La vente gagne de l'argent tant que $C \times S < P$.
3. Comme $C$ est positif, cela revient à $S < P / C$.
4. Le cours du jour n'apparaît nulle part dans $P / C$.
:::

:::exemple titre="Lire une distance"
Exemple fictif. Un voilier est vendu $756\,000$ dollars et coûte $630\,000$ €. Un matin, il faut $1{,}12$ dollar pour un euro. Où est le cours mort, et de combien l'euro peut-il encore monter ?

--- solution ---

1. $756\,000 / 630\,000 = 1{,}20$.
2. Distance : $1{,}20 - 1{,}12 = 0{,}08$, soit huit cents.
3. En pour-cent du cours : $0{,}08 / 1{,}12 \approx 7{,}1$ %.
4. À $1{,}24$, la vente perdrait $630\,000 - 756\,000 / 1{,}24 = 20\,323$ €.
:::

Le petit programme suivant fait le tour du contrat de Morvane : un million de dollars, un coût de $870\,000$ €.

:::python
```python
prix, cout = 1_000_000, 870_000
for s in (1.06, 1.10, 1.14, 1.18):
    recu = prix / s
    marge = round(recu - cout)
    print(s, round(recu), marge)
mort = round(prix / cout, 4)
print("cours mort", mort)
```

```sortie
1.06 943396 73396
1.1 909091 39091
1.14 877193 7193
1.18 847458 -22542
cours mort 1.1494
```
:::

:::point id=P5 type=nombre reponse="1.22" tolerance=0.0001
Exemple fictif. Une vedette est vendue $549\,000$ dollars et coûte $450\,000$ €. À partir de quel cours la vente devient-elle une perte ?
:::

## Vendre en dollars, acheter en dollars {#S5}

:::definition id=def-net titre="Exposition nette"
À une date donnée, et pour une seule monnaie :

$$\text{exposition nette} = \text{à recevoir} - \text{à payer}$$

- Positive : on attend des dollars, la **hausse** de l'euro fait perdre.
- Négative : on doit des dollars, la **baisse** de l'euro fait perdre.
- Nulle : le cours ne change rien.

Les trésoriers l'appellent aussi **position de change**.
:::

:::methode titre="Chiffrer un risque de change"
1. Choisir une date.
2. Lister les dollars à recevoir et à payer ce jour-là, offres fermes comprises.
3. Soustraire. Ne pas mélanger deux dates.
4. Dire dans quel sens est le danger.
5. Chiffrer un cent, puis trouver le cours mort.
:::

:::exemple titre="Les moteurs de Morvane"
Pour son bateau suivant, Morvane attend $1\,000\,000$ dollars. Le même jour, il doit $300\,000$ dollars pour des moteurs américains. Le cours passe de $1{,}10$ à $1{,}18$.

--- solution ---

1. Exposition nette : $700\,000$ dollars à recevoir.
2. En euros : $636\,364$ avant, $593\,220$ après. Perte : $43\,143$ €, sans arrondir en route.
3. **Contrôle.** Sur les ventes, il perd $61\,633$ €. Sur les achats, il gagne $18\,490$ €. La différence est la même.
:::

:::attention
Payer des achats en dollars avec des ventes en dollars s'appelle une **couverture naturelle** (*natural hedge*). Elle ne vaut que pour la même monnaie **et** la même date. Des moteurs payés en mars ne protègent pas une vente encaissée en juin : entre les deux, le cours a eu le temps de bouger.
:::

Trois gestes réduisent une exposition sans rien demander à une banque : recevoir une partie des dollars plus tôt et les changer, acheter dans la même monnaie à la même date, écrire une partie du prix en euros. Aucun n'est gratuit : un acompte ou un prix en euros se négocie, et changer de fournisseur a son prix. Attendre que le cours s'améliore n'en fait pas partie : c'est garder le risque, en espérant.

:::point id=P6 type=nombre reponse="420000" unite="dollars"
Exemple fictif. En juin, une société attend $600\,000$ dollars et doit en payer $180\,000$. En novembre, elle devra payer $90\,000$ dollars de plus. Quelle est son exposition nette de juin, en dollars à recevoir ?
:::

## Comme en entretien {#S6}

On ne te demandera pas de réciter une définition. On te donnera deux nombres et un cours, puis on attendra ta première phrase. Commence par la date et par le sens du virement.

:::exemple titre="« Vous vendez en dollars. Que craignez-vous ? »"
Exemple fictif. Une vente de $540\,000$ dollars, un coût de $432\,000$ €, un cours de $1{,}20$.

--- solution ---

1. **Comment y penser** : on attend des dollars, donc on craint la hausse de l'euro. Cours mort : $540\,000 / 432\,000 = 1{,}25$.
2. Marge au cours du jour : $540\,000 / 1{,}20 - 432\,000 = 18\,000$ €.
3. Un cent de hausse : $540\,000 / 1{,}21 = 446\,281$ €, soit $3\,719$ € de moins.
4. **À voix haute** : « Je crains la hausse de l'euro. Un cent me coûte environ trois mille sept cents euros, et ma marge est de dix-huit mille : je tiens cinq cents, pas davantage. »
:::

:::exemple titre="« Mon concurrent achète en dollars. Est-il mieux placé que moi ? »"
Exemple fictif. Tu achètes tout en euros et tu vends en dollars. Ton concurrent vend au même prix, et paie la moitié de ses coûts en dollars, à la même date.

--- solution ---

1. **Comment y penser** : compare les expositions nettes, pas les ventes. La sienne est plus petite que la tienne.
2. Quand l'euro monte, il perd moins que toi. Quand l'euro baisse, il gagne moins que toi.
3. **À voix haute** : « Il est moins sensible au cours, dans les deux sens. Mieux placé, c'est autre chose : cela dépend du mouvement, et personne ne le connaît d'avance. »
:::

:::resume
- $S$ : dollars pour un euro. Des dollars aux euros, on divise, au cours client du jour où l'argent est changé.
- L'exposition naît avec le prix promis en dollars, et finit quand les dollars sont changés.
- L'euro monte : qui attend des dollars perd, qui en doit gagne. Facturer en euros déplace le risque chez le client.
- Un cent se chiffre par différence de deux sommes en euros. Une hausse de $10$ % n'est pas l'inverse d'une baisse de $10$ %.
- Cours mort : prix en dollars sur coût en euros. Il ne dépend pas du cours du jour.
- On ne surveille que l'exposition nette, date par date.
:::

:::references
- [bce-change] couvre : les cours de référence de l'euro, publiés vers 16 h les jours ouvrés pour information, en anglais.
- [openstax-finance] couvre : le risque de change des entreprises qui vendent ou achètent à l'étranger, en anglais.
:::
