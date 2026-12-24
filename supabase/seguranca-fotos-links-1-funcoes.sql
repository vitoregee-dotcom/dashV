-- PartsFlow v115.3438 - PASSO 1 de 2. Rodar ANTES de publicar o site. Só acrescenta: as páginas atuais continuam funcionando.
-- Fotos: sem login, só dá pra ver as pendentes (QR do estoque), abrir uma pelo id e ACRESCENTAR foto válida.
-- Links: sem login, só dá pra abrir um link sabendo o código. Ninguém mais lista os códigos.
begin;

create or replace function public.pf_foto_pendentes()
returns jsonb language sql stable security definer set search_path = '' as $$
  select coalesce(jsonb_agg(jsonb_build_object('id',id,'ref',ref,'marca',marca,'descricao',descricao,'locacao',locacao) order by criado_em),'[]'::jsonb)
  from public.fotos_solicitacoes where status = 'pendente'
$$;

create or replace function public.pf_foto_ver(p_id text)
returns jsonb language sql stable security definer set search_path = '' as $$
  select jsonb_build_object('id',id,'ref',ref,'marca',marca,'descricao',descricao,'locacao',locacao,'obs',obs,
                            'solicitante_nome',solicitante_nome,'status',status,'fotos',fotos)
  from public.fotos_solicitacoes where id = p_id
$$;

-- Recebe só as fotos novas; as anteriores nunca são trocadas nem apagadas.
create or replace function public.pf_foto_enviar(p_id text, p_fotos jsonb, p_por text default null)
returns jsonb language plpgsql security definer set search_path = '' as $$
declare s public.fotos_solicitacoes; f jsonb;
begin
  if p_fotos is null or jsonb_typeof(p_fotos) <> 'array' or jsonb_array_length(p_fotos) not between 1 and 20 then
    raise exception 'Envie de 1 a 20 fotos por vez.' using errcode = '22023';
  end if;
  for f in select * from jsonb_array_elements(p_fotos) loop
    if jsonb_typeof(f) <> 'string' or length(f #>> '{}') > 3000000
       or (f #>> '{}') !~ '^data:image/jpeg;base64,[A-Za-z0-9+/]+={0,2}$' then
      raise exception 'Foto inválida.' using errcode = '22023';
    end if;
  end loop;
  select * into s from public.fotos_solicitacoes where id = p_id for update;
  if not found then raise exception 'Solicitação não encontrada.' using errcode = 'P0002'; end if;
  if jsonb_array_length(s.fotos) + jsonb_array_length(p_fotos) > 40 then
    raise exception 'Esta solicitação já tem fotos demais.' using errcode = '22023';
  end if;
  update public.fotos_solicitacoes
     set fotos = fotos || p_fotos, status = 'atendida', processado = false, atendido_em = now(),
         atendido_por = left(coalesce(nullif(trim(p_por),''),'Estoque'),80)
   where id = p_id returning * into s;
  -- o e-mail só volta depois de um envio aceito (a página avisa quem pediu a foto)
  return public.pf_foto_ver(p_id) || jsonb_build_object('solicitante_email',s.solicitante_email,'atendido_por',s.atendido_por,'atendido_em',s.atendido_em);
end $$;

create or replace function public.pf_form_link(p_codigo text)
returns jsonb language sql stable security definer set search_path = '' as $$
  select jsonb_build_object('atalho_id',atalho_id,'atalho_nome',atalho_nome,'texto',texto,'tipo',tipo,
                            'expira_em',expira_em,'aceita_arquivos',aceita_arquivos)
  from public.formulario_links where codigo = p_codigo and (expira_em is null or expira_em > now())
$$;

create or replace function public.pf_link_aceita_arquivos(p_codigo text)
returns boolean language sql stable security definer set search_path = '' as $$
  select exists(select 1 from public.formulario_links
                where codigo = p_codigo and aceita_arquivos and (expira_em is null or expira_em > now()))
$$;

revoke execute on function public.pf_foto_pendentes(), public.pf_foto_ver(text), public.pf_foto_enviar(text,jsonb,text),
  public.pf_form_link(text), public.pf_link_aceita_arquivos(text) from public;
grant execute on function public.pf_foto_pendentes(), public.pf_foto_ver(text), public.pf_foto_enviar(text,jsonb,text),
  public.pf_form_link(text), public.pf_link_aceita_arquivos(text) to anon, authenticated;

-- O anexo do cliente dependia de ler formulario_links sem login. Mesma regra, agora pela função.
alter policy "cadastro-clientes upload anon por link valido" on storage.objects
  with check (bucket_id = 'cadastro-clientes' and public.pf_link_aceita_arquivos((storage.foldername(name))[1]));

commit;
