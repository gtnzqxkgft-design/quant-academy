## Un autocollant {#S1}

:::presentation
Un programme lit très bien les panneaux, jusqu'au jour où quelqu'un cherche à le tromper. Tu calcules une petite retouche qui change sa réponse, tu comptes combien de photos y résistent, et tu mesures ce que coûte une défense.
:::

:::objectifs
- Calculer la pire retouche d'une somme, et attaquer un petit réseau par la règle de la chaîne.
- Expliquer pourquoi beaucoup de petites poussées peuvent faire un grand effet.
- Mesurer une précision robuste, et dire ce qu'elle ne prouve pas.
- Entraîner un modèle sous attaque, et chiffrer ce qu'il perd.
:::

## La pire petite retouche {#S2}

:::definition id=def-adverse titre="Exemple adverse"
C'est une entrée à peine modifiée, choisie pour que le modèle change de réponse. La retouche permise est limitée : ici, chaque entrée bouge de $\varepsilon$ au plus. Les poids du modèle, eux, ne bougent pas.
:::

:::propriete id=prop-pire titre="La pire baisse d'une somme"
Soit un score $s(x) = w_1 x_1 + \dots + w_n x_n + b$. Si chaque entrée bouge de $\varepsilon$ au plus, la plus forte baisse possible vaut $\varepsilon \,(|w_1| + \dots + |w_n|)$.
:::

:::demonstration de=prop-pire
Appelons $d_i$ la retouche de l'entrée $i$, avec $|d_i| \le \varepsilon$. Le score change de $w_1 d_1 + \dots + w_n d_n$. Chaque terme vérifie $w_i d_i \ge -|w_i|\,|d_i| \ge -\varepsilon |w_i|$. La baisse ne dépasse donc pas $\varepsilon \sum |w_i|$. Elle est atteinte en prenant $d_i = -\varepsilon$ si $w_i > 0$, et $d_i = +\varepsilon$ si $w_i < 0$.
:::

Pour un réseau, le score n'est pas une simple somme. Tout près d'une image, on le remplace par sa pente. L'article de 2015 suit la pente de l'erreur $L$ par rapport à l'entrée, notée $\nabla_x L$, et choisit $x + \varepsilon\,\mathrm{signe}(\nabla_x L)$. C'est la propriété précédente, appliquée à l'erreur et dans l'autre sens : on cherche la plus forte hausse.

:::methode titre="Attaquer un réseau à une couche cachée"
1. Calcule la couche cachée et le score $s$.
2. Calcule la pente de l'erreur par rapport au score. Pour $L = \ln(1 + e^{-s})$, elle vaut $-\frac{1}{1 + e^{s}}$.
3. Calcule la pente du score par rapport à chaque entrée : multiplie le long de chaque chemin, puis ajoute les chemins. Un neurone éteint, bloqué à 0, ferme le sien.
4. Multiplie les deux : c'est la règle de la chaîne.
5. Ajoute $\varepsilon$ fois le signe obtenu, et recalcule le vrai score.
:::

:::exemple titre="Un réseau à deux neurones"
$h_1 = \max(0,\ 3x_1 - x_2)$, $h_2 = \max(0,\ x_1 + x_2)$, $s = 2h_1 - h_2 - 1$. Au-dessus de 0, il dit « stop », et c'est la bonne réponse. On part de $x_1 = x_2 = 1$, avec $\varepsilon = 0{,}2$.

--- solution ---

Au départ, $h_1 = 2$, $h_2 = 2$ et $s = 1$. La pente de l'erreur par rapport au score vaut $-1 / (1 + e) \approx -0{,}27$.

Les deux neurones sont allumés. La pente du score vaut $2 \times 3 - 1 = 5$ pour $x_1$, et $2 \times (-1) - 1 = -3$ pour $x_2$. Celle de l'erreur vaut donc environ $-1{,}34$ et $0{,}81$.

Les signes sont $-$ et $+$. On obtient $x_1 = 0{,}8$ et $x_2 = 1{,}2$, puis $h_1 = 1{,}2$, $h_2 = 2$ et $s = -0{,}6$. La réponse a basculé.
:::

Le même calcul en Python, pour trois tailles de retouche :

:::python
```python
import math

def reseau(x1, x2):
    h1 = max(0, 3 * x1 - x2)
    h2 = max(0, x1 + x2)
    return h1, h2, 2 * h1 - h2 - 1

def pente_erreur(x1, x2):
    h1, h2, s = reseau(x1, x2)
    par_score = -1 / (1 + math.exp(s))
    par_h1 = 2 * (h1 > 0)       # 0 si le neurone est éteint
    par_h2 = -1 * (h2 > 0)
    g1 = par_score * (3 * par_h1 + par_h2)
    g2 = par_score * (-1 * par_h1 + par_h2)
    return g1, g2

def signe(v):
    return (v > 0) - (v < 0)

g1, g2 = pente_erreur(1, 1)
print('pentes', round(g1, 2), round(g2, 2))

for pas in (0, 0.2, 1):
    s = reseau(1 + pas * signe(g1), 1 + pas * signe(g2))[2]
    erreur = math.log(1 + math.exp(-s))
    print('pas', pas, 'score', round(s, 2), 'erreur', round(erreur, 2))
```
:::

L'erreur passe de 0,31 à 1,04 pour un pas de 0,2, et le score de 1 à $-0{,}6$. La pente annonçait exactement cela : $1 - 0{,}2 \times 8$. Pour un pas de 1, elle annonce $-7$, mais le vrai score est $-3$ : en route, le premier neurone s'est éteint, et la pente a changé.

:::attention
Une pente ne vaut que tout près. Avec $s(x) = 4(x - 0{,}5)^2 - 0{,}2$, un pas de 1 depuis $x = 0$ laisse le score à $0{,}8$. Deux pas de $0{,}25$ l'amènent à $-0{,}2$.
:::

:::point id=P1 type=nombre reponse="0.4"
Un score est une simple somme. Trois entrées ont pour pentes 2, −1 et 1. Chacune peut bouger de 0,1 au plus. De combien le score peut-il baisser au maximum ?
:::

## Des milliers de petits riens {#S3}

:::propriete id=prop-racine titre="Dirigé contre hasard"
Soit un score qui est une simple somme de $n$ entrées, avec des pentes de même taille $m$, et une retouche de taille $\varepsilon$. Dans le pire sens, le score bouge de $n m \varepsilon$. Avec des signes tirés au hasard, indépendamment, $+$ ou $-$ une chance sur deux, l'écart-type de son mouvement vaut $\sqrt{n}\, m \varepsilon$.
:::

:::demonstration de=prop-racine
Dans le pire sens, les $n$ poussées de taille $m\varepsilon$ s'ajoutent. Au hasard, chaque poussée vaut $+m\varepsilon$ ou $-m\varepsilon$, une chance sur deux : sa moyenne est nulle, sa variance vaut $m^2\varepsilon^2$. Les poussées sont indépendantes, donc les variances s'ajoutent : $n m^2 \varepsilon^2$. La racine donne l'écart-type. Le rapport des deux est $\sqrt{n}$.
:::

Pour 10 000 entrées, la retouche choisie pousse cent fois plus fort que l'écart-type du hasard. Un essai avec du bruit ne remplace donc pas une attaque.

:::attention
Ce calcul est démontré pour une somme, pas pour un vrai réseau. Les auteurs de l'article de 2015 défendent l'idée qu'un réseau se comporte assez souvent comme une somme, tout près d'une image, pour que cela explique sa fragilité. C'est une explication, et elle se discute. D'autres pistes existent. Le modèle peut s'appuyer sur des indices utiles mais fragiles, comme la teinte de la section 5. Un article de 2025 relie aussi cette fragilité à la superposition. Ces causes peuvent agir ensemble.
:::

:::point id=P2 type=nombre reponse="2"
Un score est une simple somme de 4 000 entrées, avec des pentes de taille 0,05. Chacune bouge de 0,01 dans le pire sens. De combien le score baisse-t-il ?
:::

## Mesurer la résistance {#S4}

:::definition id=def-robuste titre="Précision robuste"
C'est la part des photos qui restent bien lues quelle que soit la retouche permise. Elle s'annonce avec la taille $\varepsilon$ de cette retouche. Une photo mal lue au départ compte comme perdue.
:::

:::methode titre="Annoncer une robustesse"
1. Dis qui attaque, et ce qu'il a le droit de changer.
2. Mesure la précision ordinaire.
3. Attaque chaque photo de plusieurs façons, et garde la pire.
4. Compte ce qui tient, sur toutes les photos.
5. Donne le nombre avec la retouche et les attaques essayées.
:::

Une attaque donne un plafond : la vraie précision robuste ne peut pas être plus haute que celle mesurée. Une preuve donne un plancher. Entre les deux, on ne sait pas.

:::attention
La confiance affichée ne protège pas. Dans l'exemple de 2015, le réseau donne 57,7 % au panda et 99,3 % au faux gibbon. Et une défense qui rend la pente nulle, par exemple en arrondissant, cache la direction sans supprimer la faille.
:::

:::point id=P3 type=nombre reponse="66" unite="%"
Sur 50 photos, 44 sont bien lues. Sous attaque, 11 de ces bonnes réponses basculent. Quelle est la précision robuste, en % ?
:::

## Se défendre, et à quel prix {#S5}

:::definition id=def-entrainement titre="Entraînement robuste"
À chaque tour, on cherche la pire retouche de chaque photo, puis on corrige les poids pour réduire l'erreur sur ces photos retouchées. Pour un score qui est une simple somme, cela revient à retirer $\varepsilon \sum |w_i|$ à la marge avant de calculer l'erreur.
:::

Voici un monde inventé de dix vrais panneaux stop. La forme vaut 1, sauf pour un panneau où elle vaut −1. La teinte vaut toujours 0,2. Le score est une somme : un poids pour la forme, un poids pour la teinte. D'autres panneaux, exactement opposés, donneraient les mêmes corrections.

On entraîne deux fois le même modèle, sur les mêmes données et depuis les mêmes poids. La seule différence est la retouche $e$ subie pendant l'entraînement : 0, puis 0,3. Les poids restent positifs ou nuls, donc la pire retouche retire $e$ à chaque indice.

:::python
```python
import math

formes = [1] * 9 + [-1]
teinte = 0.2

def entraine(e):
    a, b = 1, 1                      # poids de la forme, de la teinte
    for tour in range(2000):
        da, db = 0, 0
        for forme in formes:
            x, z = forme - e, teinte - e          # la pire retouche
            surprise = 1 / (1 + math.exp(a * x + b * z))
            da = da + surprise * x / 10
            db = db + surprise * z / 10
        a, b = max(0, a + da), max(0, b + db)     # un pas de descente
    return a, b

def precision(a, b, e):
    bons = 0
    for forme in formes:
        if a * (forme - e) + b * (teinte - e) > 0:
            bons = bons + 1
    return bons * 10

for nom, e in (('ordinaire', 0), ('robuste', 0.3)):
    a, b = entraine(e)
    print(nom, 'forme', round(a, 1), 'teinte', round(b, 1))
    print('   sans attaque', precision(a, b, 0), '%')
    print('   attaque 0.3 ', precision(a, b, 0.3), '%')
```
:::

| Entraînement | Poids de la forme | Poids de la teinte | Sans attaque | Attaque de 0,3 |
|---|---|---|---|---|
| Ordinaire | environ 1,1 | environ 19 | 100 % | 0 % |
| Robuste | environ 2 | 0 | 90 % | 90 % |

Personne n'a choisi ces poids. L'entraînement ordinaire monte la teinte, car elle seule permet de lire le dixième panneau. L'entraînement robuste voit une teinte de $0{,}2 - 0{,}3 = -0{,}1$ : elle nuit, et son poids descend jusqu'à 0. Il garde la forme, et renonce au dixième panneau.

La robustesse coûte ici 10 points de précision ordinaire, et en rapporte 90 sous attaque. Ce prix vient des données : si la forme ne se trompait sur aucun panneau, il serait nul. Il dépend aussi de la retouche à craindre : sous 0,2, la teinte attaquée garde le bon signe.

Il reste un coût en temps. Ici, la pire retouche est connue d'avance. Pour un réseau, il faut la chercher : avec $k$ passages d'attaque avant chaque correction, l'entraînement dure environ $k + 1$ fois plus longtemps, si tous les passages coûtent autant.

:::point id=P4 type=nombre reponse="18" unite="h"
Un entraînement ordinaire dure 6 heures. On ajoute 2 passages d'attaque avant chaque correction, chacun aussi long qu'une correction. Combien d'heures en tout ?
:::

## Comme en entretien {#S6}

:::exemple titre="« Faut-il payer pour la version robuste ? »"
Un service lit des chèques photographiés par les clients (exemple inventé). La version actuelle lit juste 95 % des images ordinaires et 20 % des images truquées. La version robuste : 90 % et 65 %. Que conseilles-tu ?

--- solution ---

Raisonne d'abord sur la menace : ici, le client envoie lui-même l'image, donc il peut la truquer. Appelle $q$ la part d'images truquées. Les deux versions se valent quand $5(1 - q) = 45q$, soit $q = 10\,\%$, si toutes les erreurs coûtent autant. Mais une image truquée mal lue coûte sans doute plus cher. Si elle coûte neuf fois plus, l'égalité devient $5(1 - q) = 405q$, soit environ 1,2 %.

En deux phrases : « À coût égal, la version robuste gagne au-delà de 10 % d'images truquées ; si une fraude coûte neuf fois une erreur ordinaire, elle gagne dès 1,2 % environ. Je demande donc d'abord le coût d'une fraude et leur fréquence, puis je vérifie les 65 % avec une attaque plus forte. »
:::

## Récapitulatif {#S7}

:::resume
- La pire baisse d'une somme : le pas, fois les tailles des pentes.
- Pour un réseau : le signe de la pente, puis un petit pas.
- Beaucoup de poussées invisibles font un grand effet.
- Une attaque qui échoue ne prouve pas la solidité.
- Une robustesse s'annonce avec une taille de retouche.
- L'entraînement robuste coûte du calcul, parfois de la précision.
:::

:::references
- [goodfellow-2015] couvre : l'attaque par le signe de la pente de l'erreur, son explication par les auteurs, et l'exemple du panda pris pour un gibbon. En anglais.
- [superposition-compression-2025] couvre : un lien entre la superposition et la fragilité face aux attaques. En anglais.
:::
