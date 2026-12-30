## Une ligne que personne n'a demandée {#S1}

:::mission ref=K01 kp=IA-102.C2:perimetre retour=S3 titre="Les centimes disparus"
La remise marche. Un petit client, lui, se plaint.
--- apres ---
La remise était juste. **L'arrondi, lui, n'était pas dans ta demande**, et il touchait tous les paniers. On relit donc tout ce qui change, pas seulement ce qu'on attendait.
:::

:::predire ref=K02 kp=IA-102.C2:effet titre="Un seul caractère"
Un signe égal en plus. Rien d'autre.
--- apres ---
La taille d'un changement ne dit rien de son **effet**. Un caractère peut ouvrir une porte, cent lignes peuvent ne rien changer.
:::

## Lire les signes {#S2}

:::estompe ref=K03 kp=IA-102.C2:lecture montrer=0 titre="Moins, plus, rien"
**L'idée** : un signe en début de ligne dit ce que la ligne devient.
--- etape but="La ligne qui part" ---
Elle commence par `-`.
--- etape but="La ligne qui arrive" ---
Elle commence par `+`.
--- etape but="Le nouveau résultat" ---
Garde seulement la nouvelle version.
:::

:::carte ref=K05 kp=IA-102.C2:lecture titre="Les lignes sans signe"
Elles prennent de la place. Pourquoi les montrer ?
:::

:::exemple ref=K04/3 kp=IA-102.C2:lecture pourquoi_apres=1 titre="Une prime sur 1 000 €"
Le taux passe de 0,10 à 0,15.
--- etape but="La ligne qui reste" ---
Celle qui commence par `+`.
--- etape but="Le résultat" ---
$1000 \times 0{,}15 = 150$ €.
:::

:::carte ref=K06 kp=IA-102.C2:lecture titre="Appliquer le changement"
Écris la nouvelle version, sans les signes.
:::

:::carte ref=K07 kp=IA-102.C2:lecture titre="Compter les lignes"
Des lignes arrivent, d'autres partent.
:::

:::piege ref=K08 kp=IA-102.C2:lecture confiance=oui titre="« J'ai seulement corrigé »"
Un résumé poli, et un différentiel plus long que prévu.
--- apres ---
Le résumé sert-il quand même ? Oui : **compare-le au différentiel**. Chaque écart entre les deux est une question à poser.
:::

:::recap refs=P1,K07/2 kp=IA-102.C2:lecture titre="La nouvelle version"
:::

## Demandé, ou en trop {#S3}

:::classer ref=K09 kp=IA-102.C2:perimetre titre="Trois changements reçus"
Une seule phrase demandée. Range ce qui est arrivé.
:::

:::estompe ref=K10 kp=IA-102.C2:perimetre montrer=0 titre="Quarante centimes"
**L'idée** : calculer ce que tu attends, puis ce que le code renvoie.
--- etape but="Attendu" ---
Le panier, plus la livraison.
--- etape but="Reçu" ---
Les centimes sont coupés d'abord.
--- etape but="À la fin du mois" ---
Mille commandes.
:::

:::exemple ref=K11/3 kp=IA-102.C2:perimetre pourquoi_apres=1 titre="Dix lignes au lieu de deux"
5 minutes pour comprendre chaque ligne imprévue.
--- etape but="Les lignes en trop" ---
$10 - 2 = 8$.
--- etape but="Le temps perdu" ---
$8 \times 5 = 40$ minutes.
:::

:::carte ref=K12 kp=IA-102.C2:perimetre titre="Vingt lignes de cadeau"
Ta demande est là, bien entourée.
:::

:::piege ref=K13 kp=IA-102.C2:perimetre confiance=oui titre="La bonne surprise"
Personne ne l'avait demandée, et elle est utile.
--- apres ---
Comment éviter ces surprises ? Ajoute une ligne à ta consigne : **« ne change rien d'autre »**. Puis vérifie quand même.
:::

:::recap refs=P2,K11/1 kp=IA-102.C2:perimetre titre="Les lignes en trop"
:::

## Ce qui change pour de vrai {#S4}

:::estompe ref=K14 kp=IA-102.C2:effet montrer=0 titre="Le panier à 100 €"
**L'idée** : passer la même entrée dans les deux versions.
--- etape but="Loin du bord, avant" ---
101 dépasse 100.
--- etape but="Au bord, avant" ---
100 ne dépasse pas 100.
--- etape but="Au bord, après" ---
L'égalité suffit maintenant.
:::

:::carte ref=K16 kp=IA-102.C2:effet titre="Deux lignes échangées"
Les mêmes lignes, dans un autre ordre.
:::

:::exemple ref=K17/3 kp=IA-102.C2:effet pourquoi_apres=1 titre="On part de 7"
Ajouter 8 et multiplier par 2, dans les deux ordres.
--- etape but="Avant" ---
$(7 + 8) \times 2 = 30$.
--- etape but="Après" ---
$7 \times 2 + 8 = 22$.
--- etape but="La baisse" ---
$30 - 22 = 8$.
:::

:::carte ref=K15 kp=IA-102.C2:effet titre="Faire comparer la machine"
Garde l'ancienne version sous un autre nom, et compare.
:::

:::manipuler ref=K19 kp=IA-102.C2:effet modele=fonction famille=affine m=3 p=-30 x=0 x_min=0 x_max=20 x_pas=1 y_min=-35 y_max=35 nom_x="envois par mois" nom_y="gain du client (€)" nom_zero="prix égal" sans=formule masquer=racines titre="Qui gagne, qui perd ?"
Un nouveau tarif arrive dans le code. Avance le nombre d'envois.
:::

:::piege ref=K18 kp=IA-102.C2:effet confiance=oui titre="Tous les anciens essais passent"
Du vert partout, sans avoir rien ajouté.
--- apres ---
Alors à quoi servent-ils ? À voir **ce que tu aurais cassé sans le vouloir**. Pour la nouveauté, écris un essai qui échouait hier.
:::

:::recap refs=P3,K17/1 kp=IA-102.C2:effet titre="Avant, après"
:::

## Accepter, refuser, revenir {#S5}

:::estompe ref=K20 kp=IA-102.C2:decision montrer=0 titre="Trois changements, une erreur"
**L'idée** : chaque essai réussi rend des lignes innocentes.
--- etape but="Tout d'un bloc" ---
Toutes les lignes sont suspectes.
--- etape but="Un par un" ---
Seulement le dernier changement.
--- etape but="La règle" ---
Quand faut-il essayer ?
:::

:::carte ref=K21 kp=IA-102.C2:decision titre="Les gestes, dans l'ordre"
Cinq gestes, toujours les mêmes.
:::

:::exemple ref=K23/3 kp=IA-102.C2:decision pourquoi_apres=1 titre="Panne à 14 h 35"
La dernière version enregistrée date de 14 h 05.
--- etape but="Ce qui est sauvé" ---
Tout, jusqu'à 14 h 05.
--- etape but="Ce qui est perdu" ---
$35 - 5 = 30$ minutes.
:::

:::carte ref=K24 kp=IA-102.C2:decision titre="La règle en code"
Accepter, c'est aussi savoir dire non.
:::

:::carte ref=K22 kp=IA-102.C2:decision titre="Le correctif du correctif"
Chaque réparation en demande une autre.
:::

:::piege ref=K25 kp=IA-102.C2:decision confiance=oui titre="Quatre cents lignes, le soir"
Le code est propre, bien présenté, et très long.
--- apres ---
Pourquoi est-ce si tentant ? Un texte bien présenté **a l'air juste**. Méfie-toi surtout de ce qui se lit trop facilement.
:::

:::recap refs=P4,K23/1 kp=IA-102.C2:decision titre="Petit, essayé, gardé"
:::

## Comme en entretien {#S6}

:::carte ref=K27 kp=IA-102.C2:effet titre="Le stock à zéro"
On te laisse trente secondes.
:::

:::predire ref=K28 kp=IA-102.C2:perimetre titre="Trois lignes noyées dans deux cents"
La correction est bonne. Le paquet, moins.
--- apres ---
En équipe, la règle s'écrit souvent ainsi : **une raison par changement**. Celui qui relit sait ce qu'il cherche.
:::

:::carte ref=K26 kp=IA-102.C2:decision titre="Votre façon de relire"
On cherche une méthode, pas une qualité.
:::

:::predire ref=K30 kp=IA-102.C2:effet titre="Le prix d'un caractère"
Traduis ce changement en euros par jour.
--- apres ---
Un responsable ne lit pas le code. **« Ce changement coûte 300 € par jour »**, il le comprend tout de suite.
:::

:::piege ref=K29 kp=IA-102.C2:decision confiance=oui titre="La faute à l'IA ?"
La question vérifie ton sérieux, pas ta technique.
--- apres ---
Que dire ensuite ? **Ce que tu as changé depuis** : un essai de plus, une relecture plus courte. Une erreur racontée avec sa correction fait bonne impression.
:::

:::travail duree=40 titre="Ton premier morceau, relu"
Reprends la page de contrats écrite au chapitre précédent. Demande à une IA le premier morceau seul, puis un petit changement dessus.
--- grille ---
- La première version est enregistrée avant de demander le changement.
- Le différentiel tient sur un écran.
- Chaque ligne changée est marquée : demandée, ou en trop.
- Une entrée où les deux versions diffèrent est écrite, avec les deux résultats.
- Ta décision tient en une phrase : accepté, refusé ou à refaire, et pourquoi.
--- apres ---
Garde cette page avec le code : elle montre comment tu travailles. Au chapitre suivant, tu écriras les essais avant de demander.
:::

:::recap refs=K04/2,K07/3 kp=IA-102.C2:lecture titre="Relire avant d'accepter"
:::
