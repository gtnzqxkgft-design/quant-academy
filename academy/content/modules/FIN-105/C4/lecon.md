## Dividende crédité {#S1}

:::presentation
Un matin, ton action a perdu $81{,}6$ %. Tu n'as rien fait, la société va bien, et presque rien n'a disparu. Un dividende, une division, une émission, un rachat : ces opérations déplacent de l'argent ou redécoupent des parts. Elles affolent les écrans. Ce chapitre t'apprend un seul geste, « fais le total », qui dit chaque fois ce que tu as vraiment gagné ou perdu.
:::

:::objectifs
- Dire ce qu'une action donne le droit de recevoir, de décider et de savoir.
- Savoir qui touche un dividende, et de combien le cours baisse ce matin-là.
- Calculer le cours théorique après une division, une augmentation de capital ou un rachat.
- Donner un prix à un droit de souscription, et ne pas le laisser mourir.
- Corriger un historique de cours avant d'en tirer une conclusion.
:::

Dans tout le chapitre, les impôts, les frais et le courtage sont ignorés, sauf si l'énoncé en parle. Un cours **théorique** est celui qu'on lirait s'il ne se passait rien d'autre. Le marché, lui, ajoute ses nouvelles.

:::definition id=def-droits titre="Ce que donne une action"
- **Recevoir** : une part du dividende quand il y en a un, et de ce qui reste si la société ferme, une fois les dettes payées.
- **Décider** : voter à l'assemblée, élire ceux qui surveillent la direction. Le nombre de voix par action dépend du pays et des statuts.
- **Savoir** : lire les comptes avant de voter.

La société possède ses biens et doit ses dettes. L'actionnaire ne possède que ses actions : au pire, elles tombent à $0$ €.
:::

Personne ne peut **exiger** un dividende. En France, l'assemblée vote le montant que la direction propose. Aux États-Unis, c'est le conseil d'administration, élu par les actionnaires, qui décide.

:::definition id=def-detachement titre="Le détachement"
Le **détachement** est le matin où l'action commence à s'échanger **sans** son dividende. Celui qui l'avait la veille au soir touche le dividende, même s'il vend aussitôt. L'argent arrive quelques jours plus tard. Les Anglais disent *ex-dividend date*.
:::

:::propriete id=prop-detachement titre="Le cours au détachement"
Si l'action clôture à $P$ et détache un dividende $D_0$, son cours théorique le lendemain matin est $P - D_0$.
:::

:::demonstration de=prop-detachement
**Idée.** Faire le total, la veille et le matin.

1. La veille, un actionnaire a une action, de valeur $P$.
2. Le matin, il a une action et une promesse de $D_0$ euros. Sans autre nouvelle, le total est le même.
3. L'action seule vaut donc $P - D_0$.
4. Si elle valait plus, il suffirait d'acheter la veille et de revendre le matin pour gagner sans risque : tout le monde le ferait, et le prix de la veille monterait.
:::

:::exemple titre="Une baisse qui cache une hausse"
Exemple fictif. Grifflon clôture à $41{,}50$ €, détache $1{,}50$ €, et ouvre à $40{,}80$ €. Bonne ou mauvaise nuit ?

--- solution ---

1. Cours théorique : $41{,}50 - 1{,}50 = 40$ €.
2. L'écran compare à la veille : $-1{,}69$ %.
3. Le marché, lui, a fait $\dfrac{40{,}80}{40} = 1{,}02$, soit $+2$ %. Bonne nuit.
:::

:::point id=P1 type=nombre reponse="2" unite="%"
Exemple fictif. Une action clôture à $26{,}80$ €. Le lendemain matin, elle détache un dividende de $0{,}80$ € et ouvre à $26{,}52$ €. Dividende mis à part, de combien a-t-elle varié, en % ? Écris le signe.
:::

## Votre action a été divisée {#S2}

:::definition id=def-division titre="Diviser, regrouper, distribuer"
- **Division** : chaque action en devient $k$. Le cours théorique est divisé par $k$. En anglais, *stock split*.
- **Regroupement** : l'inverse, plusieurs actions en deviennent une seule.
- **Actions gratuites** : une nouvelle pour $n$ anciennes. Elles étaient $n$, elles sont $n + 1$ à se partager la même valeur.
:::

Aucun euro n'entre, aucun ne sort. La valeur de la société, son bénéfice, la part et les voix de chacun ne bougent pas. Seul ce qui se compte **par action** change.

:::exemple titre="Une gratuite pour cinq"
Exemple fictif. Tu as $60$ actions à $54$ €. La société en offre une pour cinq. Que possèdes-tu ensuite ?

--- solution ---

1. Actions : $60 + 12 = 72$.
2. Valeur totale, inchangée : $60 \times 54 = 3\,240$ €. Cours théorique : $\dfrac{3\,240}{72} = 45$ €.
3. Le cours baisse d'un **sixième**, pas d'un cinquième : dans chaque groupe de six, une seule est gratuite.
:::

:::attention
Une action à $20$ € n'est pas « moins chère » qu'une action à $80$ €. Le prix d'une société, c'est son cours **fois** son nombre d'actions.
:::

:::point id=P2 type=nombre reponse="33" unite="€"
Exemple fictif. Une action cote $44$ €. La société distribue une action gratuite pour trois possédées. Quel est le cours théorique ensuite, en € ?
:::

## Vous avez reçu 100 droits {#S3}

Quand une société a besoin d'argent, elle peut créer des actions et les vendre. C'est une **augmentation de capital**.

:::definition id=def-augmentation titre="Le cours après une émission"
$Q$ actions anciennes au cours $P$. $m$ nouvelles vendues au **prix d'émission** $E$. Cours théorique après l'opération :

$$P' = \dfrac{QP + mE}{Q + m}$$

C'est une moyenne où chaque prix compte autant de fois qu'il y a d'actions.
:::

Si $E = P$, alors $P' = P$ : ce n'est pas l'émission qui fait baisser le cours, c'est le rabais. Mais qui n'achète pas voit sa part des votes diminuer dans tous les cas : c'est la **dilution**.

:::exemple titre="Une nouvelle pour quatre anciennes"
Exemple fictif. Grifflon cote $30$ € et crée une action à $20$ € pour quatre anciennes. Où va le cours ?

--- solution ---

1. Le panier : $4 \times 30 + 20 = 140$ €.
2. Cinq actions se le partagent : $\dfrac{140}{5} = 28$ €. Ni $20$, ni $25$.
3. À l'échelle de la société : $\dfrac{300 + 50}{10 + 2{,}5} = 28$ €. Même résultat.
:::

:::definition id=def-droit titre="Le droit de souscription"
Chaque action ancienne reçoit un **droit**. Il faut $\dfrac{Q}{m}$ droits pour acheter une action nouvelle au prix $E$. Un droit se vend en bourse pendant la période de souscription. Dans ce chapitre, un droit oublié ne vaut plus rien à la fin ; dans certains pays, la société vend pour toi les droits que tu n'as pas utilisés.
:::

:::propriete id=prop-droit titre="Ce que vaut un droit"
La valeur théorique d'un droit est $P - P' = \dfrac{m \times (P' - E)}{Q}$.
:::

:::demonstration de=prop-droit
**Idée.** Le panier, regardé des deux côtés.

1. Le panier : $(Q + m) \times P' = QP + mE$.
2. On range les anciennes d'un côté, les nouvelles de l'autre : $Q \times (P - P') = m \times (P' - E)$. Ce que perdent les anciennes est exactement ce que gagnent les nouvelles.
3. On divise par $Q$ : $P - P' = \dfrac{m \times (P' - E)}{Q}$.
4. À gauche, la baisse que le droit doit réparer. À droite, ce qu'un droit fait économiser à l'acheteur. Les deux prix sont le même.
:::

Avec $100$ actions Grifflon : acheter les nouvelles laisse $3\,000$ €, vendre ses droits aussi. Ne rien faire laisse $2\,800$ €. L'opération est neutre ; l'oubli ne l'est pas.

:::point id=P3 type=nombre reponse="47" unite="€"
Exemple fictif. Une action cote $49$ €. La société crée une action nouvelle à $35$ € pour six anciennes. Quel est le cours théorique après l'opération, en € ?
:::

:::point id=P4 type=nombre reponse="4" unite="€"
Exemple fictif. Une action cote $35$ €. La société crée deux actions nouvelles pour trois anciennes, à $25$ € l'une. Chaque ancienne reçoit un droit. Combien vaut un droit, en théorie, en € ?
:::

## La société rachète ses actions {#S4}

:::definition id=def-rachat titre="Le rachat d'actions"
La société achète ses propres actions avec sa caisse, puis les annule. Si elle en rachète $m$ au prix $E$, il reste $QP - mE$ de valeur pour $Q - m$ actions. En anglais, *buyback*.
:::

Au cours du jour, le cours théorique ne bouge pas : la caisse et le nombre d'actions diminuent dans la même proportion. Le **bénéfice par action** monte, parce que le même bénéfice se partage entre moins d'actions. Ce n'est pas un enrichissement : derrière chaque action, il y a moins d'argent en caisse.

:::exemple titre="Payer trop cher"
Exemple fictif. $11$ M d'actions à $40$ €. La société en rachète $1$ M à $50$ €. Qui gagne ?

--- solution ---

1. Reste : $440 - 50 = 390$ M€, pour $10$ M d'actions, soit $39$ €.
2. Les restants perdent $1$ € sur $10$ M d'actions : $10$ M€.
3. Le vendeur a reçu $10$ € de trop sur $1$ M d'actions : $10$ M€. La valeur a changé de mains.
:::

:::point id=P5 type=nombre reponse="28" unite="€"
Exemple fictif. Une société a $8$ M d'actions à $30$ €. Elle en rachète $2$ M à $36$ € et les annule. Quel est le cours théorique ensuite, en € ?
:::

## Le graphique a changé pendant la nuit {#S5}

:::definition id=def-ajustement titre="Le cours ajusté"
On multiplie tous les cours d'**avant** l'opération par un coefficient.

- Division en $k$ : $\dfrac{1}{k}$.
- Dividende $D_0$, après une clôture à $P$ : $\dfrac{P - D_0}{P}$.

Plusieurs opérations : on multiplie les coefficients. Les cours d'aujourd'hui ne changent pas.
:::

Pourquoi multiplier, et non retirer des euros ? Parce qu'une multiplication laisse intactes toutes les variations en % du passé. C'est de ces variations que l'on tire un rendement ou un risque.

:::exemple titre="Un dividende de trois euros"
Exemple fictif. Une action clôture à $120$ €, détache $3$ €, et finit le lendemain à $114{,}66$ €. Quelle est sa vraie variation ?

--- solution ---

1. Coefficient : $\dfrac{117}{120} = 0{,}975$.
2. Veille ajustée : $120 \times 0{,}975 = 117$ €.
3. $\dfrac{114{,}66}{117} = 0{,}98$ : $-2$ %. Le cours brut disait $-4{,}45$ %.
:::

:::python
```python
cours = [78.0, 80.0, 20.6, 20.8]   # une action en devient quatre avant la troisième séance
coefficient = [0.25, 0.25, 1, 1]
ajuste = [c * k for c, k in zip(cours, coefficient)]
for avant, apres in zip(ajuste, ajuste[1:]):
    print(f"{100 * (apres / avant - 1):+.2f} %")
```

```sortie
+2.56 %
+3.00 %
+0.97 %
```
:::

:::finance faits="sp500_var_2025_pct,spy_var_2025_pct"
En 2025, l'indice S&P 500 a gagné 16,39 %, et le cours ajusté de SPY, un fonds qui le copie, 17,72 %. Les deux sont en dollars. La copie n'a pas battu l'original : l'indice suit les cours seuls, le cours ajusté compte aussi les dividendes. Ces chiffres décrivent le passé, pas l'avenir.
:::

:::point id=P6 type=nombre reponse="49" unite="€"
Exemple fictif. Une action clôture à $75$ €, puis détache un dividende de $1{,}50$ €. Il y a deux ans, elle cotait $50$ €. Que vaut cet ancien cours, une fois ajusté du dividende, en € ?
:::

## Comme en entretien {#S6}

Devant n'importe quelle opération, la même phrase : « nombre d'actions fois cours, plus l'argent reçu, moins l'argent versé ». Le total de la veille est celui du matin. L'écart qui reste, c'est le marché.

:::exemple titre="Moins 81,6 % au réveil"
Exemple fictif. $100$ actions Grifflon à $62$ €. Dans la nuit : dividende de $2$ € détaché, puis division en cinq. Ce matin : $11{,}40$ €. Combien as-tu perdu ?

--- solution ---

1. **Comment y penser.** Hier, $6\,200$ €. Ce matin, $500 \times 11{,}40 + 200 = 5\,900$ €.
2. Contrôle : cours théorique $\dfrac{62 - 2}{5} = 12$ €. Il manque $0{,}60$ € sur $500$ actions, soit $300$ €.
3. **À voix haute.** « De soixante-deux à douze, ce sont les opérations. De douze à onze quarante, c'est le marché. J'ai perdu trois cents euros. »
:::

:::exemple titre="Des actions nouvelles sans sortir un euro"
Exemple fictif. $140$ actions à $30$ €. Une nouvelle à $20$ € contre quatre droits ; un droit vaut $2$ €. Combien de droits vendre pour payer les nouvelles avec le reste ?

--- solution ---

1. **Comment y penser.** Une nouvelle coûte quatre droits à remettre, et vingt euros, soit dix droits à vendre : quatorze en tout.
2. $\dfrac{140}{14} = 10$ nouvelles. On vend $100$ droits, on en utilise $40$.
3. **À voix haute.** « J'arrive à cent cinquante actions à vingt-huit euros : quatre mille deux cents euros, comme avant. »
:::

:::exemple titre="Une émission réservée"
Exemple fictif. $10$ M d'actions à $30$ €. $2{,}5$ M de nouvelles à $20$ €, réservées à un seul investisseur, sans droits pour les autres. Qui paie ?

--- solution ---

1. **Comment y penser.** Cours théorique : $28$ €. Les anciens perdent $2$ € sur $10$ M d'actions : $20$ M€.
2. L'investisseur gagne $8$ € sur $2{,}5$ M d'actions : $20$ M€.
3. **À voix haute.** « Son gain est exactement leur perte. Je demanderais ce qu'il apporte d'autre que son argent. »
:::

:::resume
- Une action permet de recevoir, de décider, de savoir. Elle ne permet pas de se servir, ni d'exiger un dividende.
- Détachement : $P - D_0$. Qui avait l'action la veille au soir touche l'argent.
- Division, regroupement, actions gratuites : le total ne bouge pas.
- Émission : $P' = \dfrac{QP + mE}{Q + m}$. Un droit vaut $P - P'$ ; oublié, il est perdu.
- Rachat : $\dfrac{QP - mE}{Q - m}$. Au juste prix, le cours tient ; trop cher, les restants paient.
- Ajuster : multiplier le passé par $\dfrac{1}{k}$ ou $\dfrac{P - D_0}{P}$.
- Erreurs fréquentes : prendre une division pour une perte, oublier les quantités dans une moyenne, confondre bénéfice par action et richesse.
:::

:::references
- [openstax-finance] couvre : les droits de l'actionnaire, les dividendes et les divisions d'actions, en anglais.
- [bkm-investments] couvre : le détachement, les cours ajustés et les indices sans dividendes, en anglais.
- [mit-15-401] couvre : les actions et leurs dividendes, cours gratuit en anglais.
:::
