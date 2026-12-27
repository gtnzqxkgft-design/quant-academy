"""Builds a compiled content folder where PHYS-101.C1 is a chapter of « manipuler » cards, for
app/e2e/manipuler.mjs: one card per figure, each with its K question. Only PHYS-101 is compiled.
Nothing is written in academy/content.

    python3 app/e2e/fixture_manipuler.py <dossier de sortie>             (from the repository root)
    python3 app/e2e/fixture_manipuler.py <dossier de sortie> --maths
    python3 app/e2e/fixture_manipuler.py <dossier de sortie> --analyse

The first one has the figures of motion (position with one then two ships, vecteurs with two then
four sliders, acceleration, pas_a_pas); `--maths` those of functions and chance (fonction, loi,
frequence), one card per family; `--analyse` those of calculus and linear algebra (secante, limite,
combinaison, matrice), whose questions are typed in every form of answer: a vector, a matrix, a line,
an interval, a limit, an expression.
"""

from __future__ import annotations

import sys
from pathlib import Path

from fixture import build

CARTES_TOML = r"""
[[notion]]
id = 'PHYS-101.C1:vitesse'
titre = '''Vitesse et graphe de la position'''
competence = 'PHYS-101:unites_si'

[[notion]]
id = 'PHYS-101.C1:vecteurs'
titre = '''Composantes d'un vecteur'''
competence = 'PHYS-101:unites_si'

[[notion]]
id = 'PHYS-101.C1:acceleration'
titre = '''Mouvement accéléré'''
competence = 'PHYS-101:unites_si'

[[question]]
id = 'PHYS-101.C1.K01'
type = 'nombre'
niveau = 1
competences = ['PHYS-101:unites_si']
enonce = '''Une sonde avance en ligne droite à vitesse constante. À l'instant $0$, elle est à la position $-10$ m ; après $8$ s, elle est à la position $14$ m. Quelle est sa vitesse, en m/s ?'''
reponse = '3'
unite = 'm/s'
verif = { calcul = '(14 + 10) / 8' }
indices = ['''De combien de mètres la position a-t-elle changé en $8$ s ?''']
solution = '''La position passe de $-10$ m à $14$ m : elle change de $24$ m en $8$ s. La vitesse est $24 \div 8 = 3$ m/s.'''

[[question.piege]]
reponse = '1.75'
erreur = 'methode:depart_oublie'
retour = '''$14 \div 8$ suppose un départ à la position $0$. D'où part la sonde ?'''

[[question]]
id = 'PHYS-101.C1.K02'
type = 'nombre'
niveau = 1
competences = ['PHYS-101:unites_si']
enonce = '''Un cargo a $20$ km d'avance et roule à $3$ km/h. Un rover part au même instant, à $8$ km/h, dans le même sens. Au bout de combien d'heures le rover rattrape-t-il le cargo ?'''
reponse = '4'
unite = 'h'
verif = { calcul = '20 / (8 - 3)' }
solution = '''Chaque heure, le rover reprend $8 - 3 = 5$ km. Il faut $20 \div 5 = 4$ h.'''

[[question.piege]]
reponse = '2.5'
erreur = 'methode:cargo_immobile'
retour = '''$20 \div 8$ suppose que le cargo ne bouge pas. Pendant ce temps, où va-t-il ?'''

[[question]]
id = 'PHYS-101.C1.K03'
type = 'probleme'
niveau = 1
competences = ['PHYS-101:unites_si']
enonce = '''Le vent a pour composantes $(-1 ; 2)$ m/s. Par rapport au sol, un drone doit avancer à $(3 ; 4)$ m/s. Sa vitesse par rapport à l'air s'ajoute à celle du vent.'''
solution = '''On cherche $\vec a$ tel que $\vec a + \vec b = (3 ; 4)$ : on soustrait composante par composante.'''

[[question.partie]]
id = 'a'
type = 'nombre'
enonce = '''Quelle est la composante horizontale de sa vitesse par rapport à l'air, en m/s ?'''
reponse = '4'
verif = { calcul = '3 - (-1)' }
solution = '''$3 - (-1) = 4$.'''

[[question.partie]]
id = 'b'
type = 'nombre'
enonce = '''Et la composante verticale, en m/s ?'''
reponse = '2'
verif = { calcul = '4 - 2' }
solution = '''$4 - 2 = 2$.'''

[[question]]
id = 'PHYS-101.C1.K04'
type = 'nombre'
niveau = 1
competences = ['PHYS-101:unites_si']
enonce = '''Une fusée part du repos avec une accélération constante de $3$ m/s². Quelle distance parcourt-elle pendant les $6$ premières secondes, en mètres ?'''
reponse = '54'
unite = 'm'
verif = { calcul = '3 * 6^2 / 2' }
solution = '''À $6$ s, la vitesse vaut $3 \times 6 = 18$ m/s. L'aire du triangle sous la vitesse est $6 \times 18 \div 2 = 54$ m.'''

[[question.piege]]
reponse = '108'
erreur = 'methode:vitesse_finale_partout'
retour = '''$18 \times 6$ suppose que la fusée va à $18$ m/s dès le départ. Quelle est la forme de l'aire sous la vitesse ?'''

[[question]]
id = 'PHYS-101.C1.K05'
type = 'qcm'
niveau = 1
competences = ['PHYS-101:unites_si']
enonce = '''On calcule une chute pas à pas, avec un pas de temps $\Delta t$ constant. On divise $\Delta t$ par $2$. Que devient l'écart entre la position calculée et la position exacte, à la fin de la chute ?'''
solution = '''L'écart est proportionnel au pas de temps : un pas deux fois plus petit donne un écart deux fois plus petit.'''

[[question.choix]]
texte = '''Il est divisé par $2$'''
correct = true

[[question.choix]]
texte = '''Il ne change pas'''
erreur = 'notion:ecart_constant'
retour = '''Règle $\Delta t$ sur $1$ s, puis sur $0{,}5$ s. L'écart affiché est-il le même ?'''

[[question.choix]]
texte = '''Il est divisé par $4$'''
erreur = 'notion:ecart_carre'
retour = '''Compare l'écart pour $1$ s et pour $0{,}5$ s. Combien de fois le second tient-il dans le premier ?'''

[[question]]
id = 'PHYS-101.C1.K06'
type = 'nombre'
niveau = 1
competences = ['PHYS-101:unites_si']
enonce = '''Deux moteurs poussent un satellite dans deux directions perpendiculaires, avec des forces de $3$ N et de $4$ N. Quelle est la norme de la force totale, en newtons ?'''
reponse = '5'
unite = 'N'
verif = { calcul = 'sqrt(3^2 + 4^2)' }
solution = '''Les deux forces sont les côtés d'un rectangle, la somme en est la diagonale : $\sqrt{3^2 + 4^2} = 5$ N.'''

[[question.piege]]
reponse = '7'
erreur = 'methode:normes_ajoutees'
retour = '''$3 + 4$ ajoute les longueurs. Les deux flèches ont-elles la même direction ?'''
"""

CARTES_MD = r"""## Grandeurs, valeurs et unités {#S1}

:::manipuler modele=position ref=K01 kp=PHYS-101.C1:vitesse titre="Une sonde, une droite" x0=-10 v=1 v_min=-3 v_max=5 v_pas=0.5 t=0 t_min=0 t_max=10 t_pas=0.5
Règle la vitesse pour que la sonde soit à $14$ m quand le chronomètre affiche $8$ s.
--- apres ---
La vitesse est la pente de la droite : en $2$ s, la position monte de $6$ m, donc de $3$ m par seconde.
:::

:::manipuler modele=position ref=K02 kp=PHYS-101.C1:vitesse titre="Le rover et le cargo" x0=0 v=8 x0b=20 vb=3 t=0 t_min=0 t_max=8 t_pas=0.5 nom_a=rover nom_b=cargo unite_x=km unite_t=h
Fais avancer le temps jusqu'à ce que le rover rejoigne le cargo.
--- apres ---
Les deux droites se croisent quand les deux véhicules sont au même endroit au même instant.
:::

:::manipuler modele=vecteurs ref=K03 kp=PHYS-101.C1:vecteurs titre="Voler dans le vent" ax=1 ax_min=-5 ax_max=5 ax_pas=1 ay=0 ay_min=-5 ay_max=5 ay_pas=1 bx=-1 by=2 unite_x="m/s" nom_a=drone nom_b=vent
Règle la vitesse du drone pour que la somme soit $(3 ; 4)$. Tu peux aussi tirer la flèche.
--- apres ---
Les composantes s'ajoutent une par une : $4 + (-1) = 3$ et $2 + 2 = 4$.
:::

:::manipuler modele=acceleration ref=K04 kp=PHYS-101.C1:acceleration titre="Décollage" v0=0 a=1 a_min=-2 a_max=4 a_pas=0.5 t=0 t_min=0 t_max=8 t_pas=0.5 masquer=x confiance=oui
Règle l'accélération sur $3$ m/s², amène le temps à $6$ s, puis calcule l'aire du triangle sous la vitesse.
--- apres ---
L'aire sous la vitesse est la distance parcourue : un triangle de base $6$ s et de hauteur $18$ m/s.
:::

:::manipuler modele=pas_a_pas ref=K05 kp=PHYS-101.C1:acceleration titre="Une chute, pas à pas" x0=80 a=-9.81 dt=1 dt_min=0.1 dt_max=1 dt_pas=0.1 t_max=4 lettre=h
Compare l'écart final pour un pas de $1$ s et pour un pas de $0{,}5$ s.
--- apres ---
L'écart suit le pas de temps : deux fois plus de pas, deux fois moins d'écart.
:::

:::manipuler modele=vecteurs ref=K06 kp=PHYS-101.C1:vecteurs titre="Deux moteurs" ax=1 ax_min=-5 ax_max=5 ax_pas=1 ay=1 ay_min=-5 ay_max=5 ay_pas=1 bx=-1 bx_min=-5 bx_max=5 bx_pas=1 by=2 by_min=-5 by_max=5 by_pas=1 unite_x=N
Règle $\vec a$ sur $(3 ; 0)$ et $\vec b$ sur $(0 ; 4)$, puis lis la norme de la somme.
--- apres ---
La somme est la diagonale du rectangle : sa norme n'est pas la somme des normes.
:::

:::recap refs=E01
:::
"""


def question(number: int, enonce: str, reponse: str, calcul: str, solution: str, extra: str = '', kind: str = 'nombre') -> str:
    return f"""
[[question]]
id = 'PHYS-101.C1.K{number:02d}'
type = '{kind}'
niveau = 1
competences = ['PHYS-101:unites_si']
enonce = '''{enonce}'''
reponse = '{reponse}'
{extra}
verif = {{ calcul = '{calcul}' }}
solution = '''{solution}'''
"""


NOTIONS = """
[[notion]]
id = 'PHYS-101.C1:fonctions'
titre = '''Lire une fonction'''
competence = 'PHYS-101:unites_si'

[[notion]]
id = 'PHYS-101.C1:hasard'
titre = '''Mesurer le hasard'''
competence = 'PHYS-101:unites_si'
"""

# (kp, title, figure, instruction, after, question): the figures are the examples of V2.md §3.3.
MATHS: tuple[tuple[str, str, str, str, str, tuple[str, ...]], ...] = (
    ('fonctions', 'Le résultat d\'une position',
     'modele=fonction famille=affine m=1 m_min=-5 m_max=5 m_pas=1 p=50 x=0 x_min=0 x_max=40 x_pas=1 '
     'nom_x="hausse du cours" nom_y="résultat" unite_x=€ unite_y=€ masquer=racines',
     'Règle la pente pour perdre $2$ € par euro de hausse, puis cherche où le résultat s\'annule.',
     'La pente est ce que la position gagne ou perd quand le cours monte de $1$ €.',
     ('Une position rapporte $50$ € si le cours ne bouge pas. Chaque euro de hausse lui fait perdre $2$ €. '
      'Pour quelle hausse, en euros, son résultat est-il nul ?', '25', '50 / 2',
      'On résout $50 - 2x = 0$ : $x = 25$ €.', "unite = '€'")),
    ('fonctions', 'Le meilleur écart de prix',
     'modele=fonction famille=trinome a=-1 b=4 b_min=2 b_max=8 b_pas=1 c=-5 x=0 x_min=0 x_max=8 x_pas=0.5 '
     'y_min=-6 y_max=12 masquer=sommet',
     'Règle $b$ sur $6$, puis fais avancer $x$ jusqu\'au point le plus haut.',
     'Le sommet est au milieu des deux racines, $1$ et $5$.',
     ('Le bénéfice d\'un teneur de marché, en milliers d\'euros par jour, vaut $-x^2 + 6x - 5$ quand il affiche un '
      'écart de $x$ centimes entre achat et vente. Pour quel écart, en centimes, est-il le plus grand ?', '3',
      '-6 / (2 * (-1))', 'Le sommet est en $x = -b / (2a) = -6 / (-2) = 3$.')),
    ('fonctions', 'Doubler son capital',
     'modele=fonction famille=exponentielle u0=1000 taux=0.05 x=0 x_min=0 x_max=30 x_pas=1 niveau=2000 '
     'compare=affine compare_m=50 compare_p=1000 nom_a="intérêts composés" nom_b=simples nom_y=capital unite_x=ans '
     'unite_y=€ masquer=antecedent lettre=n',
     'Fais avancer les années jusqu\'à ce que le capital composé dépasse $2\\,000$ €.',
     'Avec des intérêts simples, il aurait fallu $20$ ans.',
     ('Un capital de $1\\,000$ € rapporte $5\\ \\%$ par an, intérêts composés. Au bout de combien d\'années entières '
      'dépasse-t-il $2\\,000$ € ?', '15', 'ceil(ln(2) / ln(1.05))', '$1{,}05^{14} \\approx 1{,}98$ et $1{,}05^{15} \\approx 2{,}08$ : '
      'il faut $15$ ans.')),
    ('fonctions', 'Le taux qui multiplie par dix',
     'modele=fonction famille=exponentielle u0=1000 taux=0.02 taux_min=0.01 taux_max=0.12 taux_pas=0.01 x_min=0 '
     'x_max=40 niveau=10000 echelle=log unite_x=ans unite_y=€',
     'Monte le taux jusqu\'à ce que la droite atteigne $10\\,000$ € avant $40$ ans.',
     'Sur un axe logarithmique, une croissance à taux constant est une droite.',
     ('Quel est le plus petit taux annuel, en pourcentage entier, qui transforme $1\\,000$ € en plus de $10\\,000$ € '
      'en $40$ ans ?', '6', 'ceil(100 * (10^(1/40) - 1))', '$1{,}05^{40} \\approx 7{,}0$ et $1{,}06^{40} \\approx 10{,}3$ : '
      'il faut $6\\ \\%$.')),
    ('fonctions', 'Compter les doublements',
     'modele=fonction famille=logarithme base=2 x=1 x_min=1 x_max=64 x_pas=1 masquer=image',
     'Amène $x$ sur $32$ et lis la hauteur du point.',
     'Le logarithme de base $2$ compte les doublements.',
     ('Un capital est multiplié par $32$. Combien de fois a-t-il doublé ?', '5', 'ln(32) / ln(2)', '$2^5 = 32$.')),
    ('fonctions', 'Acheter un call',
     'modele=fonction famille=option k=100 prime=4 prime_min=2 prime_max=20 prime_pas=2 x=60 x_min=60 x_max=150 x_pas=2 '
     'nom_x="cours final" nom_y=gain unite_x=€ unite_y=€ masquer=seuil lettre=s',
     'Règle la prime sur $8$ €, puis fais monter le cours jusqu\'au gain nul.',
     'Sous le prix d\'exercice, la perte est la prime, jamais plus.',
     ('Un call de prix d\'exercice $100$ € coûte $8$ €. À partir de quel cours final, en euros, l\'acheteur '
      'rentre-t-il dans ses frais ?', '108', '100 + 8', '$x - 100 - 8 = 0$ donne $x = 108$ €.', "unite = '€'")),
    ('fonctions', 'Put ou call',
     'modele=fonction famille=option type=put k=100 prime=6 x=130 x_min=60 x_max=140 x_pas=5 trace=complet '
     'compare=option compare_k=100 compare_prime=8 nom_a=put nom_b=call unite_x=€ unite_y=€ masquer=image lettre=s',
     'Fais tomber le cours à $80$ € et lis le gain du put.',
     'Le put gagne quand le cours baisse, le call quand il monte.',
     ('Un put de prix d\'exercice $100$ € a coûté $6$ €. Le cours final est $80$ €. Quel est le gain, en euros ?', '14',
      '100 - 80 - 6', 'On vend $100$ € ce qui en vaut $80$ : $20 - 6 = 14$ €.', "unite = '€'")),
    ('hasard', 'Un modèle de risque à l\'épreuve',
     'modele=loi famille=binomiale n=100 p=0.05 seuil=5 seuil_min=0 seuil_max=16 seuil_pas=1 nom_x=dépassements',
     'Monte le seuil jusqu\'à ce que la probabilité affichée passe sous $5\\ \\%$.',
     'Dix dépassements ou plus : le modèle est sans doute faux.',
     ('Une perte dépasse la limite prévue avec une probabilité de $0{,}05$ chaque jour, indépendamment des autres. Sur '
      '$100$ jours, quel est le plus petit $k$ tel que $P(X \\geq k)$ soit inférieure à $0{,}05$ ?', '10', '10',
      '$P(X \\geq 9) \\approx 0{,}063$ et $P(X \\geq 10) \\approx 0{,}028$.')),
    ('hasard', 'Le prix juste d\'un pari',
     'modele=loi famille=finie valeurs=-10,0,25 probas=0.5,0.2,0.3 mise=0 mise_min=0 mise_max=5 mise_pas=0.5 '
     'nom_x="gain net" unite_x=€',
     'Augmente la mise jusqu\'à ce que l\'espérance soit nulle.',
     'Une mise retire la même somme à chaque gain : l\'espérance baisse d\'autant, l\'écart-type ne bouge pas.',
     ('Un pari rapporte $25$ € avec une probabilité de $0{,}3$, $0$ € avec $0{,}2$ et fait perdre $10$ € avec $0{,}5$. '
      'Quelle mise, en euros, le rend équitable ?', '2.5', '25 * 0.3 - 10 * 0.5', '$25 \\times 0{,}3 - 10 \\times 0{,}5 = 2{,}5$ €.',
      "unite = '€'")),
    ('hasard', 'Attendre un six',
     'modele=frequence famille=de favorables=6 graine=7 n=0 n_min=0 n_max=600 n_pas=10 masquer=probabilite',
     'Lance le dé et regarde vers quelle valeur va la fréquence.',
     'La fréquence s\'approche de $1/6$, sans jamais y être tenue.',
     ('On lance un dé équilibré $600$ fois. Combien de six attend-on en moyenne ?', '100', '600 / 6',
      '$600 \\times 1/6 = 100$.')),
    ('hasard', 'Pile, encore pile',
     'modele=frequence famille=piece graine=7 n=0 n_min=0 n_max=200 n_pas=5',
     'Lance la pièce $200$ fois et suis la fréquence.',
     'Au début elle saute, ensuite elle se calme.',
     ('On lance une pièce équilibrée $200$ fois. Combien de piles attend-on en moyenne ?', '100', '200 / 2',
      '$200 \\times 1/2 = 100$.')),
    ('hasard', 'Deviner l\'urne',
     'modele=frequence famille=urne boules=10 gagnantes=3 graine=11 n=0 n_min=0 n_max=1000 n_pas=20 nom_a=rouge nom_b=noire '
     'masquer=probabilite',
     'Tire $1\\,000$ boules et estime la part des rouges.',
     'On estime une probabilité inconnue avec une fréquence : c\'est ce que fait un quant avec des cours passés.',
     ('Une urne contient $3$ boules rouges et $7$ noires. On en tire une au hasard. Quelle est la probabilité qu\'elle '
      'soit rouge ?', '0.3', '3 / 10', '$3 / 10 = 0{,}3$.', "forme = 'probabilite'")),
    ('hasard', 'La roulette',
     'modele=frequence famille=pari valeurs=-1,35 probas=36/37,1/37 graine=2 n=0 n_min=0 n_max=2000 n_pas=20 unite_x=€ '
     'masquer=esperance',
     'Joue $2\\,000$ fois $1$ € sur un numéro. Où va le gain moyen ?',
     'Le casino gagne en moyenne moins de $3$ centimes par euro, sur des millions de paris.',
     ('À la roulette, miser $1$ € sur un numéro fait gagner $35$ € avec une probabilité de $1/37$ et perdre $1$ € sinon. '
      'Quel est le gain moyen par partie, en euros, arrondi au centième ?', '-0.03', '(35 - 36) / 37',
      '$(35 - 36) / 37 \\approx -0{,}03$ €.', "unite = '€'\ntolerance = '0.005'")),
)


_X = 'x_min=-1 x_max=3'
_AB = 'a=0 a_min=-4 a_max=4 a_pas=1 b=0 b_min=-4 b_max=4 b_pas=1'

# The figures of calculus and linear algebra: the examples of V2.md §3.3 (tests/academy/test_manip_analyse.py checks it).
ANALYSE: tuple[tuple[str, str, str, str, str, tuple[str, ...]], ...] = (
    ('fonctions', 'De la sécante à la tangente',
     'modele=secante f="x^2" a=1 h=1 h_crans=-1,-0.5,-0.1,-0.01,-0.001,0.001,0.01,0.1,0.5,1 '
     f'{_X} masquer=derivee',
     'Rapproche $h$ de zéro, des deux côtés, et suis le taux d\'accroissement.',
     'Le taux vaut $2 + h$ : plus $h$ est petit, plus il est proche de la pente de la tangente.',
     ('De quel nombre le taux d\'accroissement de $f(x) = x^2$ en $a = 1$ s\'approche-t-il quand $h$ tend vers $0$ ?', '2', '2 * 1',
      'Le taux vaut $\\dfrac{(1 + h)^2 - 1}{h} = 2 + h$, qui tend vers $2$.', "forme = 'limite'", 'expression')),
    ('fonctions', 'Remplacer la courbe par sa tangente',
     f'modele=secante f="x^2" a=1 h=1 h_crans=-1,-0.5,-0.1,-0.01,-0.001,0.001,0.01,0.1,0.5,1 {_X} approximation=oui sans=image',
     'Divise $h$ par $10$. Par combien l\'erreur est-elle divisée ?',
     'L\'erreur est $h^2$ : divisée par $100$ quand $h$ est divisé par $10$.',
     ('Quelle est l\'équation réduite de la tangente à la courbe de $f(x) = x^2$ au point d\'abscisse $1$ ?', 'y = 2x - 1',
      'y - 1 = 2(x - 1)', 'La tangente passe par $(1 ; 1)$ avec la pente $2$ : $y = 1 + 2(x - 1) = 2x - 1$.', "forme = 'reduite'", 'droite')),
    ('fonctions', 'Une tangente verticale',
     'modele=secante f="racine(x)" a=0 h=1 h_crans=0.0001,0.001,0.01,0.1,0.5,1 x_min=0 x_max=2 masquer=derivee',
     'Rapproche $h$ de zéro et regarde la pente de la sécante.',
     'La fonction n\'a pas de nombre dérivé en $0$ : sa tangente y est verticale.',
     ('Quelle est la limite du taux d\'accroissement de $\\sqrt{x}$ en $0$, quand $h$ tend vers $0$ par valeurs positives ?', '+inf', '+inf',
      'Le taux vaut $\\sqrt{h} / h = 1 / \\sqrt{h}$, qui dépasse tout nombre.', "forme = 'limite'", 'expression')),
    ('fonctions', 'Où la pente s\'annule',
     'modele=secante f="x^2*exp(-x)" a=1 a_min=-0.5 a_max=4 a_pas=0.5 h=0.1 h_crans=-0.5,-0.1,-0.01,0.01,0.1,0.5 x_min=-1 x_max=5 y_min=-0.5 '
     'y_max=2 masquer=derivee',
     'Déplace $a$ avec un petit $h$ : en quels points la sécante devient-elle horizontale ?',
     'La dérivée s\'annule en $0$ et en $2$, là où $2x - x^2 = 0$.',
     ('Donne une expression de $f\'(x)$ pour $f(x) = x^2 \\mathrm{e}^{-x}$.', '(2x - x^2)*exp(-x)', '2x*exp(-x) - x^2*exp(-x)',
      'Dérivée d\'un produit : $2x\\,\\mathrm{e}^{-x} - x^2\\,\\mathrm{e}^{-x} = (2x - x^2)\\,\\mathrm{e}^{-x}$.', '', 'expression')),
    ('fonctions', 'Rester dans la bande',
     'modele=limite u="1 + (-1)^n/n" limite=1 epsilon=0.5 epsilon_crans=0.1,0.2,0.5 rang=1 rang_min=1 rang_max=30 rang_pas=1 n_max=40',
     'Règle $\\varepsilon$ sur $0{,}1$, puis monte $N$ jusqu\'à ce que plus aucun terme ne sorte.',
     'Une bande plus fine demande un rang plus grand, mais il y en a toujours un.',
     ('Quel est le plus petit rang $N$ à partir duquel $u_n$ reste à $0{,}1$ de sa limite $1$, au plus ?', '10', '1 / 0.1',
      'On veut $1/n \\leq 0{,}1$, donc $n \\geq 10$.')),
    ('fonctions', 'Hésiter entre deux valeurs',
     'modele=limite u="(-1)^n" limite=1 limite_min=-1.5 limite_max=1.5 limite_pas=0.5 epsilon=0.5 rang=1 rang_min=1 rang_max=25 rang_pas=1 '
     'n_max=30 sans_limite=oui',
     'Cherche une limite $\\ell$ et un rang $N$ qui gardent tous les termes dans la bande.',
     'Quelle que soit la limite essayée, un terme sur deux sort de la bande.',
     ('Quelle est la limite de la suite $u_n = (-1)^n$ ?', 'pas de limite', 'pas de limite',
      'La suite prend sans fin les valeurs $1$ et $-1$ : aucune bande de demi-largeur $0{,}5$ ne contient les deux.',
      "forme = 'limite'", 'expression')),
    ('fonctions', 'La limite là où la fonction n\'existe pas',
     'modele=limite f="(x^2 - 1)/(x - 1)" en=1 limite=2 epsilon=0.5 epsilon_crans=0.2,0.5 delta=1 delta_min=0.1 delta_max=1 delta_pas=0.1 '
     f'{_X}',
     'Règle $\\varepsilon$ sur $0{,}2$, puis réduis $\\delta$ jusqu\'à ce que la courbe reste dans la bande.',
     'La courbe a un trou en $1$, et pourtant elle y a une limite.',
     ('Sur quel intervalle, centré en $1$, la distance de $f(x)$ à $2$ vaut-elle au plus $0{,}2$ (sans compter $x = 1$) ?', '[0.8 ; 1.2]',
      '[1 - 0.2 ; 1 + 0.2]', 'Pour $x \\neq 1$, $f(x) = x + 1$, donc $\\lvert f(x) - 2 \\rvert = \\lvert x - 1 \\rvert$.', '', 'ensemble')),
    ('fonctions', 'Loin vers la droite',
     'modele=limite f="2 + sin(x)/x" en=inf limite=2 epsilon=0.2 epsilon_crans=0.1,0.2,0.4 rang=1 rang_min=1 rang_max=20 rang_pas=1 '
     'x_min=0.5 x_max=30 y_min=1.5 y_max=3',
     'Trouve à partir de quel $x$ la courbe ne quitte plus la bande.',
     'La courbe oscille, mais de moins en moins haut.',
     ('Quelle est la limite de $2 + \\dfrac{\\sin x}{x}$ en $+\\infty$ ?', '2', '2 + 0',
      '$\\left\\lvert \\dfrac{\\sin x}{x} \\right\\rvert \\leq \\dfrac{1}{x}$, qui tend vers $0$.', "forme = 'limite'", 'expression')),
    ('fonctions', 'Atteindre la cible',
     f'modele=combinaison ux=2 uy=1 vx=-1 vy=2 wx=4 wy=7 {_AB} maillage=oui nom_a=λ nom_b=μ',
     'Règle les deux coefficients pour que la somme arrive sur la cible.',
     'Deux vecteurs qui ne sont pas alignés permettent d\'atteindre tout point du plan, d\'une seule façon.',
     ('Donne le couple $(\\lambda ; \\mu)$ tel que $\\lambda \\vec u + \\mu \\vec v = (4 ; 7)$, avec $\\vec u = (2 ; 1)$ et '
      '$\\vec v = (-1 ; 2)$.', '(3 ; 2)', '((4*2 + 7*1)/5 ; (2*7 - 1*4)/5)',
      '$2\\lambda - \\mu = 4$ et $\\lambda + 2\\mu = 7$ donnent $\\lambda = 3$ et $\\mu = 2$.', '', 'vecteur')),
    ('fonctions', 'Une cible hors d\'atteinte',
     f'modele=combinaison ux=2 uy=1 vx=-4 vy=-2 wx=3 wy=3 {_AB} inatteignable=oui'.replace(' b=0', ' b=1'),
     'Essaie d\'atteindre la cible. Où vont tous les résultats ?',
     'Les deux vecteurs sont alignés : toutes leurs combinaisons restent sur une même droite.',
     ('Sur quelle droite sont tous les points que tu peux atteindre ?', 'x - 2y = 0', '2y = x',
      'Chaque résultat est un multiple de $(2 ; 1)$ : son ordonnée est la moitié de son abscisse, $y = x/2$.', '', 'droite')),
    ('fonctions', 'Une matrice, deux colonnes',
     'modele=matrice a=1 a_min=-3 a_max=3 a_pas=1 b=0 b_min=-3 b_max=3 b_pas=1 c=0 c_min=-3 c_max=3 c_pas=1 d=1 d_min=-3 d_max=3 d_pas=1 sans=aire',
     'Règle la matrice pour que $\\vec{e_1}$ aille en $(2 ; 1)$ et $\\vec{e_2}$ en $(-1 ; 1)$. Tu peux tirer les flèches.',
     'La première colonne est l\'image du premier vecteur de la base, la seconde celle du second.',
     ('Quelle matrice à $2$ lignes et $2$ colonnes envoie $(1 ; 0)$ sur $(2 ; 1)$ et $(0 ; 1)$ sur $(-1 ; 1)$ ?', '2 ; -1 | 1 ; 1',
      '3 - 1 ; -1 | 2 - 1 ; 1', 'On écrit les deux images en colonnes.', '', 'matrice')),
    ('fonctions', 'Écraser le plan',
     'modele=matrice a=2 b=1 c=1 d=2 d_min=-1 d_max=2 d_pas=0.5 vx=1 vy=-1 masquer=aire',
     'Baisse $d$ jusqu\'à ce que l\'image du carré n\'ait plus de surface, puis plus bas encore.',
     'Quand l\'aire est nulle, tout le plan tombe sur une droite. En dessous, le carré est retourné : l\'aire est négative.',
     ('Pour quelle valeur de $d$ la matrice $\\begin{pmatrix} 2 & 1 \\\\ 1 & d \\end{pmatrix}$ écrase-t-elle le plan sur une droite ?', '0.5',
      '1 / 2', 'L\'aire signée est $2d - 1$, nulle pour $d = 0{,}5$.')),
)


def series(cards: tuple[tuple[str, str, str, str, str, tuple[str, ...]], ...]) -> tuple[str, str]:
    toml, md = NOTIONS, '## Grandeurs, valeurs et unités {#S1}\n\n'
    for k, (kp, title, figure, told, after, asked) in enumerate(cards, start=1):
        toml += question(k, *asked)
        md += (f':::manipuler ref=K{k:02d} kp=PHYS-101.C1:{kp} titre="{title}" {figure}\n{told}\n--- apres ---\n{after}\n'
               ':::\n\n')
    return toml, md + ':::recap refs=E01\n:::\n'


def main(argv: list[str]) -> int:
    if len(argv) not in (1, 2) or argv[1:] not in ([], ['--maths'], ['--analyse']):
        print(__doc__, file=sys.stderr)
        return 2
    toml, md = series({'--maths': MATHS, '--analyse': ANALYSE}[argv[1]]) if argv[1:] else (CARTES_TOML, CARTES_MD)
    return build(Path(argv[0]).resolve(), 'PHYS-101', 'C1', toml, md, only=('PHYS-101',))


if __name__ == '__main__':
    raise SystemExit(main(sys.argv[1:]))
