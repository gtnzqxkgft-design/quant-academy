## L'argent n'est jamais gratuit {#S1}

:::mission ref=K01 kp=FIN-106.C1:exclusifs retour=S6 titre="Vingt-sept contre vingt et un"
Samedi, 19 h 40. Lumivale, trois cinémas de quartier. Inès dirige, Gaspard est son associé. L'entrepreneur attend leur réponse avant le générique de fin. Gaspard brandit son téléphone : « Le balcon rapporte $27$ % par an, le grand écran $21$ % seulement. On prend le balcon, et on va voir le film. »
--- apres ---
Garde ton choix. Ce soir, quatre juges vont voter, un par un, et ils ne seront pas d'accord. C'est le quotidien de la **finance d'entreprise** (*corporate finance*) : les décisions d'argent d'un dirigeant.
:::

:::predire ref=K02 kp=FIN-106.C1:cout-opportunite confiance=oui titre="Le prêt entre amis"
Avant les travaux, une affaire plus simple. Un ami te rend tes $10\,000$ €, un an après, au centime près. Avec un gâteau. Tu as l'impression de n'avoir rien perdu.
--- apres ---
L'ami est honnête, et le gâteau était bon. Mais tes euros avaient autre chose à faire. Ce qu'ils auraient rapporté **ailleurs** est un vrai coût : le **coût d'opportunité**.
:::

:::classer ref=K03 kp=FIN-106.C1:cout-opportunite titre="Ailleurs, mais où ?"
Inès peut aussi renoncer aux travaux et placer l'argent. Encore faut-il comparer ce qui se compare : un film d'horreur ne se juge pas face à un documentaire sur les loutres.
--- apres ---
Un rendement plus haut paie souvent un risque plus grand. On compare donc le projet à un placement **de même risque**. C'est lui qui fixe la barre.
:::

:::carte ref=K04 kp=FIN-106.C1:cout-opportunite lire=def-taux-exige titre="La barre à franchir"
Le rendement que l'on aurait ailleurs, au même risque, s'appelle le **taux exigé**. On le note $k$. Tu l'as déjà écrit $r$ pour une obligation, puis $k$ pour une action : c'est la même idée. Les cinémas voisins rapportent $10$ % : Lumivale exige $10$ %.
--- apres ---
Juste sous cette barre, un projet rend plus que sa mise, et il appauvrit quand même les associés. C'est l'idée la plus dure à faire avaler à Gaspard.
:::

:::piege ref=K05 kp=FIN-106.C1:cout-opportunite confiance=oui titre="« Il est déjà dans la caisse »"
Gaspard tapote le coffre. « Cet argent, on ne l'emprunte à personne. Il est à nous. Il ne coûte rien ! »
--- apres ---
L'argent de la caisse appartient aux associés. Ils pourraient le reprendre et le placer. L'utiliser leur coûte exactement ce à quoi ils renoncent. Il reste à le **compter**, année par année.
:::

## La VAN tranche {#S2}

:::predire ref=K06 kp=FIN-106.C1:van confiance=oui titre="Cent quinze de mieux, vraiment ?"
19 h 52. La salle se remplit. Au dos d'un ticket, Gaspard additionne les recettes du balcon : $3 \times 105 = 315$. Il retire la mise : $315 - 200 = 115$. « Cent quinze mille euros de plus pour nous ! »
--- apres ---
Le ticket mélange des euros de ce soir et des euros de dans trois ans. Ramenons-les tous à ce soir, puis comptons.
:::

:::exemple ref=K07 kp=FIN-106.C1:van pourquoi_apres=1 figure=voyage-van titre="Le balcon, flux par flux"
En k€, à $10$ %. Un flux est positif quand l'argent entre, négatif quand il sort. Les recettes tombent en fin d'année. L'impôt est ignoré dans tout ce chapitre.
--- etape but="Ce soir : on paie" ---
$-200$, tel quel.
--- etape but="On ramène chaque recette" ---
$\frac{105}{1{,}10} = 95{,}45$ ; $\frac{105}{1{,}10^2} = 86{,}78$ ; $\frac{105}{1{,}10^3} = 78{,}89$.
--- etape but="On additionne tout" ---
$-200 + 95{,}45 + 86{,}78 + 78{,}89 = 61{,}12$. Vu de ce soir, le balcon enrichit les associés de $61$ k€, pas de $115$.
:::

:::estompe ref=K08 kp=FIN-106.C1:van montrer=1 parties=b,c,d titre="Le bar du hall"
Autre idée d'Inès : un bar, avec du vrai café. Des recettes plus régulières que les films, donc une barre plus basse. Le premier flux est ramené. Le reste est pour toi.
--- etape but="Le flux de l'année 1" ---
$200 / 1{,}08 = 185{,}2$.
--- etape but="Le flux de l'année 2" ---
$250 / 1{,}08^2 = 214{,}3$.
--- etape but="Le flux de l'année 3" ---
$180 / 1{,}08^3 = 142{,}9$.
--- etape but="Le tout, mise comprise" ---
$185{,}2 + 214{,}3 + 142{,}9 - 500 = 42{,}4$.
:::

:::carte ref=K09 kp=FIN-106.C1:van lire=def-van titre="Premier juge : la VAN"
Ce que tu viens de calculer est la **valeur actuelle nette**, ou VAN (*net present value*) : tous les flux ramenés à aujourd'hui, mise comprise.
$$\text{VAN} = -I + \frac{F_1}{1+k} + \dots + \frac{F_n}{(1+k)^n}$$
Positive, on accepte. Négative, on refuse. Au grand écran de passer.
--- apres ---
Premier vote : $61$ k€ pour le balcon, $194$ pour l'écran. La VAN choisit le **grand écran**. « Un juge, ce n'est pas un jury », répond Gaspard.
:::

:::piege ref=K10 kp=FIN-106.C1:van confiance=oui titre="La machine à peluches"
Pour le hall de la deuxième salle, Gaspard a repéré une machine à pince. Les recettes dépassent la mise de $20$ k€. « Tu vois bien, là, pas besoin de calcul. »
--- apres ---
L'argent n'a pas disparu : il en rentre $20$ de plus qu'il n'en sort. Il est **mal employé**. La même somme, ailleurs, aurait fait mieux.
:::

:::piege ref=K11 kp=FIN-106.C1:van confiance=oui titre="Une case trop à droite"
Gaspard recopie un projet dans son tableur. La dépense glisse d'une case : la voilà en année $1$, avec les premières recettes. « C'est la même somme, ça ne change rien. »
--- apres ---
L'erreur est classique : dans beaucoup de tableurs, la fonction VAN actualise **dès la première case** qu'on lui donne. On lui confie les flux à partir de l'année $1$, et l'on retire la mise à part.
:::

:::recap kp=FIN-106.C1:van refs=K04,K09,P2 titre="Trois calculs avant que la lumière baisse"
:::

## Une richesse que l'on touche ce soir {#S3}

:::predire ref=K12 kp=FIN-106.C1:richesse confiance=oui titre="La moto et le mariage"
20 h 05. Bande-annonce. Gaspard chuchote un doute : cette « richesse », elle arrive dans des années. Lui veut une moto, ce soir. Inès garde tout pour le mariage de sa fille, dans un an. Un même projet peut-il plaire aux deux ?
--- apres ---
Un impatient et une patiente, et un seul vote ? Vérifions en remplissant leurs deux portefeuilles.
:::

:::estompe ref=K13 kp=FIN-106.C1:richesse montrer=1 parties=b,c,d titre="Deux portefeuilles, deux calendriers"
Imagine que les $100$ k€ sont à elle seule, puis à lui seul. La question est la même : que devient ce portefeuille **sans** le projet, et **avec** ?
--- etape but="Inès, sans projet, dans un an" ---
$100 \times 1{,}10 = 110$.
--- etape but="Gaspard, avec le projet, ce soir" ---
Il emprunte $132 / 1{,}10 = 120$. Le projet remboursera.
--- etape but="Ce que Gaspard y gagne, ce soir" ---
$120 - 100 = 20$.
--- etape but="Ce qu'Inès y gagne, dans un an" ---
$132 - 110 = 22$.
:::

:::carte ref=K14 kp=FIN-106.C1:richesse figure=deux-droites titre="Une droite qui se déplace"
Chaque point est un partage possible : tant ce soir, tant dans un an. Sans le projet, on vit sur la droite du bas. Avec, sur celle du haut. L'écart mesuré sur l'axe « ce soir », $20$, est la VAN. Et si l'on veut $60$ ce soir, que reste-t-il dans un an ?
--- apres ---
Quel que soit le point que tu aimais en bas, il en existe un en haut qui donne plus **aux deux dates**. Voilà pourquoi tout le monde lève la main.
:::

:::carte ref=K15 kp=FIN-106.C1:richesse lire=prop-richesse titre="La preuve, avec des lettres"
Deux nombres ne prouvent rien. Remplaçons-les par $I$, la mise, $F$, ce que le projet rend dans un an, et $k$, écrit en nombre : $0{,}10$ pour $10$ %. Une seule chose est supposée : la banque prête et rémunère l'argent **au même taux**.
--- apres ---
Un dirigeant n'a donc pas à demander à chacun s'il est pressé. Il cherche la VAN. Ensuite, chaque associé s'arrange avec la banque.
:::

:::piege ref=K16 kp=FIN-106.C1:richesse confiance=oui titre="La banque n'est pas si gentille"
Gaspard ouvre l'application de sa vraie banque. Elle rémunère ses économies à $5$ %. Pour la moto, elle lui prête à $15$ %.
--- apres ---
La preuve reposait sur une condition : **un seul taux** pour prêter et pour emprunter. Sans elle, deux associés sincères peuvent voter différemment. Cite-la dès que tu dis « la VAN met tout le monde d'accord ».
:::

## Le TRI, et quand lui faire confiance {#S4}

:::predire ref=K17 kp=FIN-106.C1:tri titre="Jusqu'où ça tient ?"
20 h 40. Gaspard revient à la charge. « $10$ % exigés, d'accord. Et si c'était $15$ ? $20$ ? À partir de quand on dit non ? » Pour une fois, c'est une très bonne question. Commence par un projet d'un an.
--- apres ---
Avec une seule recette, une division suffit. Avec trois, il faut chercher. Va voir jusqu'où tient le balcon.
:::

:::manipuler ref=K18 kp=FIN-106.C1:tri modele=secante lettre=r f="-200+105/(1+r/100)+105/(1+r/100)^2+105/(1+r/100)^3" a=10 a_min=0 a_max=40 a_pas=1 h=1 h_crans=1,5 x_min=0 x_max=45 y_min=-60 y_max=120 sans=derivee,formule masquer=taux nom_x="taux exigé en %" nom_y="VAN en k€" titre="Pousse le balcon jusqu'à la rupture"
La courbe est la VAN du balcon. Fais glisser $a$, le taux exigé : $f(a)$ est la VAN à ce taux, $f(a+h)$ la VAN un point plus loin. Cherche où elles n'ont plus le même signe.
--- apres ---
La VAN s'annule entre $26$ et $27$ %, à $26{,}7$ % précisément. Gaspard avait arrondi. Ce taux de rupture s'appelle le **taux de rendement interne**, ou TRI (*internal rate of return*). Le « taux d'accroissement » de la figure est la VAN perdue pour un point de taux en plus.
:::

:::estompe ref=K19 kp=FIN-106.C1:tri montrer=1 parties=b,c,d titre="Au tour du grand écran"
Trois recettes : pas de formule commode. On encadre, on essaie, on resserre, comme pour le rendement d'une obligation.
--- etape but="Encadrer" ---
$+11{,}1$ à $20$ %, $-63{,}0$ à $25$ % : le TRI est entre les deux.
--- etape but="Essayer 21 %" ---
$480 \times 2{,}0739 - 1\,000 = -4{,}5$.
--- etape but="Garder la bonne moitié" ---
Entre $20$ et $21$ %.
--- etape but="Resserrer au dixième" ---
À $20{,}7$ %, la VAN vaut $+0{,}1$. Le TRI du grand écran est $20{,}7$ %.
--- apres ---
Deuxième vote : $26{,}7$ % pour le balcon, $20{,}7$ pour l'écran. Le TRI choisit le **balcon**. Un partout. Gaspard se ressert du pop-corn.
:::

:::python kp=FIN-106.C1:tri titre="La machine vérifie le jury"
```python
def van(taux, flux):
    total = 0
    for t, f in enumerate(flux):
        total += f / (1 + taux) ** t
    return total

# une mise, puis des recettes
def tri(flux, bas, haut):
    while haut - bas > 0.0001:
        milieu = (bas + haut) / 2
        if van(milieu, flux) > 0:
            bas = milieu
        else:
            haut = milieu
    return bas

balcon = [-200, 105, 105, 105]
ecran = [-1000, 480, 480, 480]
print(round(100 * tri(balcon, 0, 1), 1))
print(round(100 * tri(ecran, 0, 1), 1))
# et à 0 % ?
print(van(0, balcon))
```
```sortie
26.7
20.7
115.0
```
--- apres ---
La dernière ligne est le total du ticket de Gaspard. Additionner sans actualiser, c'est exiger $0$ %.
:::

:::carte ref=K20 kp=FIN-106.C1:tri lire=prop-tri figure=tri-regle titre="Le feu vert, et sa condition"
Si l'argent sort **d'abord**, puis ne fait que rentrer, la VAN baisse quand le taux monte. Elle coupe zéro une fois au plus. Alors, pour un projet **pris seul**, un TRI supérieur à $k$ veut dire une VAN positive.
--- apres ---
Deux mots à ne pas perdre : « d'abord » et « pris seul ». Tout le reste de la soirée se joue sur ces deux mots.
:::

:::piege ref=K21 kp=FIN-106.C1:tri confiance=oui titre="Vingt pour cent, tout de suite"
Gaspard a trouvé comment remplir la caisse : vendre ce soir des cartes d'abonnement d'un an. L'argent arrive tout de suite. Les séances promises coûteront l'an prochain. Le tableur affiche un TRI de $20$ %.
--- apres ---
Recevoir d'abord, payer ensuite, c'est **emprunter**. Le TRI devient alors un prix : on le veut plus petit que $k$. Le feu vert et le feu rouge ont échangé leurs places.
:::

:::recap kp=FIN-106.C1:tri refs=K14,K17,P4 titre="Trois questions pendant l'entracte"
:::

## Deux tableurs, deux réponses {#S5}

:::predire ref=K22 kp=FIN-106.C1:tri-pieges confiance=oui titre="La voisine n'est pas d'accord"
Entracte. Cet été, Inès veut un chapiteau sur la place. En partant, il faudra tout remettre en état. Son tableur affiche un TRI de $10$ %. La directrice du cinéma voisin refait le calcul, avec les mêmes flux : $20$ %.
--- apres ---
Un tableur s'arrête au premier zéro qu'il rencontre, et cela dépend d'où il part. Il ne te prévient pas qu'il y en a un autre.
:::

:::manipuler ref=K23 kp=FIN-106.C1:tri-pieges modele=fonction famille=trinome a=-0.1 b=3 c=-20 x=0 x_min=0 x_max=30 x_pas=1 nom_x="taux exigé" nom_y="gain en fin de projet" unite_x=% unite_y=k€ sans=delta,sommet,formule masquer=racines nom_zero="VAN nulle à" titre="Le projet qui n'aime que le milieu"
La hauteur est le gain du chapiteau, compté à la fin de la deuxième année : VAN $\times (1+k)^2$. Même signe que la VAN. Promène le taux.
--- apres ---
Taux trop bas : la remise en état pèse lourd. Taux trop haut : c'est la recette qui fond. À $10$ % exigés, ce chapiteau ne crée exactement rien. Inès range les piquets.
:::

:::carte ref=K24 kp=FIN-106.C1:tri-pieges lire=prop-signes titre="Compte les retournements"
Avant de croire un TRI, écris les signes des flux dans l'ordre. Le chapiteau fait « moins, plus, moins » : **deux changements de signe**. Un projet a au plus autant de TRI que de changements. Un seul : tout va bien. Deux ou plus : reviens à la VAN.
:::

:::piege ref=K25 kp=FIN-106.C1:tri-pieges confiance=oui titre="Le tableur répond « erreur »"
Dernière lubie de l'été : une séance en plein air. Il faudra refaire la pelouse après. Gaspard demande le TRI, le tableur répond « erreur ». Il recommence. « Erreur. » « Il est cassé, ton tableur. »
--- apres ---
Deux changements de signe, et zéro TRI. « Le TRI dépasse-t-il $k$ ? » n'a plus aucun sens ici. La VAN, elle, a répondu.
:::

## Trois juges contre un {#S6}

:::predire ref=K26 kp=FIN-106.C1:delai-indice titre="Le juge pressé"
21 h 50. Le film repart. Gaspard change de méthode : « Moi, je veux revoir ma mise vite. » Il compte les années pour le balcon.
--- apres ---
C'est le **délai de récupération** (*payback*). Pour l'écran : $1\,000 / 480 \approx 2{,}1$ ans. Troisième vote : le balcon, de justesse.
:::

:::carte ref=K27 kp=FIN-106.C1:delai-indice lire=def-indice titre="Le juge du rapport"
L'**indice de profitabilité** divise la valeur actuelle des recettes par la mise. Au-dessus de $1$, la VAN est positive. Certains divisent la VAN elle-même par la mise : demande toujours laquelle des deux versions tu lis. Commence par le balcon.
--- apres ---
Quatrième vote : $1{,}31$ pour le balcon, $1{,}19$ pour l'écran. **Trois juges contre un.** La VAN est seule, et le film finit dans vingt minutes. Interrogeons les témoins.
:::

:::piege ref=K28 kp=FIN-106.C1:delai-indice confiance=oui titre="La pince contre l'arcade"
Premier témoin : le délai. Pour le même coin du hall, la machine à peluches revient, face à une borne d'arcade.
--- apres ---
Le délai oublie deux choses : le prix du temps, et tout ce qui arrive **après** la mise récupérée. Il mesure une attente, pas une richesse. Un juge de moins.
:::

:::manipuler ref=K29 kp=FIN-106.C1:exclusifs modele=fonction famille=affine m=-2 p=60 compare=affine compare_m=-10 compare_p=200 x=5 x_min=0 x_max=30 x_pas=0.5 nom_x="taux exigé" nom_y="gain dans un an" unite_x=% unite_y=k€ nom_a="projection" nom_b="festival" sans=racines,formule titre="Petite soirée ou grand festival ?"
Une seule salle libre. La hauteur est VAN $\times (1+k)$ : même signe et même classement que la VAN. Promène le taux.
--- apres ---
TRI de $30$ % pour la projection, de $20$ % pour le festival. Pourtant, sous $17{,}5$ %, le festival gagne. Un pourcentage ne dit pas **de quelle somme** il est le pourcentage.
:::

:::estompe ref=K30 kp=FIN-106.C1:exclusifs montrer=1 parties=b,c,d titre="Les huit cent mille euros de plus"
Inès pose sa lampe. « Prendre l'écran, c'est prendre le balcon **et** une rallonge. Jugeons la rallonge toute seule : on paie d'abord, on encaisse ensuite. »
--- etape but="Ce que l'on paie en plus" ---
$1\,000 - 200 = 800$.
--- etape but="Ce que l'on touche en plus" ---
$480 - 105 = 375$ par an.
--- etape but="La VAN de la rallonge" ---
$375 \times 2{,}487 - 800 = 132{,}6$, soit $133$ k€.
--- etape but="Son TRI" ---
$19{,}2$ %.
--- apres ---
Choisir le balcon, c'est laisser $133$ k€ sur la table. Et la rallonge rapporte $19{,}2$ % par an, quand on en exige $10$. Gaspard repose son pop-corn.
:::

:::carte ref=K31 kp=FIN-106.C1:exclusifs lire=prop-exclusifs figure=courbes-croisees titre="Le soir où Gaspard aura raison"
Le TRI de la rallonge est le **taux de croisement** : là, les deux VAN sont égales. Avant lui, l'écran est devant. Après, le balcon. Entre deux projets qui s'excluent, on compare des **VAN** au taux exigé, pas des taux entre eux.
--- apres ---
Gaspard ne s'était pas trompé dans ses calculs. Il répondait à une autre question : « lequel supporte le taux le plus haut ? »
:::

:::recap kp=FIN-106.C1:exclusifs refs=K24,K27,P6 titre="Trois questions avant le générique"
:::

## Comme en entretien {#S7}

:::carte ref=K32 kp=FIN-106.C1:exclusifs titre="À toi : cinquante pour cent, ou trente ?"
Lundi matin. Le recruteur n'a pas vu le film. « Deux affaires d'un an, une seule possible. Vous avez une minute. » Il lance le chronomètre.
:::

:::carte ref=K33 kp=FIN-106.C1:exclusifs titre="À toi : la question incomplète"
« Cette fois, même mise des deux côtés. La taille ne joue plus. Lequel prenez-vous ? » Il manque quelque chose à sa question. Beaucoup de candidats calculent sans le dire.
:::

:::piege ref=K34 kp=FIN-106.C1:tri-pieges confiance=oui titre="Quarante pour cent, on signe ?"
« Notre tableur donne $40$ %. On exige $8$. J'imagine que vous signez ? » Il sourit un peu trop. Regarde les flux avant le taux.
:::

:::carte ref=K35 kp=FIN-106.C1:delai-indice titre="À toi : cinq cents, pas un de plus"
« La banque ne suit plus. Trois bons projets, et un budget qui ne suffit pas pour tous. » C'est ici que le juge du rapport retrouve un métier.
:::

:::piege ref=K36 kp=FIN-106.C1:richesse confiance=oui titre="« Je veux mon argent ce soir »"
Dernière question. Le recruteur se lève, croise les bras et joue un actionnaire fâché. Tu as deux phrases pour le faire changer d'avis.
--- apres ---
Toute la soirée, les flux t'étaient offerts. Dans une vraie entreprise, personne ne te les tend : il faut les tirer d'un compte de résultat, d'un stock et d'un impôt. Maëlle, qui veut lancer un yaourt, t'attend au chapitre suivant.
:::
