// The online service of the accounts (docs/quant_academy/V2.md §5), in one place. Both values are given by the build
// (vite.config.ts); the key is public by design: every line of the log is protected by its account.
// Without them, the app has no account: no screen says a word about one, and nothing is asked online. What is loaded on
// demand for it (AccountCard.tsx, engine.ts) is then left out of the build: the variable is read where each one is
// imported (screens/Me.tsx, start.ts), because the build looks for these files before it knows WITH_ACCOUNT.

export const CLOUD_URL: string = import.meta.env.VITE_QA_CLOUD_URL ?? '';
export const CLOUD_KEY: string = import.meta.env.VITE_QA_CLOUD_KEY ?? '';
export const WITH_ACCOUNT: boolean = !!import.meta.env.VITE_QA_CLOUD_URL && !!import.meta.env.VITE_QA_CLOUD_KEY;
