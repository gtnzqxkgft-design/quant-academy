## Assez, mais pas tout de suite {#S1}

:::mission ref=K01 kp=FIN-111.C3:vente-forcee retour=S6 figure=bilan-mercredi titre="Vendredi, 9 h"
Tu tiens la trésorerie de Banque Nuvelle. Hier, un message a fait le tour des clients : « leurs titres ont perdu $18$ millions ». Depuis, les virements sortent. La directrice relit son communiqué. Avant qu'elle l'envoie, vérifie sa phrase.
--- apres ---
Une banque peut posséder plus qu'elle ne doit et tomber en deux jours : ses biens ne valent leur prix que si elle a le temps de les vendre. Devant un bilan, pose toujours deux questions : est-ce assez, et en combien de temps ?
:::

:::predire ref=K02 kp=FIN-111.C3:deux-questions confiance=oui titre="Deux banques, un lundi"
Avant Nuvelle, deux cas plus simples. Même taille, même lundi, même somme à rendre. Cherche ce qui les sépare vraiment.
--- apres ---
La plus riche des deux ne paie pas lundi. L'autre, déjà dans le rouge, peut payer encore longtemps si les retraits restent petits. « Riche » et « capable de payer » sont deux choses.
:::

:::carte ref=K03 kp=FIN-111.C3:deux-questions lire=def-deux-questions titre="Deux mots, deux questions"
**Liquide** (*liquid*) : peut-elle payer ce qu'on lui réclame **maintenant** ? **Solvable** (*solvent*) : possède-t-elle plus qu'elle ne doit, **en tout** ? La première se joue en heures, la seconde sur tout le bilan. Attention : dans la vie courante, « un client solvable » veut dire « qui paiera ». Ici, le mot est plus étroit.
:::

:::classer ref=K04 kp=FIN-111.C3:deux-questions titre="Quatre dossiers sur le bureau"
Quatre banques, une minute chacune. Deux soustractions suffisent.
--- apres ---
Le deuxième dossier fera la une demain, avec $80$ M€ d'avance. Le troisième paie, et personne n'en parle : il lui manque pourtant $15$ M€. Un journal voit la file, pas le bilan.
:::

:::piege ref=K05 kp=FIN-111.C3:deux-questions confiance=oui titre="« Puisons dans nos fonds propres ! »"
Quelqu'un le propose dans chaque crise. Cherche sur quel compte se trouve cet argent.
--- apres ---
Les fonds propres disent **qui perd en premier**. Ce n'est pas une caisse : personne ne peut y prendre de quoi faire un virement.
:::

:::recap kp=FIN-111.C3:deux-questions refs=P1,K37 titre="Un trou, puis une affiche"
:::

## Des titres sûrs, et 18 millions de moins {#S2}

:::predire ref=K06 kp=FIN-111.C3:titres-taux confiance=oui titre="Mercredi soir : le message dit vrai"
Nuvelle a payé ses titres $180$ millions. L'État remboursera chaque euro. Pourtant, un acheteur n'en donne plus que $162$. Que sait-il que la directrice n'a pas envie d'entendre ?
--- apres ---
Au premier chapitre, un titre à taux fixe **attendait** : la hausse des taux ne change pas ses intérêts. C'est toujours vrai. Ce qui change, c'est le **prix** qu'on t'en donne si tu veux le revendre. De combien ?
:::

:::exemple ref=K07 kp=FIN-111.C3:titres-taux pourquoi_apres=2 titre="De 180 à 162"
Au prix de $180$, ces titres rapportent $1$ % par an et versent tout d'un coup, dans trois ans. L'acheteur, lui, peut avoir $4{,}6$ % ailleurs. Quel prix le décide ?
--- etape but="Ce que le titre versera" ---
$180 \times 1{,}01^3 \approx 185{,}45$ M€, dans trois ans.
--- etape but="Ce que l'acheteur exige" ---
Son prix, placé trois ans à $4{,}6$ %, doit donner cette somme : prix $\times\, 1{,}046^3 = 185{,}45$.
--- etape but="On en tire le prix" ---
$185{,}45 / 1{,}046^3 \approx 162{,}05$ M€.
--- etape but="Contrôler le sens" ---
Les taux ont monté, le prix a baissé : $18$ M€ de moins, soit $10$ %.
:::

:::carte ref=K09 kp=FIN-111.C3:titres-taux lire=prop-prix-titre titre="À toi : fixe le prix"
Deux temps, toujours les mêmes. D'abord la somme versée à la fin : on **monte** au taux du titre. Puis le prix d'aujourd'hui : on **redescend** au taux que l'acheteur exige. Autant d'années dans les deux sens.
:::

:::manipuler ref=K08 kp=FIN-111.C3:titres-taux modele=fonction famille=exponentielle u0=180 taux=-0.0344 x=3 x_min=0 x_max=15 x_pas=1 niveau=120 nom_x="années à attendre" nom_y="prix de vente" unite_x=ans unite_y=M€ sans=formule masquer=antecedent titre="Et s'il fallait attendre plus longtemps ?"
Les titres de Nuvelle versent dans trois ans. Pousse la durée. En dessous de la ligne pointillée, la baisse des titres suffit à effacer $60$ M€ de fonds propres, sans un seul client mauvais payeur.
--- apres ---
Même État, même hausse des taux. À un an de la fin, la baisse est de $3{,}4$ % ; à dix ans, de $29{,}5$ %. Un titre peut être **sûr** à la fin et très instable en chemin.
:::

:::piege ref=K10 kp=FIN-111.C3:titres-taux confiance=oui titre="Alors, ces 18 millions sont perdus ?"
Le message parle au passé : « ont perdu ». La directrice jure qu'il ne manque rien. Suis les titres jusqu'à leur dernier jour.
--- apres ---
Souvent, selon les normes et l'intention de la banque, le bilan garde ces titres à $180$. La baisse existe, et personne ne la voit. Il suffit d'une raison de vendre.
:::

:::recap kp=FIN-111.C3:titres-taux refs=P2,K09 titre="Fixe deux prix, sans la recette"
:::

## Payer, vendre, brader {#S3}

:::predire ref=K11 kp=FIN-111.C3:vente-forcee confiance=oui titre="Jeudi, 18 h : 34 millions sont partis"
Première journée de retraits. La directrice pâlit devant le total. Regarde les deux côtés du bilan avant de pâlir avec elle.
--- apres ---
Payer un déposant ne coûte rien. Alors qu'est-ce qui tue une banque ? Ce qu'elle doit faire **pour** le payer, quand les réserves sont vides.
:::

:::predire ref=K12 kp=FIN-111.C3:vente-forcee confiance=oui titre="Vendredi, 11 h : les réserves sont vides"
À ce rythme, Nuvelle devra trouver $90$ millions avant 14 heures. L'acheteur de titres est au téléphone. Il sait que tu es pressé, et son prix le dit. Combien mets-tu sur la table ?
--- apres ---
Tu cèdes plus que tu ne reçois. L'écart est le prix de la vitesse : c'est ce que l'acheteur compte gagner en attendant à ta place.
:::

:::carte ref=K13 kp=FIN-111.C3:vente-forcee lire=prop-perte-vente titre="Le prix d'un million trouvé vite"
Une **vente forcée** (*fire sale*) : vendre vite, donc moins cher. Pour recevoir $N$ à une part $v$ de la valeur, on cède $N / v$. L'argent reçu repart chez les clients. Ce qui manque, lui, sort des fonds propres.
:::

:::estompe ref=K15 kp=FIN-111.C3:vente-forcee montrer=1 parties=b,c,d titre="Trois poches, dans l'ordre"
Réserves, titres, crédits. Pour chaque poche, deux nombres : ce qu'elle **apporte**, ce qu'elle **coûte**. La banque est plus petite que Nuvelle, la méthode est la même.
--- etape but="Vider les réserves" ---
$133 - 30 = 103$ M€ encore à trouver. Coût : zéro.
--- etape but="Vendre les titres" ---
$100 \times 0{,}95 = 95$ reçus. Coût : $5$.
--- etape but="Céder des crédits" ---
Il manque $8$. On cède $8 / 0{,}8 = 10$. Coût : $2$.
--- etape but="Le coussin, le soir" ---
$30 - 5 - 2 = 23$ M€.
:::

:::manipuler ref=K16 kp=FIN-111.C3:vente-forcee modele=fonction famille=affine m=-0.4 p=42 x=0 x_min=0 x_max=150 x_pas=5 nom_x="crédits bradés" nom_y="fonds propres" unite_x=M€ unite_y=M€ sans=formule masquer=racines nom_zero="plus rien à" titre="La dernière poche"
Il ne reste que des crédits à vendre, et l'acheteur n'en donne que $60$ %. Pousse, et regarde le coussin fondre.
--- apres ---
En cédant ces crédits, la banque a trouvé $63$ M€. Deux chiffres pour une même vente : ce qui part, ce qui rentre. L'écart est le prix de l'urgence.
:::

:::fichier nom=ruee-prete.xlsx ref=K17 kp=FIN-111.C3:vente-forcee corrige=ruee-corrige.xlsx titre="Deux jours, heure par heure"
Les retraits de Nuvelle, ligne par ligne. Les trois poches se vident déjà toutes seules. Il manque une colonne, la seule que la directrice regardera. Écris-la, puis change **une** cellule.
--- apres ---
Le coussin a tenu seize heures, puis il a disparu en deux. Tu tiens ta réponse à la directrice. C'est le revers du métier vu au premier chapitre : prêter pour longtemps un argent que l'on peut reprendre demain. Restent deux questions : pourquoi ses clients ont-ils couru, et qui pouvait arrêter la chute ?
:::

:::piege ref=K18 kp=FIN-111.C3:vente-forcee confiance=oui figure=pente titre="« Ce sera six de plus »"
La directrice a tracé la courbe jusqu'à $30$ %, puis elle a sorti sa règle. Avant de la croire, demande-toi avec quoi elle paiera la suite.
--- apres ---
Trois poches, trois pentes : plate, douce, raide. Le danger n'est pas sur la partie que l'on a déjà vue.
:::

:::recap kp=FIN-111.C3:vente-forcee refs=P3,K14 titre="Le même calcul, sans tableur"
:::

## Faut-il courir ? {#S4}

:::predire ref=K19 kp=FIN-111.C3:courir confiance=oui titre="Change de côté : tu es client"
Oublie la trésorerie. Ta banque est saine, et tu le sais. Ce matin, une file commence devant la porte. Tu enfiles ta veste, ou tu te recouches ?
--- apres ---
Deux mondes tiennent debout : tout le monde dort, ou tout le monde court. On passe de l'un à l'autre avec un message.
:::

:::carte ref=K20 kp=FIN-111.C3:courir lire=def-ruee titre="Cinq maillons"
Une **ruée** (*bank run*) : beaucoup de déposants retirent en même temps, de peur d'arriver trop tard. Un jeudi, la banque va bien. Le lendemain, elle ferme. Que s'est-il passé entre les deux ?
:::

:::estompe ref=K21 kp=FIN-111.C3:courir montrer=1 parties=b figure=reste titre="Vendredi, 18 h : ceux qui sont restés"
Ils ont fait confiance. Ils ont reçu le communiqué rassurant. Regarde ce qui les attend, selon que l'on a du temps ou non.
--- etape but="Si l'on attend la fin des crédits" ---
$426 / 432 \approx 0{,}986$ : $98{,}6$ € pour $100$ €.
--- etape but="S'il faut tout vendre ce soir" ---
$426 \times 0{,}6 = 255{,}6$, et $255{,}6 / 432 \approx 0{,}592$ : $59{,}2$ € pour $100$ €.
:::

:::piege ref=K22 kp=FIN-111.C3:courir confiance=oui titre="Le message était faux"
Rien n'était vrai. Les titres se vendent à leur prix. La banque dément, chiffres à l'appui. L'histoire devrait s'arrêter là. S'arrête-t-elle ?
--- apres ---
Un message faux ne change pas le bilan. Il change la file, et la file change le bilan.
:::

:::predire ref=K23 kp=FIN-111.C3:qui-part confiance=oui figure=clientele titre="Combien de coups de téléphone ?"
Quarante pour cent des dépôts en deux jours. On imagine des rues noires de monde. Regarde plutôt qui sont les clients de Nuvelle, puis compte.
--- apres ---
Des patrons qui se connaissent et partagent la même messagerie. Pas de file, pas de bruit : quelques dizaines de virements depuis un téléphone.
:::

:::carte ref=K25 kp=FIN-111.C3:qui-part lire=def-garantie titre="Le plafond qui fait dormir"
La **garantie des dépôts** rembourse chaque client d'une banque qui tombe, jusqu'à un **plafond**. Sous le plafond, celui qui croit à cette promesse n'a rien à gagner à courir. Chez Nuvelle, elle couvre tous les particuliers, et presque rien des sociétés.
:::

:::recap kp=FIN-111.C3:qui-part refs=K36,P5,K24 titre="Qui repart les mains vides ?"
:::

## Deux filets {#S5}

:::predire ref=K26 kp=FIN-111.C3:dernier-ressort confiance=oui titre="Vendredi, 16 h : un numéro à appeler"
Les derniers titres s'en vont. Il manquera encore $72$ millions ce soir, et l'acheteur de crédits propose $60$ %. Quelqu'un d'autre peut prêter : la banque centrale. Refais la fin de journée.
--- apres ---
Mêmes clients, mêmes retraits, même message. Une seule chose a changé : personne n'a dû brader.
:::

:::carte ref=K27 kp=FIN-111.C3:dernier-ressort lire=def-dernier-ressort titre="Elle prête, mais pas les yeux fermés"
La banque centrale est le **prêteur en dernier ressort** (*lender of last resort*). Elle demande un intérêt et une **garantie** : des crédits laissés en gage, comptés sous leur valeur. Même mot que la garantie des dépôts, autre chose : ici, on protège celle qui prête.
:::

:::estompe ref=K28 kp=FIN-111.C3:dernier-ressort montrer=1 parties=b,c,d titre="Sauve celle-ci"
Autre banque, autre vendredi. Cette fois, tu as le numéro dès le matin. Combien demandes-tu, que laisses-tu, et que reste-t-il ?
--- etape but="Vider les réserves" ---
$160 - 40 = 120$ M€ encore à trouver.
--- etape but="Vendre les titres, puis appeler" ---
$110 \times 0{,}9 = 99$ reçus. Prêt : $120 - 99 = 21$.
--- etape but="La garantie" ---
$21 / 0{,}7 = 30$ M€ de crédits mis de côté.
--- etape but="Le coussin, le soir" ---
$40 - 11 = 29$ M€.
:::

:::piege ref=K29 kp=FIN-111.C3:dernier-ressort confiance=oui titre="Le filet troué"
Le numéro répond, le prêt arrive, personne ne brade rien. On débouche une bouteille. Relis le bilan de mercredi avant de boire.
--- apres ---
Un prêt donne du temps. Il ne donne pas de fonds propres. Le soir d'une crise, tout le problème est de savoir laquelle des deux banques on a en face.
:::

:::classer ref=K30 kp=FIN-111.C3:dernier-ressort titre="Quatre gestes d'urgence"
Tout le monde crie une idée dans la salle. Dis ce que chacune fait vraiment, en premier.
--- apres ---
La dernière n'apporte pas un euro à la banque. C'est pourtant la seule qui parle à ceux qui hésitent encore devant la file.
:::

:::travail duree=30 fichier=ruee-corrige.xlsx titre="Un an plus tôt"
Rouvre le classeur corrigé, feuille *Hypotheses*. On est un an avant la ruée. Essaie trois mesures, **une à la fois**, en revenant au départ entre deux essais : des titres plus courts (prix de vente $97$ %) ; des crédits préparés pour être vendus ($75$ %) ; $20$ M€ apportés par les propriétaires, gardés en réserves (deux cellules : réserves et fonds propres). Puis écris à la directrice laquelle tu choisis.
--- grille ---
- Chaque essai part des hypothèses d'origine : une seule mesure change à la fois.
- Les fonds propres du vendredi soir sont notés pour les trois essais, en M€.
- Pour chaque mesure, une phrase dit ce qu'elle coûte pendant les années calmes.
- La recommandation tient en une phrase, avec un nombre et une raison.
--- apres ---
Pour contrôler tes trois vendredis soir : environ $15$, $18$ et $27{,}3$ M€.

Une protection se paie les années où il ne se passe rien. C'est pour cela qu'on la refuse souvent, et qu'on la regrette le vendredi.
:::

:::recap kp=FIN-111.C3:dernier-ressort refs=P6,K27 titre="Le prêt et le gage, de mémoire"
:::

## Comme en entretien {#S6}

:::carte ref=K31 kp=FIN-111.C3:vente-forcee titre="À toi : trois lignes au tableau"
On te tend un feutre. « Une banque, cent quatre-vingt-quatre millions de retraits. Allez-y. » Pas de tableur. Parle en écrivant.
:::

:::carte ref=K32 kp=FIN-111.C3:dernier-ressort titre="À toi : « Cinq pour cent, c'est cher »"
La directrice hésite à appeler la banque centrale. Le taux l'effraie. Mets ses deux solutions dans la même unité.
:::

:::carte ref=K33 kp=FIN-111.C3:vente-forcee titre="À toi : une seule mesure, un an plus tôt"
« Vous êtes nommé un an avant la ruée. Le conseil vous accorde une décision, pas deux. » Calcule, puis défends-toi.
:::

:::carte ref=K34 kp=FIN-111.C3:titres-taux titre="À toi : soixante ou quarante-deux ?"
« Le bilan dit soixante. Notre analyste dit quarante-deux. Qui ment ? » Méfie-toi du mot « ment ».
:::

:::carte ref=K35 kp=FIN-111.C3:courir titre="À toi : la file toute la nuit"
La question a l'air de porter sur les gens. Elle porte sur ta façon de séparer une banque et une situation.
--- apres ---
Il te reste à répondre à la directrice, qui attend depuis vendredi matin.

Ensuite, une autre question : qui ouvre les comptes d'une banque **avant** le premier message, et avec quels nombres peut-on lui dire non ? C'est le dernier chapitre.
:::
