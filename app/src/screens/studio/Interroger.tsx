// #/studio/document — a question to a PDF: the sentence that answers, word for word, with its page, or nothing. Everything shown here
// comes from the engine (moteur/, in Python, run on this device): the counts, the passages it read, their share of the question.

import { Fragment, useEffect, useId, useRef, useState, type DragEvent, type FormEvent } from 'react';
import { Link } from 'wouter';
import rapport from '../../../../moteur/rapport.json';
import { documentGarde, lire, lireExemple, oublier, ouvrir, poser, Refuse, type Citation, type DocumentLu, type Ouvert, type Raison, type Reponse } from '../../moteur/moteur';
import { usePython } from '../../python/usePython';
import { useTitre } from '../../ui/annonce';
import { Icon } from '../../ui/icons';
import { DOCUMENT, Liste } from './Liste';
import './studio.css';
import './interroger.css';

const CODE = 'https://github.com/gtnzqxkgft-design/quant-academy/tree/main/moteur';
const ESSAIS = ['Qu\'est-ce qu\'un short squeeze ?', 'Combien peut-on perdre en vendant à découvert ?', 'Comment se calcule l\'alpha ?', 'Qui a créé le premier hedge fund ?'];
const REFUS: Record<Raison, readonly [string, string]> = {
  abime: ['Ce fichier n\'est pas un PDF lisible.', 'Vérifie qu\'il s\'ouvre sur ton appareil, ou exporte-le de nouveau en PDF.'],
  protege: ['Ce PDF demande un mot de passe.', 'Enregistre une copie sans mot de passe, puis réessaie.'],
  scan: ['Ce PDF ne contient presque pas de texte.', 'Ce sont sans doute des pages scannées, donc des photos. Le moteur ne lit que du vrai texte.'],
  lourd: ['Ce fichier dépasse 30\u00a0Mo.', 'Exporte seulement le chapitre utile, puis réessaie.'],
  reseau: ['Le lecteur de PDF n\'est pas encore sur cet appareil.', 'Il pèse moins d\'un mégaoctet. Réessaie avec du réseau\u202f: une fois suffit.'],
  python: ['Python n\'a pas répondu.', 'Réessaie. Si le document est très long, commence par un seul chapitre.'],
};

type Etat = { nom: 'attend' } | { nom: 'vide'; refus?: Raison } | { nom: 'lit'; titre: string; faites: number; total: number } | { nom: 'pret'; lu: DocumentLu; ouvert: Ouvert };
const PUCE = /^[-•–▪◦*]\s+/;
const pourcent = (part: number): string => `${Math.round(part * 100)}\u00a0%`;
const compte = (n: number, un: string, plusieurs: string): string => `${n.toLocaleString('fr-FR')}\u00a0${n > 1 ? plusieurs : un}`;
const raisonDe = (error: unknown): Raison => (error instanceof Refuse ? error.raison : 'python');

export function Interroger() {
  useTitre('Studio : interroger un PDF');
  const python = usePython(true, '');
  const [etat, setEtat] = useState<Etat>({ nom: 'attend' });
  const [reponse, setReponse] = useState<{ question: string; dit: Reponse } | null>(null);
  const ici = python.etat === 'ici' || python.etat === 'demarre';

  // the document of the last time
  useEffect(() => {
    if (!ici) return undefined;
    let alive = true;
    void documentGarde().then(async (lu) => {
      const ouvert = lu ? await ouvrir(lu).catch(() => null) : null;
      if (alive) setEtat((now) => (now.nom !== 'attend' ? now : lu && ouvert ? { nom: 'pret', lu, ouvert } : { nom: 'vide' }));
    });
    return () => { alive = false; };
  }, [ici]);

  const prendre = async (titre: string, lecture: (suit: (faites: number, total: number) => void) => Promise<DocumentLu>) => {
    setReponse(null);
    setEtat({ nom: 'lit', titre, faites: 0, total: 0 });
    try {
      const lu = await lecture((faites, total) => setEtat({ nom: 'lit', titre, faites, total }));
      setEtat({ nom: 'pret', lu, ouvert: await ouvrir(lu) });
    } catch (error) {
      setEtat({ nom: 'vide', refus: raisonDe(error) });
    }
  };
  const choisir = (file: File | undefined) => {
    if (file) void prendre(file.name, async (suit) => lire(file.name.replace(/\.pdf$/i, ''), await file.arrayBuffer(), false, suit));
  };
  const changer = () => {
    setReponse(null);
    setEtat({ nom: 'vide' });
    void oublier().catch(() => undefined);
  };

  return (
    <div className="qa-studio qa-interroger" data-etat={etat.nom}>
      <Liste current={DOCUMENT} />
      <section className="qa-studio-code" aria-label="Document et question">
        {etat.nom === 'vide' && <Choix refus={etat.refus} choisir={choisir} exemple={() => void prendre('Panorama des hedge funds', lireExemple)} />}
        {etat.nom === 'lit' && (
          <div className="qa-moteur-lit" role="status">
            <h1>{etat.titre}</h1>
            <p>{etat.total > 0 ? `Page ${etat.faites} sur ${etat.total}` : 'Le lecteur se prépare…'}</p>
            <progress aria-label="Pages lues" max={etat.total || 1} value={etat.total > 0 ? etat.faites : undefined} />
          </div>
        )}
        {etat.nom === 'pret' && <Questions key={etat.lu.cle} lu={etat.lu} reponse={reponse} dire={setReponse} changer={changer} />}
        {etat.nom === 'attend' && (
          <div className="qa-moteur-lit" role="status">
            <h1>Interroge un PDF</h1>
            <p>{python.titre || 'Python démarre…'} {python.texte}</p>
            {python.geste && <button type="button" className="qa-btn qa-btn-secondary" onClick={python.geste.faire}>{python.geste.label}</button>}
          </div>
        )}
      </section>
      <aside className="qa-studio-cote" aria-label="Dans le moteur">
        <Chemin ouvert={etat.nom === 'pret' ? etat.ouvert : null} dit={reponse?.dit ?? null} />
        <Valeur />
      </aside>
    </div>
  );
}

function Choix({ refus, choisir, exemple }: { refus: Raison | undefined; choisir: (file: File | undefined) => void; exemple: () => void }) {
  const [dessus, setDessus] = useState(false);
  const input = useRef<HTMLInputElement | null>(null);
  const drop = (event: DragEvent) => {
    event.preventDefault();
    setDessus(false);
    choisir(event.dataTransfer.files[0]);
  };
  return (
    <div className="qa-moteur-choix" data-dessus={dessus || undefined} onDragOver={(event) => { event.preventDefault(); setDessus(true); }} onDragLeave={() => setDessus(false)} onDrop={drop}>
      <h1>Interroge un PDF</h1>
      <p>Pose une question à ton cours. Le moteur cite la phrase et la page, ou il se tait.</p>
      {refus && <div className="qa-notice" role="alert"><Icon name="alert" size={18} /><span><strong>{REFUS[refus][0]}</strong> {REFUS[refus][1]}</span></div>}
      <div className="qa-moteur-gestes">
        <button type="button" className="qa-btn qa-btn-primary" onClick={() => input.current?.click()} data-action="choisir"><Icon name="text" size={18} />Choisir un PDF</button>
        <button type="button" className="qa-btn qa-btn-secondary" onClick={exemple} data-action="exemple">Essayer avec un exemple</button>
      </div>
      <input ref={input} type="file" accept="application/pdf,.pdf" hidden onChange={(event) => { choisir(event.target.files?.[0]); event.target.value = ''; }} />
      <small>Le fichier est lu sur ton appareil. Il n'est envoyé nulle part.</small>
    </div>
  );
}

function Questions({ lu, reponse, dire, changer }: { lu: DocumentLu; reponse: { question: string; dit: Reponse } | null; dire: (dit: { question: string; dit: Reponse } | null) => void; changer: () => void }) {
  const id = useId();
  const [question, setQuestion] = useState('');
  const [cherche, setCherche] = useState(false);
  const [panne, setPanne] = useState<Raison | null>(null);
  const demander = async (texte: string) => {
    if (cherche || texte.trim() === '') return;
    setQuestion(texte);
    setCherche(true);
    setPanne(null);
    try {
      dire({ question: texte.trim(), dit: await poser(lu, texte.trim()) });
    } catch (error) {
      setPanne(raisonDe(error));
    }
    setCherche(false);
  };
  const envoyer = (event: FormEvent) => {
    event.preventDefault();
    void demander(question);
  };
  return (
    <>
      <header className="qa-moteur-document">
        <Icon name="text" size={20} />
        <h1>{lu.nom}</h1>
        <button type="button" className="qa-btn qa-btn-quiet" onClick={changer} data-action="changer">Changer</button>
      </header>
      <form className="qa-moteur-question" onSubmit={envoyer}>
        <label htmlFor={id}>Ta question</label>
        <div>
          <input id={id} className="qa-input" value={question} onChange={(event) => setQuestion(event.target.value)} autoComplete="off" enterKeyHint="search" maxLength={300} />
          <button type="submit" className="qa-btn qa-btn-primary" disabled={question.trim() === ''} aria-busy={cherche || undefined} data-action="chercher"><Icon name="search" size={18} />Chercher</button>
        </div>
      </form>
      {lu.exemple && !reponse && (
        <ul className="qa-moteur-essais" aria-label="Questions à essayer">
          {ESSAIS.map((une) => <li key={une}><button type="button" onClick={() => void demander(une)}>{une.replace(/ \?$/, '\u202f?')}</button></li>)}
        </ul>
      )}
      <div aria-live="polite" className="qa-moteur-reponse">
        {panne && <p className="qa-notice"><Icon name="alert" size={18} /><span><strong>{REFUS[panne][0]}</strong> {REFUS[panne][1]}</span></p>}
        {reponse && !panne && <Dit key={reponse.question} dit={reponse.dit} lu={lu} />}
      </div>
    </>
  );
}

const liste = (mots: string[]): string => mots.map((mot) => `«\u202f${mot}\u202f»`).join(', ');

function Dit({ dit, lu }: { dit: Reponse; lu: DocumentLu }) {
  if (dit.vide) return <div className="qa-moteur-silence qa-rise"><h2>Ajoute un mot précis.</h2><p>Ta question ne contient que des mots courants. Le moteur a besoin d'un mot du document.</p></div>;
  const pages = [...new Set(dit.consultes.map((un) => un.page))].sort((a, b) => a - b);
  if (dit.citations.length === 0) {
    return (
      <div className="qa-moteur-silence qa-rise" data-reponse="refus">
        <h2>Je ne trouve pas la réponse dans ce document.</h2>
        {dit.absents.length > 0 && <p>{dit.absents.length > 1 ? 'Mots absents du document' : 'Mot absent du document'}{'\u202f'}: {liste(dit.absents)}.</p>}
        {pages.length > 0 && <p>Pages les plus proches{'\u202f'}: {pages.join(', ')}. Essaie avec les mots du document.</p>}
      </div>
    );
  }
  return (
    <div className="qa-rise" data-reponse="citation">
      {dit.citations.map((une, k) => <Cite key={`${une.page}-${k}`} une={une} lu={lu} seconde={k > 0} />)}
      {dit.absents.length > 0 && (
        <p className="qa-notice"><Icon name="alert" size={18} /><span>{liste(dit.absents)} {dit.absents.length > 1 ? 'n\'apparaissent' : 'n\'apparaît'} nulle part dans le document. Vérifie que la phrase répond bien à ta question.</span></p>
      )}
    </div>
  );
}

/** An item of a list has a line of its own, with the sentences that go with it. */
function blocs(phrases: string[]): { point: boolean; phrases: string[] }[] {
  const out: { point: boolean; phrases: string[] }[] = [];
  for (const phrase of phrases) {
    if (out.length === 0 || PUCE.test(phrase)) out.push({ point: PUCE.test(phrase), phrases: [phrase] });
    else out[out.length - 1]!.phrases.push(phrase);
  }
  return out;
}

/** The sentence, inside what surrounds it: « sans frais » may be followed by « sauf la première année ». */
function Cite({ une, lu, seconde }: { une: Citation; lu: DocumentLu; seconde: boolean }) {
  return (
    <figure className="qa-moteur-cite" data-seconde={seconde || undefined}>
      <figcaption><strong>Page {une.page}</strong>{une.titre && <span>{une.titre}</span>}</figcaption>
      <blockquote>
        {blocs(une.phrases).map(({ point, phrases }, k) => (
          <p key={k} className={point ? 'qa-moteur-point' : undefined}>
            {phrases.map((phrase, n) => <Fragment key={n}>{n > 0 && ' '}{phrase === une.extrait ? <mark>{phrase.replace(PUCE, '')}</mark> : phrase.replace(PUCE, '')}</Fragment>)}
          </p>
        ))}
      </blockquote>
      <details>
        <summary>Lire la page {une.page} en entier</summary>
        {(lu.pages[une.page - 1] ?? []).map((ligne, k) => <p key={k}>{ligne}</p>)}
      </details>
    </figure>
  );
}

function Chemin({ ouvert, dit }: { ouvert: Ouvert | null; dit: Reponse | null }) {
  const trouves = dit?.consultes ?? [];
  return (
    <section className="qa-moteur-chemin">
      <h2>Dans le moteur</h2>
      <ol>
        <li data-fait={ouvert !== null || undefined}><h3>Lire</h3><p>{ouvert ? compte(ouvert.pages, 'page de texte', 'pages de texte') : 'Le PDF devient du texte, page par page.'}</p></li>
        <li data-fait={ouvert !== null || undefined}><h3>Découper</h3><p>{ouvert ? `${compte(ouvert.passages, 'passage court', 'passages courts')}, chacun avec sa page` : 'Chaque page devient des passages de 80 mots au plus.'}</p></li>
        <li data-fait={dit !== null || undefined}>
          <h3>Chercher</h3>
          {trouves.length === 0 && <p>{ouvert ? `Un index de ${compte(ouvert.mots, 'mot', 'mots')} attend ta question.` : 'Les passages qui partagent des mots avec ta question.'}</p>}
          {dit && trouves.length > 0 && (
            <>
              <p>Part de ta question retrouvée dans chaque passage. Sous {pourcent(dit.seuil)}, il se tait.</p>
              <ul className="qa-moteur-trouves">
                {trouves.map((un, k) => (
                  <li key={k}>
                    <details>
                      <summary>
                        <span>Page {un.page}</span>
                        <span className="qa-moteur-barre" data-assez={un.part >= dit.seuil || undefined} aria-hidden="true"><i style={{ width: `${un.part * 100}%` }} /><b style={{ left: `${dit.seuil * 100}%` }} /></span>
                        <span>{pourcent(un.part)}</span>
                      </summary>
                      <p>{un.titre && <strong>{un.titre}. </strong>}{un.texte}</p>
                    </details>
                  </li>
                ))}
              </ul>
            </>
          )}
        </li>
        <li data-fait={dit !== null || undefined}>
          <h3>{dit && dit.citations.length === 0 ? 'Se taire' : 'Citer'}</h3>
          <p>{!dit ? 'La phrase est recopiée mot pour mot, ou rien n\'est affiché.'
            : dit.citations.length > 0 ? 'Phrase retrouvée mot pour mot dans la page annoncée.' : 'Aucun passage ne couvre assez ta question.'}</p>
        </li>
      </ol>
    </section>
  );
}

/** What it is worth, measured (moteur/evaluer.py): the document it was never adjusted on. */
function Valeur() {
  const { avec_reponse: avec, bonne_page: bonnes, sans_reponse: sans, bons_refus: refus } = rapport.mesure;
  const { avec_reponse: courantes, bonne_page: comprises } = rapport.courant;
  return (
    <section className="qa-moteur-valeur">
      <h2>Ce qu'il vaut aujourd'hui</h2>
      <p>Mesuré sur {avec + sans + courantes} questions, avec un document qu'il n'avait jamais vu.</p>
      <dl>
        <div><dt>Cite la bonne page, avec les mots du document</dt><dd>{bonnes} fois sur {avec}</dd></div>
        <div><dt>Cite la bonne page, en langage courant</dt><dd>{comprises} fois sur {courantes}</dd></div>
        <div><dt>Se tait quand la réponse n'y est pas</dt><dd>{refus} fois sur {sans}</dd></div>
      </dl>
      <p>Il compare des mots, pas du sens. Pose ta question avec le vocabulaire du document. Comprendre tes propres mots est la prochaine pièce à construire.</p>
      <nav aria-label="Aller plus loin">
        <Link href="/cours/IA-202"><Icon name="book" size={18} />Le cours{'\u202f'}: retrouver et citer</Link>
        <a href={CODE} target="_blank" rel="noreferrer"><Icon name="code" size={18} />Le code Python, étape par étape</a>
      </nav>
    </section>
  );
}
