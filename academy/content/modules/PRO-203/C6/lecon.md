## 95 % de quoi ? {#S1}

:::presentation
Un capteur vient de sonner, et son vendeur jure qu'il est « fiable à 95 % ». Pourtant, cinq fois sur six, il n'y aura rien au fond du trou. Ce chapitre montre comment un appareil honnête peut avoir si souvent tort, comment décider quand même, et comment régler le bouton qui fait sonner. Tu sauras le faire sans formule compliquée : en comptant des cas, puis en comparant des prix.
:::

:::objectifs
- Ranger une alarme ou un silence dans l'une des quatre cases.
- Calculer la part d'alarmes justes en comptant des cas.
- Trouver la chance à partir de laquelle il faut agir.
- Choisir un réglage selon le coût de chaque erreur.
:::

Le réseau d'eau, le vendeur, la banque et tous leurs chiffres sont des exemples fictifs. Voici le fil. Cette nuit, un capteur écoute les $10\,000$ vannes d'un réseau. Une vanne sur cent fuit. Le capteur signale $95$ % des fuites, mais il sonne aussi pour $5$ % des vannes saines.

:::definition id=def-quatre-cas titre="Les quatre cases"
Un appareil qui surveille peut sonner ou se taire. Le problème peut exister ou non. Cela fait quatre cases :

- **alarme juste** : il sonne, et le problème existe ;
- **fausse alarme** : il sonne, et il n'y a rien ;
- **manqué** : il se tait, alors que le problème existe ;
- **silence juste** : il se tait, et il n'y a rien.

Deux cases sont des erreurs : la fausse alarme et le manqué.
:::

:::exemple titre="Une nuit sur dix mille vannes"
Remplir les quatre cases du réseau.

--- solution ---
1. Vannes qui fuient : $10\,000 \times 0{,}01 = 100$. Vannes saines : $9\,900$.
2. Alarmes justes : $100 \times 0{,}95 = 95$. Manqués : $5$.
3. Fausses alarmes : $9\,900 \times 0{,}05 = 495$. Silences justes : $9\,405$.
4. Total : $95 + 5 + 495 + 9\,405 = 10\,000$. Le compte y est.
:::

:::attention
« Avoir souvent raison » ne prouve rien quand le problème est rare. Un boîtier vide, qui ne sonne jamais, a raison devant les $9\,900$ vannes saines : $99$ fois sur $100$. Notre capteur n'a raison que $95$ fois sur $100$. Le boîtier vide ne trouve pourtant aucune fuite.
:::

Le silence renseigne aussi. $9\,410$ vannes se sont tues, dont $5$ qui fuient. Une vanne silencieuse n'a donc plus qu'une chance sur $1\,900$ environ de fuir, au lieu d'une sur $100$.

:::point id=P1 type=nombre reponse="195" unite="alarmes"
Un capteur écoute $3\,000$ vannes, dont $60$ fuient. Il signale $80$ % des fuites et sonne pour $5$ % des vannes saines. Combien d'alarmes en tout ?
:::

## Fouiller, ou attendre ? {#S2}

:::definition id=def-deux-parts titre="Part détectée et part d'alarmes justes"
- La **part détectée** : alarmes justes ÷ vrais cas.
- La **part d'alarmes justes** : alarmes justes ÷ toutes les alarmes.

Le numérateur est le même. Le total change, et tout change avec lui.

Dans les livres, une alarme juste s'appelle un « vrai positif », la part détectée la « sensibilité », et la part des cas sains qui restent silencieux la « spécificité ».
:::

:::propriete id=prop-part-juste titre="La part d'alarmes justes"
Un problème touche une part $f$ des cas. L'appareil sonne pour une part $d$ des vrais cas et pour une part $e$ des cas sains. Alors :
$$\text{part juste} = \frac{f \times d}{f \times d + (1 - f) \times e}.$$
:::

:::demonstration de=prop-part-juste
**Idée.** On compte des cas au lieu de manipuler des probabilités. Prenons le réseau : $f = 0{,}01$, $d = 0{,}95$, $e = 0{,}05$, sur $10\,000$ vannes.

1. $10\,000 \times f = 100$ vannes fuient ; $10\,000 \times (1 - f) = 9\,900$ sont saines.
2. Alarmes justes : $100 \times d = 95$.
3. Fausses alarmes : $9\,900 \times e = 495$.
4. Part d'alarmes justes : $\dfrac{95}{95 + 495} = \dfrac{95}{590} \approx 16{,}1$ %.
5. Avec des lettres, chaque nombre de vannes contient le facteur $10\,000$. Il se simplifie en haut et en bas : il reste la formule.
:::

Il n'est pas nécessaire de retenir la formule. Compter sur $10\,000$ cas donne le même résultat, et se raconte à voix haute.

:::propriete id=prop-seuil-agir titre="Le seuil d'action"
Agir coûte $c$ à chaque alarme. Ignorer un vrai problème coûte $g$. En moyenne, agir coûte moins cher dès que la part d'alarmes justes dépasse $\dfrac{c}{g}$.
:::

:::demonstration de=prop-seuil-agir
**Idée.** On compare deux totaux sur cent alarmes, dont $k$ sont justes.

1. Agir à chaque fois coûte $100 \times c$.
2. Ne jamais agir coûte $k \times g$.
3. Agir est moins cher quand $100 \times c < k \times g$, donc quand $\dfrac{k}{100} > \dfrac{c}{g}$.
:::

:::exemple titre="La pelleteuse"
Creuser coûte $2\,000$ €, réparation comprise. Laisser une fuite jusqu'au prochain contrôle coûte $8\,000$ €. Une alarme sur six est juste. Faut-il creuser ?

--- solution ---
1. Seuil d'action : $\dfrac{2\,000}{8\,000} = 25$ %.
2. Part d'alarmes justes : $16{,}1$ %, en dessous du seuil.
3. On ne creuse pas : attendre coûte en moyenne $0{,}161 \times 8\,000 \approx 1\,290$ € par alarme, moins que $2\,000$ €.
:::

:::attention
Le seuil d'action n'est pas $50$ %. Il vaudrait $50$ % seulement si ignorer un problème coûtait le double d'une intervention. Plus l'erreur ignorée est grave, plus le seuil descend.
:::

:::finance sans_donnees="Montants fictifs, choisis pour que le calcul se fasse de tête."
Une banque accorde des petits prêts. Un client qui rembourse lui rapporte $300$ €, un client qui ne rembourse pas lui coûte $6\,000$ €. Accepter rapporte tant que la part $p$ de mauvais clients vérifie $300(1 - p) > 6\,000p$, donc $p < \dfrac{300}{6\,300} \approx 4{,}8$ %. La banque refuse donc des clients qui auraient remboursé $95$ fois sur $100$.
:::

:::point id=P2 type=nombre reponse="22.5" unite="%" tolerance="0.06"
Une nuit, un capteur a sonné $320$ fois. $72$ alarmes étaient justes. Le réseau comptait $90$ fuites. Quelle est la part d'alarmes justes, en % ?
:::

:::point id=P3 type=nombre reponse="7" unite="%"
Vérifier une alarme coûte $350$ €. Ignorer un vrai incident coûte $5\,000$ €. À partir de quelle part d'alarmes justes faut-il vérifier, en % ?
:::

## Plus c'est rare, plus elle ment {#S3}

:::propriete id=prop-rarete titre="Le même appareil, ailleurs"
Quand un problème devient plus rare, la part d'alarmes justes baisse, même si l'appareil ne change pas. Une alarme est aussi souvent juste que fausse quand les vrais cas qui sonnent sont aussi nombreux que les cas sains qui sonnent :
$$f \times d = (1 - f) \times e.$$
:::

Avec notre capteur, sur $10\,000$ vannes :

- $0{,}1$ % de fuites : $9{,}5$ alarmes justes en moyenne, $499{,}5$ fausses, soit $1{,}9$ % de justes ;
- $1$ % : $95$ et $495$, soit $16{,}1$ % ;
- $5$ % : $475$ et $475$, soit $50$ % ;
- $20$ % : $1\,900$ et $400$, soit $82{,}6$ %.

Les fausses alarmes changent peu d'une ligne à l'autre, car les vannes saines restent très nombreuses. Ce sont les alarmes justes qui font la différence.

:::attention
La part d'alarmes justes n'est pas une qualité de l'appareil. C'est une qualité de l'appareil **là où il est posé**. Un vendeur qui la mesure sur un banc d'essai, avec autant de vannes percées que de vannes saines, trouve $95$ %. Il n'a pas menti ; son banc ne ressemble pas à ton réseau.
:::

:::exemple titre="Améliorer une alarme sans y toucher"
Le réseau a deux quartiers : $1\,000$ vannes anciennes, dont $50$ fuient, et $9\,000$ vannes récentes, dont $50$ fuient aussi. On n'a de quoi écouter que $1\,000$ vannes. Où aller ?

--- solution ---
1. Quartier ancien : $50 \times 0{,}95 = 47{,}5$ alarmes justes en moyenne, et $950 \times 0{,}05 = 47{,}5$ fausses. Une alarme sur deux est juste.
2. Quartier récent, $1\,000$ vannes au hasard : environ $5{,}6$ fuites, donc $5{,}3$ alarmes justes, et $49{,}7$ fausses. Une alarme sur dix est juste.
3. On écoute d'abord le quartier ancien.
:::

:::point id=P4 type=nombre reponse="37.0" unite="%" tolerance="0.06"
Un capteur signale $95$ % des fuites et sonne pour $5$ % des vannes saines. Dans une vallée de $10\,000$ vannes, $3$ % fuient. Quelle part de ses alarmes est juste, en %, au dixième ?
:::

## Un seul bouton {#S4}

Le capteur mesure un bruit, en décibels (dB). Le bruit des vannes saines suit une loi normale de moyenne $m = 40$ et d'écart-type $\sigma = 6$. Celui des fuites suit une loi normale de moyenne $m = 60$ et de même écart-type. Rappel : dans une cloche, environ $68$ % des valeurs sont à moins d'un écart-type de la moyenne, et $95$ % à moins de deux.

:::definition id=def-reglage titre="Le seuil, et ses deux erreurs"
Le **seuil** est la valeur à partir de laquelle l'appareil sonne.

- Les fausses alarmes sont les vannes **saines** à droite du seuil.
- Les manqués sont les **fuites** à gauche du seuil.

Monter le seuil réduit les fausses alarmes et augmente les manqués. Le descendre fait l'inverse.
:::

`LOI.NORMALE.N(seuil;moyenne;écart-type;VRAI)` donne la part des valeurs **sous** le seuil. Pour les manqués, on la lit telle quelle. Pour les fausses alarmes, on prend le reste : $1$ moins cette part.

:::exemple titre="Le réglage du vendeur"
Seuil à $50$ dB, $9\,900$ vannes saines, $100$ fuites. Combien d'erreurs de chaque sorte ?

--- solution ---
1. `=1-LOI.NORMALE.N(50;40;6;VRAI)` donne $0{,}0478$ : $9\,900 \times 0{,}0478 \approx 473$ fausses alarmes.
2. `=LOI.NORMALE.N(50;60;6;VRAI)` donne $0{,}0478$ : $100 \times 0{,}0478 \approx 5$ manqués.
3. Le « $95$ % » et le « $5$ % » du vendeur sont ces nombres, arrondis.
:::

:::attention
Les deux cloches ont la même taille sur le dessin, car elles montrent des **parts**. En nombre de vannes, la cloche des vannes saines serait $99$ fois plus grande. C'est pour cela que deux erreurs de même part donnent $473$ fausses alarmes et $5$ manqués.
:::

Un bouton déplace les erreurs, il ne les supprime pas. Pour réduire les deux à la fois, il faut un meilleur micro, qui sépare davantage les cloches, ou une deuxième vérification.

:::point id=P5 type=nombre reponse="1571" unite="vannes" tolerance="2"
Le seuil est réglé sur $46$ dB. `LOI.NORMALE.N(46;40;6;VRAI)` donne $0{,}8413$. Combien des $9\,900$ vannes saines sonnent, environ ?
:::

## Le prix de chaque erreur {#S5}

:::definition id=def-cout-reglage titre="Le coût d'un réglage"
Le **coût** d'un réglage est la somme de deux produits :

- fausses alarmes × prix d'une vérification ;
- manqués × prix d'un manqué.

Le bon réglage est celui dont le coût est le plus petit. Il dépend des deux prix, pas seulement de l'appareil.
:::

Une fuite trouvée coûte $2\,000$ €, une fuite manquée $8\,000$ €. Le **prix d'un manqué** est ce qu'il coûte de plus : $6\,000$ €. Simplification : aller écouter les vraies alarmes coûte aussi, mais il y en a moins de cent, et leur nombre change peu. On laisse cette somme de côté pour comparer.

Pour le réseau, si une écoute à pied coûte $120$ € et un manqué $6\,000$ € :

- $48$ dB : $903$ fausses alarmes et $2$ manqués, soit $120\,360$ € ;
- $50$ dB : $473$ et $5$, soit $86\,760$ € ;
- $52$ dB : $225$ et $9$, soit $81\,000$ € ;
- $54$ dB : $97$ et $16$, soit $107\,640$ € ;
- $56$ dB : $38$ et $25$, soit $154\,560$ €.

:::exemple titre="Sous l'hôpital"
Mêmes vannes, mais un manqué coûterait $40\,000$ €. Faut-il garder le réglage du vendeur, $50$ dB, ou descendre à $48$ ?

--- solution ---
1. Descendre ajoute $903 - 473 = 430$ fausses alarmes, soit $430 \times 120 = 51\,600$ €.
2. Descendre évite $5 - 2 = 3$ manqués, soit $3 \times 40\,000 = 120\,000$ €.
3. On gagne plus que l'on ne perd : on descend à $48$ dB. L'appareil sonnera presque deux fois plus, et c'est voulu.
:::

:::attention
Le réglage qui fait le moins d'erreurs **en nombre** n'est pas le moins cher. À $58$ dB, le capteur ne se trompe que $50$ fois. Mais $37$ de ces erreurs sont des fuites ratées : $223\,560$ € en tout, presque trois fois plus qu'à $52$ dB.
:::

:::point id=P6 type=nombre reponse="69000" unite="€"
Un réglage donne $180$ fausses alarmes et $7$ manqués. Vérifier coûte $150$ €, un manqué coûte $6\,000$ €. Combien coûtent ces erreurs, en € ?
:::

## Comme en entretien {#S6}

Quand on te vante un appareil ou un modèle qui « a raison » $95$ fois sur $100$, pose quatre questions, dans cet ordre. $95$ % de quoi ? Quelle est la fréquence du problème, chez moi ? Combien coûte chacune des deux erreurs ? Combien d'alarmes mon équipe peut-elle vérifier ?

:::exemple titre="Trois heures du matin, la réponse"
Le capteur du début vient de sonner. On peut creuser pour $2\,000$ €, attendre, ou envoyer quelqu'un écouter à pied pour $120$ €. Que faire ?

--- solution ---
1. Une alarme sur six est juste. Creuser demande $25$ % : non.
2. Écouter à pied coûte $120$ €, pour $16{,}1$ % de chances d'économiser $6\,000$ €, soit environ $970$ € en moyenne : oui, largement.
3. Sur la nuit : $590 \times 120 = 70\,800$ € d'écoute, pour $95 \times 6\,000 = 570\,000$ € économisés, réparations payées.
:::

:::attention
Une alarme trop bavarde finit ignorée, puis débranchée. Régler l'appareil sur ce que l'équipe peut vérifier fait partie du métier.
:::

:::resume
- Quatre cases : alarme juste, fausse alarme, manqué, silence juste.
- Part d'alarmes justes : alarmes justes ÷ **toutes** les alarmes. On compte sur $10\,000$ cas.
- On agit quand cette part dépasse : prix pour agir ÷ prix d'un problème ignoré.
- Le même appareil a plus souvent tort là où le problème est plus rare.
- Un seuil déplace les erreurs : moins de fausses alarmes, plus de manqués.
- Le bon réglage dépend du prix de chaque erreur, pas de leur nombre.
:::

:::references
- [mit-15-060] couvre : la modélisation d'une décision de gestion à partir de données (en anglais).
:::
