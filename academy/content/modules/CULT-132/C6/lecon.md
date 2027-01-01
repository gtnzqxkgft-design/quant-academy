## Cinq façons de rester quelqu'un {#S1}

:::presentation
Dernier chapitre. Un prisonnier récite un poème. Des femmes racontent la guerre autrement qu'on ne le leur avait demandé. Des petites filles jouent avec un voile obligatoire. Une ville refuse de voir des rats. Une visiteuse prend un robot pour une femme. Trois de ces livres racontent des vies réelles, et certaines pages sont très dures. Pour finir, nous poserons une question gênante : lire rend-il meilleur ?
:::

:::objectifs
- Raconter une scène de chacun des cinq livres, sans dire la fin.
- Distinguer un témoignage d'un roman, et savoir ce que l'on peut demander à chacun.
- Calculer ce qui double, et comprendre pourquoi on le voit trop tard.
- Dire ce que l'on sait, et ce que l'on ne sait pas, des effets de la lecture.
:::

## Le dire, pour que cela existe {#S2}

:::definition id=def-temoignage titre="Le témoignage"
Quelqu'un raconte ce qu'il a **vécu**, et il **promet** de ne pas inventer. Il peut se **tromper** sur un détail. On peut le **comparer** à d'autres.
:::

:::exemple titre="Si c'est un homme, de Primo Levi"
Italie, 1947. Témoignage. Levi a survécu à Auschwitz. Un jour, il doit aller chercher la soupe avec Jean, un jeune Alsacien qui voudrait apprendre l'italien. Ils ont une heure. À quoi sert un poème quand on a faim ?

--- solution ---

Levi lui récite un passage de Dante, où un homme dit à ses marins qu'ils ne sont pas faits pour vivre comme des bêtes. Il manque des vers. Levi écrit qu'il donnerait sa soupe du jour pour les retrouver. Ce chapitre a été écrit presque en entier en une demi-heure, pendant une pause, dans l'usine où il travaillait après la guerre. Jean, plus tard, se rappellera surtout un autre moment. Les deux disent vrai.
:::

:::exemple titre="La guerre n'a pas un visage de femme, de Svetlana Alexievitch"
Biélorussie, 1985. Témoignages recueillis. Des femmes ont été soldates, tireuses, infirmières, dans l'armée soviétique. Quarante ans après, on ne leur a presque rien demandé. Qui a le droit de dire à quoi ressemblait une victoire ?

--- solution ---

Elles parlent du froid, du sang, des bottes trop grandes, et de la peur. Un censeur reproche à l'autrice de salir la victoire. Le livre attend deux ans. Dans une édition plus récente, elle a remis des passages que l'on avait coupés, et sa conversation avec le censeur. Elle a reçu le prix Nobel en 2015.
:::

:::attention
Alexievitch choisit, coupe et assemble les voix. Des critiques lui demandent où finit le témoignage, et où commence l'écriture. C'est une bonne question à poser à tout recueil.
:::

:::point id=P1 type=nombre unite="livres" reponse="900"
Un petit éditeur fictif imprime 3 000 livres. Il en vend 70 %. Combien en reste-t-il ?
:::

## Un matin comme les autres {#S3}

:::definition id=def-signe titre="Le signe avant-coureur"
C'est un **petit fait** qui annonce un **grand changement**. On le comprend surtout **après**. Sur le moment, il a toujours une **autre explication**.
:::

:::exemple titre="La Peste, d'Albert Camus"
Algérie et France, 1947. Roman. À Oran, un médecin trouve un rat mort dans l'escalier. Le concierge est vexé : il n'y a pas de rats chez lui. Combien de signes faut-il pour croire ce que l'on ne veut pas croire ?

--- solution ---

Un rat, c'est une farce. Cent rats, c'est la faute de la mairie. On discute du mot avant de s'occuper des malades. Beaucoup ont lu dans cette peste une image de l'Occupation. Roland Barthes a reproché au livre de changer des coupables en microbe. Camus a répondu qu'une terreur sans nom permet de les viser toutes. À toi de dire qui te convainc.
:::

:::exemple titre="Persépolis, de Marjane Satrapi"
France, de 2000 à 2003. Témoignage en bande dessinée. Iran, 1980 : Marji a dix ans, et le voile devient obligatoire à l'école. Qu'est-ce qui change dans une classe, quand l'État choisit les habits ?

--- solution ---

Les filles et les garçons sont séparés. On n'explique rien. Les petites jouent, et les parents baissent la voix. Le livre montre une famille qui rit, qui a peur, et qui manifeste. En 2013, des écoles de Chicago l'ont retiré de certaines classes, et des élèves ont protesté. Marjane Satrapi est morte à Paris, en juin 2026.
:::

:::propriete id=prop-double titre="Le jour qui pèse plus que tous les autres"
Si un nombre **double** chaque jour, celui d'aujourd'hui est **plus grand** que tous les jours d'avant **réunis**.
:::

:::demonstration de=prop-double
On part de $a$. Ajoute $a$ à la somme des jours passés. $a + a = 2a$. Puis $2a + 2a = 4a$. Puis $4a + 4a = 8a$. Chaque jour, on retombe sur le nombre du lendemain. Donc la somme des jours passés, plus $a$, donne le nombre d'aujourd'hui. Il manque exactement $a$ à la somme : elle est plus petite.
:::

:::python
```python
avant, rats = 0, 3
for jour in range(8):
    avant = avant + rats
    rats = rats * 2
print(avant, rats)
```
```sortie
765 768
```
:::

:::attention
Rien ne double éternellement. Une épidémie ralentit, parce que l'on se protège, ou parce qu'il reste moins de personnes à toucher. Le calcul vaut pour le début.
:::

:::point id=P2 type=nombre unite="rats" reponse="96"
Le premier jour, on trouve 3 rats. Le nombre double chaque jour. Combien en trouve-t-on le sixième jour ?
:::

## À quoi reconnais-tu un humain ? {#S4}

:::definition id=def-robot titre="Robot"
Le mot vient du tchèque *robota*, le **travail forcé**. Il naît en 1920, dans une **pièce de théâtre**. Ces robots-là sont faits d'une sorte de **chair**, et non de métal.
:::

:::exemple titre="R.U.R., de Karel Čapek"
Tchécoslovaquie, 1920. Théâtre. Helena visite une usine qui fabrique des ouvriers artificiels. Elle veut les défendre. On lui présente la secrétaire, puis les directeurs. À quoi reconnais-tu un humain ?

--- solution ---

Elle se trompe deux fois. Elle parle à Sulla comme à une femme, et aux directeurs comme à des robots. Le public rit. Puis la question reste. Le directeur, lui, rêve d'un monde où plus personne n'aurait à travailler. Il n'est pas méchant. Il n'a pas demandé leur avis aux ouvriers, ni aux robots. Dès 1923, la pièce était traduite en trente langues, et le mot avait fait le tour du monde.
:::

:::attention
Un test qui cherche « le vrai humain » accuse toujours des innocents. Avant de s'en servir, il faut dire combien, et prévoir comment ils pourront répondre.
:::

:::point id=P3 type=nombre unite="humains" reponse="180"
Sur 4 000 messages fictifs, 25 % viennent de robots. Un test accuse par erreur 6 % des humains. Combien d'humains sont accusés à tort ?
:::

## Lire rend-il meilleur ? {#S5}

:::definition id=def-ensemble titre="Aller ensemble"
Deux choses **vont ensemble** quand l'une est plus forte là où l'autre l'est aussi. Cela ne dit pas **laquelle** entraîne l'autre, ni s'il y en a une **troisième** derrière.
:::

:::exemple titre="L'étude de 2013, et celle de 2016"
En 2013, des chercheurs annoncent que lire un passage de bon roman aide, tout de suite, à deviner les émotions des autres. En 2016, d'autres recommencent, avec 792 personnes. Que trouvent-ils ?

--- solution ---

Rien, pour un seul passage. En revanche, ceux qui ont beaucoup lu dans leur vie réussissent mieux le test. Est-ce grâce aux livres ? On l'ignore. Les auteurs de 2013 contestent la façon dont l'expérience a été refaite. La discussion est encore ouverte, et c'est ainsi que la science avance : lentement, et à plusieurs.
:::

:::methode titre="Devant une phrase comme « lire rend meilleur »"
1. Demande qui a été comparé à qui.
2. Demande si l'on a tiré au sort.
3. Demande combien sont partis en route.
4. Cherche si quelqu'un a recommencé.
:::

:::attention
Il y a eu des bourreaux cultivés. Lire ne protège de rien tout seul. Cela donne des vies de plus à regarder. Ce que l'on en fait, ensuite, n'est pas écrit dans le livre.
:::

:::point id=P4 type=nombre unite="personnes" reponse="126"
Une étude fictive réunit 700 lecteurs. 10 % abandonnent. Les autres forment 5 groupes égaux. Combien de personnes par groupe ?
:::

## Comme face à un proche {#S6}

:::exemple titre="La fiche, au fond du livre"
Dans la bibliothèque de mon village, chaque livre avait une fiche, avec le nom de ceux qui l'avaient emprunté. Ma mère est morte quand j'avais neuf ans. À quinze ans, j'ai trouvé sa signature au dos d'un roman. Qu'aurais-tu fait ?

--- solution ---

Je les ai cherchés tous. J'ai lu ce qu'elle avait lu, dans l'ordre des dates. Il y avait des policiers, un livre sur les abeilles, et un été entier de Russes. Elle avait emprunté le dernier un mois avant sa mort. Sur la fiche, il n'y avait pas de date de retour. Le livre était chez nous, sur l'étagère du haut. Il avait vingt-deux ans de retard, quand je l'ai enfin rapporté. La bibliothécaire a lu le nom. Elle a regardé le mien, sur ma carte. Elle a pris son tampon, elle a mis la date du jour, et elle a repoussé le livre vers moi. « Alors, je le prolonge », a-t-elle dit.
:::

## Récapitulatif {#S7}

:::resume
Levi récite Dante, et il en témoigne. Des soldates racontent ce qu'on leur disait de taire. Une ville nie ses rats, et un nombre qui double ne prévient pas. Une loi entre dans une cour d'école. Helena prend un robot pour une femme. Lire beaucoup et comprendre les autres vont ensemble. On ignore encore pourquoi.
:::

:::references
- [levi-homme-1947] couvre : les deux éditions de *Si c'est un homme*.
- [levi-ulysse-nemla] couvre : la marche de la soupe, et les deux souvenirs.
- [guerre-femmes-nobel] couvre : le livre d'Alexievitch, et la censure.
- [peste-camus] couvre : *La Peste*, et le reproche de Barthes.
- [persepolis-cbldf] couvre : *Persépolis*, et les écoles de Chicago.
- [satrapi-1969-2026] couvre : les dates de Marjane Satrapi.
- [rur-capek] couvre : *R.U.R.* et le mot « robot ».
- [fiction-empathie-panero-2016] couvre : l'étude de 2016, et le débat.
:::
