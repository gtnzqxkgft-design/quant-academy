"""Le moteur d'apprentissage. Première pièce : poser une question à un PDF, et obtenir une réponse avec sa page, ou un refus.

Le chemin d'une question, un fichier par étape :

    lire.py       le PDF devient des pages de texte propre
    decouper.py   les pages deviennent des passages courts, qui gardent leur page
    chercher.py   la question reçoit les passages qui lui ressemblent, avec un score
    repondre.py   la meilleure phrase est citée mot pour mot, ou le moteur se tait
    evaluer.py    combien de fois a-t-il raison ? 114 questions, dont 26 sans réponse et 40 en langage courant

Aucun modèle de langage ici : le moteur n'écrit rien, il cite. Il tourne sans réseau, dans l'app comme dans un terminal.
"""

from __future__ import annotations
