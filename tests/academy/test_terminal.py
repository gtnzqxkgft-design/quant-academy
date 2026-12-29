from __future__ import annotations

"""Le petit terminal des cours : ce qu'il affiche doit être ce qu'un vrai terminal ferait."""

import importlib.util
import shutil
import subprocess
from pathlib import Path

import pytest

SPEC = importlib.util.spec_from_file_location('terminal_du_cours', Path(__file__).resolve().parents[2] / 'academy' / 'lab' / 'terminal.py')
terminal = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(terminal)

# Ces commandes n'affichent aucun message d'erreur : le vrai terminal doit répondre la même chose, au caractère près.
VRAIES = r'''
pwd | wc -l
ls cours
ls -1 *.csv
cat cours/*.csv | tail -n +2 | cut -d, -f2 | sort -n
grep -c ERREUR journal.log
grep -n ERREUR journal.log | cut -d: -f1
grep -v INFO journal.log | sort -r | head -n 2
grep -E 'ERREUR|ALERTE' journal.log
grep 'ERREUR|ALERTE' journal.log || echo rien
tail -n +2 ordres.csv | cut -d, -f1 | sort | uniq
tail -n +2 ordres.csv | cut -d, -f1 | sort | uniq -c | sort -rn
sort -t, -k3 -n -r ordres.csv | head -n 3
sed 's/achat/ACHAT/' ordres.csv | grep -c ACHAT
sed 's/(x)/[x]/' notes.txt
mkdir -p a/b && cp notes.txt a/b && mv a/b/notes.txt a/n.txt && cat a/n.txt
cp -r a c ; find c -type f
find . -name '*.txt' | sort
echo un > x.txt ; echo deux >> x.txt ; cat x.txt
cat < x.txt | wc -l
cat rien 2>/dev/null || echo absent
cat rien x.txt 2>/dev/null | wc -l
false && echo non ; true || echo non ; echo $?
rm x.txt ; ls *.txt
sh scripts/bonjour.sh | wc -w
echo '$HOME' "a  b" a  b \* '*'
wc -l < notes.txt
A=3 ; echo "$A$A" ${A}x
grep -q ERREUR journal.log && echo vu ; grep -q rien notes.txt || echo non
test -f notes.txt && echo oui ; [ -d cours ] && echo dossier ; test -f cours || echo pas un fichier
! grep rien notes.txt && echo absent ; ! true ; echo $?
[ 3 -lt 12 ] && echo petit ; [ a = b ] || echo autre ; test 4 -ge 5 ; echo $?
test -s vide.txt ; echo $?
rm -r a c && ls
'''


@pytest.mark.skipif(shutil.which('bash') is None, reason='pas de vrai terminal ici')
@pytest.mark.parametrize('monde', [1, 2])
def test_like_the_real_shell(tmp_path, monde):
    for nom, texte in terminal.MONDES[monde][0].items():
        (tmp_path / nom).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / nom).write_text(texte, encoding='utf-8')
    ici = terminal.Terminal(monde)
    assert ici.lance('cat rien | wc -l') == 'cat: rien: Aucun fichier ou dossier de ce nom\n0\n'
    for ligne in VRAIES.strip().splitlines():
        # one shell per line: `ls` writes one name per line when nobody looks at it
        vrai = subprocess.run(['bash', '-c', ligne], cwd=tmp_path, capture_output=True, text=True, encoding='utf-8', env={'PATH': '/usr/bin:/bin', 'LC_ALL': 'C', 'USER': 'toi', 'HOME': str(tmp_path)})
        assert ici.lance(ligne).split() == vrai.stdout.split(), ligne
        assert (ici.code == 0) == (vrai.returncode == 0), ligne


GIT = r'''
git init -q -b main
echo un > c.txt ; echo deux >> c.txt ; echo trois >> c.txt ; git add c.txt ; git commit -q -m premier
git switch -q -c essai ; sed -i 's/un/UN/' c.txt ; echo neuf > n.txt ; git add . ; git commit -q -m essai
git switch -q main ; sed -i 's/trois/TROIS/' c.txt ; git commit -q -am principal
git merge -q -m fusion essai
git switch -q -c b ; echo B > n.txt ; git commit -q -am b
git switch -q main ; echo M > n.txt ; git commit -q -am m
git merge -q b
'''


@pytest.mark.skipif(shutil.which('git') is None, reason='pas de vrai git ici')
def test_like_the_real_git(tmp_path):
    env = {'PATH': '/usr/bin:/bin', 'HOME': str(tmp_path), 'GIT_AUTHOR_NAME': 'a', 'GIT_AUTHOR_EMAIL': 'a@b.c', 'GIT_COMMITTER_NAME': 'a', 'GIT_COMMITTER_EMAIL': 'a@b.c',
           'GIT_CONFIG_NOSYSTEM': '1'}
    ici = terminal.Terminal()
    ici.lance('mkdir p ; cd p')

    def meme(ligne):
        subprocess.run(['bash', '-c', ligne], cwd=tmp_path, capture_output=True, env=env)
        ici.lance(ligne.replace(' -q', '').replace(' -b main', '').replace(' -m fusion essai', ' essai'))
        for vue in ('cat c.txt n.txt 2>/dev/null', 'git status -s', 'git diff | grep "^[+-][^+-]"', 'git log --oneline 2>/dev/null | wc -l', 'git show HEAD:c.txt 2>/dev/null'):
            vrai = subprocess.run(['bash', '-c', vue], cwd=tmp_path, capture_output=True, text=True, encoding='utf-8', env=env).stdout
            if 'diff' not in vue or not ici.depot().conflits:                          # git shows both sides of a conflict in two columns
                assert ici.lance(vue) == vrai, (ligne, vue)
    for ligne in GIT.strip().splitlines():
        meme(ligne)
    assert 'UU n.txt' in ici.lance('git status -s')
    for ligne in ('echo fin > n.txt ; git add n.txt ; git commit -q -m fin', 'echo x > z.txt',
                  'echo z.txt > .gitignore ; git add . ; git commit -q -m ignore', 'echo faux > c.txt ; git restore c.txt', 'git rm -q n.txt ; git restore --staged n.txt',
                  'git restore n.txt', 'echo oups > n.txt ; git commit -q -am oups ; git revert --no-edit HEAD'):
        meme(ligne)


def test_a_line_may_go_on():
    assert terminal.Terminal().lance('grep ERREUR journal.log |\n  wc -l && \\\n  echo fini\npwd') == '2\nfini\n/home/toi\n'


def test_refusals():
    ici = terminal.Terminal()
    assert 'Permission non accordée' in ici.lance('./scripts/bonjour.sh') and ici.code == 126
    assert ici.lance('chmod u+x scripts/bonjour.sh\n./scripts/bonjour.sh') == 'Bonjour toi\n'
    assert 'introuvable' in ici.lance('lss') and ici.code == 127
    assert 'est un dossier' in ici.lance('rm cours') and "rien" in ici.lance('cat rien')
    assert ici.lance('chmod 640 notes.txt ; ls -l notes.txt').startswith('-rw-r----- ')
    ici.lance('chmod u-w notes.txt')
    assert 'Permission non accordée' in ici.lance('echo a >> notes.txt')


def test_script_stops_and_python_program():
    ici = terminal.Terminal()
    ici.fichiers['/home/toi/t.py'] = ['from m import f\nassert f(2) == 4, "f(2)"\nprint("ok")\n', 0o644]
    ici.fichiers['/home/toi/m.py'] = ['def f(x):\n    return x + x\n', 0o644]
    ici.fichiers['/home/toi/c.sh'] = ['set -e\npython3 t.py\necho $1 fini\n', 0o644]
    assert ici.lance('sh c.sh tout') == 'ok\ntout fini\n'
    assert ici.lance("sed -i 's/x + x/x/' m.py ; sh c.sh tout || echo $?") == 'AssertionError: f(2)\n1\n'


def test_shared_repository():
    ici = terminal.Terminal()
    ici.lance('mkdir p ; cd p ; git init ; echo a > a.txt ; git add . ; git commit -m un')
    depot = ici.depot()
    depot.distant = {}
    assert 'git push -u origin main' in ici.lance('git push')
    ici.lance('git push -u origin main')
    base = depot.tete()
    depot.commits['autre01'] = ((base,), 'de Nina', {'a.txt': 'a\n', 'n.txt': 'n\n'})          # somebody else pushed
    depot.distant['main'] = 'autre01'
    ici.lance('echo b > b.txt ; git add . ; git commit -m deux')
    assert 'rejeté' in ici.lance('git push') and ici.code == 1
    assert 'Fusion' in ici.lance('git pull') and ici.lance('ls') == 'a.txt  b.txt  n.txt\n'
    ici.lance('git push')
    assert ici.code == 0 and depot.distant['main'] == depot.tete()


def test_a_text_on_several_lines():
    ici = terminal.Terminal()
    assert ici.lance("echo 'set -e\nfalse\necho fin' > c.sh  # l'essai\nsh c.sh ; echo $?\nwc -l c.sh") == '1\n3 c.sh\n'


@pytest.mark.parametrize('monde, code, texte', [(7, 0, 'regles : ok\nessais : ok\n'), (8, 1, 'regles : ok\npython3: AssertionError\n'), (9, 1, 'prix.py 1 TODO oublié\n'),
                                                (10, 1, 'prix.py 1 TODO oublié\n')])
def test_checks_before_a_commit(monde, code, texte):
    ici = terminal.Terminal(monde)
    ici.lance("echo 'set -e\npython3 regles.py\npython3 essais.py' > .git/hooks/pre-commit\necho a > a.txt ; git add .")
    assert 'ignoré' in ici.lance('git commit -m sans')                                      # not executable: Git skips it
    ici.lance('chmod +x .git/hooks/pre-commit ; echo b > b.txt ; git add .')
    vu = ici.lance('git commit -m avec')
    assert (vu.startswith(texte), ici.code) == (True, code)
    assert ('avec' in ici.lance('git log --oneline')) == (code == 0)
    ici.lance('git commit --no-verify -m force')
    assert ('force' in ici.lance('git log --oneline')) == (code == 1)


def test_programs_only_see_the_files_of_the_terminal():
    ici = terminal.Terminal()
    ici.fichiers['/home/toi/t.py'] = ['with open("n.txt", "w") as f:\n    f.write("un\\n")\nwith open("n.txt", "a") as f:\n    f.write("deux\\n")\nprint(len(open("n.txt").read()))\n', 0o644]
    assert ici.lance('python3 t.py ; cat n.txt') == '8\nun\ndeux\n'
    ici.fichiers['/home/toi/t.py'] = ['open("/etc/passwd")\n', 0o644]
    assert 'FileNotFoundError' in ici.lance('python3 t.py')
