// The player (src/audio/sons.ts): one element, slices of the bundle, 0.75 with the pitch kept, silences for the student, and what
// it says when a browser refuses a sound or cannot read it. The element is a false one here: the sounds are really decoded in
// e2e/langues.mjs.

import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { bytesOf, week } from './semaine';

class FauxAudio {
  static made: FauxAudio[] = [];
  static answer: 'ok' | 'NotAllowedError' | 'NotSupportedError' | 'muet' | 'lent' | 'coupe' = 'ok';
  preload = ''; src = ''; preservesPitch = false; webkitPreservesPitch = false; defaultPlaybackRate = 1; paused = true;
  onended: (() => void) | null = null;
  onerror: (() => void) | null = null;
  played: { src: string; rate: number; pitch: boolean }[] = [];
  private rate = 1;
  get playbackRate() { return this.rate; }
  set playbackRate(value: number) { this.rate = value; const last = this.played.at(-1); if (last) last.rate = value; }
  constructor() { FauxAudio.made.push(this); }
  private refuse: (() => void) | null = null;
  pause() { this.paused = true; this.refuse?.(); this.refuse = null; }
  async play(): Promise<void> {
    if (FauxAudio.answer === 'NotAllowedError' || FauxAudio.answer === 'NotSupportedError') throw new DOMException('', FauxAudio.answer);
    if (FauxAudio.answer === 'lent') return new Promise<void>((_, reject) => { this.refuse = () => reject(new DOMException('', 'AbortError')); });
    if (FauxAudio.answer === 'coupe') { FauxAudio.answer = 'ok'; throw new DOMException('', 'AbortError'); }
    this.paused = false;
    this.rate = 1;                                                   // some browsers forget the speed when the source changes
    this.played.push({ src: this.src, rate: 1, pitch: this.preservesPitch });
    if (FauxAudio.answer === 'ok') setTimeout(() => { if (!this.paused) this.onended?.(); }, 300);
  }
}

const bytes = new Blob([new Uint8Array(bytesOf(week.sons.chemin))]);
const [un, deux] = Object.keys(week.sons.table) as [string, string];
let made: Blob[] = [];
let given: string[] = [];

async function player() {
  vi.resetModules();
  const sons = await import('../../src/audio/sons');
  sons.brancher(week, bytes);
  return sons;
}

beforeEach(() => {
  [FauxAudio.made, FauxAudio.answer, made, given] = [[], 'ok', [], []];
  vi.stubGlobal('Audio', FauxAudio);
  vi.stubGlobal('window', Object.assign(new EventTarget(), { setTimeout, clearTimeout }));
  vi.stubGlobal('document', Object.assign(new EventTarget(), { visibilityState: 'visible' }));
  vi.stubGlobal('location', new URL('http://localhost/#/langues/zh/J1'));
  vi.spyOn(URL, 'createObjectURL').mockImplementation((blob) => { made.push(blob as Blob); return `blob:${made.length}`; });
  vi.spyOn(URL, 'revokeObjectURL').mockImplementation((url) => { given.push(url); });
  vi.useFakeTimers({ toFake: ['setTimeout', 'clearTimeout', 'setInterval', 'clearInterval'] });
});
afterEach(() => {
  vi.useRealTimers();
  vi.restoreAllMocks();
  vi.unstubAllGlobals();
});

describe('le lecteur', () => {
  it('plays the very bytes of the sound, one element for all, and reads each slice once', async () => {
    const sons = await player();
    const heard = sons.jouer('a', [{ son: un }, { son: deux }, { son: un }]);
    await vi.advanceTimersByTimeAsync(1000);
    expect(await heard).toBe(true);
    expect(FauxAudio.made).toHaveLength(1);
    expect(FauxAudio.made[0]!.played.map((one) => one.src)).toEqual(['blob:1', 'blob:2', 'blob:1']);
    const { debut, octets } = week.sons.table[un]!;
    expect(Buffer.from(await made[0]!.arrayBuffer())).toEqual(bytesOf(week.sons.chemin).subarray(debut, debut + octets));
    expect(made[0]!.type).toBe('audio/mp4');
  });

  it('« Plus lentement »: 0.75 and the pitch kept, even when the browser forgets the speed', async () => {
    const sons = await player();
    const heard = sons.jouer('a', [{ son: un }], true);
    await vi.advanceTimersByTimeAsync(1000);
    await heard;
    expect(FauxAudio.made[0]!.played).toEqual([{ src: 'blob:1', rate: 0.75, pitch: true }]);
    const whole = sons.jouer('a', [{ son: un }]);
    await vi.advanceTimersByTimeAsync(1000);
    await whole;
    expect(FauxAudio.made[0]!.played[1]!.rate).toBe(1);
  });

  it('leaves the student his silence, and says whose turn it is', async () => {
    const sons = await player();
    const seen: string[] = [];
    sons.onLecture(() => { const now = sons.lecture(); seen.push(now.piste === null ? 'fin' : `${now.pas} ${now.voix ? 'toi' : 'son'}`); });
    const heard = sons.jouer('a', [{ son: un }, { silence: 1500, voix: true }, { son: un }]);
    await vi.advanceTimersByTimeAsync(400);
    expect(sons.lecture()).toMatchObject({ piste: 'a', pas: 1, voix: true });
    await vi.advanceTimersByTimeAsync(1000);
    expect(sons.lecture().pas).toBe(1);
    await vi.advanceTimersByTimeAsync(2000);
    expect([await heard, seen]).toEqual([true, ['0 son', '1 toi', '2 son', 'fin']]);
  });

  it('stops what was playing when something else starts, and when it is asked', async () => {
    const sons = await player();
    const [first, second] = [sons.jouer('a', [{ son: un }, { son: un }]), sons.jouer('b', [{ son: deux }])];
    expect(sons.lecture().piste).toBe('b');
    await vi.advanceTimersByTimeAsync(8000);
    expect(await second).toBe(true);
    const third = sons.jouer('c', [{ silence: 500 }]);
    sons.arreter();
    expect(sons.lecture().piste).toBeNull();
    await vi.advanceTimersByTimeAsync(8000);
    expect(await third).toBe(false);
    void first;
    expect(FauxAudio.made[0]!.played.filter((one) => one.src === 'blob:1').length).toBeLessThanOrEqual(1);
  });

  it('a sound that was stopped says nothing more: neither its refusal nor its delay touches the one that plays now', async () => {
    const sons = await player();
    FauxAudio.answer = 'lent';                                                 // still loading when the second one starts
    const first = sons.jouer('a', [{ son: un }]);
    FauxAudio.answer = 'ok';
    const second = sons.jouer('b', [{ son: deux }]);
    await vi.advanceTimersByTimeAsync(400);
    expect(sons.lecture().piste).toBeNull();                                   // over after its own 300 ms, not after the delay
    expect([await first, await second]).toEqual([false, true]);
    FauxAudio.answer = 'muet';
    void sons.jouer('a', [{ son: un }]);
    await vi.advanceTimersByTimeAsync(week.sons.table[un]!.duree_ms + 5900);
    FauxAudio.answer = 'ok';
    const third = sons.jouer('c', [{ son: deux }]);                            // the delay of the first one falls while it plays
    await vi.advanceTimersByTimeAsync(400);
    expect([sons.lecture().piste, await third]).toEqual([null, true]);
  });

  it('a start cut by the browser is tried once more; a sound that cannot be read does not hold the card', async () => {
    const sons = await player();
    FauxAudio.answer = 'coupe';
    const heard = sons.jouer('a', [{ son: un }]);
    await vi.advanceTimersByTimeAsync(400);
    expect([await heard, sons.lecture().panne, sons.peutRepondre(true)]).toEqual([true, false, true]);
    FauxAudio.answer = 'NotSupportedError';
    expect(sons.peutRepondre(await sons.jouer('a', [{ son: un }]))).toBe(true);
    FauxAudio.answer = 'NotAllowedError';
    expect(sons.peutRepondre(await sons.jouer('a', [{ son: un }]))).toBe(false);
  });

  it('says why nothing is heard: a touch is wanted, or the sound cannot be read', async () => {
    const sons = await player();
    FauxAudio.answer = 'NotAllowedError';
    expect(await sons.jouer('a', [{ son: un }])).toBe(false);
    expect(sons.lecture()).toMatchObject({ piste: null, bloque: true, panne: false });
    expect(sons.peutPartirSeul()).toBe(false);
    FauxAudio.answer = 'NotSupportedError';
    expect(await sons.jouer('a', [{ son: un }])).toBe(false);
    expect(sons.lecture()).toMatchObject({ bloque: false, panne: true });
    expect(await sons.jouer('a', [{ son: 'zh.m.rien' }])).toBe(false);
    expect(sons.lecture().panne).toBe(true);
    FauxAudio.answer = 'muet';                                                 // started, and never ended
    const lost = sons.jouer('a', [{ son: un }]);
    await vi.advanceTimersByTimeAsync(week.sons.table[un]!.duree_ms + 7000);
    expect(await lost).toBe(true);
    expect(sons.peutPartirSeul()).toBe(true);
  });

  it('gives back the addresses of the week before, and never cuts beyond the bundle', async () => {
    const sons = await player();
    const heard = sons.jouer('a', [{ son: un }]);
    await vi.advanceTimersByTimeAsync(1000);
    await heard;
    const next = { ...week, id: 'zh.S2' };
    sons.brancher(next, new Blob([new Uint8Array(4)]));
    expect(given).toEqual(['blob:1']);
    expect([sons.branche(next), sons.branche(week), sons.branche(null)]).toEqual([true, false, false]);
    expect(sons.tranche(week, new Blob([new Uint8Array(4)]), deux)).toBeNull();
    expect(await sons.jouer('a', [{ son: deux }])).toBe(false);
    for (const [key, son] of Object.entries(week.sons.table)) expect(sons.tranche(week, bytes, key)!.size, key).toBe(son.octets);
  });
});
