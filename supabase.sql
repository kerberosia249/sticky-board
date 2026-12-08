-- Supabase SQL Editor에 붙여넣고 Run
create table if not exists public.boards (
  user_id uuid primary key default auth.uid() references auth.users on delete cascade,
  data jsonb not null,
  updated_at timestamptz not null default now()
);
alter table public.boards enable row level security;
drop policy if exists "own board" on public.boards;
create policy "own board" on public.boards for all
  using (auth.uid() = user_id) with check (auth.uid() = user_id);
