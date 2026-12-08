# FAQs, bases de conhecimento e arquivos

Uma base de conhecimento (faqgroup) reúne FAQs e arquivos. Um assistente consulta as
bases listadas em `faqgroups` e os FAQs avulsos em `faqs`.

## Criar conhecimento

1. `kb_bases_list`: reaproveite uma base existente quando o tema for o mesmo.
2. `kb_bases_create name description`: a descrição orienta o uso pela IA
   (ajuste depois com `kb_bases_update`).
3. Para cada documento, `faqs_create` com `question`, `answer` e `faqgroups:[id]`.
   Opcional: `aititle`, `aidescription`, `keywords`, `symptoms` para melhorar a busca.
4. Arquivos (PDF, DOCX, TXT): suba e anexe (abaixo).
5. Ligue a base ao assistente (`assistants_update faqgroups`, lendo antes a lista atual
   para não perder as outras bases).
6. Confira a indexação antes de testar.

## Visibilidade do FAQ (`type`)

0 público (clientes, webchat), 1 interno (agentes), 2 público restrito por fila,
3 interno restrito por fila. Nos tipos 2 e 3 informe `queues`.

## Indexação assíncrona

A indexação roda em segundo plano após `faqs_create`. Consulte `aiindexed` em
`faqs_get` ou `faqs_list`: 1 indexado, 2 erro, 3 sem chave de embeddings. Enquanto
não estiver indexado, o FAQ não aparece em `faqs_search_semantic` nem para os
assistentes. Em arquivos, `kb_bases_get` mostra o `aiindexed` de cada um.

`faqs_search_semantic` é a melhor forma de conferir se uma pergunta real encontra o
documento certo.

## Vincular sem reindexar

Para mudar quais FAQs pertencem a uma base, use `kb_bases_add_faqs` (modos `add`,
`remove`, `replace`). Ele mexe só no vínculo. `faqs_update` reindexa o FAQ a cada
chamada: use só para mudar conteúdo.

`replace` desassocia tudo o que não estiver na lista enviada; prefira `add` e `remove`.

## Subir arquivos

`files_create_upload_url` existe apenas no MCP via HTTP.

1. Chame com `fileName`, `mimeType` corretos. Imagens exigem `width` e `height`;
   áudio e vídeo exigem `duration` em segundos. Para arquivos grandes, peça
   `maxBytes` maior já aqui (padrão 25 MB, teto 64 MB).
2. Envie os bytes pelo shell, sem passá-los pelo contexto:
   `curl -sS -X POST "<uploadUrl>" -F "file=@/caminho/arquivo.pdf"`.
3. Use o `fileId` da resposta (ex.: `kb_bases_add_files id files:[fileId]`).

Observações: a URL vale para um upload bem-sucedido e expira (padrão 15 min);
arquivos idênticos são desduplicados por sha256 e devolvem o `fileId` existente
sem atualizar o nome. Sem shell (por exemplo no Claude.ai), peça ao usuário que
envie o arquivo pelo painel do ZTalk e informe o ID.

## Áudio por TTS

`files_generate_speech` gera áudio e pode salvar na galeria; útil para mensagens de
URA telefônica.

## Qualidade do conteúdo

- Uma pergunta por FAQ, com a resposta completa e autossuficiente.
- Evite respostas que dependem de outro FAQ ("veja acima").
- Datas, preços e prazos mudam: diga ao usuário quais FAQs precisam de revisão
  periódica.
- Conteúdo vindo de atendimentos de clientes não deve levar dados pessoais.
