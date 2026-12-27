## Dans quel sens se lit un cours {#S1}

:::presentation
Un commercial réclame sa prime. Il a vendu pour 687 000 dollars dans l'année et annonce 761 000 €. Les factures sont dans un tableau, les cours du dollar dans un autre. Pour lui répondre, il faut relier les deux : aller chercher, pour chaque facture, le cours de son jour, décider quoi faire des dimanches, et vérifier que rien ne s'est perdu en route. Relier deux tableaux est un geste quotidien pour un analyste : des factures et des clients, des commandes et des livraisons, des titres et leurs prix.
:::

:::objectifs
- Convertir une monnaie dans le bon sens et contrôler l'ordre de grandeur.
- Prévoir ce que rend une recherche entre deux tableaux.
- Choisir une recherche exacte ou approchée.
- Trouver les lignes sans correspondance et les traiter avec une règle écrite.
- Contrôler un rapprochement : clé unique, nombre de lignes, total.
:::

La lecture et les questions se font sur téléphone. Une carte de la première partie et une carte de la troisième demandent un ordinateur et un tableur. Cadrelune (exemple fictif) est un grossiste en pièces et outillage de vélo ; ses clients, ses montants et tous les cours de change de ce chapitre sont inventés.

:::definition id=def-cours titre="Cours de change"
Un **cours** « 1,10 dollar pour un euro » dit combien de dollars il faut pour acheter **un** euro. De l'euro vers le dollar, on multiplie par le cours. Du dollar vers l'euro, on divise : on cherche combien d'euros tiennent dans la somme.
:::

Les unités le confirment. Un cours se mesure en « dollars par euro ». Des dollars divisés par des dollars par euro donnent des euros, comme des kilomètres divisés par des kilomètres par heure donnent des heures.

Avant tout calcul, une question gratuite : le résultat doit-il être plus grand ou plus petit ? Si un euro vaut plus d'un dollar, une somme compte toujours moins d'euros que de dollars.

:::exemple titre="Encadrer un total"
Des factures totalisent 252 000 dollars sur un an. Un euro a valu entre 1,05 dollar et 1,20 dollar. Que dire du total en euros ?

--- solution ---

1. Au cours le plus bas : $252\,000 \div 1{,}05 = 240\,000$ €. C'est le plus grand total possible.
2. Au cours le plus haut : $252\,000 \div 1{,}20 = 210\,000$ €. C'est le plus petit.
3. Le vrai total est entre les deux. Un résultat de 280 000 € est donc faux, avant même d'ouvrir le fichier.
:::

Quand l'euro monte de 1,08 dollar à 1,12 dollar, celui qui vend en dollars y perd, celui qui achète en dollars y gagne. Un cours ne monte ni « bien » ni « mal » : tout dépend de la monnaie que l'on possède.

:::point id=P1 type=nombre reponse="6000" unite="€"
Un euro vaut 1,25 dollar. Une facture porte 7 500 dollars. Combien d'euros cela fait-il ?
:::

## Aller chercher dans l'autre tableau {#S2}

:::definition id=def-recherche titre="Recherche entre deux tableaux"
Une **recherche** prend une valeur, la trouve dans une colonne d'un autre tableau, et ramène une autre colonne de la même ligne. La valeur commune aux deux tableaux s'appelle la **clé**. `RECHERCHEX` (en anglais `XLOOKUP`) demande trois choses : quoi chercher, où chercher, quoi ramener.
:::

Avec une référence en D2, les références du catalogue en A2:A90 et les prix en C2:C90 :

- avec une version récente : `=RECHERCHEX(D2; $A$2:$A$90; $C$2:$C$90)` ;
- partout : `=INDEX($C$2:$C$90; EQUIV(D2; $A$2:$A$90; 0))`.

`EQUIV` (`MATCH`) donne le **rang** de la valeur dans la liste, `INDEX` ramène la case de ce rang. `RECHERCHEX` n'existe pas dans Excel 2016 et 2019, ni dans certaines versions de LibreOffice. Tu verras aussi `RECHERCHEV` (`VLOOKUP`), plus ancienne : elle désigne la colonne à ramener par son numéro, et se trompe si quelqu'un insère une colonne. En anglais, les arguments se séparent par des virgules.

:::definition id=def-approchee titre="Recherche exacte, recherche approchée"
Une recherche **exacte** exige l'égalité ; si la valeur manque, elle affiche `#N/A`. Une recherche **approchée** ramène la dernière ligne qui ne dépasse pas la valeur cherchée ; la table doit être triée du plus petit au plus grand.
:::

Une référence, un nom, un numéro demandent l'exacte : la ligne d'à côté est une autre pièce. Un barème par paliers demande l'approchée : 7,3 kg ne figure pas dans les tarifs, on veut le palier de 5 kg. Dans `EQUIV`, `0` demande l'exacte et `1` l'approchée. Dans `RECHERCHEX`, l'exacte est le réglage de départ ; pour l'approchée, on écrit `-1` en cinquième place : `=RECHERCHEX(D2; $A$2:$A$9; $B$2:$B$9; ; -1)`. La quatrième place, laissée vide, dit quoi afficher si rien n'est trouvé.

:::exemple titre="Des frais par paliers"
Des frais de dossier valent 1,5 % dès 0 €, 1,2 % dès 10 000 €, 0,9 % dès 50 000 €. Quel taux pour un emprunt de 48 000 € ?

--- solution ---

1. 48 000 n'est pas dans la table : une recherche exacte afficherait `#N/A`.
2. Dernier palier atteint : 10 000 €. Le taux est de 1,2 %.
3. Frais : $48\,000 \times 1{,}2\,\% = 576$ €.
4. **Contrôle.** On essaie les bornes : à 50 000 € exactement, le palier suivant est atteint.
:::

:::point id=P2 type=nombre reponse="75" unite="€"
Les cases A2 à A5 contiennent les références R10, R20, R30 et R40. Les prix, en B2 à B5, sont 4 €, 9 €, 12,50 € et 18 €. Que rend `=INDEX(B2:B5; EQUIV("R30"; A2:A5; 0))*6` ?
:::

## Les lignes sans correspondance {#S3}

:::definition id=def-orpheline titre="Ligne orpheline"
Une ligne est **orpheline** quand sa clé n'existe pas dans l'autre tableau. `=NB.SI($F$2:$F$256; B2)` (`COUNTIF`) rend alors zéro. On cherche les orphelines dans les deux sens.
:::

La différence entre les deux nombres de lignes ne donne pas le nombre d'orphelines. Six commandes et quatre réceptions peuvent laisser trois commandes sans réception, si l'une des réceptions n'a pas de commande.

Une orpheline demande une décision, et cette décision s'écrit. Pour un cours de change, la règle habituelle est le **dernier cours connu** : un dimanche, on prend celui du vendredi. Une recherche approchée sur des dates triées le trouve seule. On ne prend pas le cours du lundi : le dimanche, personne ne le connaissait.

`=SIERREUR(…; 0)` (`IFERROR`) fait taire l'erreur en comptant la ligne pour zéro. Le total devient trop petit et plus rien ne le montre. Mieux vaut un mot, comme « à traiter », que l'on peut compter.

:::exemple titre="Une facture du dimanche"
Une facture de 5 830 dollars est datée d'un dimanche. Un euro valait 1,10 dollar le vendredi et 1,06 dollar le lundi. Quel montant enregistrer ?

--- solution ---

1. La recherche exacte affiche `#N/A` : aucun cours le dimanche.
2. Règle : le dernier cours connu, celui du vendredi.
3. $5\,830 \div 1{,}10 = 5\,300$ €.
4. Avec le cours du lundi, on trouverait 5 500 € : 200 € d'écart pour une seule facture. D'où l'intérêt d'écrire la règle.
:::

Chaque vente se convertit à son propre cours. Un cours moyen traite toutes les ventes comme si elles avaient la même taille : il ne tombe juste que par chance.

:::finance sans_donnees="les cours de change du chapitre sont fictifs ; les cours officiels se lisent à la source citée"
La Banque centrale européenne publie chaque jour ouvré des cours de référence de l'euro, en « unités de monnaie étrangère pour un euro ». Elle n'en publie pas les jours de fermeture. Ces cours servent d'information : une banque n'est pas obligée d'échanger à ce prix.
:::

:::point id=P3 type=nombre reponse="4" unite="commandes"
Commandes passées : 511, 512, 513, 514, 516, 517, 518, 519. Réceptions : 511, 513, 516, 519, 520. Combien de commandes attendent encore leur réception ?
:::

## Contrôler le rapprochement {#S4}

:::definition id=def-cle-double titre="Clé en double"
Une clé est **en double** quand elle apparaît plusieurs fois dans le tableau où l'on cherche. Un tableur ramène la première ligne trouvée, sans prévenir. Une base de données écrit toutes les correspondances : le nombre de lignes augmente.
:::

:::propriete id=prop-lignes titre="Combien de lignes après un rapprochement"
On relie $n$ lignes à un second tableau, en écrivant une ligne par correspondance. Si $z$ lignes n'ont aucune correspondance, si $a$ lignes en ont deux et si toutes les autres en ont une, on obtient $n - z + a$ lignes.
:::

:::demonstration de=prop-lignes
Les $z$ lignes sans correspondance disparaissent. Les $a$ lignes à deux correspondances en écrivent $2a$. Les autres, au nombre de $n - z - a$, en écrivent une chacune. Le total vaut $(n - z - a) + 2a = n - z + a$. Il peut donc être égal à $n$ alors que tout est faux : il suffit que $z = a$. C'est pourquoi on regarde aussi les orphelines et le total des montants.
:::

Un rapprochement se fait en cinq gestes : vérifier que la clé est unique dans le tableau où l'on cherche ; écrire la recherche et la copier ; compter les orphelines ; les traiter selon une règle écrite ; comparer le nombre de lignes et le total, avant et après. Un total qui baisse signale des lignes perdues, un total qui monte des lignes répétées.

:::python
```python
clients = [('C04', 'Nord'), ('C09', 'Sud'), ('C04', 'Nord')]
factures = [('F1', 'C04', 500), ('F2', 'C09', 300), ('F3', 'C04', 200), ('F4', 'C31', 100)]

lignes = []
orphelines = []
for numero, client, montant in factures:
    trouves = [zone for code, zone in clients if code == client]
    if len(trouves) == 0:
        orphelines.append(numero)
    for zone in trouves:
        lignes.append((numero, zone, montant))

print('lignes', len(factures), 'puis', len(lignes))
print('orphelines', orphelines)
print('total', sum(m for _, _, m in factures), 'puis', sum(m for _, _, m in lignes))
```

```sortie
lignes 4 puis 5
orphelines ['F4']
total 1100 puis 1700
```
:::

:::attention
Quand une intelligence artificielle rapproche deux fichiers pour toi, demande trois nombres : combien de lignes avant et après, combien d'orphelines, quel total avant et après. Sans eux, un résultat « sans erreur » ne prouve rien.
:::

:::point id=P4 type=nombre reponse="217" unite="lignes"
Tu relies 200 factures à un fichier de clients, en écrivant une ligne par correspondance. Un client, qui a 9 factures, figure deux fois dans le fichier. Un autre, qui a 4 factures, y figure trois fois. Toutes les factures ont un client. Combien de lignes obtiens-tu ?
:::

## Comme en entretien {#S5}

Sur les monnaies, deux réflexes suffisent presque toujours : écrire les unités, et dire si le résultat sera plus grand ou plus petit avant de calculer.

:::exemple titre="L'aller-retour au guichet"
Un guichet achète l'euro 1,08 dollar et le vend 1,10 dollar. Tu changes 10 000 € en dollars, puis tout en euros. Que perds-tu ?

--- solution ---

1. **Comment y penser.** Le guichet achète tes euros : $10\,000 \times 1{,}08 = 10\,800$ dollars.
2. Il te vend ensuite des euros : $10\,800 \div 1{,}10 \approx 9\,818{,}18$ €. Tu as perdu 181,82 €.
3. **À voix haute.** « L'écart entre les deux cours est de deux centimes sur 1,10, soit environ 1,8 %. C'est le vrai prix de l'échange. »
:::

:::resume
- Un cours dit combien coûte un euro : du dollar vers l'euro, on divise. Contrôle : si un euro vaut plus d'un dollar, il y a moins d'euros que de dollars.
- `RECHERCHEX`, ou `INDEX` avec `EQUIV` : quoi chercher, où chercher, quoi ramener.
- Exacte pour une clé qui désigne, approchée pour un barème trié.
- Une ligne orpheline se compte, puis se traite avec une règle écrite. Jamais de zéro à la place d'une erreur.
- Une clé en double répète des lignes et gonfle le total.
- Cinq gestes : clé unique, recherche, orphelines, règle, lignes et total avant et après.
:::

:::references
- [microsoft-excel-recherchex] couvre : les arguments de RECHERCHEX, la recherche exacte par défaut, les réglages approchés et les versions d'Excel qui ne l'ont pas.
- [bce-change] couvre : les cours de référence de l'euro, exprimés en unités de monnaie étrangère pour un euro et publiés les jours ouvrés ; en anglais.
:::
