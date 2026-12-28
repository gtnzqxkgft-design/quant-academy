## L'argent des autres {#S1}

:::mission ref=K01 kp=FIN-112.C3:resultat-fiscal retour=S6 figure=releve titre="« J'ai 109 000 €, je signe »"
Début janvier. Inès dirige Sillonair et tient un stylo. Un hangar pour ses drones : $70\,000$ €, un an payé d'avance, sans TVA. Elle te tend son téléphone. Donne un nombre, puis ta confiance. On rouvrira ce compte plus loin.
--- apres ---
Un compte plein n'est pas un bénéfice : deux parts attendent déjà l'État, la TVA puis l'impôt. Retire-les avant de promettre le reste.
:::

:::predire ref=K02 kp=FIN-112.C3:trois-poches titre="Un tiroir, deux directions"
Avant Inès, un compte plus simple. Un seul mois, une seule taxe, et de l'argent qui entre et sort dans le même tiroir.
--- apres ---
L'État ne réclame pas toute la taxe de tes clients. Il en retire d'abord celle que tu as payée à tes fournisseurs.
:::

:::carte ref=K03 kp=FIN-112.C3:trois-poches lire=def-trois-poches figure=trois-poches titre="Trois poches pour une seule taxe"
**TVA collectée** : celle que tes clients t'ont versée. **TVA déductible** : celle que tu as avancée à tes fournisseurs. **TVA à payer** : la première moins la seconde. En anglais, *VAT*.
:::

:::classer ref=K04 kp=FIN-112.C3:trois-poches titre="Le bureau d'Inès"
Rien n'a été rangé depuis octobre. Fais trois piles, elle te regarde.
--- apres ---
Deux papiers sur cinq ne connaissent pas la TVA. Beaucoup de calculs faux commencent par un salaire que l'on divise par $1{,}2$.
:::

:::exemple ref=K05 kp=FIN-112.C3:trois-poches pourquoi_apres=3 titre="Premier retrait"
Sillonair vend pour $240\,000$ € HT, achète pour $95\,000$ € HT, verse $60\,000$ € de salaires. TVA : $20$ %. Que retire l'État en premier ?
--- etape but="Ce que les clients ont confié" ---
$240\,000 \times 20$ % $= 48\,000$ €.
--- etape but="Ce que Sillonair a déjà avancé" ---
$95\,000 \times 20$ % $= 19\,000$ €. Les salaires n'y sont pas.
--- etape but="Ce qui repart" ---
$48\,000 - 19\,000 = 29\,000$ €.
:::

:::manipuler modele=fonction famille=affine ref=K06 kp=FIN-112.C3:trois-poches titre="Et si l'État te devait de l'argent ?" m=-0.2 p=48 x=60 x_min=0 x_max=360 x_pas=20 niveau=-16 nom_x="achats HT" nom_y="TVA à payer" unite_x=k€ unite_y=k€ sans=racines,formule masquer=antecedent
Les ventes restent à $240$ k€ HT. Fais grossir les achats et regarde la TVA fondre, puis passer sous zéro. Arrête-toi quand l'État doit $16$ k€.
--- apres ---
Sous zéro, c'est un **crédit de TVA**. Tu le gardes pour la déclaration suivante, ou, à partir d'un certain montant, tu en demandes le remboursement. Une entreprise qui investit beaucoup connaît bien ce moment.
:::

:::estompe ref=K07 kp=FIN-112.C3:trois-poches montrer=1 parties=b,c titre="Des ailes avant la saison"
Au premier trimestre, l'école a payé ses parapentes : c'est l'État qui lui doit. Au deuxième, les cours se remplissent. Combien part vraiment vers l'État ?
--- etape but="Trimestre 1 : qui doit à qui ?" ---
Sur les ventes : $90 \times 20$ % $= 18$ k€. Sur les achats : $150 \times 20$ % $= 30$ k€. Donc $18 - 30 = -12$ k€ : l'État doit.
--- etape but="Trimestre 2, seul" ---
$40$ k€ sur les ventes, $22$ k€ sur les achats : $40 - 22 = 18$ k€.
--- etape but="Reprendre le crédit" ---
$18 - 12 = 6$ k€.
:::

## La TVA ne fait que passer {#S2}

:::predire ref=K10 kp=FIN-112.C3:neutre titre="Deux chemins"
Le premier retrait est passé. Regarde le compte. Puis oublie-le, et refais le résultat avec les seuls montants hors taxe.
--- apres ---
La banque et le comptable tombent d'accord dès que la TVA est repartie. Tant qu'elle est là, l'écran te flatte.
:::

:::carte ref=K11 kp=FIN-112.C3:neutre lire=prop-neutre titre="La preuve, en désordre"
Un exemple ne prouve rien. Remplace les nombres par des lettres et suis l'argent. Si le taux s'efface à la fin, la TVA est **neutre** : elle passe par l'entreprise sans rien changer à son résultat.
:::

:::carte ref=K12 kp=FIN-112.C3:neutre figure=chaine-tva titre="Alors, qui paie ?"
L'État touche bien de l'argent. Si la TVA ne coûte rien à ceux qui la versent, quelqu'un la supporte. Suis le lot de drones, vente après vente.
:::

:::piege ref=K13 kp=FIN-112.C3:neutre confiance=oui titre="La facture de décembre"
Neutre pour le résultat. Et pour le compte en banque ? Prends un calendrier : une livraison, une facture, un client qui prend son temps.
--- apres ---
L'État encaisse parfois avant toi. Une entreprise qui grandit vite et que l'on paie tard avance de la TVA tous les mois.
:::

:::recap refs=K08,K09,P2 kp=FIN-112.C3:trois-poches titre="Sans regarder : le compte et la taxe"
:::

## Quand elle reste collée {#S3}

:::predire ref=K14 kp=FIN-112.C3:tva-cout titre="Deux factures jumelles"
Même montant, même taxe, même jour. Deux semaines plus tard, l'une a coûté plus cher que l'autre.
--- apres ---
La preuve demandait une condition : que toute la TVA des achats se récupère. La voiture vient de la casser.
:::

:::carte ref=K15 kp=FIN-112.C3:tva-cout lire=def-tva-cout titre="Une taxe devenue un prix"
Une TVA que l'on ne récupère pas entre dans le **coût** de l'achat. Deux raisons : la loi exclut cet achat, comme une voiture de tourisme ; ou l'activité de l'acheteur est exonérée de TVA, comme les soins d'un dentiste.
:::

:::classer ref=K16 kp=FIN-112.C3:tva-cout titre="Elle revient, ou pas ?"
Ne regarde pas l'objet. Regarde qui l'achète, puis si la loi l'exclut.
--- apres ---
Le même appareil peut coûter $20$ % plus cher à l'un qu'à l'autre, sans que le vendeur y soit pour rien.
:::

:::estompe ref=K17 kp=FIN-112.C3:tva-cout montrer=1 parties=b,c titre="Le fauteuil du dentiste"
La taxe est entrée dans le prix. Suis-la jusque dans le résultat de chaque année.
--- etape but="Le coût, taxe perdue comprise" ---
$20 \times 1{,}2 = 24$ k€.
--- etape but="La part d'une année" ---
$24 / 5 = 4{,}8$ k€.
--- etape but="Ce que la taxe perdue pèse par an" ---
$4{,}8 - 4 = 0{,}8$ k€.
:::

:::travail duree=10 titre="Trois tickets de caisse"
Sors trois tickets : courses, vêtement, restaurant, comme tu veux. Trouve la ligne de TVA, souvent tout en bas. Tu y liras peut-être plusieurs taux.
--- grille ---
- Pour chaque ticket : le prix HT, la TVA et le total, en euros.
- Une vérification : le prix HT plus la TVA redonne le total, au centime près.
- Le total de TVA que j'ai payé avec ces trois tickets.
- Une phrase : qui a versé cette TVA à l'État, et qui l'a supportée ?
--- apres ---
Pour toi, cet argent est parti. Tu es le bout de la chaîne.
:::

## Deux résultats pour une même année {#S4}

:::predire ref=K19 kp=FIN-112.C3:resultat-fiscal titre="Mille cinq cents euros de trop"
La TVA est réglée. Reste l'impôt sur les bénéfices. Ici, le comptable en trouve plus que prévu. Remonte la piste, comme un enquêteur : quel montant explique l'écart ?
--- apres ---
Une même année a donc deux résultats : celui que la société montre, et celui que l'État taxe. C'est la société qui corrige elle-même, puis qui paie ; l'État contrôle ensuite.
:::

:::carte ref=K20 kp=FIN-112.C3:resultat-fiscal lire=def-resultat-fiscal figure=passage titre="De l'un à l'autre"
**Résultat comptable** $R$ : celui des comptes, avant impôt. **Résultat fiscal** $F$ : la base de l'impôt. On ajoute les charges refusées $N$, on retire les produits non taxés $D$ : $F = R + N - D$. Les métiers du chiffre disent **réintégrations** pour $N$, **déductions** pour $D$.
:::

:::exemple ref=K21 kp=FIN-112.C3:resultat-fiscal pourquoi_apres=3 titre="Deuxième retrait"
Sillonair a payé une amende de $5\,000$ € pour un vol interdit. Quelle base l'État va-t-il taxer ?
--- etape but="Partir du résultat des comptes" ---
$240\,000 - 95\,000 - 60\,000 - 5\,000 = 80\,000$ €.
--- etape but="Chercher ce que l'État refuse" ---
L'amende. Les achats et les salaires passent.
--- etape but="Défaire son effet" ---
$80\,000 + 5\,000 = 85\,000$ €.
:::

:::classer ref=K22 kp=FIN-112.C3:resultat-fiscal titre="Ajouter, retirer, ou rien"
Deux repères. L'État refuse de payer une part de ses propres sanctions. Et il évite de taxer deux fois le bénéfice d'une filiale, déjà taxé chez elle.
--- apres ---
« Rien » est la réponse la plus fréquente dans la vraie vie : une charge utile à l'activité est en principe acceptée. On cherche les exceptions.
:::

:::piege ref=K23 kp=FIN-112.C3:resultat-fiscal confiance=oui titre="Un mot, deux portes"
Sur la feuille, les deux lignes portent le même nom : « pénalités ». Le calcul, lui, les sépare.
--- apres ---
Devant une ligne douteuse, demande qui a fixé la somme : un contrat entre entreprises, ou l'État qui punit ?
:::

:::recap refs=K18,P1,P4 kp=FIN-112.C3:tva-cout titre="Sans regarder : ce qui revient, ce qui reste"
:::

## Le taux que l'on paie vraiment {#S5}

:::predire ref=K25 kp=FIN-112.C3:taux-effectif titre="Plus d'impôt que de bénéfice"
Le directeur du parc d'attractions relit le chiffre de sa comptable et croit à une faute de frappe. Calme-le, ou donne-lui raison.
--- apres ---
Un impôt de $12{,}5$ pour un bénéfice de $10$ : ce parc paie $125$ % de ce qu'il gagne. Le taux voté, lui, n'a pas bougé.
:::

:::carte ref=K26 kp=FIN-112.C3:taux-effectif lire=def-taux-effectif titre="Le taux de la loi, le taux du compte"
Le **taux légal** s'applique au résultat fiscal. Le **taux effectif** (*effective tax rate*) compare l'impôt au résultat que tout le monde regarde : impôt ÷ résultat avant impôt. C'est lui que l'on cite pour comparer deux groupes.
:::

:::manipuler modele=fonction famille=affine ref=K27 kp=FIN-112.C3:taux-effectif titre="Pousse le taux à trente" m=0.3125 p=25 x=0 x_min=0 x_max=40 x_pas=4 niveau=30 compare=affine compare_m=0 compare_p=25 nom_x="charges refusées" nom_y="impôt / résultat" nom_a="taux effectif" nom_b="taux légal" unite_x=k€ unite_y=% sans=racines,formule masquer=antecedent
Un résultat avant impôt de $80$ k€, qui ne bouge pas. Fais monter les charges refusées. Une droite grimpe, l'autre reste couchée. Où la première atteint-elle $30$ % ?
--- apres ---
La droite monte d'un pas régulier. Chaque tranche de charges refusées ajoute le même supplément : une formule courte se cache derrière.
:::

:::carte ref=K28 kp=FIN-112.C3:taux-effectif lire=prop-taux titre="La formule que tu viens de voir"
Écris-la toi-même, en deux lignes. Puis sers-t'en pour comparer deux sociétés qui ont fait la même bêtise.
:::

:::piege ref=K30 kp=FIN-112.C3:taux-effectif confiance=oui titre="Elle a perdu de l'argent"
La patinoire a fondu : l'année finit dans le rouge. Au moins, pas d'impôt cette fois ?
--- apres ---
Une perte dans les comptes n'est pas une perte pour l'impôt. Demande-toi toujours laquelle des deux on te montre.
:::

:::recap refs=K24,K29,P3 kp=FIN-112.C3:taux-effectif titre="Sans regarder : la base, puis le taux"
:::

## Les pertes d'hier, les taux de demain {#S6}

:::predire ref=K31 kp=FIN-112.C3:deficit titre="Une bonne année, enfin"
La première année, personne ne voulait de sous-marins. La deuxième, si. L'État passe à la caisse : combien prend-il ?
--- apres ---
Pour l'impôt, une année n'est pas une île. La perte d'hier est restée quelque part, prête à servir.
:::

:::carte ref=K32 kp=FIN-112.C3:deficit lire=def-deficit figure=reservoir titre="Un réservoir de pertes"
Un résultat fiscal négatif est un **déficit**. On le garde : c'est un **déficit reporté**. Il se retire des bénéfices fiscaux suivants, sans limite de durée. Un réservoir que chaque bonne année vide un peu.
:::

:::estompe ref=K33 kp=FIN-112.C3:deficit montrer=1 parties=b,c titre="Trois années de cors de chasse"
L'année 2 a puisé dans le réservoir. À toi de vider le reste.
--- etape but="Année 2 : le réservoir baisse" ---
$90 - 30 = 60$ k€ encore à utiliser, impôt nul.
--- etape but="Année 3 : la base" ---
$130 - 60 = 70$ k€.
--- etape but="Année 3 : l'impôt" ---
$70 \times 25$ % $= 17{,}5$ k€.
:::

:::piege ref=K34 kp=FIN-112.C3:deficit confiance=oui titre="Le stagiaire est content"
« On ne doit rien ! » Il a déjà prévenu le directeur. Relis ses deux lignes avant que la déclaration ne parte.
--- apres ---
Un euro de perte gardée n'économise pas un euro : il économise vingt-cinq centimes. Et seulement le jour où la société gagne de l'argent.
:::

:::carte ref=K36 kp=FIN-112.C3:deficit titre="Ces taux ont une date"
$20$ %, $25$ %, $15$ % : relevés en décembre 2026. Une loi de finances les revoit chaque année. Avant de t'en servir, ouvre la fiche « impôt sur les sociétés » de service-public.fr ou d'impots.gouv.fr. Lis sa date, puis l'année de bénéfices dont elle parle.
:::

:::recap refs=K35,P5,P6 kp=FIN-112.C3:deficit titre="Sans regarder : les pertes au travail"
:::

## Comme en entretien {#S7}

:::carte ref=K37 kp=FIN-112.C3:neutre titre="« La TVA est neutre, donc rien ne change ? »"
Le recruteur sourit : il a glissé un piège dans sa phrase. Mets-toi devant la vitrine, à la place du client.
:::

:::carte ref=K38 kp=FIN-112.C3:trois-poches titre="« C'est louche, non ? »"
Un collègue te passe un dossier avec une moue. Fais les deux poches d'abord. Le soupçon attendra.
:::

:::carte ref=K39 kp=FIN-112.C3:taux-effectif titre="À toi : un taux trop bas"
Deux corrections en sens contraire. Écris-les l'une sous l'autre, avec leur signe, avant de toucher aux pourcents.
:::

:::carte ref=K40 kp=FIN-112.C3:deficit titre="À toi : quatre millions en réserve"
Cette règle ne gêne que les grands bénéfices. Lis-la deux fois : la moitié de quoi ?
:::

:::carte ref=K41 kp=FIN-112.C3:resultat-fiscal titre="Sans aide : ce que tu dis à Inès"
Son stylo est toujours là. Tu as le bon nombre ; fais-en une décision. Avant d'ouvrir la solution, dis tes deux phrases tout haut.
:::
