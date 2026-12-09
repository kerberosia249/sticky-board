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
-- 새 Supabase 프로젝트는 테이블 권한을 자동으로 주지 않으므로 로그인 사용자에게 권한 부여
grant select, insert, update, delete on public.boards to authenticated;
