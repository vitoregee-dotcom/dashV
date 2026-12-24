-- PartsFlow v115.3438 - EMERGÊNCIA: desfaz o passo 2 (reabre a falha de segurança). As funções do passo 1 podem ficar.
begin;
grant select, update on public.fotos_solicitacoes to anon;
grant select (codigo,atalho_id,atalho_nome,texto,criado_em,tipo,expira_em,aceita_arquivos) on public.formulario_links to anon;
create policy "anon pode ler por id" on public.fotos_solicitacoes for select to anon using (true);
create policy "anon pode atualizar por id" on public.fotos_solicitacoes for update to anon using (true) with check (true);
create policy "anon pode ler" on public.formulario_links for select to anon using (true);
commit;
