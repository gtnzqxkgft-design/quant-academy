-- Quant Academy : coller une fois dans Supabase > SQL Editor > Run (réexécutable)
-- SUPABASE_KEY est alors la clé secrète du projet (« secret », ou « service_role »), gardée côté serveur : la clé
-- publique (« publishable », ou « anon ») n'ouvre pas cette table.
create table if not exists public.academy_events (
  seq       bigint generated always as identity,
  event_id  text primary key,
  user_id   text not null default 'default',
  ts        text not null,
  kind      text not null,
  module_id text,
  ref_id    text,
  schema_v  integer not null default 2,
  payload   text not null default '{}'
);
create index if not exists academy_events_user_seq on public.academy_events (user_id, seq);
-- Table en ajout seul (§7), pour service_role et personne d'autre : un projet Supabase accorde par défaut tous les
-- droits sur les nouvelles tables à anon, authenticated et service_role ; on les retire, puis on rend lecture et ajout.
alter table public.academy_events enable row level security;
revoke all on public.academy_events from anon, authenticated, service_role;
grant select, insert on public.academy_events to service_role;
