## Multiplier à chaque étape {#S1}

:::presentation
Un capital qui rapporte, une dette qui gonfle, un fonds qui prélève ses frais, un signal dont l'importance s'efface : à chaque étape, on multiplie par le même nombre. Ce chapitre répond à la question suivante : que devient une quantité qui se multiplie, encore et encore ? Tu connais déjà les puissances. Tu vas t'en servir comme un quant : compter les étapes sans te tromper, additionner une suite entière de paiements, donner un prix à une promesse d'argent, convertir un taux d'une durée à une autre, puis rencontrer le nombre $e$, qui apparaît quand les intérêts travaillent sans arrêt.
:::

:::objectifs
- Écrire $u_n = u_0 q^n$, et retrouver la raison ou le départ à partir de deux relevés.
- Additionner les termes d'une suite géométrique, et savoir d'où vient la formule.
- Donner un prix à une suite de paiements, même infinie.
- Calculer avec $a^x$ pour tout exposant, et convertir un taux d'une durée à une autre.
- Calculer avec $e^{rt}$ et estimer de tête une puissance comme $1{,}01^{365}$.
:::

Les chiffres de l'inflation viennent de l'Insee, la distance de la Terre à la Lune de la NASA. Les placements, prêts, fonds, contrats et modèles sont des exemples fictifs.

Une publicité promet « seulement $1$ % par jour ». Chaque jour multiplie la somme par $1{,}01$ : au bout d'un an, par $1{,}01^{365} \approx 37{,}8$. En deux ans, $1\,000$ € deviendraient $1{,}43$ million. Personne ne tient un tel rythme : cette promesse est un signal d'arnaque. À l'inverse, perdre $1$ % par jour ne laisse que $0{,}99^{365} \approx 0{,}026$, soit $2{,}6$ % du capital.

:::definition id=def-geometrique titre="Suite géométrique"
Une suite de nombres $u_0, u_1, u_2, \dots$ est **géométrique** quand on passe d'un terme au suivant en multipliant toujours par le même nombre $q$, appelé la **raison** : $u_{n+1} = q \times u_n$. Quand une quantité varie de $t$ % à chaque étape, $q = 1 + \dfrac{t}{100}$ : une hausse de $5$ % donne $q = 1{,}05$, une baisse de $15$ % donne $q = 0{,}85$.
:::

:::propriete id=prop-terme-general titre="Terme général"
Si $(u_n)$ est géométrique de raison $q$, alors $u_n = u_0 \times q^n$. Plus généralement, entre deux rangs $m$ et $n$, il y a $n - m$ multiplications : $u_n = u_m \times q^{n-m}$.
:::

:::demonstration de=prop-terme-general
**Idée.** Compter les multiplications.

1. $u_1 = q\,u_0$, puis $u_2 = q\,u_1 = q^2 u_0$ : chaque étape ajoute un facteur $q$.
2. De $u_0$ à $u_n$, il y a $n$ étapes, donc $n$ facteurs : $u_n = u_0 \times q^n$.
3. De $u_m$ à $u_n$, il reste $n - m$ étapes, donc $u_n = u_m \times q^{n-m}$.
:::

:::exemple titre="Ce que coûtent 2 % de frais par an"
Un fonds fictif prélève $2$ % par an. Sans aucun gain, que reste-t-il de $10\,000$ € après $30$ ans ?

--- solution ---

1. Retirer $2$ %, c'est garder $98$ % : $q = 0{,}98$.
2. $u_{30} = 10\,000 \times 0{,}98^{30} \approx 5\,455$ €.
3. Le fonds a pris environ $45$ % du départ, et non $60$ % : chaque année, les $2$ % portent sur une somme plus petite.
:::

:::exemple titre="Deux relevés suffisent"
Une application fictive compte $1\,800$ utilisateurs au bout de $2$ mois et $6\,075$ au bout de $5$ mois, avec le même facteur chaque mois. Combien en avait-elle au départ ?

--- solution ---

1. De $2$ à $5$ mois, trois multiplications : $q^3 = \dfrac{6\,075}{1\,800} = 3{,}375$.
2. $q = 3{,}375^{1/3} = 1{,}5$ : le nombre d'utilisateurs augmente de moitié chaque mois.
3. $u_0 = \dfrac{1\,800}{1{,}5^2} = 800$.
:::

:::attention
Compte les hausses, pas les relevés. Entre huit relevés annuels, il y a sept hausses. Et la raison n'est pas le taux : pour $+5$ %, on multiplie par $1{,}05$, pas par $0{,}05$.
:::

:::point id=P1 type=nombre reponse="4"
Une suite géométrique a tous ses termes positifs. On sait que $u_1 = 12$ et $u_3 = 108$. Que vaut $u_0$ ?
:::

## Additionner les étapes {#S2}

Au casino, un joueur double sa mise après chaque perte : $1$ €, $2$ €, $4$ €… Après dix pertes, il a perdu $1\,023$ €, un euro de moins que sa mise suivante. Au onzième coup, il risque donc $1\,024$ € pour finir avec $1$ € de gain. Ce « un de moins » vient d'une formule générale.

:::propriete id=prop-somme titre="Somme de termes consécutifs"
Pour $q \neq 1$, la somme des $n$ premières puissances de $q$, de l'exposant $0$ à l'exposant $n - 1$, vaut
$$1 + q + q^2 + \dots + q^{n-1} = \dfrac{q^n - 1}{q - 1} = \dfrac{1 - q^n}{1 - q}.$$
Si la suite commence par $u_0$, on multiplie cette somme par $u_0$. Dans la formule, l'exposant $n$ est le **nombre de termes**.
:::

:::demonstration de=prop-somme
**Idée.** Décaler la somme d'un cran, puis soustraire : presque tout s'efface.

1. On pose $S = 1 + q + q^2 + \dots + q^{n-1}$. En multipliant chaque terme par $q$ : $qS = q + q^2 + \dots + q^{n-1} + q^n$.
2. On soustrait. Les termes de $q$ à $q^{n-1}$ sont dans les deux sommes et s'annulent : $qS - S = q^n - 1$.
3. Donc $(q - 1)S = q^n - 1$. Comme $q \neq 1$, on divise par $q - 1$.
:::

:::exemple titre="Des réserves pour 50 ans, vraiment ?"
Une mine fictive a $50\,000$ tonnes de réserves et en extrait $1\,000$ cette année. L'extraction augmente de $5$ % par an. Les réserves tiennent-elles plus de $26$ ans ?

--- solution ---

1. Les extractions annuelles sont $1\,000$, $1\,000 \times 1{,}05$, $1\,000 \times 1{,}05^2$, et ainsi de suite. La vingt-sixième vaut $1\,000 \times 1{,}05^{25}$.
2. Total des $26$ années : $1\,000 \times \dfrac{1{,}05^{26} - 1}{0{,}05} \approx 51\,100$ tonnes.
3. C'est plus que les réserves. Avec $25$ années, on n'arrive qu'à $47\,700$ tonnes environ. La mine est donc vide pendant la vingt-sixième année, et non au bout de $50$ ans.
:::

Le même calcul donne un prix à une suite de paiements. Recevoir $500$ € dans un an vaut moins que les recevoir aujourd'hui : au taux de $5$ %, il suffit de placer $\dfrac{500}{1{,}05} \approx 476$ €. Ce nombre s'appelle la **valeur actuelle** du paiement.

:::exemple titre="Le prix de quatre paiements"
Un contrat fictif verse $500$ € dans un an, puis dans deux, trois et quatre ans. Le taux est de $5$ % par an. Combien vaut-il aujourd'hui ?

--- solution ---

1. Chaque paiement est divisé par $1{,}05$ autant de fois qu'il y a d'années à attendre : $\dfrac{500}{1{,}05} + \dfrac{500}{1{,}05^2} + \dfrac{500}{1{,}05^3} + \dfrac{500}{1{,}05^4}$.
2. C'est une somme géométrique de premier terme $\dfrac{500}{1{,}05}$ et de raison $\dfrac{1}{1{,}05}$. Elle vaut $500 \times \dfrac{1 - 1{,}05^{-4}}{0{,}05} \approx 1\,773$ €.
3. Contrôle : $476{,}19 + 453{,}51 + 431{,}92 + 411{,}35 = 1\,772{,}97$ €. C'est moins que $2\,000$ €, comme prévu.
:::

:::propriete id=prop-somme-infinie titre="Somme sans fin"
Si $-1 < q < 1$, la somme $1 + q + q^2 + \dots + q^{n-1}$ se rapproche, quand $n$ grandit, du nombre $\dfrac{1}{1 - q}$. On écrit $1 + q + q^2 + q^3 + \dots = \dfrac{1}{1 - q}$.
:::

:::demonstration de=prop-somme-infinie
**Idée.** Regarder ce que devient $q^n$ dans la formule de la somme.

1. Pour $n$ termes, la somme vaut $\dfrac{1 - q^n}{1 - q}$.
2. Quand $q$ est entre $-1$ et $1$, multiplier encore et encore par $q$ rapproche $q^n$ de $0$ : $0{,}5^{10} \approx 0{,}001$, $0{,}5^{20} \approx 0{,}000\,001$.
3. Il reste $\dfrac{1}{1 - q}$. Si $q \geq 1$, au contraire, la somme grandit sans plafond.
:::

:::propriete id=prop-rente titre="Prix d'une rente éternelle"
Un contrat verse $C$ € par an, pour toujours, à partir de l'an prochain. Au taux annuel $r > 0$, sa valeur actuelle est $V = \dfrac{C}{r}$.
:::

:::demonstration de=prop-rente
**Idée.** Chercher le capital qui fabrique le contrat ; puis vérifier par la somme.

1. Un capital $V$ placé au taux $r$ rapporte $rV$ par an. S'il doit rapporter exactement $C$ sans jamais diminuer, il faut $rV = C$, donc $V = \dfrac{C}{r}$.
2. Par la somme : les paiements valent aujourd'hui $\dfrac{C}{1+r} + \dfrac{C}{(1+r)^2} + \dots$, une somme sans fin de premier terme $\dfrac{C}{1+r}$ et de raison $q = \dfrac{1}{1+r}$, comprise entre $0$ et $1$.
3. Elle vaut $\dfrac{C}{1+r} \times \dfrac{1}{1-q}$. Or $1 - q = \dfrac{r}{1+r}$, donc le total est $\dfrac{C}{1+r} \times \dfrac{1+r}{r} = \dfrac{C}{r}$. Les deux chemins se rejoignent.
:::

:::finance sans_donnees="exemple fictif : une rente et un immeuble inventés"
Exemple fictif. Un contrat verse $50$ € par an, pour toujours, et le taux est de $4$ % par an. Son prix est $\dfrac{50}{0{,}04} = 1\,250$ €, un nombre fini, alors que le total des versements n'a pas de plafond. La raison : les $50$ € versés dans deux cents ans valent aujourd'hui environ $2$ centimes. Un acheteur d'immeuble raisonne de la même façon quand il divise un loyer net annuel par le rendement qu'il exige : $12\,000$ € de loyers et $5$ % exigés donnent un prix de $240\,000$ €. Si le premier versement a lieu tout de suite, il faut l'ajouter en plus.
:::

:::python
```python
total = 0
paiement = 500
for annee in range(1, 5):
    total = total + paiement / 1.05 ** annee
print(round(total, 2))
```
```sortie
1772.98
```
:::

La boucle ajoute les quatre paiements ramenés à aujourd'hui. Python garde tous les chiffres : il trouve un centime de plus que la somme des quatre valeurs arrondies.

:::point id=P2 type=fraction reponse="127/64" forme=irreductible
Calcule la somme $1 + \dfrac{1}{2} + \dfrac{1}{4} + \dots + \dfrac{1}{64}$, où chaque terme est la moitié du précédent. Donne une fraction irréductible.
:::

:::point id=P3 type=nombre reponse="120000" unite="€"
Une fondation veut verser une bourse de $3\,000$ € par an, pour toujours. La première sera versée dans un an. L'argent est placé à $2{,}5$ % par an. Quel capital faut-il aujourd'hui, en € ?
:::

## Entre deux étapes {#S3}

Un placement fictif gagne $44$ % en un an, toujours au même rythme. Combien gagne-t-il en six mois ? Pas $22$ % : deux fois $22$ % feraient $1{,}22^2 \approx 1{,}49$. Il faut un coefficient $q$ avec $q \times q = 1{,}44$, donc $q = 1{,}2$ : la hausse est de $20$ %. On vient de calculer $1{,}44^{0{,}5}$ : un exposant peut être une fraction d'étape.

:::definition id=def-exponentielle titre="Fonction exponentielle de base a"
Pour $a > 0$, le nombre $a^x$ a un sens pour tout nombre réel $x$, pas seulement pour les entiers : $a^{1/2} = \sqrt{a}$, $a^{3/4}$ est le cube de la racine quatrième de $a$, et les autres exposants s'obtiennent en les encadrant par des fractions. La fonction qui à $x$ associe $a^x$ est la **fonction exponentielle** de base $a$. Elle est toujours positive, croissante si $a > 1$, décroissante si $0 < a < 1$.
:::

:::propriete id=prop-regles titre="Règles de calcul"
Pour $a > 0$ et pour tous nombres $x$ et $y$ :
$$a^{x+y} = a^x \times a^y, \qquad (a^x)^y = a^{xy}$$
$$a^{x-y} = \dfrac{a^x}{a^y}, \qquad a^{-x} = \dfrac{1}{a^x}, \qquad a^0 = 1$$
:::

Tu connais ces règles pour les exposants entiers et fractionnaires ; on admet qu'elles restent vraies pour tous les nombres réels. Elles ont une lecture concrète : avancer de $y$ dans l'exposant multiplie le résultat par $a^y$, où que l'on soit sur la courbe.

:::attention
Les exposants s'ajoutent dans un produit, jamais dans une somme. $2^{10} + 2^{10}$ vaut $2 \times 2^{10} = 2^{11}$, soit $2\,048$ ; $2^{20}$ dépasse un million. Et $a^{-x}$ n'est pas négatif : c'est l'inverse de $a^x$.
:::

:::propriete id=prop-taux-equivalent titre="Taux équivalent"
Si un taux $r$ s'applique à une période et qu'une année en contient $k$, le taux annuel équivalent $r_{\text{an}}$ vérifie $1 + r_{\text{an}} = (1 + r)^k$. Dans l'autre sens, $1 + r = (1 + r_{\text{an}})^{1/k}$.
:::

:::demonstration de=prop-taux-equivalent
**Idée.** Deux taux sont équivalents s'ils donnent la même somme au bout d'un an.

1. Avec le taux par période, un euro devient $(1 + r)^k$ au bout d'un an. Avec le taux annuel, il devient $1 + r_{\text{an}}$. On écrit que les deux sont égaux.
2. En élevant les deux membres à la puissance $\dfrac{1}{k}$ : $1 + r = (1 + r_{\text{an}})^{1/k}$.
:::

:::exemple titre="De l'année au mois"
Un prêt fictif coûte $6$ % par an. Quel est le taux mensuel équivalent ?

--- solution ---

1. $q^{12} = 1{,}06$, donc $q = 1{,}06^{1/12} \approx 1{,}00487$ : environ $0{,}487$ % par mois.
2. Ce n'est pas $\dfrac{6}{12} = 0{,}5$ % : douze mois à $0{,}5$ % feraient $1{,}005^{12} \approx 1{,}0617$, donc $6{,}17$ % sur l'année.
:::

:::exemple titre="De la séance à l'année"
Un automate fictif gagne $0{,}05$ % par séance de bourse. Quel est son rendement sur $252$ séances ?

--- solution ---

$1{,}0005^{252} \approx 1{,}134$ : environ $13{,}4$ %. Additionner les gains donnerait $12{,}6$ %. L'écart vient des gains sur les gains.
:::

:::finance faits="inflation_france_2022_pct,inflation_france_2023_pct,inflation_france_2024_pct,inflation_france_2025_pct,inflation_france_2022_2025_pct"
En France, les prix ont augmenté, en moyenne annuelle, de $5{,}2$ % en 2022, $4{,}9$ % en 2023, $2{,}0$ % en 2024 et $0{,}9$ % en 2025, selon l'Insee. En tout, $1{,}052 \times 1{,}049 \times 1{,}020 \times 1{,}009 \approx 1{,}136$ : les prix ont monté de $13{,}6$ %, un peu plus que la somme des quatre taux, $13{,}0$. Vu de l'autre côté, $100$ € laissés dans un tiroir depuis 2021 n'achètent plus que $\dfrac{100}{1{,}136} \approx 88$ € de ce qu'ils achetaient. Le taux moyen équivalent est $1{,}136^{1/4} - 1 \approx 3{,}2$ % par an.
:::

:::python
```python
coef = 1
for taux in [5.2, 4.9, 2.0, 0.9]:
    coef = coef * (1 + taux / 100)
print(round(100 * (coef - 1), 1))
```
```sortie
13.6
```
:::

La variable `coef` contient le coefficient multiplicateur depuis le début. À chaque tour, on le multiplie par celui de l'année.

:::point id=P4 type=nombre reponse="180" unite="%" tolerance="0.5"
Un prêteur fictif annonce « seulement $2$ % par semaine ». Sans aucun remboursement, de combien de pour cent la dette augmente-t-elle en $52$ semaines ? Arrondis au pour cent.
:::

## Le nombre e {#S4}

Une banque fictive verse $100$ % d'intérêts par an. En une fois, $1$ € devient $2$ €. En deux fois, $50$ % puis $50$ %, il devient $1{,}5^2 = 2{,}25$ €. En $n$ fois, il devient $\left(1 + \dfrac{1}{n}\right)^n$ :

| Versements par an | 1 | 2 | 12 | 365 | un million |
|---|---|---|---|---|---|
| Valeur de 1 € | 2 | 2,25 | 2,613 | 2,7146 | 2,7183 |

La valeur monte, mais elle plafonne. Le plafond est un des nombres les plus utiles des mathématiques.

:::definition id=def-e titre="Le nombre e et les intérêts continus"
Le nombre $e \approx 2{,}718$ est la valeur dont $\left(1 + \dfrac{1}{n}\right)^n$ se rapproche quand $n$ devient très grand. La fonction $x \mapsto e^x$ s'appelle **la** fonction exponentielle ; on la note aussi $\exp(x)$. Un taux est dit **continu** quand les intérêts s'ajoutent à chaque instant.
:::

:::propriete id=prop-continu titre="Croissance continue"
Au taux continu $r$ par an, un capital est multiplié par $e^{rt}$ en $t$ années. Une somme $C$ reçue dans $t$ années vaut aujourd'hui $C \times e^{-rt}$.
:::

:::demonstration de=prop-continu
**Idée.** Découper chaque année en périodes si courtes que le taux de chacune soit $\dfrac{1}{m}$, puis reconnaître $e$.

1. On partage l'année en $n$ périodes, chacune au taux $\dfrac{r}{n}$. En $t$ années, le capital est multiplié par $\left(1 + \dfrac{r}{n}\right)^{nt}$.
2. On pose $m = \dfrac{n}{r}$. Alors $\dfrac{r}{n} = \dfrac{1}{m}$ et $nt = m \times rt$ : le coefficient s'écrit $\left[\left(1 + \dfrac{1}{m}\right)^m\right]^{rt}$.
3. Quand $n$ devient très grand, $m$ aussi, et le crochet se rapproche de $e$. Le coefficient se rapproche donc de $e^{rt}$.
4. Si une somme $V$ devient $C$ en $t$ années, $V e^{rt} = C$, donc $V = \dfrac{C}{e^{rt}} = C e^{-rt}$.
:::

:::exemple titre="1 000 € pendant dix ans"
On place $1\,000$ € à $5$ % pendant dix ans. Compare des intérêts versés une fois par an et des intérêts continus.

--- solution ---

1. Une fois par an : $1\,000 \times 1{,}05^{10} \approx 1\,629$ €.
2. En continu : $1\,000 \times e^{0{,}05 \times 10} = 1\,000 \times e^{0{,}5} \approx 1\,649$ €.
3. L'écart est petit : le mot « continu » change la formule bien plus que le résultat. Il change surtout la facilité des calculs.
:::

:::exemple titre="1 000 € dans trois ans"
On te doit $1\,000$ € dans trois ans. Au taux continu de $4$ %, combien vaut cette promesse aujourd'hui ? Et à $5$ % ?

--- solution ---

1. À $4$ % : $1\,000 \times e^{-0{,}12} \approx 887$ €.
2. À $5$ % : $1\,000 \times e^{-0{,}15} \approx 861$ €. Quand les taux montent, une promesse d'argent futur vaut moins. C'est le mouvement que surveillent tous ceux qui détiennent des obligations.
:::

Pourquoi les quants aiment-ils tant les taux continus ? Parce qu'ils s'additionnent. Une année à $5$ %, puis une année à $-2$ %, en continu : $e^{0{,}05} \times e^{-0{,}02} = e^{0{,}03}$. Avec des taux ordinaires, il faudrait multiplier $1{,}05$ par $0{,}98$.

:::propriete id=prop-petit-taux titre="Petit taux"
Pour un taux $r$ proche de $0$, $e^r \approx 1 + r$. L'erreur est d'environ $\dfrac{r^2}{2}$ : $e^{0{,}01} \approx 1{,}01005$. On en tire $(1 + r)^n \approx e^{rn}$, une très bonne estimation tant que $r$ est petit et que $n r^2$ reste petit aussi.
:::

On admet cette propriété. Elle permet d'estimer de tête des puissances énormes : $1{,}0002^{10\,000} \approx e^2 \approx 7{,}4$, et la valeur exacte est $7{,}388$. Pour la publicité du début, $1{,}01^{365} \approx e^{3{,}65} \approx 38$.

:::point id=P5 type=nombre reponse="670" unite="€" tolerance="0.5"
On te doit $1\,000$ € dans huit ans. Au taux continu de $5$ % par an, combien vaut cette promesse aujourd'hui, en € ? Arrondis à l'euro.
:::

## Comme en entretien {#S5}

En entretien, on ne te demande pas de réciter une formule. On regarde comment tu découpes un problème, si tu sais estimer avant de calculer, et si tu contrôles ta réponse. Trois réflexes de ce chapitre reviennent sans cesse : $2^{10} \approx 10^3$, regrouper ce qui se multiplie, et reconnaître une somme sans fin.

:::exemple titre="Plier une feuille jusqu'à la Lune"
On plie en deux une feuille de $0{,}1$ mm, encore et encore. Combien de plis pour dépasser la distance de la Terre à la Lune, $384\,400$ km ?

--- solution ---

1. **Comment y penser.** Chaque pli double l'épaisseur, et dix plis la multiplient par environ mille. Il suffit de compter les milliers.
2. $384\,400$ km font $3{,}8 \times 10^{11}$ mm. Il faut donc multiplier $0{,}1$ mm par $3{,}8 \times 10^{12}$.
3. Quarante plis donnent environ $10^{12}$. Il manque un facteur proche de $4$ : deux plis. Total : $42$.
4. **Contrôle.** $2^{42} \times 0{,}1$ mm $\approx 440\,000$ km ; $2^{41}$ ne donne que $220\,000$ km.
:::

:::exemple titre="Un jeu favorable qui ruine"
À chaque coup d'un jeu fictif, on gagne $50$ % ou on perd $40$ % de tout ce que l'on a, avec une chance sur deux. On part de $100$ € et on rejoue tout. Que reste-t-il après $20$ coups, dont $10$ gagnés ?

--- solution ---

1. **Comment y penser.** Les résultats se multiplient, donc l'ordre ne compte pas : on fait des paires, un gain et une perte.
2. Une paire multiplie par $1{,}5 \times 0{,}6 = 0{,}9$. Dix paires : $100 \times 0{,}9^{10} \approx 35$ €.
3. En moyenne, un coup rapporte pourtant $\dfrac{50 - 40}{2} = 5$ %. Cette moyenne décrit un coup isolé. Elle ne dit pas ce que devient ton argent quand tu rejoues tout : là, ce sont les coefficients qui se multiplient. C'est pourquoi un quant s'occupe autant de la taille de la mise que de la qualité du pari.
:::

:::exemple titre="Une somme qui n'est pas géométrique"
Combien vaut $\dfrac{1}{2} + \dfrac{2}{4} + \dfrac{3}{8} + \dfrac{4}{16} + \dots$, sans fin ?

--- solution ---

1. **Comment y penser.** Ranger les morceaux en couches : $\dfrac{3}{8}$, c'est $\dfrac{1}{8} + \dfrac{1}{8} + \dfrac{1}{8}$.
2. Première couche : $\dfrac{1}{2} + \dfrac{1}{4} + \dfrac{1}{8} + \dots = 1$. Deuxième couche : $\dfrac{1}{4} + \dfrac{1}{8} + \dots = \dfrac{1}{2}$. La troisième vaut $\dfrac{1}{4}$, et ainsi de suite.
3. Total : $1 + \dfrac{1}{2} + \dfrac{1}{4} + \dots = 2$.
:::

:::resume
- Suite géométrique : $u_n = u_0 q^n$, et $u_n = u_m q^{n-m}$ entre deux relevés. On compte les multiplications, pas les relevés.
- Somme de $n$ puissances, à partir de l'exposant $0$ : $\dfrac{q^n - 1}{q - 1}$. Sans fin, si $-1 < q < 1$ : $\dfrac{1}{1 - q}$.
- Rente éternelle, premier paiement dans un an : $V = \dfrac{C}{r}$.
- $a^{x+y} = a^x a^y$, $(a^x)^y = a^{xy}$, $a^{-x} = \dfrac{1}{a^x}$, pour tous les exposants réels.
- Taux équivalents : $1 + r_{\text{an}} = (1 + r)^k$. On ne multiplie ni ne divise jamais un taux par le nombre de périodes, sauf pour une estimation.
- Taux continu : multiplier par $e^{rt}$ avance de $t$ années, multiplier par $e^{-rt}$ recule. Petit taux : $e^r \approx 1 + r$.
:::

:::references
- [openstax-college-algebra] couvre : les suites et sommes géométriques, les fonctions exponentielles et le nombre e ; en anglais.
- [openstax-finance] couvre : la valeur actuelle, les rentes et les taux équivalents ; en anglais.
- [insee-prix-consommation-2023] couvre : la hausse moyenne des prix en France en 2022 et en 2023 ; en français.
- [insee-prix-consommation-2025] couvre : la hausse moyenne des prix en France en 2024 et en 2025 ; en français.
- [nasa-fiche-lune] couvre : la distance moyenne de la Terre à la Lune ; en anglais.
:::
