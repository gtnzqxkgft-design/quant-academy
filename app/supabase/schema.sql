-- Quant Academy v2 : progression en ligne (docs/quant_academy/V2.md §5). Réexécutable.
-- Même journal que sur l'appareil : une ligne par événement, jamais modifiée ni effacée. Chaque compte ne lit et
-- n'ajoute que ses propres lignes (RLS). `seq` donne l'ordre d'arrivée : un appareil demande ce qu'il n'a pas encore.
create table if not exists public.qa_events (
  user_id     uuid not null default auth.uid() references auth.users (id) on delete cascade,
  event_id    text not null check (char_length(event_id) between 8 and 64),
  seq         bigint generated always as identity,
  ts          text not null check (ts ~ '^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d{6}Z$'),
  kind        text not null check (kind ~ '^[a-z_]{3,40}$'),
  module_id   text check (char_length(module_id) <= 32),
  ref_id      text check (char_length(ref_id) <= 160),
  schema_v    smallint not null,
  payload     jsonb not null check (jsonb_typeof(payload) = 'object' and octet_length(payload::text) <= 65536),
  received_at timestamptz not null default now(),
  primary key (user_id, event_id)
);
create index if not exists qa_events_user_seq on public.qa_events (user_id, seq);

alter table public.qa_events enable row level security;
revoke all on public.qa_events from anon, authenticated;
grant select on public.qa_events to authenticated;
grant insert (event_id, ts, kind, module_id, ref_id, schema_v, payload) on public.qa_events to authenticated;

drop policy if exists qa_events_lire on public.qa_events;
create policy qa_events_lire on public.qa_events for select to authenticated using ((select auth.uid()) = user_id);
drop policy if exists qa_events_ajouter on public.qa_events;
-- Un compte anonyme (sans adresse, si ce mode est activé un jour) n'ajoute rien.
create policy qa_events_ajouter on public.qa_events for insert to authenticated
  with check ((select auth.uid()) = user_id and not coalesce(((select auth.jwt()) ->> 'is_anonymous')::boolean, false));
