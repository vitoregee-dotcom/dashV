-- PartsFlow v115.3438 - PASSO 2 de 2. Rodar DEPOIS que o site novo estiver no ar. É este que fecha as tabelas pra quem não tem login.
begin;
drop policy if exists "anon pode ler por id" on public.fotos_solicitacoes;
drop policy if exists "anon pode atualizar por id" on public.fotos_solicitacoes;
drop policy if exists "anon pode ler" on public.formulario_links;
revoke all on public.fotos_solicitacoes from anon;
revoke all on public.formulario_links from anon;
commit;
