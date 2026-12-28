## Un angle droit et un côté {#S1}

:::presentation
Une côte, deux stations, une fusée au large. Personne n'ira mesurer la distance avec un mètre : elle se calcule, à partir d'un côté et de deux angles. Ce chapitre apprend à trouver tout ce qui manque dans un triangle, d'abord avec un angle droit, puis sans. La même méthode sert à un géomètre, à un navigateur, et à qui veut la distance d'une étoile.
:::

:::objectifs
- Trouver un côté d'un triangle rectangle avec un angle et un autre côté.
- Retrouver un angle à partir de deux longueurs, puis de trois.
- Employer la loi des sinus, et savoir quand deux triangles conviennent.
- Employer la loi des cosinus, et reconnaître Pythagore dedans.
- Choisir la bonne loi en regardant ce qui est donné.
- Mesurer une distance sans y aller, et dire pourquoi une base trop courte trompe.
:::

Dans ce chapitre, tous les angles sont en **degrés**. Règle ta calculatrice, puis vérifie : $\sin 30^\circ$ doit donner $0{,}5$. La côte, les bateaux, le fleuve et les placements sont des exemples fictifs. Le rayon de la Terre, la distance de la Lune et la parallaxe de l'étoile sont réels.

Du haut d'un phare de $45$ m, un bateau est vu $6$° sous l'horizontale. Un angle et une hauteur suffisent pour le situer.

Dans un triangle rectangle, le plus grand côté, en face de l'angle droit, est l'**hypoténuse**. Choisis ensuite un angle aigu : le côté d'en face est l'**opposé**, celui qui le touche est l'**adjacent**. Si tu changes d'angle, ces deux noms s'échangent.

:::propriete id=prop-rectangle titre="Les rapports du triangle rectangle"
Dans un triangle rectangle d'hypoténuse $r$, pour un angle aigu $\theta$ :
$$\text{adjacent} = r\cos\theta, \qquad \text{opposé} = r\sin\theta, \qquad \tan\theta = \dfrac{\text{opposé}}{\text{adjacent}}.$$
:::

:::demonstration de=prop-rectangle
**Idée.** Le triangle est celui du cercle trigonométrique, agrandi.

1. Sur le cercle de rayon $1$, l'angle $\theta$ dessine un triangle rectangle de côtés $\cos\theta$ et $\sin\theta$, d'hypoténuse $1$.
2. Deux triangles rectangles qui ont le même angle $\theta$ ont la même forme : l'un est l'agrandissement de l'autre.
3. L'hypoténuse passe de $1$ à $r$ : tout est multiplié par $r$.
4. En divisant l'opposé par l'adjacent, $r$ disparaît : il reste $\dfrac{\sin\theta}{\cos\theta} = \tan\theta$.
:::

:::exemple titre="Le bateau vu du phare"
À quelle distance du pied du phare est le bateau ?

--- solution ---

1. L'horizontale du gardien et la mer sont parallèles : du bateau, le haut du phare est vu à $6$° au-dessus de l'eau.
2. Depuis le bateau, la hauteur est l'opposé, la distance $d$ l'adjacent. On prend la tangente.
3. $\tan 6^\circ = \dfrac{45}{d}$, donc $d = \dfrac{45}{\tan 6^\circ} \approx 428$ m.
:::

Reste le problème inverse : les longueurs sont connues, l'angle ne l'est pas.

:::definition id=def-reciproques titre="Arc sinus, arc cosinus, arc tangente"
- $\operatorname{arcsin}(x)$ est l'angle compris entre $-90$° et $90$° dont le sinus vaut $x$.
- $\operatorname{arccos}(x)$ est l'angle compris entre $0$° et $180$° dont le cosinus vaut $x$.
- $\operatorname{arctan}(x)$ est l'angle compris strictement entre $-90$° et $90$° dont la tangente vaut $x$.

Les deux premiers n'existent que si $-1 \leq x \leq 1$.
:::

Une passerelle de $8$ m descend de $3$ m : $\sin\theta = \dfrac{3}{8}$, donc $\theta = \operatorname{arcsin}(0{,}375) \approx 22^\circ$.

:::attention
La touche notée $\sin^{-1}$ n'est pas l'inverse $\dfrac{1}{\sin}$ : c'est $\operatorname{arcsin}$. Et elle ne rend qu'**un** angle. Or $\theta$ et $180^\circ - \theta$ ont le même sinus. Si l'angle cherché est obtus (plus de $90$°), c'est à toi de le retrouver. $\operatorname{arccos}$ n'a pas ce défaut entre $0$° et $180$°.
:::

:::point id=P1 type=nombre reponse="376" tolerance="0.5" unite=m
Du haut d'une falaise de $80$ m, une balise est vue $12$° sous l'horizontale. À combien de mètres du pied de la falaise est-elle ? Arrondis à l'unité.
:::

:::point id=P2 type=nombre reponse="15.1" tolerance="0.05" unite="°"
Un sous-marin avance de $260$ m à l'horizontale pendant qu'il descend de $70$ m. Quel angle sa route fait-elle avec l'horizontale ? Arrondis au dixième de degré.
:::

## Sans angle droit : les sinus {#S2}

Dans un triangle quelconque, on trace soi-même l'angle droit qui manque. Une hauteur coupe le triangle en deux triangles rectangles, et elle appartient aux deux.

On note $a$ le côté en face de $\hat A$, $b$ en face de $\hat B$, $c$ en face de $\hat C$.

:::propriete id=prop-sinus titre="Loi des sinus"
Dans tout triangle $ABC$ : $\dfrac{a}{\sin\hat A} = \dfrac{b}{\sin\hat B} = \dfrac{c}{\sin\hat C}$.
:::

:::demonstration de=prop-sinus
**Idée.** Calculer la même hauteur de deux façons.

1. Si $\hat A$ et $\hat B$ sont aigus, la hauteur issue de $C$ vaut $b\sin\hat A$ dans le triangle de gauche.
2. Elle vaut $a\sin\hat B$ dans celui de droite. Donc $b\sin\hat A = a\sin\hat B$.
3. On divise par $\sin\hat A\sin\hat B$, qui n'est pas nul : $\dfrac{b}{\sin\hat B} = \dfrac{a}{\sin\hat A}$.
4. Si $\hat A$ est obtus, la hauteur tombe en dehors du triangle. Elle vaut $b\sin(180^\circ - \hat A)$, qui est encore $b\sin\hat A$.
5. La hauteur issue d'un autre sommet donne la troisième égalité.
:::

:::propriete id=prop-aire titre="Aire d'un triangle"
L'aire du triangle $ABC$ vaut $\dfrac{1}{2}bc\sin\hat A$ : la base $c$, fois la hauteur $b\sin\hat A$, divisée par deux.
:::

:::exemple titre="Un pan de toit"
Un triangle a $\hat A = 34^\circ$, $\hat B = 81^\circ$ et $a = 6$ m. Trouve $b$.

--- solution ---

1. La paire complète est $a = 6$ m, en face de $34$°.
2. $\dfrac{b}{\sin 81^\circ} = \dfrac{6}{\sin 34^\circ}$.
3. $b = \dfrac{6 \times \sin 81^\circ}{\sin 34^\circ} \approx 10{,}6$ m. Le plus grand angle fait face au plus grand côté.
:::

:::propriete id=prop-deux-triangles titre="Zéro, un ou deux triangles"
On connaît l'angle aigu $\hat A$, le côté $b$ et le côté $a$. La hauteur issue de $C$ vaut $h = b\sin\hat A$.
- Si $a < h$ : aucun triangle.
- Si $a = h$ : un seul, rectangle en $B$.
- Si $h < a < b$ : deux triangles, dont les angles $\hat B$ sont supplémentaires (leur somme vaut $180$°).
- Si $a \geq b$ : un seul.
:::

Avec $\hat A = 30^\circ$, $b = 10$ et $a = 7$ : $\sin\hat B = \dfrac{10 \times 0{,}5}{7} \approx 0{,}714$. Deux angles conviennent : $45{,}6$° et $134{,}4$°. Une mesure de plus est nécessaire pour trancher.

:::point id=P3 type=nombre reponse="10.2" tolerance="0.05" unite=cm
Dans un triangle, $\hat A = 50^\circ$, $\hat B = 60^\circ$ et $a = 9$ cm. Combien de cm mesure $b$ ? Arrondis au dixième.
:::

## Deux côtés et l'angle entre eux {#S3}

Deux voiliers quittent le même port, sur des routes qui s'écartent de $60$°. L'un a fait $8$ km, l'autre $5$ km. Aucun côté connu ne fait face à un angle connu : la loi des sinus ne s'ouvre pas.

:::propriete id=prop-cosinus titre="Loi des cosinus"
Dans tout triangle $ABC$ : $a^2 = b^2 + c^2 - 2bc\cos\hat A$, où $\hat A$ est l'angle **entre** les côtés $b$ et $c$.
:::

:::demonstration de=prop-cosinus
**Idée.** Poser le triangle sur un repère et mesurer $BC$ avec Pythagore.

1. On place $A$ en $(0 ; 0)$ et $B$ en $(c ; 0)$. Le point $C$ est à la distance $b$ de $A$, à l'angle $\hat A$ : il est en $(b\cos\hat A ; b\sin\hat A)$.
2. Pythagore donne $a^2 = (b\cos\hat A - c)^2 + (b\sin\hat A)^2$.
3. On développe : $a^2 = b^2\cos^2\hat A - 2bc\cos\hat A + c^2 + b^2\sin^2\hat A$.
4. On regroupe : $a^2 = b^2(\cos^2\hat A + \sin^2\hat A) + c^2 - 2bc\cos\hat A$. La parenthèse vaut $1$.
:::

Les coordonnées de $C$ sont celles du cercle, valables pour tout angle. La preuve ne change donc pas quand $\hat A$ est obtus : $C$ passe à gauche de $A$, et sa première coordonnée devient négative.

Le terme $-2bc\cos\hat A$ corrige Pythagore. Pour un angle aigu, il retire ; à $90$°, il est nul ; pour un angle obtus, le cosinus est négatif et le terme ajoute.

:::exemple titre="Les deux voiliers"
Quelle distance les sépare ? Et si leurs routes s'écartaient de $120$° ?

--- solution ---

1. À $60$° : $a^2 = 64 + 25 - 2 \times 8 \times 5 \times \dfrac{1}{2} = 49$, donc $a = 7$ km.
2. À $120$° : $a^2 = 64 + 25 + 40 = 129$, donc $a \approx 11{,}4$ km.
3. À $90$°, on aurait $\sqrt{89} \approx 9{,}4$ km : entre les deux, comme prévu.
:::

:::propriete id=prop-angle titre="Un angle à partir de trois longueurs"
Si $a$, $b$ et $c$ sont les côtés d'un triangle : $\cos\hat A = \dfrac{b^2 + c^2 - a^2}{2bc}$.
L'angle $\hat A$ est aigu si $a^2 < b^2 + c^2$, droit si $a^2 = b^2 + c^2$, obtus si $a^2 > b^2 + c^2$.
:::

Pour un cadre de $4$, $5$ et $6$ dm, le plus grand angle a pour cosinus $\dfrac{16 + 25 - 36}{40} = \dfrac{1}{8}$ : il vaut environ $82{,}8$°, presque un angle droit.

:::attention
Trois longueurs ne font pas toujours un triangle. Avec $30$, $40$ et $80$ m, la formule donne un cosinus de $-1{,}625$. Aucun angle n'a ce cosinus : les deux petits côtés, bout à bout, ne couvrent pas le grand.
:::

:::finance sans_donnees="exemple fictif : deux placements dont les risques sont 6 k€ et 10 k€, de corrélation 0,5"
Le risque d'un placement se mesure par l'**écart-type** de son gain : de combien il s'écarte d'habitude de sa moyenne. La **corrélation** $\rho$, entre $-1$ et $1$, dit si deux placements bougent ensemble. Pour les deux réunis, $\sigma^2 = \sigma_1^2 + \sigma_2^2 + 2\rho\,\sigma_1\sigma_2$. C'est la loi des cosinus, avec un signe plus : les deux flèches sont mises bout à bout, et $\rho$ est le cosinus du virage entre elles. Avec $6$ et $10$ k€ (milliers d'euros) et $\rho = 0{,}5$ : $\sigma = \sqrt{36 + 100 + 60} = 14$ k€, et non $16$.
:::

:::point id=P4 type=nombre reponse="10.8" tolerance="0.05" unite=m
Un terrain triangulaire a deux côtés de $10$ m et $14$ m, qui forment un angle de $50$°. Combien de mètres mesure le troisième côté ? Arrondis au dixième.
:::

:::point id=P5 type=nombre reponse="109.5" tolerance="0.05" unite="°"
Un triangle a des côtés de $5$, $6$ et $9$ cm. Combien de degrés mesure son plus grand angle ? Arrondis au dixième.
:::

## De la côte aux étoiles {#S4}

Un triangle est fixé par trois mesures bien choisies. Le tableau dit quel outil ouvre le calcul.

| Ce qui est donné | L'outil |
|---|---|
| un angle droit et deux autres mesures, dont un côté | les rapports du triangle rectangle |
| un côté et l'angle d'en face, plus une mesure | la loi des sinus |
| deux angles et un côté | la somme des angles, puis la loi des sinus |
| deux côtés et l'angle entre eux | la loi des cosinus |
| trois côtés | la loi des cosinus, lue à l'envers |

:::definition id=def-triangulation titre="Triangulation"
**Trianguler**, c'est mesurer une base et les angles à ses deux bouts, puis calculer la position du troisième sommet sans s'y rendre.
:::

:::exemple titre="La largeur d'un canal"
Deux points P et Q d'une rive sont à $30$ m l'un de l'autre. Un poteau C, au bord de l'autre rive, est vu à $56$° de la rive depuis P et à $80$° depuis Q. Quelle est la largeur du canal ?

--- solution ---

1. Angle au poteau : $180 - 56 - 80 = 44$, donc $44$°.
2. Visée depuis P : $PC = \dfrac{30 \times \sin 80^\circ}{\sin 44^\circ} \approx 42{,}5$ m.
3. La largeur fait face à l'angle de $56$° dans un triangle rectangle d'hypoténuse $PC$ : $PC \times \sin 56^\circ \approx 35$ m.
:::

:::definition id=def-parallaxe titre="Parallaxe"
La **parallaxe** d'un objet est l'angle, vu de l'objet, entre deux points d'observation. En astronomie, pour une étoile, ces deux points sont le Soleil et la Terre.
:::

Tends le pouce, ferme un œil puis l'autre : il saute devant le mur. Plus le pouce est loin, plus le saut est petit. Pour la Lune, les deux yeux sont deux observateurs sur la Terre.

L'angle entre leurs deux directions vaut $0{,}951$°. Le triangle est rectangle, et le rayon de la Terre fait face à cet angle : $d = \dfrac{6\,378{,}1}{\sin 0{,}951^\circ} \approx 384\,000$ km. La distance moyenne de référence est $384\,400$ km.

Pour Proxima, l'étoile la plus proche du Soleil, on prend pour base la distance de la Terre au Soleil. L'angle ne fait que $0{,}768$ seconde d'arc, soit $\dfrac{0{,}768}{3\,600} \approx 0{,}000213$ degré. L'étoile est à $\dfrac{1}{\tan(0{,}768/3\,600)}$ fois la base : environ $270\,000$ fois la distance de la Terre au Soleil.

Quand l'angle est si petit, les deux visées sont presque parallèles, et la moindre erreur déplace beaucoup leur croisement. Ce programme le montre avec une base de $70$ m, et deux angles qui diffèrent d'un dixième de degré.

:::python
```python
import math
base = 70
for angle in [89, 89.1]:
    pente = math.tan(math.radians(angle))
    print(round(base / 2 * pente))
```
```sortie
2005
2228
```
:::

Il existe aussi une méthode sans angle : la **trilatération**, à partir de distances. À $5$ km d'une première balise et à $6$ km d'une seconde, deux points conviennent, comme deux cercles qui se coupent. Une troisième distance élimine l'intrus. La navigation par satellite fait cela dans l'espace, avec au moins quatre satellites, car elle doit aussi régler l'horloge du récepteur.

:::point id=P6 type=nombre reponse="56" tolerance="0.5" unite=m
Deux points P et Q d'une rive sont à $50$ m l'un de l'autre. Un rocher R, au bord de la rive d'en face, est vu à $62$° de la rive depuis P et à $70$° depuis Q. Quelle est la largeur de la rivière, en mètres ? Arrondis à l'unité.
:::

## Comme un quant {#S5}

**La mission.** Deux stations à $12$ km, des angles de $58$° et $71$° : l'angle à la fusée vaut $51$°. $AC \approx 14{,}6$ km et $BC \approx 13{,}1$ km. À $48$ km/h, la vedette de A met $18$ minutes ; à $36$ km/h, le canot de B en met $22$. Le plus proche arrive second : on compare des durées, pas des distances.

**Le risque caché.** Deux risques de $8$ et $5$ k€, réunis, en font $7$. Trois côtés connus : $\rho = \dfrac{49 - 64 - 25}{80} = -0{,}5$. Un total plus petit que le plus gros des deux annonce une corrélation négative.

**Ce qui borne.** Avec deux côtés de $6$ et $8$ dm, l'aire vaut $24\sin\theta$. Un sinus ne dépasse pas $1$ : l'aire maximale est $24$ dm², à $90$°.

**La base courte.** À $88$°, une erreur de $0{,}1$° multiplie la distance par $\dfrac{\tan 88{,}1^\circ}{\tan 88^\circ} \approx 1{,}05$. À $71$°, avec une base dix fois plus longue, par $\dfrac{\tan 71{,}1^\circ}{\tan 71^\circ} \approx 1{,}006$. Mieux vaut écarter les stations que changer d'appareil.

**Le cap du retour.** Un cap se compte depuis le nord, dans le sens des aiguilles d'une montre. Après $9$ km au cap $60$° et $12$ km au cap $150$°, le virage fait $90$° : le port est à $15$ km. Le bateau est vu du port au cap $60 + \operatorname{arctan}\left(\dfrac{12}{9}\right) \approx 113$ ; le retour se fait à l'opposé, au cap $293$°.

:::resume
- Triangle rectangle : adjacent $= r\cos\theta$, opposé $= r\sin\theta$, et $\tan\theta =$ opposé ÷ adjacent. Les noms dépendent de l'angle choisi.
- Longueurs connues, angle cherché : $\operatorname{arcsin}$, $\operatorname{arccos}$, $\operatorname{arctan}$. $\operatorname{arcsin}$ ne montre jamais l'angle obtus.
- Un côté et l'angle d'en face : $\dfrac{a}{\sin\hat A} = \dfrac{b}{\sin\hat B} = \dfrac{c}{\sin\hat C}$. Attention au second triangle.
- Deux côtés et l'angle entre eux : $a^2 = b^2 + c^2 - 2bc\cos\hat A$. À $90$°, c'est Pythagore.
- Trois côtés : $\cos\hat A = \dfrac{b^2 + c^2 - a^2}{2bc}$. Hors de $[-1 ; 1]$, le triangle n'existe pas.
- Trianguler : une base, deux angles. Plus la base est courte devant la distance, plus une petite erreur d'angle coûte cher.
:::

:::references
- [uai-2015-b3] couvre : le rayon nominal de la Terre à l'équateur ; en anglais.
- [nasa-fiche-lune] couvre : la distance moyenne de la Terre à la Lune ; en anglais.
- [reyle-2021-10pc] couvre : la parallaxe de Proxima du Centaure, arrondie ici à 0,768 seconde d'arc ; en anglais.
:::
