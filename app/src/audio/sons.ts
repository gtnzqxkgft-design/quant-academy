// The one player of the app. A sound is a slice of the bundle of its week, given to an <audio> element: on a phone it plays with
// the ringer off, and « Plus lentement » keeps the pitch, which Web Audio does not. The same element serves every time: a browser
// that wants a touch before the first sound lets the following ones come by themselves.
//
// Everything that is played goes through `jouer`: a list of steps, sounds and silences left to the student. Starting something else
// stops what was playing. While it plays, the app signals an activity: listening is work too (store/activity.ts).

import { useSyncExternalStore } from 'react';
import type { Semaine } from '../content/langues';
import { ping } from '../store/activity';

export const LENT = 0.75;
const PING_MS = 30_000;
const LATE_MS = 6_000;                       // a sound that says nothing for that long after its end is over

export type Pas =
  | { son: string; id?: string }             // a sound of the bundle; `id`: what the screen marks meanwhile
  | { silence: number; id?: string; voix?: boolean };       // ms; `voix`: the student speaks

export interface Lecture {
  piste: string | null;                      // what is playing, as named by the screen that started it
  pas: number;                               // the step, from 0
  id: string | null;
  voix: boolean;                             // the student's turn
  lent: boolean;
  bloque: boolean;                           // the browser wants a touch first
  panne: boolean;                            // the sound could not be read on this device
}

const RIEN: Lecture = { piste: null, pas: 0, id: null, voix: false, lent: false, bloque: false, panne: false };
let etat: Lecture = RIEN;
const listeners = new Set<() => void>();

function dire(next: Lecture): void {
  etat = next;
  for (const listener of [...listeners]) listener();
}

export const lecture = (): Lecture => etat;
export function onLecture(listener: () => void): () => void {
  listeners.add(listener);
  return () => { listeners.delete(listener); };
}
export const useLecture = (): Lecture => useSyncExternalStore(onLecture, lecture, lecture);

// ---- the bundle in use ---------------------------------------------------------------------------------------

export interface Paquet { week: Semaine; bytes: Blob }

let paquets: readonly Paquet[] = [];         // a key said by two of them is played from the first
const urls = new Map<string, string>();

/** The sounds of these weeks from now on. Weeks added after those already there stop nothing; otherwise the addresses of the
 * ones before are given back. Only the sounds played get an address: the others stay in their bundle. */
export function brancherTout(list: readonly Paquet[]): void {
  if (!paquets.every((one) => list.some((other) => other.bytes === one.bytes))) {
    arreter();
    for (const url of urls.values()) URL.revokeObjectURL(url);
    urls.clear();
  }
  paquets = list;
}

export const brancher = (week: Semaine, bytes: Blob): void => brancherTout([{ week, bytes }]);

export const branche = (week: Semaine | null): boolean => week !== null && paquets.some((one) => one.week === week);

const porteur = (key: string): Paquet | undefined => paquets.find((one) => one.week.sons.table[key] !== undefined);

/** One whole sound, or null when the bundle has no such key. */
export function tranche(week: Semaine, bytes: Blob, key: string): Blob | null {
  const son = week.sons.table[key];
  if (son === undefined || son.debut < 0 || son.debut + son.octets > bytes.size) return null;
  return bytes.slice(son.debut, son.debut + son.octets, week.sons.type);
}

function adresse(key: string): string | null {
  const known = urls.get(key);
  if (known !== undefined) return known;
  const paquet = porteur(key);
  const part = paquet && tranche(paquet.week, paquet.bytes, key);
  if (!part) return null;
  const url = URL.createObjectURL(part);
  urls.set(key, url);
  return url;
}

export const duree = (key: string): number => porteur(key)?.week.sons.table[key]?.duree_ms ?? 1_000;

// ---- playing ---------------------------------------------------------------------------------------------------

let audio: HTMLAudioElement | null = null;
let tour = 0;                                // each start has its number: what a former one still says is not listened to
let heart: ReturnType<typeof setInterval> | undefined;
let touche = false;                          // a sound has played since the page opened

/** Whether a card may start its sound by itself: the student has already played one, the browser will not refuse. */
export const peutPartirSeul = (): boolean => touche;

function element(): HTMLAudioElement {
  if (audio === null) {
    audio = new Audio();
    audio.preload = 'auto';
    const kept = audio as HTMLAudioElement & { webkitPreservesPitch?: boolean };
    kept.preservesPitch = true;
    kept.webkitPreservesPitch = true;
  }
  return audio;
}

/** One sound to its end. Rejects when the browser refuses it or cannot read it. */
function unSon(key: string, lent: boolean): Promise<void> {
  const url = adresse(key);
  if (url === null) return Promise.reject(new DOMException('no sound', 'NotSupportedError'));
  const player = element();
  return new Promise<void>((resolve, reject) => {
    const rate = lent ? LENT : 1;
    let timer: ReturnType<typeof setTimeout> | undefined;
    // The element is shared: a sound that was stopped may still speak later. It leaves the one that plays now alone.
    const over = (then: () => void) => () => {
      clearTimeout(timer);
      if (player.onended === ended) player.onended = player.onerror = null;
      then();
    };
    const ended = over(resolve);
    player.onended = ended;
    player.onerror = over(() => reject(new DOMException('unreadable', 'NotSupportedError')));
    player.src = url;
    player.defaultPlaybackRate = rate;
    player.playbackRate = rate;
    timer = setTimeout(ended, duree(key) / rate + LATE_MS);
    player.play().then(() => { player.playbackRate = rate; }, (error: unknown) => over(() => reject(error))());
  });
}

const attendre = (ms: number): Promise<void> => new Promise((resolve) => { setTimeout(resolve, ms); });

/** Plays these steps. `true` once all of it was heard; `false` when it was stopped, refused or unreadable. */
export async function jouer(piste: string, pas: readonly Pas[], lent = false): Promise<boolean> {
  arreter();
  const mine = (tour += 1);
  const alive = (): boolean => mine === tour;
  ping();
  heart = setInterval(() => ping(), PING_MS);
  try {
    for (const [k, step] of pas.entries()) {
      dire({ ...RIEN, piste, pas: k, id: step.id ?? null, voix: 'silence' in step && step.voix === true, lent });
      if ('silence' in step) await attendre(step.silence);
      else {
        await unSon(step.son, lent).catch((error: unknown) => {
          if (!alive() || (error as { name?: string } | null)?.name !== 'AbortError') throw error;
          return unSon(step.son, lent);                        // cut by the sound before it, not by the student: once more
        });
        touche = true;
      }
      if (!alive()) return false;
    }
    fini();
    return true;
  } catch (error) {
    if (!alive()) return false;
    fini();
    const name = (error as { name?: string } | null)?.name;
    dire({ ...RIEN, bloque: name === 'NotAllowedError', panne: name !== 'NotAllowedError' });
    return false;
  }
}

/** After `jouer`: whether the student may answer. A sound this device cannot read does not hold the card. */
export const peutRepondre = (done: boolean): boolean => done || etat.panne;

function fini(): void {
  clearInterval(heart);
  ping();
  dire(RIEN);
}

export function arreter(): void {
  tour += 1;
  if (audio !== null) {
    audio.onended = audio.onerror = null;
    audio.pause();
  }
  clearInterval(heart);
  if (etat !== RIEN) dire(RIEN);
}
