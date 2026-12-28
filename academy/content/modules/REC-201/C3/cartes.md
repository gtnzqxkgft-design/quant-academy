## 105 € dans un an {#S1}

:::mission ref=K01 kp=REC-201.C3:prix-taux retour=S5 titre="Odile veut 100 €, pas un centime de moins"
Déjeuner du dimanche. Ta tante Odile, retraitée, pose un papier à côté du plat. Elle est ravie, et elle coupe la parole. Réponds au jugé.
--- apres ---
Quand les taux montent, un papier déjà émis vaut moins : il promet toujours la même somme, et l'on trouve mieux ailleurs. En entretien, dis-le comme à Odile, sans un mot de métier.
:::

:::predire ref=K02 kp=REC-201.C3:prix-taux titre="À la place de l'acheteur"
Oublie Odile une minute : c'est toi qui as $100$ € à placer. Fais trois essais avant de dire si son papier t'intéresse.
--- apres ---
Pour avoir ces $105$ €, il suffit de placer un peu plus de $99$ € ailleurs. Pourquoi paierais-tu le papier davantage ? Cette somme, c'est son **prix**.
:::

:::carte ref=K03 kp=REC-201.C3:prix-taux lire=def-prix-taux figure=meme-arrivee titre="Même arrivée, départ plus bas"
Le papier d'Odile est une **obligation** : un prêt que l'on peut revendre. Le **taux exigé** est ce que l'on trouve ailleurs, pour la même durée et le même risque. Son **prix** est la somme qui, placée à ce taux, donnerait autant.
--- apres ---
Un seul versement, dans un an : **prix = versement ÷ (1 + taux)**. Un taux plus grand divise davantage, donc le prix baisse.
:::

:::exemple ref=K04 kp=REC-201.C3:prix-taux pourquoi_apres=4 titre="Ce qu'Odile peut espérer"
Son papier (exemple fictif) verse $105$ € dans un an. Hier, on trouvait $5$ % ailleurs ; ce matin, $6$ %.
--- etape but="Ce qui ne bouge pas" ---
$105$ € dans un an : c'est écrit.
--- etape but="Ce qui a bougé" ---
Ailleurs, $1$ € devient $1{,}06$ € en un an, au lieu de $1{,}05$ €.
--- etape but="La somme qui arrive au même point" ---
$105 / 1{,}06 \approx 99{,}06$ €.
--- etape but="Le contrôle" ---
$99{,}06 \times 1{,}06 \approx 105{,}00$ €. À $5$ %, c'était $100 \times 1{,}05$.
:::

:::estompe ref=K05 kp=REC-201.C3:prix-taux montrer=1 parties=b,c titre="« Et si ça redescend ? »"
Odile n'attend pas la fin de ta phrase. Demain, dit-elle, on ne trouvera peut-être plus que $4$ % ailleurs. Bonne ou mauvaise nouvelle pour elle ?
--- etape but="Ce que devient 1 € ailleurs" ---
$1 \times 1{,}04 = 1{,}04$ €.
--- etape but="Le prix du papier" ---
$105 / 1{,}04 \approx 100{,}96$ €.
--- etape but="Par rapport à ce qu'elle a payé" ---
$100{,}96 - 100 = 0{,}96$ € de plus.
:::

:::piege ref=K06 kp=REC-201.C3:prix-taux confiance=oui titre="Qui touche vraiment 6 % ?"
Retour à ce matin. Odile insiste : le taux a monté, donc son papier rapporte plus. Le voisin écoute, et sort son portefeuille.
--- apres ---
« Les taux montent, donc ça rapporte plus » : vrai pour celui qui prête **aujourd'hui**, faux pour celui qui a déjà prêté à taux fixe. Le papier neuf affiche un meilleur taux ; l'ancien s'ajuste par son prix.
:::

:::carte ref=K07 kp=REC-201.C3:prix-taux titre="« Alors je vends, et je place à 6 % ! »"
Odile a trouvé la parade. Elle a déjà son manteau sur le dos. Avant qu'elle parte, fais le calcul jusqu'au bout.
--- apres ---
Vendre n'efface pas la baisse, garder ne l'évite pas : elle a eu lieu ce matin, quand le taux a bougé. Avoir besoin de cet argent est une raison de vendre ; fuir une baisse déjà faite n'en est pas une.
:::

:::carte ref=K08 kp=REC-201.C3:prix-taux titre="À voix haute : trente secondes pour Odile"
Elle repose son manteau : « Explique, alors. » À voix haute, sans écrire, trente secondes. Puis vérifie que tu as nommé ce qui a bougé. L'app n'écoute rien et ne note aucun oral : elle te donne de quoi te corriger.
--- apres ---
Si tu as dit « il rapporte moins », reprends : il verse pareil. C'est **ailleurs** que l'on trouve mieux.
:::

:::recap refs=K09 kp=REC-201.C3:prix-taux titre="Un autre papier, sans regarder"
:::

## L'expliquer à Odile {#S2}

:::predire ref=K10 kp=REC-201.C3:duree confiance=oui titre="« J'en ai un autre, sur dix ans »"
Odile sort un deuxième papier de son sac. Celui-là, elle l'avait presque oublié : rien pendant dix ans, puis $100$ € d'un coup.
--- apres ---
Au prix d'hier, ce papier rapporte $5$ % par an, dix ans de suite, quand on trouve $6$ % ailleurs. L'acheteur se fait rembourser ces dix années **tout de suite**, dans le prix.
:::

:::manipuler ref=K11 kp=REC-201.C3:duree modele=fonction famille=exponentielle u0=70 u0_min=50 u0_max=70 u0_pas=1 taux=0.05 taux_min=0.05 taux_max=0.07 taux_pas=0.01 x=10 x_min=0 x_max=10 niveau=100 y_min=40 y_max=150 nom_x="années" nom_y="ta somme" unite_x=ans unite_y=€ sans=formule titre="Combien mettre de côté aujourd'hui ?"
Règle le taux sur $6$ %, puis baisse la somme de départ euro par euro. Arrête-toi au dernier euro qui atteint encore $100$ €.
--- apres ---
À $5$ %, il fallait $62$ €. Un seul point de taux en plus, et le départ descend de plusieurs euros. Au centime près, le papier d'Odile passe de $61{,}39$ à $55{,}84$ €.
:::

:::carte ref=K12 kp=REC-201.C3:duree lire=def-duree titre="Dix ans, dix divisions"
Un versement dans un an se divise une fois par $1{,}06$. Dans dix ans, **dix fois** : c'est diviser par $1{,}06^{10} \approx 1{,}79$. Plus le versement est loin, plus une même hausse du taux mange une grande **part** du prix. Essaie avec une autre durée.
--- apres ---
Compare avec un an : la même hausse y coûtait moins de $1$ %. Devant une baisse, demande donc d'abord : **des prêts de quelle durée ?**
:::

:::piege ref=K13 kp=REC-201.C3:duree confiance=oui titre="« J'attends la fin, je n'ai rien perdu »"
Odile range ses papiers, soulagée. Elle vient de trouver une phrase qui rassure. Est-elle juste ?
--- apres ---
Sa phrase suppose deux choses : que l'emprunteur paie, et qu'elle **puisse** attendre. Si elle a besoin d'argent avant la fin, elle vendra au prix du jour.
:::

:::predire ref=K14 kp=REC-201.C3:sans-jargon titre="« Un demi-point ? C'est rien, ça »"
Marius, luthier, soupire : le taux de son prêt a pris un demi-point. Odile hausse les épaules. Trouve le nombre qui va lui faire reposer sa fourchette.
--- apres ---
« Un demi-point » ne lui disait rien. Un montant en euros, sur la dette de quelqu'un qu'elle connaît, si. **Traduis en euros, sur un cas proche.**
:::

:::classer ref=K15 kp=REC-201.C3:sans-jargon titre="Quatre mots à laisser au bureau"
Sacha, qui importe des bandes dessinées, veut aider : « La hausse du rendement actuariel fait baisser le prix, surtout si la sensibilité est forte. » C'est exact. Odile hoche la tête, et n'a rien compris. Traduis ces deux mots, et deux autres du même tiroir.
--- apres ---
Le plus traître n'est pas *spread* : Odile demandera ce que c'est. C'est **sensibilité**, un mot de tous les jours qui veut dire autre chose ici. Elle croira avoir compris.
:::

:::carte ref=K16 kp=REC-201.C3:sans-jargon lire=def-sans-jargon titre="À voix haute : quatre phrases, zéro jargon"
**Sans jargon** : des mots que l'autre emploie déjà, un seul exemple chiffré, et rien de faux. À voix haute, sans écrire, trente secondes : réponds à Odile. Puis vérifie l'ordre de tes phrases.
:::

:::piege ref=K17 kp=REC-201.C3:sans-jargon confiance=oui titre="Simple, et faux"
Une image vaut mieux qu'une formule, à condition qu'elle ne mente pas. Quatre images font le tour de la table. Trois sont à jeter.
--- apres ---
Teste une image en la poussant : si les voisins ne louent plus que $400$ €, que devient le logement loué $500$ € ? Il se revend plus cher, comme le papier quand le taux baisse. Une bonne image marche **dans les deux sens**.
:::

:::travail duree=20 titre="Une minute pour Odile"
Trouve une vraie personne qui ne travaille pas dans la finance. Explique-lui en une minute pourquoi une obligation baisse quand les taux montent, et enregistre-toi avec son accord. Puis demande-lui de te le redire : « ah, d'accord » ne prouve rien.
--- grille ---
- L'enregistrement dure une minute au plus.
- Il contient un seul exemple chiffré.
- On n'y entend ni « rendement actuariel », ni « sensibilité », ni « spread », ni « actualiser ».
- La personne a redit avec ses mots pourquoi le prix baisse.
--- apres ---
Note la phrase où elle a froncé les sourcils : c'est celle-là que tu réécris.
:::

:::recap refs=K09,P2 kp=REC-201.C3:prix-taux titre="Un prix, puis un candidat à relire"
:::

## Qui paie en dollars ? {#S3}

:::predire ref=K18 kp=REC-201.C3:qui-paie confiance=oui titre="« L'euro monte : à notre santé ! »"
Odile lit le journal à voix haute et lève son verre. Marius et Sacha hésitent : faut-il trinquer ? Réponds au jugé.
--- apres ---
Même table, même nouvelle, deux visages. Trois questions tranchent, dans cet ordre : **dans quelle monnaie est la facture ? qui la paie ? combien d'euros avant, combien après ?**
:::

:::exemple ref=K19 kp=REC-201.C3:qui-paie figure=facture-dollar pourquoi_apres=4 titre="La facture de Sacha"
Un éditeur américain lui demande $58\,800$ dollars. Avant le paiement, $1$ € passe de $1{,}05$ à $1{,}12$ dollar.
--- etape but="Dans quelle monnaie ?" ---
En dollars : $58\,800$, avant comme après.
--- etape but="Qui paie ?" ---
Sacha. Il change ses euros en dollars.
--- etape but="Combien d'euros avant ?" ---
$58\,800 / 1{,}05 = 56\,000$ €.
--- etape but="Et après ?" ---
$58\,800 / 1{,}12 = 52\,500$ € : il paie $3\,500$ € de moins.
:::

:::estompe ref=K20 kp=REC-201.C3:qui-paie montrer=1 parties=b,c titre="Marius repose son verre"
Un orchestre américain lui doit $11\,760$ dollars pour un violoncelle. Même hausse de l'euro. Cette fois, ton voisin est de l'autre côté de la facture.
--- etape but="Ce qu'il attendait" ---
$11\,760 / 1{,}05 = 11\,200$ €.
--- etape but="Ce qu'il reçoit" ---
$11\,760 / 1{,}12 = 10\,500$ €.
--- etape but="La différence" ---
$10\,500 - 11\,200 = -700$ €.
:::

:::classer ref=K21 kp=REC-201.C3:qui-paie titre="Cinq personnes, une seule nouvelle"
L'euro monte, et cinq personnes veulent savoir si elles doivent s'en réjouir. Pose à chacune tes trois questions.
--- apres ---
« L'euro monte, c'est bon pour nous » n'est ni vrai ni faux : il manque quelqu'un dans la phrase. Dis toujours **pour qui**.
:::

:::piege ref=K22 kp=REC-201.C3:qui-paie confiance=oui titre="L'éditeur américain qui facture en euros"
Sacha change de fournisseur. Le nouveau est américain, lui aussi. L'euro monte, et Sacha se frotte déjà les mains.
--- apres ---
« Fournisseur américain » ne veut pas dire « facture en dollars ». Le risque de change n'a pas disparu : en changeant la monnaie de la facture, on l'a mis dans la poche de l'éditeur.
:::

:::predire ref=K23 kp=REC-201.C3:marge-change titre="Le bois de Marius vient du Vermont"
Marius se plaint de l'euro depuis le dessert. Mais il achète aussi son bois là-bas, en dollars. A-t-il vraiment perdu tout ce qu'il raconte ?
--- apres ---
Ses achats lui rendent une partie de ce que ses ventes perdent. Regarder un seul côté, c'est raconter la moitié de l'histoire.
:::

:::carte ref=K24 kp=REC-201.C3:marge-change lire=def-exposition titre="Soustraire, puis convertir"
**Exposition** : dollars reçus, moins dollars payés, sur la même période. Quand le cours bouge, seul ce reste gagne ou perd. Positif : une hausse de l'euro coûte. Négatif : elle rapporte.
--- apres ---
On peut aussi fixer son cours d'avance avec sa banque : tu le verras dans le module sur la trésorerie, les taux et le change.
:::

:::pont ref=K25 kp=REC-201.C3:marge-change domaine=maths titre="Pour de vrai : l'euro en 2025"
Fin 2024, $1$ € valait $1{,}0406$ dollar. Fin 2025, $1{,}1747$ : l'euro a gagné $12{,}89$ %. Un livre à $20$ dollars coûte-t-il $12{,}89$ % de moins ?
--- apres ---
Le cours **divise** le prix en dollars. Quand il est multiplié par $1{,}1289$, le prix en euros est divisé par $1{,}1289$ : ce n'est pas lui retirer $12{,}89$ %. Dis toujours de quoi tu donnes la variation : du cours, ou de la facture.
:::

:::carte ref=K26 kp=REC-201.C3:qui-paie titre="À voix haute : « c'est bien, ou pas ? »"
Odile en a assez des calculs. « L'euro monte : c'est bien, oui ou non ? » À voix haute, sans écrire, trente secondes. Puis vérifie l'ordre.
:::

:::recap refs=K12,P3 kp=REC-201.C3:duree titre="Un papier lointain, une facture"
:::

## Un fait, un avis, un risque {#S4}

:::predire ref=K27 kp=REC-201.C3:trois-parts titre="« C'est écrit dans le journal ! »"
Odile brandit la page économie. Une **banque centrale** fixe le taux des prêts très courts entre elle et les banques. Demain, Odile répétera tout au marché. Aide-la à choisir.
--- apres ---
Trois phrases côte à côte, trois solidités différentes. Le journal les imprime dans la même encre : à toi de les séparer.
:::

:::carte ref=K28 kp=REC-201.C3:trois-parts lire=def-trois-parts titre="Fait, avis, risque"
**Fait** : daté, déjà arrivé, vérifiable. **Avis** : ce que quelqu'un juge ou prévoit. **Risque** : ce qui donnerait tort à cet avis. Une phrase de cette dépêche se déguise : ne te fie pas au ton.
:::

:::piege ref=K29 kp=REC-201.C3:trois-parts confiance=oui titre="Une prévision, est-ce un fait ?"
Odile a retenu la leçon : « Une prévision, ça ne vaut rien. » Pas si vite.
--- apres ---
Qu'elle le **prévoie** est un fait. Que cela **arrive** n'en est pas un. Garde toujours le nom de celui qui prévoit : sans lui, un avis se fait passer pour un fait.
:::

:::carte ref=K30 kp=REC-201.C3:trois-parts titre="À voix haute : « et toi, tu en penses quoi ? »"
Toute la table te regarde. Un avis n'est pas un conseil : tu dis ce que tu crois, jamais ce qu'il faut acheter. À voix haute, sans écrire, trente secondes. Puis vérifie l'ordre.
--- apres ---
La dernière phrase paraît t'affaiblir. Elle fait l'inverse : elle montre que tu sais quoi surveiller.
:::

:::travail duree=30 titre="Trois avis qui tiennent"
Prends trois faits de la semaine : dans ton carnet de marché si tu en tiens un, sinon dans trois articles datés. Pour chacun, écris un avis en quatre phrases, comme à table, puis dis-le sans lire.
--- grille ---
- Chaque avis part d'un fait, avec sa date et sa source.
- Chaque avis contient « je pense ».
- Chaque avis nomme ce qui lui donnerait tort.
- Aucun n'est un conseil d'achat ou de vente.
--- apres ---
Garde la feuille un mois, puis relis-la : tes avis faux t'apprendront plus que les autres, si tu avais écrit ce qui les ferait tomber.
:::

:::recap refs=P4,K36,K24 kp=REC-201.C3:trois-parts titre="Le cuivre, l'euro et une société"
Odile a découpé deux dépêches. Avant qu'elle les répète, vérifie-les. Puis reviens un instant au change, sans relire.
:::

## Comme en entretien {#S5}

:::carte ref=K31 kp=REC-201.C3:sans-jargon titre="« On l'a volée ? »"
Une question possible, posée exprès pour voir si tu sais parler à un client inquiet. À voix haute, sans écrire, trente secondes. Puis vérifie l'ordre.
:::

:::carte ref=K32 kp=REC-201.C3:prix-taux titre="Deux versements, une calculatrice"
Odile fouille encore son sac : un troisième papier, qui paie deux fois. Le voisin tend déjà un billet de $100$ €. Doit-elle le prendre ?
--- apres ---
Ton prix est sous $100$ € ? Le billet est une bonne offre. Il est au-dessus ? Elle garde son papier.
:::

:::carte ref=K33 kp=REC-201.C3:marge-change titre="Où est passé un cinquième de la marge ?"
La société n'a perdu aucun client, et son fournisseur n'a pas changé ses prix. Retrouve ce qui a mangé sa marge.
:::

:::piege ref=K34 kp=REC-201.C3:duree confiance=oui titre="Le taux monte, l'obligation aussi"
Une relance possible, juste après ton explication. Elle semble la démolir. Que répètes-tu, et que précises-tu ?
:::

:::carte ref=K35 kp=REC-201.C3:trois-parts titre="« Votre avis sur les taux ? »"
À voix haute, sans écrire, trente secondes. Puis choisis, parmi quatre candidats, celui qui répond vraiment.
--- apres ---
Odile veut une bicyclette : elle vend. Elle repose son papier d'un an à côté du plat, le voisin sort son portefeuille, et elle redemande $100$ €. Réponds-lui à voix haute, en une minute, sans un mot de métier. Puis choisis.
:::
