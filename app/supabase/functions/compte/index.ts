// Quant Academy v2: creation of an account and « mot de passe oublié » (docs/quant_academy/V2.md §5).
// The free plan of the online service sends no confirmation e-mail outside the organisation, so an account is
// created here, already confirmed, by whoever holds the activation code.
//
//   POST { "action": "creer" | "nouveau_mot_de_passe", "email": …, "mot_de_passe": …, "code": … }
//   -> 200 { "ok": true }  or  4xx/5xx { "erreur": "<short code>" }  (the app turns the code into a sentence)
//
// Deployed WITHOUT the token check of the platform (nobody has a token yet): every check is done here, and
// nothing about the person (address, password, code) is ever written to a log or sent back.
//
// Settings of the function, to set BEFORE deploying it (while none is set, every request is refused):
//   QA_CODE_SHA256     SHA-256 of the activation code: 20 letters and digits drawn at random, upper case, no dash.
//   QA_SECOURS_SHA256  optional: SHA-256 of a second code of the same form, then the only one that changes a forgotten
//                      password. Without it, the activation code does, so whoever holds it can open every account.

declare const Deno: { env: { get(name: string): string | undefined }; serve(handler: (request: Request) => Promise<Response>): void };

const MAX_ACCOUNTS = 3;
const MAX_BODY = 4096;
const MIN_PASSWORD = 10;            // characters
const MAX_PASSWORD = 72;            // bytes: beyond them, the password hash would ignore the rest
const AUTH_TIMEOUT_MS = 10_000;
const PAGE = 1000;                  // accounts read at once
const MAX_PAGES = 20;

const CORS = {
  'access-control-allow-origin': '*',            // no cookie is ever read: the code is the only key
  'access-control-allow-methods': 'POST, OPTIONS',
  'access-control-allow-headers': 'apikey, authorization, content-type, x-client-info',
  'access-control-max-age': '86400',
};

class Refusal extends Error {
  constructor(readonly status: number, readonly code: string) { super(code); }
}

function reply(status: number, body: Record<string, unknown>): Response {
  return new Response(JSON.stringify(body), {
    status, headers: { ...CORS, 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' },
  });
}

/** The body, read up to MAX_BODY bytes whatever `content-length` says. */
async function readBody(request: Request): Promise<Record<string, unknown>> {
  if (Number(request.headers.get('content-length') ?? '0') > MAX_BODY) throw new Refusal(413, 'trop_long');
  const reader = request.body?.getReader();
  if (!reader) throw new Refusal(400, 'requete');
  const bytes = new Uint8Array(MAX_BODY);
  let size = 0;
  for (;;) {
    const { done, value } = await reader.read();
    if (done) break;
    if (size + value.length > MAX_BODY) {
      void reader.cancel().catch(() => undefined);
      throw new Refusal(413, 'trop_long');
    }
    bytes.set(value, size);
    size += value.length;
  }
  try {
    const data: unknown = JSON.parse(new TextDecoder('utf-8', { fatal: true }).decode(bytes.subarray(0, size)));
    if (data !== null && typeof data === 'object' && !Array.isArray(data)) return data as Record<string, unknown>;
  } catch {
    // Not JSON: same answer as a body of another shape.
  }
  throw new Refusal(400, 'requete');
}

/** Compares the SHA-256 of the code with the one expected for this action (none set: refused), in a time that does not
 * depend on where they differ. */
async function checkCode(value: unknown, action: unknown): Promise<void> {
  const code = typeof value === 'string' ? value.toUpperCase().replace(/[^A-Z0-9]/g, '') : '';
  const digest = new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(code)));
  const setting = (name: string) => (Deno.env.get(name) ?? '').trim().toLowerCase();
  const expected = (action === 'nouveau_mot_de_passe' && setting('QA_SECOURS_SHA256')) || setting('QA_CODE_SHA256');
  let different = expected.length === 64 && code.length > 0 ? 0 : 1;
  for (let k = 0; k < 32; k += 1) different |= digest[k]! ^ (Number.parseInt(expected.slice(2 * k, 2 * k + 2), 16) || 0);
  if (different !== 0) throw new Refusal(403, 'code');
}

function readEmail(value: unknown): string {
  const email = typeof value === 'string' ? value.trim().toLowerCase() : '';
  if (email.length > 254 || !/^[^\s@"<>(),;:\\[\]]+@[^\s@"<>(),;:\\[\]]+\.[^\s@"<>(),;:\\[\]]{2,}$/.test(email)) throw new Refusal(422, 'email');
  return email;
}

function readPassword(value: unknown): string {
  if (typeof value !== 'string' || [...value].length < MIN_PASSWORD) throw new Refusal(422, 'mot_de_passe');
  if (new TextEncoder().encode(value).length > MAX_PASSWORD) throw new Refusal(422, 'mot_de_passe_long');
  return value;
}

/** Ways to present the administration key: a new secret key goes in `apikey` alone, the former one (a signed
 * token) in both headers. */
function adminHeaders(): Record<string, string>[] {
  const out: Record<string, string>[] = [];
  try {
    const keys: unknown = JSON.parse(Deno.env.get('SUPABASE_SECRET_KEYS') ?? 'null');
    const key = keys !== null && typeof keys === 'object' ? (keys as Record<string, unknown>)['default'] : null;
    if (typeof key === 'string' && key !== '') out.push({ apikey: key });
  } catch {
    // Unreadable list: the former key below.
  }
  const former = Deno.env.get('SUPABASE_SERVICE_ROLE_KEY');
  if (former) out.push({ apikey: former, authorization: `Bearer ${former}` });
  return out;
}

interface AuthAnswer { status: number; data: Record<string, unknown> }

/** One call to the administration API of the accounts. */
async function admin(method: string, path: string, body?: Record<string, unknown>): Promise<AuthAnswer> {
  const base = Deno.env.get('SUPABASE_URL');
  if (!base) throw new Refusal(500, 'panne');
  for (const headers of adminHeaders()) {
    let response: Response;
    try {
      response = await fetch(`${base}/auth/v1/admin/${path}`, {
        method, headers: { ...headers, 'content-type': 'application/json' }, signal: AbortSignal.timeout(AUTH_TIMEOUT_MS),
        ...(body ? { body: JSON.stringify(body) } : {}),
      });
    } catch {
      throw new Refusal(502, 'panne');
    }
    const data = await response.json().catch(() => ({})) as Record<string, unknown>;
    if (response.status === 401 || response.status === 403) continue;            // this key is not accepted: the next one
    return { status: response.status, data };
  }
  throw new Refusal(500, 'panne');
}

interface Account { id: string; email: string; confirmed: boolean }

/** Every account, up to the empty page after the last one (the API may give fewer than asked). One that was never
 * confirmed (a direct sign-up, without the code) cannot be used. Too many to read them all: nothing is decided on
 * a list with holes, where the account asked for could be missing. */
async function accounts(): Promise<Account[]> {
  const out: Account[] = [];
  for (let page = 1; page <= MAX_PAGES; page += 1) {
    const { status, data } = await admin('GET', `users?page=${page}&per_page=${PAGE}`);
    if (status !== 200 || !Array.isArray(data['users'])) throw new Refusal(502, 'panne');
    const users = data['users'] as Record<string, unknown>[];
    if (users.length === 0) return out;
    for (const user of users) {
      out.push({
        id: String(user['id'] ?? ''), email: String(user['email'] ?? '').toLowerCase(),
        confirmed: typeof user['email_confirmed_at'] === 'string' && user['email_confirmed_at'] !== '',
      });
    }
  }
  throw new Refusal(502, 'panne');
}

/** What the accounts API says no to: a password it finds too weak, an address taken in the meantime. */
function refusalOf({ status, data }: AuthAnswer): Refusal {
  const code = data['error_code'] ?? data['code'];
  if (code === 'email_exists' || code === 'user_already_exists') return new Refusal(409, 'email_pris');
  if (code === 'weak_password') return new Refusal(422, 'mot_de_passe');
  if (code === 'email_address_invalid') return new Refusal(422, 'email');
  if (status === 429) return new Refusal(429, 'trop_d_essais');
  return new Refusal(502, 'panne');
}

async function create(email: string, password: string): Promise<void> {
  const list = await accounts();
  const known = list.find((account) => account.email === email);
  if (known?.confirmed) throw new Refusal(409, 'email_pris');
  if (list.filter((account) => account.confirmed).length >= MAX_ACCOUNTS) throw new Refusal(409, 'complet');
  // An address registered without the code was never confirmed: whoever holds the code takes it over.
  const answer = known
    ? await admin('PUT', `users/${known.id}`, { password, email_confirm: true })
    : await admin('POST', 'users', { email, password, email_confirm: true });
  if (answer.status !== 200 && answer.status !== 201) throw refusalOf(answer);
  await keepLimit(known?.id ?? String(answer.data['id'] ?? ''));
}

/** Several creations at the same moment can all have found room. So each one counts again once its account exists,
 * and takes it back when there are too many: the last one created always sees all the others. */
async function keepLimit(id: string): Promise<void> {
  const confirmed = await accounts().then((list) => list.filter((account) => account.confirmed).length).catch(() => null);
  if (confirmed !== null && confirmed <= MAX_ACCOUNTS) return;
  if (id !== '') await admin('DELETE', `users/${id}`);
  if (confirmed === null) throw new Refusal(502, 'panne');
  // The others may take theirs back too: it is full only if three are still there.
  const left = (await accounts()).filter((account) => account.confirmed).length;
  throw left >= MAX_ACCOUNTS ? new Refusal(409, 'complet') : new Refusal(429, 'trop_d_essais');
}

/** Changing the password this way also closes every open session of the account (done by the accounts API). */
async function newPassword(email: string, password: string): Promise<void> {
  const known = (await accounts()).find((account) => account.email === email && account.confirmed);
  if (!known) throw new Refusal(404, 'compte_inconnu');
  const answer = await admin('PUT', `users/${known.id}`, { password });
  if (answer.status !== 200) throw refusalOf(answer);
}

async function handle(request: Request): Promise<Response> {
  if (request.method === 'OPTIONS') return new Response(null, { status: 204, headers: CORS });
  try {
    if (request.method !== 'POST') throw new Refusal(405, 'methode');
    const body = await readBody(request);
    const action = body['action'];
    await checkCode(body['code'], action);                // first: without the code, nothing else is said
    if (action !== 'creer' && action !== 'nouveau_mot_de_passe') throw new Refusal(400, 'requete');
    const email = readEmail(body['email']);
    const password = readPassword(body['mot_de_passe']);
    await (action === 'creer' ? create(email, password) : newPassword(email, password));
    console.log(`compte: ${action} ok`);
    return reply(200, { ok: true });
  } catch (error) {
    const refusal = error instanceof Refusal ? error : new Refusal(500, 'panne');
    console.log(`compte: refus ${refusal.code}`);
    return reply(refusal.status, { erreur: refusal.code });
  }
}

Deno.serve(handle);

export {};                          // a module: its names stay its own
