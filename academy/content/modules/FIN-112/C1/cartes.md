## La société doit, pas toi {#S1}

:::mission ref=K01 kp=FIN-112.C1:caution-perso retour=S7 titre="Trois feuilles sur la table"
Vendredi, 19 h, dans un ancien hangar à bateaux. Nora, Basile et toi ouvrez *Énigmarine*, des salles d'évasion. Trois feuilles attendent vos signatures : les **statuts**, qui fondent la société et fixent ses règles ; une feuille de la **banque** ; un contrat de **décors**. Commence par la banque. Réponds au jugé.
--- apres ---
Deux poches, donc deux pertes : l'apport s'arrête à la société, la caution ajoute tout ce qui manque à la banque. Et un plafond se négocie **avant** de signer.
:::

:::predire ref=K02 kp=FIN-112.C1:patrimoine titre="Il manque cent quatre-vingt mille euros"
Avant de signer, joue la pire fin possible. Une société comme la vôtre ferme, et l'addition ne tombe pas juste.
--- apres ---
C'est dur pour les **créanciers**, ceux à qui l'on doit de l'argent. Mais sans cette protection, qui oserait ouvrir un hangar avec deux amis ? Reste à savoir pourquoi la banque te demande une signature **en plus**.
:::

:::carte ref=K03 kp=FIN-112.C1:patrimoine lire=def-societe figure=deux-poches titre="Deux poches séparées"
Pour la loi, une **société** est une personne : elle possède, elle doit, elle signe. Son **patrimoine**, ses biens et ses dettes, n'est pas le tien. Tu lui promets un **apport**, tu reçois des **parts**. Dans une **SARL**, société à responsabilité limitée (en anglais, *limited liability*), ton risque s'arrête à cet apport.
--- apres ---
Chaque règle de droit du chapitre cite son texte : va le lire avant de t'en servir. Ce cours apprend à calculer et à poser les bonnes questions ; il ne remplace ni un avocat ni un expert-comptable.
:::

:::classer ref=K04 kp=FIN-112.C1:patrimoine titre="Dans quelle poche ?"
Le hangar déborde de choses, et de dettes. Quelqu'un frappe à la porte et demande à qui est tout cela.
--- apres ---
C'est le **nom sur le papier** qui décide, pas la personne qui s'en sert. Tes parts sont à toi. Un quart des décors, non : tu ne peux pas repartir avec une porte secrète sous le bras.
:::

:::pont ref=K05 kp=FIN-112.C1:patrimoine domaine=finance titre="Un plancher à zéro"
La société ferme. On vend tout, on paie les dettes, puis les associés se partagent ce qui reste, s'il reste quelque chose. Voici deux fins. Tu connais déjà le calcul de la première.
--- apres ---
Imagine la courbe : plate à zéro tant que les biens ne dépassent pas les dettes, puis une droite qui monte. Cette forme coudée est celle d'une **option**, un contrat des marchés que tu verras plus tard.
:::

:::piege ref=K06 kp=FIN-112.C1:patrimoine confiance=oui titre="Promettre, puis verser"
Dans une SARL, la loi permet de promettre un apport en argent et de n'en verser qu'**un cinquième** le premier jour. Pratique, quand on n'a pas la somme. Un an plus tard, tout s'arrête.
--- apres ---
« Tu ne risques que ton apport » : oui, mais l'apport **promis** (le métier dit « souscrit »), pas l'apport versé (« libéré »). Avant de dire ce que risque un associé, demande ces deux montants.
:::

## La feuille de la banque {#S2}

:::predire ref=K07 kp=FIN-112.C1:caution-perso titre="À la place de la banque"
Passe de l'autre côté de la table. La banque sait très bien que les associés ne risquent que leur apport. Alors elle calcule ce qu'elle reverrait si Énigmarine fermait.
--- apres ---
« Même rang » veut dire : le même pourcentage pour tout le monde. La banque a fait ce calcul avant toi. D'où la feuille qu'elle fait maintenant glisser vers toi.
:::

:::carte ref=K08 kp=FIN-112.C1:caution-perso lire=def-caution figure=caution titre="Ce que dit la feuille"
Une **caution** promet de payer si la société ne paie pas. **Simple**, elle peut exiger que la banque poursuive d'abord la société. **Solidaire**, elle ne le peut pas : la banque vient **directement** chez elle, et pour **tout** ce qui manque, jusqu'au montant écrit sur la feuille. Ici, le prêt entier.
--- apres ---
Ta signature rouvre la poche que la société avait fermée. Celui qui a payé se retourne ensuite contre la société, et demande leur part aux autres cautions. S'ils peuvent payer : c'est son problème, plus celui de la banque.
:::

:::exemple ref=K09 kp=FIN-112.C1:caution-perso pourquoi_apres=3 titre="Compter la perte, poche par poche"
Une autre SARL, en k€ : apport $8$, prêt $90$, et tu as signé « caution solidaire » pour tout le prêt. Elle ferme, et la banque récupère $30$.
--- etape but="Ce que tu perds dans la société" ---
Ton apport : $8$. Il ne reste rien après les créanciers.
--- etape but="Ce qui manque à la banque" ---
$90 - 30 = 60$. C'est la somme qu'elle te réclame.
--- etape but="Ta perte" ---
$8 + 60 = 68$ k€. Sans la signature, tu t'arrêtais à $8$.
:::

:::manipuler modele=fonction famille=affine ref=K10 kp=FIN-112.C1:caution-perso titre="Combien doit-elle rendre ?" m=-1 p=160 x=0 x_min=0 x_max=150 x_pas=10 niveau=40 compare=affine compare_m=0 compare_p=10 nom_x="rendu à la banque" nom_y="ta perte" nom_a="avec ta signature" nom_b="sans" unite_x="k€" unite_y="k€" masquer=antecedent sans=racines,formule
Apport $10$ k€, prêt $150$ k€. Fais monter ce que la société rend à la banque, jusqu'à ce que ta perte touche la ligne des $40$ k€.
--- apres ---
Chaque euro rendu par la société est un euro de moins pour toi. La ligne du bas, c'est toi sans signature : tu perds ton apport, et rien d'autre. Entre les deux lignes, il y a le prix de la feuille.
:::

:::estompe ref=K11 kp=FIN-112.C1:caution-perso montrer=1 parties=b,c titre="À toi, jusqu'au bout"
Une troisième SARL ferme, en k€ : $120$ de biens, $400$ de dettes au même rang, dont un prêt de $200$. Cette fois, il faut d'abord calculer ce que la banque récupère. Cette étape est faite, les deux autres sont pour toi.
--- etape but="Ce que la banque reçoit" ---
$120 / 400 = 0{,}3$ : chacun reçoit $30$ %. Pour la banque, $200 \times 0{,}3 = 60$.
--- etape but="Ce qu'elle te réclame" ---
$200 - 60 = 140$.
--- etape but="Ta perte" ---
$15 + 140 = 155$ k€.
:::

:::piege ref=K12 kp=FIN-112.C1:caution-perso confiance=oui titre="La ligne à remplir"
La feuille a une ligne vide : le montant maximal, que la caution écrit elle-même. La banque voulait tout le prêt. Basile discute, et obtient d'y écrire un nombre plus petit : son **plafond**.
--- apres ---
Un plafond se discute **avant** de signer. La banque peut refuser, ou prêter plus cher. Mais tu sais maintenant ce que vaut cette ligne, en euros.
:::

:::recap refs=K03,K07,P2 kp=FIN-112.C1:caution-perso titre="Sans regarder"
:::

## Trois façons de commander {#S3}

:::predire ref=K13 kp=FIN-112.C1:formes titre="L'oncle qui voulait dire non"
Deuxième feuille : les statuts. Basile a imprimé trois modèles, un par **forme** de société. Il suffirait de cocher. Mais son oncle attend au téléphone, avec de l'argent et une condition.
--- apres ---
Choisir une forme, c'est choisir **qui écrit les règles du jeu**. Celui qui apporte l'argent veut souvent écrire les siennes.
:::

:::carte ref=K14 kp=FIN-112.C1:formes lire=def-formes figure=trois-formes titre="Trois formes, côte à côte"
Dans les trois, sans autre signature, ton risque s'arrête à ton apport. Ce qui change : qui dirige, combien verser au départ, qui fixe les règles de vote. **SAS** : société par actions simplifiée. **SA** : société anonyme. Leurs parts s'appellent des **actions** ; l'associé d'une SA, un **actionnaire**.
--- apres ---
Dans la plupart des SA, un **conseil d'administration**, élu par les actionnaires, choisit le directeur général et le surveille. Garde-le en tête : il va empêcher une signature.
:::

:::classer ref=K15 kp=FIN-112.C1:formes titre="Quelle forme se cache derrière ?"
Cinq phrases arrachées à cinq statuts. À chaque fois, une seule des trois formes convient. Les deux dernières se démasquent par le calcul.
:::

:::piege ref=K16 kp=FIN-112.C1:formes confiance=oui titre="Un quatrième modèle"
« Et celui-ci ? » Basile en avait gardé un pour la fin : la **société en nom collectif**. Pas de capital minimal, un nom rassurant, et une phrase que personne n'avait lue.
--- apres ---
« Société » ne veut pas dire « protégé ». Avant de signer, lis la **forme**, pas le mot qui la précède.
:::

## Qui a le droit de signer ? {#S4}

:::predire ref=K17 kp=FIN-112.C1:signature confiance=oui titre="Un sous-marin grandeur nature"
L'oncle a renoncé à sa condition : ce sera une SARL, avec Nora comme **gérante**. Elle prend la troisième feuille, celle des décors, et signe seule, ravie. Basile relit les statuts et pâlit.
--- apres ---
Le vendeur a traité avec la gérante, pas avec vos accords entre vous. À lui, la société doit le prix. Avec elle, vous aurez une autre conversation.
:::

:::carte ref=K18 kp=FIN-112.C1:signature lire=def-inopposable titre="Une règle qui s'arrête à la porte"
Le **dirigeant** représente la société : quand il signe pour elle, c'est elle qui s'engage. Celui qui traite avec elle est un **tiers**. Une limite écrite dans les statuts est **inopposable** aux tiers : elle ne compte pas contre eux. Entre associés, elle compte.
:::

:::exemple ref=K19 kp=FIN-112.C1:signature pourquoi_apres=3 titre="Trois questions devant une signature"
Le contrat du sous-marin : $80\,000$ €, signé « pour Énigmarine SARL, Nora, gérante ». Ces trois questions servent devant n'importe quel contrat.
--- etape but="Au nom de qui est-ce signé ?" ---
D'Énigmarine. Nora, elle, ne doit rien au vendeur.
--- etape but="D'où vient le pouvoir de signer ?" ---
De la loi. Sinon, il faudrait enquêter avant chaque vente.
--- etape but="Qui a posé la limite ?" ---
Les statuts, pas la loi. Le vendeur peut donc l'ignorer : la société paie le prix entier.
:::

:::classer ref=K20 kp=FIN-112.C1:signature titre="Engagée, ou pas ?"
Lundi, cinq commandes partent du hangar. Pose tes trois questions à chacune, dans l'ordre.
--- apres ---
Être associé ne donne pas le droit de signer. Et toutes les limites ne se valent pas : celle des statuts reste à l'intérieur ; celle du **pouvoir écrit** que le vendeur a lu compte contre lui.
:::

:::piege ref=K21 kp=FIN-112.C1:signature confiance=oui titre="Un directeur trop serviable"
Change de décor : une SA, un conseil, un directeur général qui veut rendre service. Repose tes trois questions, surtout la dernière.
--- apres ---
Quand c'est **la loi** qui pose la limite, chacun est censé la connaître. Et ici, le tiers est une banque, dont c'est le métier.
:::

:::recap refs=K14,K12,P4 kp=FIN-112.C1:signature titre="Sans regarder"
:::

## Voter, bloquer {#S5}

:::predire ref=K22 kp=FIN-112.C1:vote titre="Cinquante-deux pour cent"
Après le sous-marin, vous relisez la page des votes. Basile : « Avec plus de la moitié, on décide de tout. » Vérifie sur la SARL de sa cousine, qui fabrique des masques de plongée.
--- apres ---
Plus de la moitié suffit pour la vie courante. Pour changer les règles du jeu, il faut davantage. Combien, exactement ?
:::

:::carte ref=K23 kp=FIN-112.C1:vote lire=def-majorites figure=barres-vote titre="Deux barres à franchir"
Dans une SARL créée après août 2005 (on dira « récente »), **approuver les comptes** demande plus de la moitié des parts. **Changer les statuts** demande au moins **deux tiers** des parts présentes ou représentées. Qui en tient plus d'un tiers peut donc dire non : c'est la **minorité de blocage**.
--- apres ---
« Représentée » : l'associé n'est pas venu, mais il a confié son vote à quelqu'un.
:::

:::exemple ref=K24 kp=FIN-112.C1:vote pourquoi_apres=3 figure=sans-un titre="Qui peut dire non, à votre table ?"
Nora a $45$ % des parts, Basile $30$ %, toi $25$ %. Tout le monde est présent. Pour savoir si quelqu'un bloque, retire-le et regarde ce qui reste. Le premier essai est dessiné.
--- etape but="Sans Nora" ---
$30 + 25 = 55$ %, sous les deux tiers : elle bloque.
--- etape but="Sans Basile" ---
$45 + 25 = 70$ %, c'est assez : il ne bloque pas.
--- etape but="Sans toi" ---
$45 + 30 = 75$ %, c'est assez : toi non plus. Ton seul pouvoir, c'est de t'allier.
:::

:::estompe ref=K25 kp=FIN-112.C1:vote montrer=1 parties=b,c titre="À toi : l'école de cirque d'à côté"
Trois associés aussi : Farid $40$ %, Lou $35$ %, Marin $25$ %. Même méthode, tous présents. Farid est déjà retiré.
--- etape but="Sans Farid" ---
$35 + 25 = 60$ %, sous les deux tiers : il bloque.
--- etape but="Sans Lou" ---
$40 + 25 = 65$ %, sous les deux tiers aussi : Lou bloque.
--- etape but="Sans Marin, puis la conclusion" ---
$40 + 35 = 75$ % : Marin ne bloque pas. Farid et Lou, oui, chacun de son côté.
:::

:::piege ref=K26 kp=FIN-112.C1:vote confiance=oui titre="« On a gagné ! »"
La cousine et sa meilleure amie veulent transformer leur SARL de masques en école de sirènes. Elles votent oui, leur associé vote non. Elles débouchent déjà une bouteille.
--- apres ---
On compte des parts, pas des têtes. Et $34$ % n'est pas un hasard : c'est le plus petit pourcentage entier qui bloque à coup sûr. Celui qui apporte de l'argent sans vouloir commander vise souvent ce nombre.
:::

:::manipuler modele=fonction famille=affine ref=K27 kp=FIN-112.C1:vote titre="La salle n'est jamais pleine" m=1.5 p=0 x=20 x_min=10 x_max=60 x_pas=2 niveau=60 nom_x="ta part du capital" nom_y="présence maximale" unite_x=% unite_y=% masquer=antecedent sans=racines,formule
Dans une SA, on compte les voix **exprimées**. La hauteur dit jusqu'à quelle présence ta part fait encore deux tiers des voix. Avance jusqu'à la ligne des $60$ %.
--- apres ---
Plus la salle est vide, moins il faut d'actions pour y faire la loi. Avant de dire qui contrôle une SA, demande combien d'actions votent vraiment.
:::

:::pont ref=K28 kp=FIN-112.C1:vote domaine=maths titre="Une fraction d'une fraction"
La loi fixe quand même un plancher. Dans une SA, la première fois que l'on réunit les actionnaires pour changer les statuts, il faut au moins **un quart** des actions présentes ou représentées. Les deux tiers se comptent ensuite sur ces présents.
--- apres ---
« Deux tiers » ne veut rien dire tant que l'on n'a pas demandé : **deux tiers de quoi ?** Pose cette question à chaque pourcentage que l'on te donne.
:::

## Quand le dirigeant paie aussi {#S6}

:::predire ref=K29 kp=FIN-112.C1:faute titre="La question de Nora"
Il est tard. Tu as vu en début de soirée que personne ne comble le trou d'une société qui ferme. Nora lève la main : « Donc, moi, la gérante, je ne risque rien ? »
--- apres ---
La société protège celui qui a tenté sa chance et perdu. Elle ne protège pas n'importe quelle conduite. Où passe la frontière ?
:::

:::carte ref=K30 kp=FIN-112.C1:faute lire=def-faute titre="Deux conditions, un plafond"
Une société en **liquidation** s'arrête, et l'on vend ses biens. S'il manque de l'argent, un juge peut en mettre **tout ou partie** à la charge du dirigeant. Il faut une **faute de gestion**, et que cette faute ait **creusé le manque**. Une simple négligence ne suffit pas.
:::

:::classer ref=K31 kp=FIN-112.C1:faute titre="Malchance, oubli ou faute ?"
Quatre gérants, quatre sociétés en liquidation. Le même trou à la fin, mais pas la même histoire.
--- apres ---
Perdre n'est pas fauter. On juge la décision avec ce que le dirigeant savait ce jour-là, pas avec ce que l'on a appris ensuite.
:::

:::piege ref=K32 kp=FIN-112.C1:faute confiance=oui titre="Une vraie faute, et pourtant"
Un créancier en colère a trouvé une faute dans le dossier du gérant. Une vraie, écrite noir sur blanc. Il croit avoir gagné.
--- apres ---
Deux questions, dans cet ordre : y a-t-il une faute ? A-t-elle creusé le trou ? Un seul « oui » ne suffit pas.
:::

:::recap refs=K23,K30,P5 kp=FIN-112.C1:faute titre="Sans regarder"
:::

## Comme en entretien {#S7}

:::carte ref=K33 kp=FIN-112.C1:patrimoine titre="Cinq nombres, un seul calcul"
Le recruteur dicte cinq nombres d'une traite et se tait. Avant de calculer, choisis ceux qui servent.
:::

:::piege ref=K34 kp=FIN-112.C1:signature confiance=oui titre="Le papier qui manque"
Cette fois, tu travailles pour la banque. Le dossier paraît complet, et ton chef veut verser l'argent ce soir.
--- apres ---
Le bon réflexe se place **avant** le versement. Après, il ne reste qu'un procès, et une garantie qui ne compte pas.
:::

:::carte ref=K35 kp=FIN-112.C1:formes titre="Même projet, deux formes"
« Vous montez la même affaire en nom collectif ou en SARL. Elle échoue. Racontez-moi la fin dans les deux cas. » Commence par la pire des deux.
:::

:::carte ref=K36 kp=FIN-112.C1:vote titre="Combien pour dire non ?"
La veille d'une assemblée, un fonds t'appelle. Il veut faire échouer le vote de demain et demande combien de voix réunir cette nuit. Une de trop coûte cher, une de moins fait tout perdre.
:::

:::travail duree=15 titre="Deux phrases pour un ami"
Un ami ouvre une SARL et signe demain, à la banque, une « caution solidaire » pour tout un prêt de $80\,000$ €. Il te dit : « Tranquille, c'est à responsabilité limitée. » Écris-lui deux phrases, puis dis-les à voix haute.
--- grille ---
- La première phrase dit qui doit rembourser si la société ne peut plus payer.
- La seconde donne le montant le plus élevé que la banque peut lui réclamer sur le prêt, en euros.
- Le message lui dit quoi demander avant de signer.
- Aucun mot de droit n'y est sans explication.
--- apres ---
Une version possible : « Ta société limite ce que tu perds dans la société, mais avec cette feuille la banque peut venir te demander tout ce qui manque, jusqu'à $80\,000$ €, sans attendre. Avant de signer, demande à écrire un montant plus petit, que tu pourrais vraiment payer. »
:::
