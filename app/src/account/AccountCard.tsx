// « Mon compte », the first card of « Moi »: create an account, sign in, forgotten password; then the address,
// the state of the backup in words, « Enregistrer maintenant », « Se déconnecter ». Loaded with the screen, not
// with the app; the engine (session and exchanges) comes only when it is needed (start.ts).

import { useCallback, useEffect, useId, useRef, useState, type FormEvent, type InputHTMLAttributes, type ReactNode } from 'react';
import { loadManifest } from '../content/loader';
import type { Manifest } from '../content/types';
import { db, useLive } from '../store/db';
import { heldAnswers, useDrafts } from '../store/moduleTest';
import { ANSWER_KINDS, onlyHere, unsaved, useUnsaved, type Unsaved } from '../store/unsaved';
import { useLearner, useNow } from '../store/useLearner';
import { plural } from '../ui/format';
import { Icon } from '../ui/icons';
import type { AccountProblem } from './engine';
import { accountRecord, useAccountBusy, useAccountRecord, type AccountRecord } from './record';
import { accountEngine } from './start';
import { accountDb, owner, syncState, type Owner } from './store';
import { pendingCount } from './sync';
import { PROBLEMS, roomOf, statusWords, type AccountView, type Tone } from './words';
import './account.css';

/** The problem carried by an AccountFailure, or « no answer » when even the engine could not be loaded. */
function problemOf(error: unknown): AccountProblem {
  const problem = (error as { problem?: AccountProblem } | null)?.problem;
  return problem !== undefined && problem in PROBLEMS ? problem : navigator.onLine === false ? 'offline' : 'service';
}

function useOnline(): boolean {
  const [online, setOnline] = useState(() => navigator.onLine !== false);
  useEffect(() => {
    const read = () => setOnline(navigator.onLine !== false);
    window.addEventListener('online', read);
    window.addEventListener('offline', read);
    return () => { window.removeEventListener('online', read); window.removeEventListener('offline', read); };
  }, []);
  return online;
}

type Stored = Omit<AccountView, 'room'>;

async function readStored(user: string): Promise<Stored> {
  const [waiting, refused, { saved_at, checked_at, trouble }] = await Promise.all([
    pendingCount(user), accountDb.refused.where('user_id').equals(user).count(), syncState(user),
  ]);
  return { waiting, refused, saved_at, checked_at, trouble };
}

/** What is stored, and what this device could not store. */
function viewOf({ waiting, ...stored }: Stored, memory: Unsaved): AccountView {
  const left = onlyHere(memory);
  const answers = left.filter((event) => ANSWER_KINDS.includes(event.kind)).length;
  return { ...stored, waiting: { all: waiting.all + left.length, answers: waiting.answers + answers }, room: roomOf(memory) };
}

// ---- forms -------------------------------------------------------------------------------------------------

function Field({ label, hint, error, wrong = false, reveal = false, ...input }: {
  label: string; hint?: string; error?: string | undefined; wrong?: boolean; reveal?: boolean;
} & InputHTMLAttributes<HTMLInputElement>) {
  const id = useId();
  const [shown, setShown] = useState(false);
  const described = [hint ? `${id}-aide` : null, error ? `${id}-erreur` : null].filter(Boolean).join(' ');
  return (
    <div>
      <label htmlFor={id}>{label}</label>
      <div className="qa-field">
        <input id={id} className="qa-input" autoCapitalize="none" autoCorrect="off" spellCheck={false} required
          aria-describedby={described || undefined} aria-invalid={error || wrong ? true : undefined} data-reveal={reveal ? '' : undefined}
          {...input} type={reveal && shown ? 'text' : input.type} />
        {reveal && (
          <button type="button" className="qa-account-reveal" onClick={() => setShown(!shown)}>
            {shown ? 'Masquer' : 'Afficher'}<span className="sr-only"> le mot de passe</span>
          </button>
        )}
      </div>
      {hint && <p className="qa-hint mt-1.5" id={`${id}-aide`}>{hint}</p>}
      {error && <p className="qa-account-error" id={`${id}-erreur`}><Icon name="alert" size={16} />{error}</p>}
    </div>
  );
}

type Panel = 'creer' | 'connexion' | 'oubli';
type FieldName = 'email' | 'mot_de_passe' | 'code';

const TITLES: Record<Panel, string> = { creer: 'Créer mon compte', connexion: 'Me connecter', oubli: 'Mot de passe oublié' };
const SUBMIT: Record<Panel, string> = { creer: 'Créer mon compte', connexion: 'Me connecter', oubli: 'Enregistrer ce mot de passe' };
/** The field a problem is about; the others are said above the button. */
const FIELD_OF: Partial<Record<AccountProblem, FieldName>> = {
  code: 'code', email: 'email', mot_de_passe: 'mot_de_passe', mot_de_passe_vide: 'mot_de_passe',
  mot_de_passe_long: 'mot_de_passe', compte_inconnu: 'email', email_pris: 'email',
};

function checkFields(panel: Panel, values: Record<FieldName, string>): AccountProblem | null {
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(values.email.trim())) return 'email';
  if (panel === 'connexion') return values.mot_de_passe === '' ? 'mot_de_passe_vide' : null;
  if ([...values.mot_de_passe].length < 10) return 'mot_de_passe';
  if (new TextEncoder().encode(values.mot_de_passe).length > 72) return 'mot_de_passe_long';
  return values.code.replace(/[^A-Za-z0-9]/g, '').length !== 20 ? 'code' : null;
}

/** One form per panel (`key`): a password missed on the way in must not wait, hidden, in the field of a new one. Only
 * the address goes from one to the other. `focus`: opened by the student, the first field to fill takes the cursor. */
function AccountForm({ panel, email, setEmail, onPanel, onDone, onCancel, again = false, focus = true }: {
  panel: Panel; email: string; setEmail: (email: string) => void; onPanel: (panel: Panel) => void;
  onDone: (panel: Panel) => void; onCancel: (() => void) | null; again?: boolean; focus?: boolean;
}) {
  const [password, setPassword] = useState('');
  const [code, setCode] = useState('');
  const [problem, setProblem] = useState<AccountProblem | null>(null);
  const [busy, setBusy] = useState(false);
  const form = useRef<HTMLFormElement | null>(null);
  const at = problem === null ? undefined : FIELD_OF[problem];
  const errorOf = (field: FieldName) => (problem !== null && at === field ? PROBLEMS[problem] : undefined);

  const show = (next: AccountProblem) => {
    setProblem(next);
    const field = FIELD_OF[next];
    window.setTimeout(() => {
      if (field) form.current?.querySelector<HTMLInputElement>(`[name="${field}"]`)?.focus();
      form.current?.querySelector('.qa-account-error, .qa-notice')?.scrollIntoView({ block: 'nearest' });      // the keyboard hides half of the screen
    }, 0);
  };
  const submit = async (event: FormEvent) => {
    event.preventDefault();
    if (busy) return;
    const wrong = checkFields(panel, { email, mot_de_passe: password, code });
    setProblem(null);
    if (wrong !== null) {
      show(wrong);
      return;
    }
    setBusy(true);
    try {
      const engine = await accountEngine();
      if (panel === 'creer') await engine.create(email, password, code);
      else if (panel === 'oubli') await engine.newPassword(email, password, code);
      else await engine.signIn(email, password);
      onDone(panel);
    } catch (error) {
      setBusy(false);
      show(problemOf(error));
    }
  };

  useEffect(() => {
    if (!focus) return;
    const fields = [...form.current?.querySelectorAll<HTMLInputElement>('input') ?? []];
    (fields.find((field) => field.value === '') ?? fields[0])?.focus();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  return (
    <form ref={form} className="qa-account-form mt-5" noValidate onSubmit={(event) => void submit(event)} aria-labelledby="qa-account-form">
      <h3 className="qa-section-label" id="qa-account-form">{again && panel === 'connexion' ? 'Me reconnecter' : TITLES[panel]}</h3>
      {panel === 'oubli' && (
        <p className="qa-hint" style={{ marginTop: -10 }}>Choisis-en un nouveau avec le code d'activation qui a servi à créer ton compte. Tes autres appareils te demanderont ce nouveau mot de passe.</p>
      )}
      <Field label="Adresse e-mail" name="email" type="email" inputMode="email" autoComplete="email" enterKeyHint="next" value={email}
        error={errorOf('email')} wrong={problem === 'identifiants'} onChange={(event) => setEmail(event.target.value)} />
      <Field label={panel === 'oubli' ? 'Nouveau mot de passe' : 'Mot de passe'} name="mot_de_passe" type="password" reveal
        autoComplete={panel === 'connexion' ? 'current-password' : 'new-password'} enterKeyHint={panel === 'connexion' ? 'go' : 'next'} value={password}
        hint={panel === 'connexion' ? undefined : '10 caractères au moins. Quelques mots à la suite, faciles à retenir, conviennent.'}
        error={errorOf('mot_de_passe')} wrong={problem === 'identifiants'} onChange={(event) => setPassword(event.target.value)} />
      {panel !== 'connexion' && (
        <Field label="Code d'activation" name="code" type="text" autoComplete="off" enterKeyHint="go" value={code}
          hint={`20 lettres et chiffres. Tu peux l'écrire avec ou sans tirets, en majuscules ou non.${panel === 'creer'
            ? ' Garde ce code et ne le donne à personne\u202f: il sert aussi à changer ton mot de passe.' : ''}`}
          error={errorOf('code')} onChange={(event) => setCode(event.target.value)} />
      )}
      <div aria-live="assertive" className="contents">
        {problem !== null && (at === undefined || problem === 'email_pris') && (
          <div className="qa-notice"><Icon name="alert" size={18} />
            <div>
              {at === undefined ? PROBLEMS[problem] : 'Si c\'est le tien, connecte-toi. Sinon, vérifie l\'adresse.'}
            </div>
          </div>
        )}
        {problem !== null && at !== undefined && <span className="sr-only">{PROBLEMS[problem]}</span>}
      </div>
      <div className="flex flex-wrap gap-2">
        <button type="submit" className="qa-btn qa-btn-primary" aria-disabled={busy}>{busy ? 'Un instant…' : again && panel === 'connexion' ? 'Me reconnecter' : SUBMIT[panel]}</button>
        {onCancel && <button type="button" className="qa-btn qa-btn-secondary" onClick={onCancel} disabled={busy}>Annuler</button>}
      </div>
      <div className="qa-account-links">
        {panel !== 'connexion' && <button type="button" onClick={() => onPanel('connexion')}>{panel === 'creer' ? 'J\'ai déjà un compte' : 'Revenir à la connexion'}</button>}
        {panel === 'connexion' && <button type="button" onClick={() => onPanel('oubli')}>Mot de passe oublié{'\u202f'}?</button>}
        {panel === 'connexion' && !again && <button type="button" onClick={() => onPanel('creer')}>Créer un compte</button>}
      </div>
    </form>
  );
}

// ---- the three other states ---------------------------------------------------------------------------------

const TONE_ICON: Record<Tone, 'check' | 'rewind' | 'alert'> = { ok: 'check', wait: 'rewind', off: 'alert' };

function State({ tone, children }: { tone: Tone; children: ReactNode }) {
  return <p className="qa-account-state" data-tone={tone}><Icon name={TONE_ICON[tone]} size={19} strokeWidth={2} /><span>{children}</span></p>;
}

/** Before everything here is erased: the answers of a module test in progress are on this device only, until its chapter is
 * finished. */
function TestsLost({ className }: { className: string }) {
  const { learner } = useLearner();
  const drafts = useDrafts();
  const [manifest, setManifest] = useState<Manifest | null>(null);
  useEffect(() => { void loadManifest().then(setManifest).catch(() => undefined); }, []);
  if (!learner || !drafts) return null;
  const held = drafts.map((draft) => ({ module: draft.module, n: heldAnswers(draft, learner) })).filter(({ n }) => n > 0);
  if (held.length === 0) return null;
  const names = held.map(({ module, n }) => {
    const title = manifest?.modules.find((m) => m.id === module)?.titre;
    return `${title === undefined ? '' : `sur «\u00a0${title}\u00a0» `}(${plural(n, 'réponse')})`;
  }).join(' et ');
  return (
    <p className={`qa-notice ${className}`} data-tests-lost={held.length}>
      <Icon name="alert" size={18} />
      <span>{held.length === 1 ? `Ton test en cours ${names} n'est pas en ligne\u202f: il sera perdu. Pour le garder, annule et finis d'abord son chapitre.`
        : `Tes tests en cours ${names} ne sont pas en ligne\u202f: ils seront perdus. Pour les garder, annule et finis d'abord leur chapitre.`}</span>
    </p>
  );
}

function Connected({ record, say, whisper }: {
  record: AccountRecord; say: (text: string) => void; whisper: (text: string, toTitle?: boolean) => void;
}) {
  const stored = useLive(() => readStored(record.id), [record.id]);
  const memory = useUnsaved();
  const online = useOnline();
  const working = useAccountBusy();
  const now = useNow(20_000);
  const [saving, setSaving] = useState(false);
  const [leaving, setLeaving] = useState<'non' | 'question' | 'effacer'>('non');
  const [busy, setBusy] = useState(false);
  const [problem, setProblem] = useState<AccountProblem | null>(null);
  const panel = useRef<HTMLDivElement | null>(null);
  const opener = useRef<HTMLButtonElement | null>(null);
  const asked = useRef(false);
  useEffect(() => {                                              // the question takes the place of the buttons, then gives it back
    if (leaving !== 'non') panel.current?.focus();
    else if (asked.current) opener.current?.focus();
    asked.current = leaving !== 'non';
  }, [leaving]);
  if (stored === undefined) return <div className="qa-skeleton mt-4 h-24" aria-hidden="true" />;
  const view = viewOf(stored, memory);
  const state = statusWords(view, online, working || saving, now);
  const complete = view.waiting.all === 0 && view.refused === 0 && view.checked_at !== null;

  const save = async () => {
    if (saving) return;
    setSaving(true);
    whisper('');
    await accountEngine().then((engine) => engine.saveNow()).catch(() => undefined);
    setSaving(false);
    const after = accountRecord();
    if (after?.id !== record.id) return;
    if (after.status === 'expired') {                            // this button is gone
      whisper('Il faut te reconnecter. Rien n\'est perdu.', true);
      return;
    }
    // Said aloud: the sentence on screen, whatever it is.
    whisper(statusWords(viewOf(await readStored(record.id), unsaved()), navigator.onLine !== false, false, new Date()).text);
  };
  const leave = async (erase: boolean) => {
    setBusy(true);
    setProblem(null);
    try {
      await (await accountEngine()).signOut(erase);
      say(erase ? 'Tu es déconnecté, et ta progression n\'est plus sur cet appareil. Elle est en ligne, dans ton compte.'
        : 'Tu es déconnecté. Ta progression reste sur cet appareil.');
    } catch (error) {
      setBusy(false);
      setProblem(problemOf(error));
    }
  };

  return (
    <>
      <p className="mt-2 text-[15px] leading-relaxed">Connecté avec <span className="qa-account-mail">{record.email}</span></p>
      <div className="mt-3" data-account-state={state.tone}><State tone={state.tone}>{state.text}</State></div>
      {view.refused > 0 && (
        <p className="qa-hint mt-2">
          Ton compte n'a pas accepté {view.refused > 1 ? `${plural(view.refused, 'élément')} de ta progression` : 'un élément de ta progression'}. «{'\u00a0'}Exporter ma progression{'\u00a0'}», plus bas, {view.refused > 1 ? 'les' : 'le'} garde aussi dans un fichier.
        </p>
      )}
      {leaving === 'non' && (
        <>
          <div className="mt-4 flex flex-wrap gap-2">
            <button type="button" className="qa-btn qa-btn-secondary" onClick={() => void save()} aria-disabled={saving}>{saving ? 'Un instant…' : 'Enregistrer maintenant'}</button>
            <button ref={opener} type="button" className="qa-btn qa-btn-quiet" onClick={() => setLeaving('question')}>Se déconnecter</button>
          </div>
          <p className="qa-hint mt-3">Tes réponses partent toutes seules en ligne. Sur un autre appareil{'\u202f'}: ouvre l'app, puis Moi, puis «{'\u00a0'}J'ai déjà un compte{'\u00a0'}».</p>
        </>
      )}
      {leaving !== 'non' && (
        <div className="qa-account-choice mt-4" ref={panel} tabIndex={-1} role="group" aria-labelledby="qa-leave">
          <h3 className="font-semibold" id="qa-leave">{leaving === 'question' ? 'Se déconnecter de cet appareil' : 'Effacer ta progression de cet appareil'}{'\u202f'}?</h3>
          {leaving === 'question' ? (
            <>
              <p className="mt-2 text-[15px] leading-relaxed">
                Ta progression reste sur cet appareil. {view.waiting.all > 0 ? 'Ce qui n\'est pas encore en ligne partira quand tu te reconnecteras ici.'
                  : view.refused > 0 ? 'Tes autres appareils en ont presque tout.' : 'Tu la retrouves aussi sur tes autres appareils.'}
              </p>
              <div className="mt-3 flex flex-wrap gap-2">
                <button type="button" className="qa-btn qa-btn-primary" onClick={() => void leave(false)} disabled={busy}>{busy ? 'Un instant…' : 'Se déconnecter'}</button>
                <button type="button" className="qa-btn qa-btn-secondary" onClick={() => setLeaving('non')} disabled={busy}>Annuler</button>
              </div>
              {complete && online && (
                <div className="qa-account-links mt-2"><button type="button" onClick={() => setLeaving('effacer')} disabled={busy}>Effacer aussi de cet appareil</button></div>
              )}
            </>
          ) : (
            <>
              <p className="mt-2 text-[15px] leading-relaxed">
                Utile sur un appareil prêté ou partagé. Ta progression est en ligne dans ton compte{'\u202f'}: en te reconnectant, tu la retrouves.
              </p>
              <TestsLost className="mt-3" />
              <div className="mt-3 flex flex-wrap gap-2">
                <button type="button" className="qa-btn qa-btn-primary" onClick={() => void leave(true)} disabled={busy}>{busy ? 'Un instant…' : 'Effacer et se déconnecter'}</button>
                <button type="button" className="qa-btn qa-btn-secondary" onClick={() => { setLeaving('non'); setProblem(null); }} disabled={busy}>Annuler</button>
              </div>
            </>
          )}
          {problem && <p className="qa-notice mt-3" role="alert"><Icon name="alert" size={18} />{PROBLEMS[problem]}</p>}
        </div>
      )}
    </>
  );
}

/** This device holds the progress of another account: nothing has moved, the student decides. */
function OtherAccount({ record, say }: { record: AccountRecord; say: (text: string) => void }) {
  const former = useLive(async (): Promise<{ owner: Owner | undefined; waiting: number }> => {
    const found = await owner();
    if (found === undefined) return { owner: undefined, waiting: 0 };
    const view = viewOf(await readStored(found.id), unsaved());
    return { owner: found, waiting: view.waiting.all + view.refused };
  }, []);
  const [busy, setBusy] = useState(false);
  const [problem, setProblem] = useState<AccountProblem | null>(null);
  if (former === undefined) return <div className="qa-skeleton mt-4 h-40" aria-hidden="true" />;
  const act = async (work: () => Promise<void>, done: string) => {
    setBusy(true);
    setProblem(null);
    try {
      await work();
      say(done);
    } catch (error) {
      setBusy(false);
      setProblem(problemOf(error));
    }
  };
  const engine = accountEngine;
  const other = <span className="qa-account-mail">{former.owner?.email ?? 'un autre compte'}</span>;
  const mine = <span className="qa-account-mail">{record.email}</span>;
  return (
    <>
      <p className="mt-2 text-[15px] leading-relaxed">Connecté avec {mine}</p>
      <div className="mt-3"><State tone="off">Cet appareil contient déjà la progression de {other}. Rien n'a été mélangé. Que veux-tu faire{'\u202f'}?</State></div>
      <div className="mt-4 flex flex-col gap-3">
        <div className="qa-account-choice">
          <p className="qa-hint">Ne garder ici que la progression de {mine}. {former.waiting === 0
            ? <>Celle de {other} quitte cet appareil et reste en ligne, dans son compte.</>
            : <>Impossible pour l'instant{'\u202f'}: une partie de celle de {other} n'est pas encore en ligne et serait perdue. Annule, puis reconnecte-toi d'abord avec cette adresse.</>}</p>
          {former.waiting === 0 && <TestsLost className="mt-3" />}
          {former.waiting === 0 && (
            <button type="button" className="qa-btn qa-btn-secondary mt-3" disabled={busy}
              onClick={() => void act(async () => (await engine()).answerOtherAccount('replace'), 'C\'est fait. Cet appareil va recevoir la progression de ton compte.')}>
              Garder seulement ce compte
            </button>
          )}
        </div>
        <div className="qa-account-choice">
          <p className="qa-hint">Ajouter la progression de cet appareil au compte {mine}. À choisir seulement si les deux sont à toi.</p>
          <button type="button" className="qa-btn qa-btn-secondary mt-3" disabled={busy}
            onClick={() => void act(async () => (await engine()).answerOtherAccount('join'), 'D\'accord. Les deux progressions vont être réunies.')}>
            Réunir les deux
          </button>
        </div>
      </div>
      {problem && <p className="qa-notice mt-3" role="alert"><Icon name="alert" size={18} />{PROBLEMS[problem]}</p>}
      <button type="button" className="qa-btn qa-btn-quiet mt-3" disabled={busy}
        onClick={() => void act(async () => (await engine()).signOut(), 'Tu es déconnecté. Rien n\'a changé sur cet appareil.')}>
        Annuler et me déconnecter
      </button>
    </>
  );
}

function Expired({ record, say, onDone }: { record: AccountRecord; say: (text: string) => void; onDone: (panel: Panel) => void }) {
  const [panel, setPanel] = useState<Panel>('connexion');
  const [moved, setMoved] = useState(false);                     // the first form comes by itself: the cursor stays where it is
  const [email, setEmail] = useState(record.email);
  return (
    <>
      <div className="mt-3"><State tone="off">Il faut te reconnecter pour que ta progression parte de nouveau en ligne. Rien n'est perdu{'\u202f'}: tout est sur cet appareil.</State></div>
      <AccountForm key={panel} panel={panel} email={email} setEmail={setEmail} onPanel={(next) => { setMoved(true); setPanel(next); }}
        onDone={onDone} onCancel={null} again focus={moved} />
      <button type="button" className="qa-btn qa-btn-quiet mt-1"
        onClick={() => void accountEngine().then((engine) => engine.signOut()).then(() => say('Tu es déconnecté. Ta progression reste sur cet appareil.')).catch(() => undefined)}>
        Continuer sans compte
      </button>
    </>
  );
}

export function AccountCard() {
  const record = useAccountRecord();
  const [panel, setPanel] = useState<Panel | null>(null);
  const [email, setEmail] = useState('');
  const [message, setMessage] = useState({ text: '', shown: true });
  const title = useRef<HTMLHeadingElement | null>(null);
  const card = useRef<HTMLElement | null>(null);
  const closed = useRef<Panel | null>(null);
  useEffect(() => {                                              // « Annuler »: back on the button that opened the form
    if (panel === null && closed.current !== null) card.current?.querySelector<HTMLElement>(`[data-opens="${closed.current === 'creer' ? 'creer' : 'connexion'}"]`)?.focus();
    closed.current = null;
  }, [panel]);
  const say = useCallback((text: string) => {
    setMessage({ text, shown: true });
    title.current?.focus();
  }, []);
  const whisper = useCallback((text: string, toTitle = false) => {                          // the state line shows it already
    setMessage({ text, shown: false });
    if (toTitle) title.current?.focus();
  }, []);
  const done = async (from: Panel) => {
    setPanel(null);
    if (accountRecord()?.status === 'question') {                  // the card asks its question, nothing is done yet
      say('');
      return;
    }
    const had = await db.events.count().catch(() => 0) > 0;
    say(from === 'creer' ? 'Ton compte est créé.'
      : from === 'oubli' ? 'Ton nouveau mot de passe est enregistré, et tu es connecté.'
        : had ? 'Tu es connecté. Ce qui est sur cet appareil et dans ton compte va être réuni.' : 'Tu es connecté.');
  };
  const status = record?.status ?? 'aucun';
  return (
    <section ref={card} className="qa-card qa-account mt-4" aria-labelledby="qa-account" data-account={status}>
      <h2 className="qa-h2" id="qa-account" ref={title} tabIndex={-1}>Mon compte</h2>
      {record === null && (
        <>
          <p className="mt-2 text-[15px] leading-relaxed">
            Commence sur ton PC, continue sur ton téléphone, à la même carte{'\u202f'}: ton compte garde ta progression en ligne.
          </p>
          {panel === null ? (
            <>
              <div className="mt-4 flex flex-wrap gap-2">
                <button type="button" className="qa-btn qa-btn-primary" data-opens="creer" onClick={() => { whisper(''); setPanel('creer'); }}>Créer mon compte</button>
                <button type="button" className="qa-btn qa-btn-secondary" data-opens="connexion" onClick={() => { whisper(''); setPanel('connexion'); }}>J'ai déjà un compte</button>
              </div>
              <p className="qa-hint mt-3">Sans compte, tout marche pareil, mais ta progression reste sur cet appareil.</p>
            </>
          ) : (
            <AccountForm key={panel} panel={panel} email={email} setEmail={setEmail} onPanel={setPanel}
              onCancel={() => { closed.current = panel; setPanel(null); }} onDone={(from) => void done(from)} />
          )}
        </>
      )}
      {record?.status === 'ok' && <Connected key={record.id} record={record} say={say} whisper={whisper} />}
      {record?.status === 'question' && <OtherAccount record={record} say={say} />}
      {record?.status === 'expired' && <Expired key={record.id} record={record} say={say} onDone={(from) => void done(from)} />}
      <p role="status" className={message.text !== '' && message.shown ? 'qa-report mt-3' : 'sr-only'}>{message.text}</p>
    </section>
  );
}
