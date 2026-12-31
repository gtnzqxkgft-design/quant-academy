// What the language screens read: the languages published, the week with its sounds, and what the student said of himself.

import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { useLocation } from 'wouter';
import type { IndexLangues, LangueInfo, Semaine, SemaineInfo } from '../../content/langues';
import { brancher, brancherTout } from '../../audio/sons';
import { choixDe, type Moi } from '../../engine/langues/phrases';
import type { Place } from '../../engine/langues/seance';
import { LanguesError, loadIndex, loadSounds, loadWeek, onLangues, semaineEntiere, start, type LanguesTrouble } from '../../offline/langues';
import { db, dropKv, setKv, useLive, type QaEvent } from '../../store/db';
import { deriveLangue, langueOf, type LangueState } from '../../store/langues';

export const CODE = 'zh';

/** The language of the page, read in its address; anywhere else, the one that is followed day by day. */
export function useCode(): string {
  const [path] = useLocation();
  return /^\/langues\/([a-z]{2})(?:\/|$)/.exec(path)?.[1] ?? CODE;
}

/** What language the reading aid is in, for the readers of screens. */
export const langLecture = (langue: { code: string }): string => (langue.code === CODE ? 'zh-Latn-pinyin' : `${langue.code}-Latn`);

/** The languages published: undefined while they are read, null when there is none. The files are kept from now on. */
export function useIndex(): IndexLangues | null | undefined {
  const [index, setIndex] = useState<IndexLangues | null | undefined>(undefined);
  useEffect(() => {
    let alive = true;
    let known = false;
    const look = () => void loadIndex().then((value) => {
      known ||= value !== null;
      if (!alive || (value === null && known)) return;
      setIndex(value);
      if (value !== null) start();
    });
    look();
    const off = onLangues(() => { if (!known) look(); });               // the network came back
    window.addEventListener('online', look);
    return () => {
      alive = false;
      off();
      window.removeEventListener('online', look);
    };
  }, []);
  return index;
}

export function useLangue(): LangueInfo | null | undefined {
  const index = useIndex();
  const code = useCode();
  return index === undefined ? undefined : langueOf(index, code);
}

export function useLangueState(events: readonly QaEvent[] | undefined): LangueState | undefined {
  const code = useCode();
  return useMemo(() => (events ? deriveLangue(events, code) : undefined), [events, code]);
}

export interface Ouverte {
  week: Semaine | null;
  sons: 'charge' | 'pret' | 'absent';        // absent: the lesson goes on, without its sounds
  trouble: LanguesTrouble | null;            // why the week, or its sounds, are not here
  retry: () => void;
}

/** A week with the sounds that go with it. The site was published again meanwhile and its former bundle is gone: the week is
 * read again. The update was cut: the former week, with its sounds. `lue`: the week, as soon as it is read. */
async function ouvrir(info: SemaineInfo, lue?: (week: Semaine) => void, fresh = false): Promise<{ week: Semaine; bytes: Blob }> {
  const week = await loadWeek(info, fresh);
  lue?.(week);
  try {
    return { week, bytes: await loadSounds(week) };
  } catch (error) {
    if (!fresh && error instanceof LanguesError && error.kind === 'absent') return ouvrir(info, lue, true);
    const entiere = await semaineEntiere(info).catch(() => null);
    if (entiere) return entiere;
    throw error;
  }
}

const troubleDe = (error: unknown): LanguesTrouble => (error instanceof LanguesError ? error.kind : 'silence');

/** A week and its sounds, ready to play. */
export function useSemaine(info: SemaineInfo | undefined): Ouverte {
  const [value, setValue] = useState<Omit<Ouverte, 'retry'>>({ week: null, sons: 'charge', trouble: null });
  const [attempt, setAttempt] = useState(0);
  useEffect(() => {
    if (!info) return undefined;
    let alive = true;
    ouvrir(info, (week) => { if (alive) setValue((was) => ({ week, sons: was.week === week ? was.sons : 'charge', trouble: null })); })
      .then(({ week, bytes }) => {
        if (!alive) return;
        brancher(week, bytes);
        setValue({ week, sons: 'pret', trouble: null });
      })
      .catch((error: unknown) => { if (alive) setValue((was) => ({ ...was, sons: 'absent', trouble: troubleDe(error) })); });
    return () => { alive = false; };
  }, [info, attempt]);
  const retry = useCallback(() => { setValue((was) => ({ ...was, sons: 'charge', trouble: null })); setAttempt((n) => n + 1); }, []);
  useEffect(() => {                                                             // the network is back: no button to find
    if (value.sons !== 'absent') return undefined;
    window.addEventListener('online', retry);
    return () => window.removeEventListener('online', retry);
  }, [value.sons, retry]);
  return { ...value, retry };
}

// ---- several weeks ----------------------------------------------------------------------------------------------

const ATTENTE_MS = 4_000;                    // one week is here: the time the others have before the screen opens without them

interface Lue { week: Semaine | null; bytes: Blob | null; trouble: LanguesTrouble | null }

export interface Plusieurs {
  pret: boolean;                             // nothing more is waited for before the screen shows
  weeks: Semaine[];                          // those to work with, in the order asked
  sons: 'pret' | 'absent';                   // absent: no week has its sounds, what is read is shown without them
  manquantes: SemaineInfo[];                 // their words and their pairs wait
  trouble: LanguesTrouble | null;
  retry: () => void;
}

/** These weeks and their sounds, each one on its own: one that is missing or spoilt does not hold back the others. Their sounds
 * are ready to play once `pret` (a week that comes later is added, and stops nothing). A week without its sounds is left aside,
 * unless none has them. */
export function useSemaines(infos: readonly SemaineInfo[]): Plusieurs {
  const [lues, setLues] = useState<ReadonlyMap<string, Lue>>(new Map());
  const [tard, setTard] = useState(false);
  const [attempt, setAttempt] = useState(0);
  const cle = infos.map((info) => info.chemin).join(' ');
  const asked = useRef(infos);
  asked.current = infos;
  useEffect(() => {
    let alive = true;
    let timer: ReturnType<typeof setTimeout> | undefined;
    for (const info of asked.current) {
      let read: Semaine | null = null;
      const noter = (lue: Lue): void => { if (alive) setLues((was) => new Map(was).set(info.chemin, lue)); };
      ouvrir(info, (week) => { read = week; }).then(({ week, bytes }) => {
        noter({ week, bytes, trouble: null });
        if (alive) timer ??= setTimeout(() => setTard(true), ATTENTE_MS);
      }, (error: unknown) => noter({ week: read, bytes: null, trouble: troubleDe(error) }));
    }
    return () => {
      alive = false;
      clearTimeout(timer);
    };
  }, [cle, attempt]);
  const value = useMemo(() => {
    const all = asked.current.map((info) => ({ info, lue: lues.get(info.chemin) }));
    const entieres = all.flatMap(({ lue }) => (lue?.week && lue.bytes ? [{ week: lue.week, bytes: lue.bytes }] : []));
    const weeks = entieres.length > 0 ? entieres.map((one) => one.week) : all.flatMap(({ lue }) => lue?.week ?? []);
    return {
      pret: all.every(({ lue }) => lue !== undefined) || (tard && entieres.length > 0),
      weeks, paquets: entieres, sons: entieres.length > 0 || all.length === 0 ? 'pret' as const : 'absent' as const,
      manquantes: all.filter(({ lue }) => !lue?.week || !weeks.includes(lue.week)).map(({ info }) => info),
      trouble: all.find(({ lue }) => lue?.trouble)?.lue?.trouble ?? null,
    };
  }, [cle, lues, tard]);
  useEffect(() => { if (value.pret && value.paquets.length > 0) brancherTout(value.paquets); }, [value]);
  const retry = useCallback(() => setAttempt((n) => n + 1), []);       // what is here stays on screen meanwhile
  const failed = value.pret && value.manquantes.length > 0;
  useEffect(() => {
    if (!failed) return undefined;
    window.addEventListener('online', retry);
    return () => window.removeEventListener('online', retry);
  }, [failed, retry]);
  return { ...value, retry };
}

// ---- said once, kept on this device -----------------------------------------------------------------------------

const KV = { prenom: 'langue-prenom', pays: 'langue-pays', aliment: 'langue-aliment', accueil: 'langue-accueil' } as const;
export type SurAppareil = Record<keyof typeof KV, string>;

export async function garder(change: Partial<SurAppareil>): Promise<void> {
  for (const [name, value] of Object.entries(change) as [keyof typeof KV, string][]) {
    await (value.trim() === '' ? dropKv(KV[name]) : setKv(KV[name], value.trim())).catch(() => undefined);
  }
}

export interface Fiche extends SurAppareil { places: Map<string, Place> }

export function useFiche(): Fiche | undefined {
  return useLive(async () => {
    const rows = new Map((await db.kv.where('key').startsWith('langue-').toArray()).map((row) => [row.key, row.value]));
    const text = (key: string): string => (typeof rows.get(key) === 'string' ? rows.get(key) as string : '');
    const places = new Map([...rows].filter(([key]) => key.startsWith('langue-place:')).map(([key, value]) => [key.slice('langue-place:'.length), value as Place]));
    return { prenom: text(KV.prenom), pays: text(KV.pays), aliment: text(KV.aliment), accueil: text(KV.accueil), places };
  }, []);
}

export const garderPlace = (place: Place): Promise<void> => setKv(`langue-place:${place.jour}`, place).catch(() => undefined);
export const oublierPlace = (jour: string): Promise<void> => dropKv(`langue-place:${jour}`).catch(() => undefined);

const PERSONNE = { chinois: '', pinyin: '' };

export function useMoi(langue: LangueInfo | null | undefined, state: LangueState | undefined, fiche: Fiche | undefined): Moi {
  const [prenom, pays, motif] = [fiche?.prenom ?? '', fiche?.pays, state?.motif];
  return useMemo(() => ({ prenom, choix: langue ? choixDe(langue, { pays, motif }) : {}, voix: langue?.voix ?? { A: PERSONNE, B: PERSONNE } }), [langue, prenom, pays, motif]);
}

const TROUBLES: Record<LanguesTrouble, string> = {
  offline: 'Tu es hors ligne, et cette semaine n\'est pas encore sur cet appareil.',
  silence: 'Le site ne répond pas.',
  page: 'Le réseau a répondu autre chose que les sons, sans doute une page de connexion ou de blocage.',
  absent: 'Ce fichier a changé sur le site. Ferme l\'app et ouvre-la de nouveau.',
  place: 'Cet appareil n\'a plus assez de place.',
};
export const troubleText = (trouble: LanguesTrouble | null): string => (trouble === null ? '' : TROUBLES[trouble]);
