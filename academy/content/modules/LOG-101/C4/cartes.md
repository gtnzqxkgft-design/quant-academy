## Une bière de plus {#S1}

:::mission ref=K01 kp=LOG-101.C4:vague retour=S3 titre="Dix devient quatre-vingts"
Lundi matin. Le plan de production vient de tomber sur ton bureau.
--- apres ---
**Une petite hausse grandit à chaque étage que l'on remonte.** Personne ne ment et personne ne se trompe. Le problème est dans la façon de commander.
:::

:::predire ref=K02 kp=LOG-101.C4:causes titre="Trois personnes prudentes"
Un magasin, un grossiste, une usine. Chacun veut éviter de manquer.
--- apres ---
On appelle cela le **coup de fouet** : un petit mouvement de la main, et le bout de la lanière claque.
:::

## Une commande prudente {#S2}

:::estompe ref=K03 kp=LOG-101.C4:commande montrer=0 titre="Deux morceaux dans une commande"
**L'idée** : remplacer ce qui est parti, puis agrandir le stock.
--- etape but="Le stock voulu" ---
Une semaine, au rythme d'aujourd'hui.
--- etape but="Ce qu'il lui manque" ---
Compare avec le stock d'avant.
--- etape but="La commande" ---
Additionne les deux morceaux.
:::

:::exemple ref=K04/3 kp=LOG-101.C4:commande pourquoi_apres=1 titre="Quatre semaines d'avance"
Les ventes passent de 50 à 60. Tu gardes quatre semaines en stock.
--- etape but="Le stock voulu" ---
Il passe de 200 à 240 : 40 à ajouter.
--- etape but="La commande" ---
$60 + 40 = 100$. Dix ventes de plus, cinquante commandées de plus.
:::

:::manipuler ref=K06 kp=LOG-101.C4:commande modele=fonction famille=affine m=10 p=110 x=0 x_min=0 x_max=6 x_pas=1 y_min=80 y_max=180 nom_x="semaines de stock" nom_y="commande" niveau=150 sans=formule,racines masquer=antecedent titre="Encore plus prudent"
Les ventes sont fixes. Seule ta prudence change.
:::

:::carte ref=K05 kp=LOG-101.C4:commande titre="Et quand ça baisse ?"
La même règle, dans l'autre sens.
:::

:::piege ref=K07 kp=LOG-101.C4:commande confiance=oui titre="Le calme est revenu"
Deux semaines à 110. Rien d'autre n'a bougé.
--- apres ---
Pourquoi 120, puis 110 ? **La commande suit la hausse, pas le niveau.** Dès que les ventes cessent de monter, elle retombe.
:::

:::recap refs=P1,K04/1 kp=LOG-101.C4:commande titre="La règle"
:::

## La vague monte {#S3}

:::estompe ref=K08 kp=LOG-101.C4:vague montrer=0 titre="Un étage plus haut"
**L'idée** : la commande de l'un est la demande de l'autre.
--- etape but="Le grossiste" ---
Il reçoit 120 au lieu de 100. Même règle.
--- etape but="L'usine" ---
Elle reçoit ce que le grossiste vient de commander.
--- etape but="Du client à l'usine" ---
Compare les deux hausses.
:::

:::manipuler ref=K10 kp=LOG-101.C4:vague modele=fonction famille=exponentielle u0=10 taux=1 x=0 x_min=0 x_max=4 x_pas=1 niveau=80 masquer=antecedent nom_x="étages" nom_y="hausse" sans=formule titre="Monte les étages"
Zéro étage, ce sont les clients. Monte.
:::

:::exemple ref=K09/3 kp=LOG-101.C4:vague pourquoi_apres=1 titre="Une demi-semaine de stock"
Chaque étage multiplie la hausse par 1,5. Les clients achètent 8 de plus.
--- etape but="Étage par étage" ---
12, puis 18, puis 27.
--- etape but="En une ligne" ---
$8 \times 1.5^3 = 27$. Avec un facteur 2, ce serait 64.
:::

:::carte ref=K11 kp=LOG-101.C4:vague titre="La vague redescend"
Le magasin ne commande plus que 110.
:::

:::carte ref=K12 kp=LOG-101.C4:vague figure=vague titre="Vu de l'usine"
Une ligne calme, une ligne folle.
:::

:::piege ref=K13 kp=LOG-101.C4:vague confiance=oui titre="Des gens plus calmes"
Le directeur veut changer les responsables.
--- apres ---
Quand accuser les gens ? **Quand un autre, à leur place, aurait fait autrement.** Ici, la règle est la même pour tous : c'est elle qu'il faut changer.
:::

:::recap refs=P2,K09/1 kp=LOG-101.C4:vague titre="Étage par étage"
:::

## Quatre causes {#S4}

:::classer ref=K14 kp=LOG-101.C4:causes titre="Qui fait la vague ?"
Trois personnes parlent. La quatrième cause, tu la connais déjà : prévoir à partir des commandes reçues.
:::

:::carte ref=K15 kp=LOG-101.C4:causes titre="Le camion plein"
Les ventes coulent, les camions sautent.
:::

:::exemple ref=K16/3 kp=LOG-101.C4:causes pourquoi_apres=1 titre="La lessive en promotion"
150 paquets par semaine d'habitude. 1 050 pendant la promotion.
--- etape but="Combien de semaines ?" ---
$1050 \div 150 = 7$ semaines de lessive dans les placards.
--- etape but="Ce qui va suivre" ---
Une est déjà en cours : il reste 6 semaines presque sans ventes.
:::

:::carte ref=K17 kp=LOG-101.C4:causes titre="Demander le double"
L'usine a prévenu : elle ne servira pas tout le monde.
:::

:::carte ref=K18 kp=LOG-101.C4:causes titre="Le lendemain de la pénurie"
Les machines neuves brillent.
:::

:::piege ref=K19 kp=LOG-101.C4:causes confiance=oui titre="Sauver le trimestre"
Il reste dix jours. Le directeur commercial a une idée.
--- apres ---
Comment juger une promotion ? **Compte aussi les semaines d'après.** Si elles baissent d'autant, on a déplacé des ventes, sans en créer.
:::

:::recap refs=P3,K17/2 kp=LOG-101.C4:causes titre="Les causes"
:::

## Calmer la vague {#S5}

:::carte ref=K20 kp=LOG-101.C4:calmer titre="Un seul chiffre"
L'usine est aveugle. Tu peux lui ouvrir une fenêtre.
:::

:::exemple ref=K21/3 kp=LOG-101.C4:calmer pourquoi_apres=1 titre="Livrer chaque jour"
Un cinquième de semaine de stock suffit. Les clients achètent 125 de plus.
--- etape but="Le facteur" ---
$1 + 0.2 = 1.2$ à chaque étage.
--- etape but="Trois étages" ---
$125 \times 1.2^3 = 216$. Avec une semaine de stock, ce serait 1 000.
:::

:::carte ref=K22 kp=LOG-101.C4:calmer titre="Deux fois plus vite"
Un délai divisé par deux, à chaque étage.
:::

:::carte ref=K23 kp=LOG-101.C4:calmer titre="Un étage de moins"
L'usine livre le magasin, sans passer par personne.
:::

:::carte ref=K24 kp=LOG-101.C4:calmer titre="Plein, mais plus souvent"
Le transporteur facture le camion entier.
:::

:::carte ref=K25 kp=LOG-101.C4:calmer titre="Partager la pénurie"
Il en faudrait 1 000. Il y en a 600.
:::

:::piege ref=K26 kp=LOG-101.C4:calmer confiance=oui titre="Le grand tableau partagé"
Tout le monde voit les ventes, en direct.
--- apres ---
Par quoi commencer ? **Par la cause la plus grosse chez toi.** Regarde un pic, et demande qui l'a créé : une prévision, un camion, un prix ou une peur.
:::

:::recap refs=P4,K21/1 kp=LOG-101.C4:calmer titre="Les remèdes"
:::

## Comme en entretien {#S6}

:::predire ref=K27 kp=LOG-101.C4:commande titre="« Plus que ses ventes ? »"
Ouvre une commande en deux.
--- apres ---
**Remplacer, puis agrandir.** Avec ces deux mots, tu peux refaire toute la vague au tableau.
:::

:::predire ref=K28 kp=LOG-101.C4:vague titre="« En une phrase »"
Dis le sens : la vague part d'où, et grandit vers où ?
--- apres ---
Ajoute un exemple chiffré : **10 chez le client, 80 à l'usine**.
:::

:::carte ref=K29 kp=LOG-101.C4:causes titre="« Côté commercial ? »"
Le jury veut savoir si tu regardes hors de l'entrepôt.
:::

:::carte ref=K30 kp=LOG-101.C4:calmer titre="« Votre première décision ? »"
Une décision, et le chiffre qui la guide.
:::

:::recap refs=K16/2,K05/2 kp=LOG-101.C4:calmer titre="Avant de partir"
:::
