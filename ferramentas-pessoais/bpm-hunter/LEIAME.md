# 🎛 BPM Hunter

Organizador de músicas pros seus sets: lê as playlists do seu Spotify, mostra o que você já
tem no Mac e o que falta, e baixa o que falta da sua conta do MuzJet.

## Como usar (Mac)
1. Baixe o `bpm-hunter.zip`, abra e ponha a pasta **bpm-hunter** onde quiser (ex.: Documentos).
2. Clique com o **botão direito** em `abrir.command` → **Abrir** (só na 1ª vez o Mac pergunta).
   Na 1ª vez ele instala o que precisa (alguns minutos).
3. Abrem duas coisas:
   - a **interface** no seu navegador (http://127.0.0.1:8765);
   - uma **janela de navegador separada** — nela você entra no **Spotify** e, quando pedir,
     no **MuzJet**. Só na 1ª vez: o login fica guardado.
4. Pronto. Com o **🤖 Automático** ligado, ele confere o Spotify a cada 10 minutos e baixa
   sozinho o que entrou nas playlists. Salve as músicas pelo celular e deixe o BPM Hunter aberto no Mac.

As músicas ficam em **Músicas › BPM Hunter**, uma pasta por playlist. Música que já está em
outra playlist é só copiada (não baixa de novo). O que ele não achar fica como **Não achei**
(o automático só tenta de novo depois de 24 h; o botão Baixar tenta na hora).

## Se algo não der certo
Na 1ª busca ele salva a página do MuzJet em `~/.bpm-hunter/diagnostico/` (.html e .png).
Se não achar nada ou não baixar, mande esses arquivos pro Claude que ele ajusta.

## Outras formas
- `abrir.command --csv ~/Downloads/playlists` — usa os CSVs do exportify.app em vez do Spotify.
- `abrir.command --demo` — só a interface, com músicas de exemplo.
- `abrir.command --pasta ~/Music/Sets` — salva em outra pasta.

A senha do MuzJet e do Spotify nunca ficam com o Claude nem neste código: você digita na janela do navegador.
