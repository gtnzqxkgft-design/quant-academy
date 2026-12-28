## Un contrat, deux signatures {#S1}

:::mission ref=K01 kp=FIN-205.C1:couverture retour=S5 titre="Qui a signé ça ?"
Quatre mois ont passé, le café s'est effondré. Dans la salle de réunion, un directeur pose un contrat sur la table et cherche le coupable. Réponds au jugé, indique ta confiance : la même question t'attend à la fin.
--- apres ---
Sans contrat, ce torréfacteur gagnait $220\,000$ € à $2\,400$ € la tonne, et perdait $20\,000$ € à $3\,600$ €. Avec, il gagne $90\,000$ € dans les deux cas. Une couverture se juge le jour où on la signe, avec tout ce qu'elle protège.
:::

:::predire ref=K02 kp=FIN-205.C1:contrat-derive titre="Un papier qui prend de la valeur"
Un contrat n'est qu'une promesse signée. Personne ne t'a donné d'argent, tu n'as pas un grain de café. Et pourtant, quelqu'un veut te racheter ce papier.
--- apres ---
Personne n'a touché à ton contrat. Il vaut $550$ € parce qu'un **autre prix** a bougé. Si le café était tombé à $2\,400$ €, plus personne ne voudrait ta place : c'est toi qui paierais pour la céder.
:::

:::carte ref=K03 kp=FIN-205.C1:contrat-derive lire=def-derive titre="Un prix sur un autre prix"
Un contrat dont la valeur dépend d'un autre prix est un **produit dérivé** (*derivative*). Cet autre prix est celui du **sous-jacent** (*underlying*) : café, action, taux, monnaie. Livré et payé maintenant : **cours au comptant** (*spot*). Fixé aujourd'hui, payé à l'**échéance**, la date prévue : **prix à terme** (*forward price*).
:::

:::predire ref=K04 kp=FIN-205.C1:contrat-derive titre="Où est passé l'argent ?"
Au bas du contrat, il y a une seconde signature : celle d'une coopérative de producteurs. Même papier, même jour, même prix. Suis l'argent.
--- apres ---
Un contrat à terme ne crée pas d'argent et n'en détruit pas : il en déplace. Reste une question gênante. Si l'un gagne toujours ce que l'autre perd, pourquoi signent-ils tous les deux ?
:::

:::carte ref=K05 kp=FIN-205.C1:contrat-derive lire=def-gain-terme figure=miroir titre="Le miroir"
$F_0$ est le prix à terme signé, $S_T$ le cours à l'échéance. L'**acheteur** (position longue, *long*) gagne $S_T - F_0$ par tonne. Le **vendeur** (position courte, *short*) gagne $F_0 - S_T$. Un résultat négatif est une perte.
:::

:::estompe ref=K06 kp=FIN-205.C1:contrat-derive montrer=1 parties=b,c titre="Le camion ou le virement"
Beaucoup de contrats se règlent sans camion : le perdant vire la différence. Le torréfacteur reçoit donc de l'argent, pas du café. Il lui en faut quand même. Paiera-t-il son café plus cher ?
--- etape but="Le contrat, réglé en argent" ---
$200 \times (3\,600 - 3\,050) = 110\,000$ € reçus.
--- etape but="Le café, acheté au cours du jour" ---
$200 \times 3\,600 = 720\,000$ € payés.
--- etape but="En tout" ---
$720\,000 - 110\,000 = 610\,000$ €, soit $3\,050$ € la tonne : le prix signé. Camion ou virement, le résultat est le même.
:::

:::recap refs=K05,P1 kp=FIN-205.C1:contrat-derive titre="Sans regarder"
:::

## Trois mobiles {#S2}

:::predire ref=K07 kp=FIN-205.C1:usages confiance=oui titre="Trois ordres identiques"
Un enquêteur poserait les trois ordres côte à côte : même quantité, même prix, même matin. Pourtant, l'un des trois clients dormira moins bien que les autres.
--- apres ---
L'ordre ne dit rien du mobile. Demande plutôt : qu'avait cette personne **avant** de signer ? Une promesse, un second contrat, ou rien du tout ?
:::

:::carte ref=K08 kp=FIN-205.C1:usages lire=def-usages figure=trois-mobiles titre="Se protéger, parier, arbitrer"
**Couverture** (*hedging*) : le contrat compense un risque déjà là. **Spéculation** : le contrat crée un risque, pris pour gagner. **Arbitrage** : la même chose achetée et vendue à deux prix ; l'écart est gagné quel que soit le cours. La question porte sur le troisième.
:::

:::classer ref=K09 kp=FIN-205.C1:usages titre="Cinq dossiers, trois mobiles"
Cinq dossiers arrivent sur ton bureau. Méfie-toi des apparences : deux personnes qui vendent n'ont pas forcément la même raison de vendre.
--- apres ---
Trois questions suffisent. Y avait-il un risque avant ? Le contrat va-t-il en sens contraire ? Y a-t-il deux prix pour la même chose ?
:::

:::piege ref=K10 kp=FIN-205.C1:couverture confiance=oui titre="« Nous, on ne joue pas »"
Le concurrent d'en face est fier de sa prudence. Il en parle volontiers, avec un petit sourire pour ceux qui signent.
--- apres ---
Sa promesse de vente est déjà un pari sur le café. Ne rien signer, c'est garder ce pari. Un dérivé n'est ni prudent ni dangereux en soi : tout dépend de ce qu'il rencontre dans l'entreprise.
:::

:::exemple ref=K11 kp=FIN-205.C1:couverture pourquoi_apres=4 titre="Tout mettre sur la table"
Exemple fictif. Un torréfacteur a vendu $80$ t à $3\,400$ € la tonne, et les a achetées à terme à $3\,050$ €. Le café finit à $3\,700$ €. Le contrat se règle en argent. Autres coûts ignorés.
--- etape but="Ce que paient les clients" ---
$80 \times 3\,400 = 272\,000$ €.
--- etape but="Ce que coûte le café, au cours du jour" ---
$80 \times 3\,700 = 296\,000$ €. Sans contrat, il perdrait $24\,000$ €.
--- etape but="Ce que rapporte le contrat" ---
$80 \times (3\,700 - 3\,050) = 52\,000$ €.
--- etape but="La marge, contrat compris" ---
$272\,000 - 296\,000 + 52\,000 = 28\,000$ €.
:::

:::manipuler ref=K12 kp=FIN-205.C1:couverture modele=fonction famille=affine m=-200 m_min=-200 m_max=50 m_pas=10 p=90000 x=0 x_min=-650 x_max=650 x_pas=50 nom_x="écart avec 3 050 €" nom_y="marge totale" unite_x="€/t" unite_y=€ sans=racines,formule titre="Une pente à régler"
La pente $m$ compte, avec un signe moins, les tonnes **non** achetées à terme : $-200$, aucun contrat. Place $x$ sur $600$ (le café à $3\,650$ €), puis règle $m$ jusqu'à garder $60\,000$ € de marge.
--- apres ---
Se couvrir, c'est ramener la pente à zéro : plus aucun cours ne change la marge. Pousse-la maintenant au-dessus de zéro. Il a acheté trop de café, et cette fois c'est une **baisse** qui lui coûte.
:::

:::estompe ref=K13 kp=FIN-205.C1:couverture montrer=1 parties=b,c titre="Protégé aux deux tiers"
Beaucoup d'entreprises ne couvrent qu'une partie de leur besoin. Fais les comptes de celle-ci, morceau par morceau.
--- etape but="La marge sans contrat" ---
$120 \times (3\,450 - 3\,350) = 12\,000$ €.
--- etape but="Le contrat" ---
$80 \times (3\,350 - 3\,050) = 24\,000$ €.
--- etape but="La marge totale" ---
$12\,000 + 24\,000 = 36\,000$ €. En couvrant tout, il aurait gardé $120 \times 400 = 48\,000$ €.
:::

:::piege ref=K14 kp=FIN-205.C1:usages titre="Vendre plus que sa récolte"
Des producteurs qui vendent leur récolte à terme : rien de plus sage. Avant de les féliciter, compte les tonnes.
--- apres ---
Les premières tonnes protègent une récolte qui existe. Les suivantes ne protègent plus rien. Une même signature peut être une couverture **et** un pari : tout est dans la quantité.
:::

:::recap refs=K08,P2 kp=FIN-205.C1:couverture titre="Sans regarder"
:::

## Sur mesure ou en rayon {#S3}

:::predire ref=K15 kp=FIN-205.C1:deux-marches titre="« C'est à prendre ou à laisser »"
Le torréfacteur connaît son besoin à la tonne près, et la date de livraison : le $12$ du mois. Il appelle un marché organisé. « Nous vendons des lots entiers », répond-on. « À nos dates. »
--- apres ---
La quantité ne tombe pas juste, et la date non plus : le marché ne propose que quelques échéances dans l'année. Il faudrait quelqu'un qui couse un contrat sur mesure. Cela existe : une banque.
:::

:::carte ref=K16 kp=FIN-205.C1:deux-marches lire=def-deux-marches figure=deux-etals titre="Le rayon et le tailleur"
**Marché organisé** (*exchange*) : contrats tous identiques, prix public. Le contrat à terme s'y appelle *future*. **De gré à gré** (*over the counter*, OTC) : deux signataires négocient montant, date et clauses. Le contrat à terme s'y appelle *forward*. L'engagement est le même.
:::

:::classer ref=K17 kp=FIN-205.C1:deux-marches titre="Rayon, tailleur, ou les deux ?"
Cinq phrases, trois réponses possibles. L'une d'elles est vraie partout : elle définit le contrat à terme lui-même.
--- apres ---
On gagne en liberté ce que l'on perd en facilité. Le tailleur s'adapte à toi ; le rayon te permet de trouver un acheteur en quelques secondes. La carte suivante montre ce que cela vaut.
:::

:::predire ref=K18 kp=FIN-205.C1:deux-marches titre="La commande est annulée"
Deux mois plus tard, le supermarché renonce. Le torréfacteur se retrouve avec des achats à terme, et aucun client. Il ne peut pas déchirer les contrats. Que peut-il faire ?
--- apres ---
Acheter puis vendre le **même** contrat : les deux engagements s'annulent. Plus rien à recevoir, plus rien à livrer. Chez le tailleur, il faudrait négocier la sortie avec la banque. Voilà pourquoi tant de gens acceptent des lots tout faits.
:::

:::piege ref=K19 kp=FIN-205.C1:deux-marches confiance=oui titre="Le Far West ?"
Un mot avant de répondre : une **chambre de compensation** est un organisme qui se place entre les signataires et garantit les paiements. La section suivante lui est consacrée.
--- apres ---
Ce règlement européen s'appelle EMIR. « De gré à gré » décrit une façon de négocier. Un contrat cousu à deux reste un contrat que l'on déclare.
:::

:::pont ref=K20 kp=FIN-205.C1:deux-marches domaine=pro titre="Pour de vrai : cinquante tonnes"
Euronext, l'entreprise qui gère la Bourse de Paris, propose un contrat à terme sur le blé. Taille : $50$ t. Prix : en euros par tonne. Les prix de la question sont inventés, pas la taille.
--- apres ---
Un euro de mouvement sur la tonne, cinquante euros par contrat. Devant un contrat inconnu, un professionnel commence par là : combien pour un mouvement d'une unité ?
:::

:::recap refs=K15,P3 kp=FIN-205.C1:deux-marches titre="Sans regarder"
:::

## Et si l'autre ne paie pas ? {#S4}

:::predire ref=K21 kp=FIN-205.C1:compensation figure=ronde titre="Trois dettes en rond"
Trois sociétés se doivent de l'argent en cercle. Personne ne paie, car chacune attend d'être payée. Une comptable arrive avec une feuille et un crayon.
--- apres ---
$220$ millions de promesses, $30$ millions de vrais virements. Et si l'une des trois tombait avant de payer ? Les deux autres tomberaient peut-être avec elle. Il manque quelqu'un au milieu.
:::

:::carte ref=K22 kp=FIN-205.C1:compensation lire=def-chambre figure=toile-etoile titre="Quelqu'un au milieu"
La **chambre de compensation** (*clearing house*) s'intercale dans chaque contrat : elle devient l'acheteur de chaque vendeur et le vendeur de chaque acheteur. Chacun n'a plus qu'un lien, avec elle, et un seul **solde net** : ce qu'il doit recevoir, moins ce qu'il doit payer.
:::

:::python kp=FIN-205.C1:compensation titre="La comptable devient un programme"
```python
# A doit 50 M€ à B, etc.
dettes = [("A", "B", 50),
          ("B", "C", 80),
          ("A", "C", 20)]
solde = {"A": 0, "B": 0,
         "C": 0}
for qui, vers, m in dettes:
    solde[qui] -= m
    solde[vers] += m
print(solde["B"])
print(sum(solde.values()))
```
```sortie
-30
0
```
--- apres ---
Le programme retire à celui qui doit, ajoute à celui qui reçoit. B reçoit $50$ et paie $80$ : $-30$. La somme est toujours nulle : ce que l'un reçoit, un autre l'a payé. Avec mille dettes, la boucle resterait la même.
:::

:::manipuler ref=K23 kp=FIN-205.C1:compensation modele=fonction famille=trinome a=0.5 b=-0.5 c=0 x=4 x_min=2 x_max=30 x_pas=1 compare=affine compare_m=1 compare_p=0 sans=racines,sommet,delta,formule nom_x=participants nom_y=liens nom_a="de gré à gré" nom_b=chambre titre="Combien de ficelles ?"
Tends une ficelle entre chaque paire de participants. Puis une seule entre chacun et la chambre. Fais avancer le nombre de participants et compare les deux courbes.
--- apres ---
Les liens directs grossissent comme un carré, ceux de la chambre comme une droite. Une faillite se propage le long des ficelles : moins il y en a, plus on peut les surveiller.
:::

:::predire ref=K24 kp=FIN-205.C1:garanties confiance=oui titre="Il ferme demain"
Cette fois, pas de chambre : un contrat de gré à gré, à deux. Le téléphone de l'autre signataire ne répond plus. Deux situations, un seul réflexe à trouver.
--- apres ---
Le danger est à sens unique. Seul un contrat qui te **rapporte** peut te faire perdre ainsi : plus tu gagnes, plus tu dépends de celui qui te doit ce gain.
:::

:::carte ref=K25 kp=FIN-205.C1:garanties lire=def-exposition titre="Ce que tu risques vraiment"
**Risque de contrepartie** : l'autre signataire ne paie pas. Ton **exposition** est la valeur $V$ du contrat pour toi, si elle est positive : $\max(V ; 0)$. Le **montant notionnel** (*notional*), ici quantité × prix signé, est une base de calcul. Il ne dit pas ce que tu peux perdre.
:::

:::piege ref=K26 kp=FIN-205.C1:garanties titre="À la une du journal"
Un journaliste a trouvé un gros nombre dans un contrat. Il l'a mis en titre. Le directeur te tend la page : « C'est vrai ? »
--- apres ---
Taille du contrat et perte possible sont deux nombres sans rapport direct. Quand on t'annonce des milliards de dérivés, demande toujours : montant notionnel, ou exposition ?
:::

:::carte ref=K27 kp=FIN-205.C1:garanties lire=def-depot titre="L'argent qui tient la chambre"
La chambre bloque de l'argent chez chaque participant : le **dépôt de garantie** (*initial margin*). Chaque soir, elle réclame de quoi couvrir les pertes du jour à ceux qui n'ont plus assez : l'**appel de marge** (*margin call*). Qui ne paie pas voit sa position fermée.
:::

:::carte ref=K28 kp=FIN-205.C1:garanties titre="Quatre poches, un seul ordre"
Le cours a bougé plus vite que prévu. Le dépôt est vide, il manque encore de l'argent, et la chambre a promis de payer tout le monde. Quelqu'un doit perdre avant les autres.
--- apres ---
Le responsable, puis la chambre, puis les innocents. Elle risque son propre argent avant le leur : une bonne raison de demander des dépôts suffisants. Ce fonds commun s'appelle le **fonds de défaut** (*default fund*).
:::

:::piege ref=K29 kp=FIN-205.C1:compensation confiance=oui titre="« Plus aucun risque »"
La toile est devenue une étoile. Tout passe désormais par un seul point. Regarde-le bien avant de répondre à ton collègue.
--- apres ---
La chambre garantit un **paiement**, pas un résultat : si le café s'effondre, l'acheteur perd quand même. Et si elle tombait, tout le monde vacillerait avec elle. Un point central se protège mieux ; encore faut-il le surveiller de très près.
:::

:::travail duree=20 titre="L'enquête, dans un vrai rapport annuel"
Ouvre le rapport annuel d'un grand groupe (transport aérien, agroalimentaire, luxe) et cherche « instruments dérivés » ou « couverture » dans les notes des comptes. Choisis **un** contrat et retrouve son mobile.
--- grille ---
- J'ai noté le groupe, l'année et la page.
- J'ai écrit le sous-jacent : une monnaie, un taux ou une matière première.
- J'ai dit quel risque de l'activité ce contrat compense, en une phrase.
- J'ai relevé un montant notionnel et une valeur, sans confondre les deux.
--- apres ---
Garde ces quatre lignes. En entretien, un exemple réel et daté montre que tu sais lire, pas seulement réciter.
:::

:::recap refs=P4,K27,P5 titre="Sans regarder"
:::

## Comme en entretien {#S5}

:::carte ref=K30 kp=FIN-205.C1:couverture titre="À toi : fais deux tas"
Le recruteur décrit la situation à voix haute, une seule fois. Il ne veut pas un nombre lâché au hasard, il veut entendre l'ordre de tes calculs.
:::

:::carte ref=K31 kp=FIN-205.C1:couverture titre="À toi : la maladie du caféier"
La coopérative s'était couverte entièrement, comme dans les livres. Puis les feuilles des caféiers ont jauni. Suis les tonnes, une par une.
:::

:::piege ref=K32 kp=FIN-205.C1:usages confiance=oui titre="« Donc cela ne sert à rien »"
Le recruteur sourit : il répète ce que tu as toi-même calculé au début du chapitre. Il attend que tu défendes les deux signataires à la fois.
:::

:::carte ref=K33 kp=FIN-205.C1:garanties titre="À toi : deux contrats, une faillite"
Même banque, même jour, deux contrats de signes contraires. Une clause, écrite des années plus tôt, change la réponse.
:::

:::carte ref=K34 kp=FIN-205.C1:deux-marches titre="À toi : en rayon, ou sur mesure ?"
Un trésorier hésite entre deux devis. Aucun n'est toujours le meilleur : trouve la frontière entre les deux.
:::
