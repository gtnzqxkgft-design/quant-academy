## Un bip qui passe {#S1}

:::presentation
Le petit point bleu de ta carte est né d'une question retournée. En 1957, deux chercheurs trouvent la route d'un satellite en l'écoutant passer. Si l'on connaît la route, on peut donc retrouver celui qui écoute. Aujourd'hui, ton téléphone fait ce calcul avec des horloges placées dans le ciel, et il doit tenir compte d'une idée d'Einstein. Ce chapitre refait le calcul, pas à pas.
:::

:::objectifs
- Expliquer ce que dit un son qui change de hauteur.
- Passer d'un temps de voyage à une distance.
- Dire pourquoi il faut quatre satellites.
- Mesurer ce que coûte une horloge qui dérive.
:::

## Un son qui change {#S2}

:::definition id=def-doppler titre="Effet Doppler"
Une onde paraît **plus haute** quand sa source approche, et **plus basse** quand elle s'éloigne. La source, elle, n'a rien changé.
:::

:::exemple titre="Écouter Spoutnik"
William Guier et George Weiffenbach écoutent le satellite à chaque passage. Que leur apprend le changement de hauteur ?

--- solution ---

L'instant où le son est normal est celui où le satellite passe au plus près. La rapidité de la bascule dit s'il passe près ou loin. En comparant plusieurs passages avec des routes possibles, ils trouvent la seule qui convient. On leur demande ensuite de faire l'inverse : avec une route connue, trouver l'endroit de l'écoute. Le premier système de navigation par satellite est sorti de là.
:::

:::attention
Plus haut ne veut pas dire plus fort. Une ambulance lointaine qui approche est faible, et son son est déjà plus haut.
:::

:::point id=P1 type=nombre unite="%" reponse="2"
Une sirène émet un son de 800 hertz. Elle approche, et tu entends 816 hertz. De combien de pour cent le son est-il plus haut ?
:::

## Du temps à la distance {#S3}

:::definition id=def-position titre="Distance par le temps"
Le satellite envoie **l'heure de départ** de son signal. Le récepteur note **l'heure d'arrivée**. La durée du voyage, multipliée par la **vitesse de la lumière**, donne la distance.
:::

:::exemple titre="Vingt mille kilomètres en un clin d'œil"
Les satellites du système américain, le GPS, tournent à environ 20 200 kilomètres. Combien de temps met leur signal, à la verticale ? Et que vaut une erreur d'un millionième de seconde ?

--- solution ---

20 200 ÷ 300 000 = 0,067 seconde environ, soit 67 millisecondes. En un millionième de seconde, la lumière parcourt 300 mètres. Il faut donc des horloges d'une précision extrême là-haut. L'Europe, la Russie et d'autres pays ont aussi leurs satellites, et ton téléphone les écoute souvent ensemble.
:::

:::python
```python
c = 300  # km par milliseconde

def distance(depart, arrivee):
    return c * (arrivee - depart)

print(distance(0, 70))
print(distance(10, 77))
print(round(20200 / c, 1))
```
```sortie
21000
20100
67.3
```
:::

:::attention
Le satellite n'écoute pas et ne sait rien de toi. C'est une application, dans le téléphone, qui peut envoyer ta position.
:::

:::point id=P2 type=nombre unite="km" reponse="24000"
Le signal d'un satellite met 0,08 seconde à t'arriver, à 300 000 kilomètres par seconde. À quelle distance est-il ?
:::

## Trois cercles et une montre {#S4}

:::definition id=def-quatre titre="Les quatre inconnues"
Un récepteur cherche **trois nombres pour le lieu** et **un nombre pour l'erreur de sa montre**. Il lui faut donc **quatre satellites** au moins.
:::

:::propriete id=prop-moitie titre="Retrouver l'erreur"
Sur une route de longueur $L$, avec une balise à chaque bout, si les deux distances mesurées $a$ et $b$ ont la même erreur $u$, alors $u = \frac{a + b - L}{2}$.
:::

:::demonstration de=prop-moitie
Les vraies distances sont $a - u$ et $b - u$. Comme on est entre les deux balises, leur somme fait la route : $(a - u) + (b - u) = L$. Donc $a + b - 2u = L$, et $u = \frac{a + b - L}{2}$. Dans l'espace, il y a trois nombres pour le lieu au lieu d'un. Le principe reste le même : une mesure de plus que d'inconnues de lieu.
:::

:::exemple titre="Une montre qui avance"
Une route de 100 kilomètres. Ta montre te donne 63 et 43 kilomètres. Où es-tu ?

--- solution ---

La somme fait 106 : six de trop, trois pour chaque mesure. Tu es donc à 60 kilomètres de la première balise, et à 40 de la seconde. Tu sais aussi que ta montre avance de dix millionièmes de seconde, puisque trois kilomètres font dix fois trois cents mètres. C'est ainsi qu'un téléphone remet sa montre à l'heure.
:::

:::attention
Un signal qui rebondit sur un immeuble fait un détour. Le récepteur le prend pour une distance plus longue.
:::

:::point id=P3 type=nombre unite="km" reponse="40"
Une route de 70 kilomètres, une balise à chaque bout. Le premier signal a parcouru 10 kilomètres de plus que le second. À combien es-tu de la première balise ?
:::

## L'heure de là-haut {#S5}

:::definition id=def-derive titre="Dérive"
Un **petit écart régulier** qui **s'ajoute à lui-même** avec le temps. Il passe inaperçu un jour, et il compte au bout d'un mois.
:::

:::methode titre="Évaluer une dérive"
1. Mesure l'écart sur une période : une heure, un jour.
2. Multiplie par le nombre de périodes sans contrôle.
3. Change cet écart en ce qui t'intéresse : une distance, une somme.
4. Décide à quel moment il faut corriger.
:::

:::exemple titre="Trente-huit millionièmes"
Une horloge de satellite avance de 45 millionièmes de seconde par jour à cause de l'altitude, et retarde de 7 à cause de la vitesse. Que se passerait-il si l'on n'y touchait pas ?

--- solution ---

45 − 7 = 38 millionièmes de seconde par jour. À 300 mètres l'un, cela fait 11,4 kilomètres. C'est un ordre de grandeur donné dans des cours : il montre pourquoi on ne peut pas ignorer la relativité. En pratique, les horloges sont réglées un peu trop lentes avant le départ, et surveillées depuis le sol.
:::

:::attention
Un signal de satellite est très faible. On peut le brouiller ou l'imiter. L'agence européenne de la sécurité aérienne constate une nette hausse des deux depuis février 2022, près de zones de conflit.
:::

:::point id=P4 type=nombre unite="m" reponse="1500"
Une horloge de satellite se trompe de 5 millionièmes de seconde. La lumière parcourt 300 mètres en un millionième de seconde. Quelle erreur de distance, en mètres ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Quatre coins de la table"
Mon grand-père a commencé à se perdre en novembre. Pas loin : au bout de la rue, devant le pressing. Il ne voulait pas de téléphone. « Je sais où j'habite », disait-il, et le plus dur était qu'il le savait. Ma tante a proposé de fermer la porte à clé. Qu'avons-nous fait ?

--- solution ---

On a demandé aux gens. La dame du pressing, le garçon de la boulangerie, le monsieur qui promène ses deux teckels, et nous. Quatre. Quand il sort, chacun le voit passer, et chacun note l'heure. Il n'en sait rien. Un soir, il n'était pas rentré. Le pressing : dix-sept heures dix. La boulangerie : dix-sept heures quinze. Les teckels : rien. Il était donc entre les deux, dans le petit square. Il était assis là, avec un pain sous le bras. « Tu as mis le temps », m'a-t-il dit. Et il m'a donné le quignon.
:::

## Récapitulatif {#S7}

:::resume
Un son qui change de hauteur trahit un mouvement. Un satellite de position envoie l'heure, et le retard donne la distance. Trois distances donnent le lieu, une quatrième corrige ta montre. Là-haut, une horloge avance de 38 millionièmes de seconde par jour, et l'on doit en tenir compte. Le satellite n'écoute pas : c'est ton téléphone qui calcule.
:::

:::references
- [guier-spoutnik] couvre : l'écoute de Spoutnik et la question retournée.
- [gps-espace] couvre : l'altitude des satellites.
- [bipm-constantes-si] couvre : la vitesse de la lumière.
- [penn-quatre-satellites] couvre : les quatre inconnues.
- [psu-gps] couvre : les 45, 7 et 38 millionièmes de seconde.
- [osu-gps] couvre : l'erreur d'environ 11 kilomètres par jour.
- [nist-1385] couvre : le réglage des horloges avant le départ.
- [easa-brouillage] couvre : le brouillage et les faux signaux.
:::
