## Deux minutes au lieu de quarante {#S1}

:::presentation
Une réponse arrive en deux minutes, et le gain semble évident. Il ne l'est pas. Tu vas compter tout ton temps, savoir à partir de combien d'usages un effort se rembourse, mettre un prix sur les erreurs, puis décider ce que tu confies, ce que tu partages et ce que tu gardes.
:::

:::objectifs
- Calculer un gain net, relecture et corrections comprises.
- Trouver le nombre d'usages qui rembourse une préparation.
- Ajouter le coût des erreurs qui passent.
- Décider : confier, partager ou garder.
:::

## Le gain net {#S2}

:::definition id=def-gain titre="Gain net"
Le gain net est ton temps sans IA, moins **tout** ton temps avec : demander, attendre devant l'écran, relire, corriger. En pourcentage, on le rapporte au temps sans IA.
:::

L'impression ne suffit pas. Début 2025, une étude a tiré au sort des tâches réelles, avec ou sans IA, chez des développeurs expérimentés. Ils pensaient aller plus vite avec l'IA ; ils allaient plus lentement. Une suite, publiée en 2026, est plus incertaine et penche plutôt vers un gain : les outils et les habitudes changent. Les deux études disent la même chose sur la méthode : mesure.

:::point id=P1 type=nombre reponse="25"
Une tâche de 50 minutes. Avec l'IA : 10 minutes pour demander, 15 pour relire et corriger. Minutes gagnées ?
:::

## Quand l'effort se rembourse {#S3}

:::propriete id=prop-equilibre titre="Nombre d'usages à l'équilibre"
Si une préparation coûte $b$ minutes et que chaque usage en fait gagner $g$, elle est remboursée après $b \div g$ usages.
:::

:::demonstration de=prop-equilibre
Après $n$ usages, le gain net vaut $n \times g - b$. Il est nul quand $n \times g = b$, donc quand $n = b \div g$.
:::

:::point id=P2 type=nombre reponse="15"
60 minutes de préparation, 4 minutes gagnées à chaque usage. Combien d'usages pour l'équilibre ?
:::

## Les erreurs qui passent {#S4}

Voici un journal de cinq tâches, avec tout ce qui compte. Lance le programme, puis remplace les nombres par les tiens :

:::python
```python
# tâche, sans IA, avec IA, usages,
# erreurs qui passent, minutes par erreur
journal = [
    ('compte rendu', 40, 25, 12, 0, 0),
    ('tri de courriels', 10, 4, 60, 3, 20),
    ('note de synthèse', 90, 95, 4, 0, 0),
    ('réponse client', 8, 3, 80, 6, 45),
    ('traduction', 30, 12, 10, 1, 60),
]

total = 0
for nom, sans, avec, n, err, prix in journal:
    brut = (sans - avec) * n
    net = brut - err * prix
    total = total + net
    print(nom, ': brut', brut, ', net', net)

print('total :', total, 'minutes')
print('en heures :', round(total / 60, 1))
```
:::

La réponse aux clients semblait la meilleure tâche : 400 minutes de gain brut. Avec ses six erreurs, il en reste 130. La note de synthèse, elle, fait perdre 20 minutes. Au total, 710 minutes sont gagnées, soit 11,8 heures, au lieu des 1 100 minutes que donnait le calcul sans les erreurs.

:::point id=P3 type=nombre reponse="140"
100 réponses, 2 minutes gagnées sur chacune. 3 erreurs passent, et chacune coûte 20 minutes. Gain net, en minutes ?
:::

## Confier, partager, garder {#S5}

:::propriete id=prop-partie titre="Accélérer une partie"
Un travail dure $T$ heures. Si $a$ heures vont $k$ fois plus vite, le nouveau total est $T - a + a \div k$. Il ne descend jamais sous $T - a$.
:::

:::demonstration de=prop-partie
Les $T - a$ autres heures ne changent pas. Les $a$ heures accélérées en prennent $a \div k$, un nombre toujours positif.
:::

:::methode titre="Trois décisions"
1. **Confier** : répétitif, règle claire, erreur sans gravité, contrôle par échantillon.
2. **Partager** : l'IA prépare, tu juges et tu signes.
3. **Garder** : ce qui engage une personne, ou ce que tu dois encore apprendre à faire.
:::

:::point id=P4 type=nombre reponse="8"
Un travail de 10 heures. L'IA rend 4 de ces heures deux fois plus rapides. Nouveau total, en heures ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Combien l'IA vous fait-elle gagner ? »"
La question attend un chiffre. La bonne réponse montre comment il est obtenu.

--- solution ---

« J'ai tenu un journal pendant deux semaines, sur vingt demandes. Quatorze m'ont fait gagner du temps, relecture comprise. Trois n'ont rien changé. Trois m'ont ralenti : je les fais de nouveau à la main. Au total, environ trois heures par semaine. J'ai aussi attrapé une erreur de montant à la relecture ; sans elle, le gain de la semaine disparaissait. » Des succès, des échecs, une mesure, une erreur attrapée.
:::

:::attention
Le temps gagné n'est pas le seul résultat. Une IA peut aussi améliorer un travail sans l'accélérer, ou l'accélérer en t'empêchant d'apprendre. Note les deux.
:::

## Récapitulatif {#S7}

:::resume
- Gain net : tout ton temps, relecture comprise.
- Équilibre : préparation divisée par le gain d'un usage.
- Une erreur rare et chère peut effacer le gain.
- Accélérer une partie ne change que cette partie.
- Mesurer, décider, remesurer.
:::

:::references
- [metr-developpeurs-ia] couvre : écart entre l'impression et la mesure chez des développeurs expérimentés, et suite de 2026 ; article non relu en entier, en anglais.
:::
