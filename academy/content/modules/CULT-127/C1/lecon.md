## Un plan de salle {#S1}

:::presentation
« Gauche » et « droite » viennent d'une salle, à Versailles, en 1789. Depuis, les deux mots ont voyagé, des idées ont changé de côté, et l'on s'en sert encore chaque jour. Que disent-ils, et que cachent-ils ? Ce chapitre ouvre un cours sur cinq familles d'idées. Il ne nomme aucun parti d'aujourd'hui, et il ne dit pas quel côté a raison.
:::

:::objectifs
- Raconter d'où viennent les deux mots.
- Montrer une idée qui a changé de côté.
- Distinguer une tendance et une personne.
- Expliquer ce qu'un seul axe laisse dehors.
:::

## Des places dans une salle {#S2}

:::definition id=def-places titre="Gauche et droite, au départ"
Deux **côtés d'une assemblée**, vus depuis la place du **président**. En septembre 1789, ceux qui veulent laisser au roi un pouvoir de blocage entier sont **à sa droite**, aux places d'honneur. Les autres sont **à sa gauche**.
:::

:::exemple titre="Le veto du roi"
Le 11 septembre 1789, l'Assemblée décide si le roi pourra refuser une loi. Par 673 voix contre 325, et 11 voix perdues, elle choisit un veto qui retarde, sans bloquer pour de bon. Comment lire ce vote ?

--- solution ---

Il y a 1 009 votants. Parmi ceux qui disent pour ou contre, 673 ÷ 998 = 67 % choisissent le veto qui retarde. Les cases débordent dès ce jour-là : Mounier défend le veto du roi sans être du camp des grands nobles. Une même main levée peut cacher deux raisons.
:::

:::attention
Le président et le public se font face. Ce qui est à droite pour l'un est à gauche pour l'autre.
:::

:::point id=P1 type=nombre unite="%" reponse="70"
Une assemblée fictive vote : 210 voix pour, 90 contre. Quelle part des voix est pour, en pour cent ?
:::

## Une idée change de côté {#S3}

:::definition id=def-etiquette titre="Une idée « de gauche » ou « de droite »"
Une idée que ce camp **défend**, dans un **pays**, à une **date**. Le mot dit qui la porte. Il ne dit ni si elle est bonne, ni si elle restera de ce côté.
:::

:::exemple titre="Les colonies, en 1885"
En juillet 1885, la Chambre des députés débat des colonies. Jules Ferry, un républicain, les défend. Les droites royaliste et nationaliste contestent leur coût. Clemenceau, à l'extrême gauche de l'époque, les refuse au nom du droit. Que devient la phrase « la droite a toujours voulu les colonies » ?

--- solution ---

Elle tombe, à cause du mot « toujours ». Il y avait des gens pour et contre des deux côtés, avec des raisons différentes : l'argent, la puissance, le droit des peuples. Plus tard, les camps se sont rangés autrement. Pour savoir ce qu'un camp pensait, il faut une date et une source.
:::

:::attention
Ce que les colonies ont fait aux peuples colonisés se juge sur les faits. Savoir qui les défendait en 1885 ne les excuse pas et ne condamne aucun parti d'aujourd'hui.
:::

:::point id=P2 type=nombre unite="voix" reponse="120"
Une assemblée fictive. À gauche, 120 sièges, et 50 % votent la loi. À droite, 200 sièges, et 30 % la votent. Combien de voix en tout ?
:::

## Une tendance, pas une personne {#S4}

:::definition id=def-tendance titre="Une tendance"
Une réponse **plus fréquente** dans un groupe que dans un autre. Elle décrit **le groupe**. Elle ne permet pas de savoir ce que pense **une personne**.
:::

:::exemple titre="Ce qui resterait des deux mots"
Les deux mots ont-ils encore un sens commun, d'un pays à l'autre ?

--- solution ---

**Oui, en partie.** Dans 27 pays d'Europe, entre 2008 et 2016, accepter davantage les écarts de richesse va avec le fait de se dire de droite, à l'Ouest comme à l'Est. **Pas si vite**, répondent d'autres chercheurs : le sens des deux mots change entre l'Ouest et l'Est. Le débat continue. Et « accepter » un écart n'est pas l'aimer : on peut y voir la récompense d'un effort, ou un mal dont le remède serait pire.
:::

:::attention
« Il est de droite, donc il pense que » : arrête-toi au mot « donc ».
:::

:::point id=P3 type=nombre unite="personnes" reponse="200"
Un sondage fictif. Sur 500 personnes d'un groupe, 60 % suivent la tendance. Combien ne la suivent pas ?
:::

## Un seul axe ne suffit pas {#S5}

:::definition id=def-axe titre="Un axe politique"
Une **ligne** sur laquelle on range les avis. Elle est **utile** pour comparer, et elle **écrase** tout ce qui ne va pas dans sa direction : l'argent, les mœurs, la nation, la nature sont des questions différentes.
:::

:::propriete id=prop-facons titre="Compter les façons de répondre"
Avec $k$ questions et $a$ réponses possibles à chacune, il y a $a^k$ façons différentes de répondre à tout.
:::

:::demonstration de=prop-facons
Pour la première question, il y a $a$ choix. Pour chacun de ces choix, il y a encore $a$ choix à la deuxième question : cela fait $a \times a$ façons. Pour chacune, encore $a$ choix à la troisième. À chaque question, on multiplie par $a$. Après $k$ questions, on a multiplié $k$ fois : $a^k$.
:::

:::python
```python
for k in range(1, 7):
    print(k, 2 ** k, 3 ** k)
```
```sortie
1 2 3
2 4 9
3 8 27
4 16 81
5 32 243
6 64 729
```
:::

:::methode titre="Écouter une idée de l'autre camp"
1. Redis-la en une phrase, sans nommer le camp.
2. Donne son meilleur argument.
3. Donne la critique la plus solide.
4. Regarde qui la défend, et qui la défendait avant.
5. Dis ce que tu en penses, et ce qui te ferait changer.
:::

:::attention
Nos cinq familles d'idées ne sont pas cinq camps. Une même personne peut en habiter deux ou trois.
:::

:::point id=P4 type=nombre unite="façons" reponse="8"
On pose trois questions, et l'on répond à chacune par oui ou par non. Combien de façons différentes de répondre à tout ?
:::

## Comme face à un proche {#S6}

:::exemple titre="Deux voix qui s'annulent"
Mon grand-père et Lucien étaient amis depuis l'école. À chaque élection, ils votaient l'un contre l'autre. Ils y allaient ensemble, à neuf heures, et ils en riaient : « On s'annule. » Ils auraient pu rester couchés. Ensuite, ils prenaient un café. Cela a duré quarante ans. Puis Lucien est mort, en janvier, et l'on a voté en avril. Qu'a fait mon grand-père ?

--- solution ---

Il a mis sa veste, et il y est allé seul, à neuf heures. Il est resté longtemps derrière le rideau. L'assesseur a toussé. Quand il est sorti, il avait les yeux rouges, et il a mis l'enveloppe dans l'urne sans regarder personne. Au café, il a commandé deux tasses. « Alors ? » lui ai-je demandé. Il a tourné sa cuillère. « J'ai pris son bulletin », a-t-il dit. « Et puis je l'ai entendu rigoler. » Il a bu une gorgée. « Alors j'ai voté comme d'habitude. Il aurait été vexé. »
:::

## Récapitulatif {#S7}

:::resume
Gauche et droite sont d'abord deux côtés d'une salle, en 1789. Les mots disent qui défend une idée, ici et maintenant : en 1885, les camps étaient rangés autrement. Une tendance décrit un groupe, pas une personne. Un seul axe aide à comparer et cache le reste. Demande : sur quelle question ?
:::

:::references
- [larousse-droite] couvre : l'origine des deux mots, et le cas de Mounier.
- [veto-1789] couvre : le vote du 11 septembre 1789.
- [herodote-droite-gauche] couvre : le débat de juillet 1885.
- [lindqvist-2020] couvre : l'enquête dans 27 pays d'Europe, et les travaux contraires qu'elle discute.
:::
