# Assistentes de IA

Um assistente atende clientes sozinho, com conhecimento (FAQs, bases, catálogo),
funções (automações), procedimentos (roteiros), conectores prontos e servidores MCP.

## Criar e configurar

1. `assistants_list`: veja se já existe um assistente para o mesmo fim.
2. `assistants_create name:"..."` cria só com o nome (há cota contratada; se estourar,
   não tente de novo).
3. `assistants_list_models`: escolha `type`. Evite os modelos em `deprecated` e use o
   `replacement` sugerido. Confira em `reasoningLevels` se o modelo aceita esforço de
   raciocínio.
4. `assistants_update` com, no mínimo:
   - `description`: o contexto inicial (identidade, tom, limites, quando transferir).
   - conhecimento: `faqgroups` (bases), `faqs` (avulsos), `productsgroups` (catálogo).
   - `exittags`: motivos de transferência.
5. Funções, procedimentos e conectores conforme a necessidade (abaixo).
6. Teste no chat virtual antes de ligar o assistente a uma fila real.

## Escrevendo um bom contexto inicial (`description`)

- Quem é, para qual empresa, para quem fala e em que tom.
- O que pode e o que não pode fazer; quando transferir para humano e com qual
  marcador de saída.
- Onde buscar a resposta (base de conhecimento, catálogo, funções) em vez de inventar.
- Regras de negócio que não podem falhar (prazo, preço, política de troca).
- Aceita variáveis do atendimento (`{{...}}`).

Proponha o texto ao usuário e ajuste com ele; é a parte que mais muda o resultado.

## Listas que substituem tudo

`functions`, `procedures`, `presets`, `mcp` e `turnfollowups` são substituídos por
inteiro. Para mudar um item:

1. `assistants_get id`.
2. Altere o item no array recebido.
3. Reenvie o array completo, preservando o `id` de cada item (em procedimentos o id
   identifica o roteiro no plano de trabalho).
4. Credenciais lidas como `"***"` voltam intactas.

## Funções (tools customizadas)

Cada função executa uma automação: `{name, description, automation, attrs[], endsturn}`.

- `description` diz ao modelo quando chamar; seja específico.
- `attrs` são os parâmetros que o modelo preenche (`key`, `description`, `type`,
  `required`).
- `endsturn=1` só quando a automação já envia a resposta ao cliente.
- Crie e teste a automação antes (ver `automacoes.md`).

## Procedimentos (roteiros)

`{id, name, description, context, steps[], autostart}`.

- Cada passo é uma tarefa verificável e independente, na ordem de execução. Evite
  "depois disso" e "por último".
- `description` diz quando usar; sem `autostart`, o assistente decide por ela.
- `autostart=1` carrega o roteiro no início (só chat/URA). Não marque roteiros que
  se excluem (venda e cancelamento).

## Conectores prontos (`presets`)

`assistants_list_preset_catalog` traz os tipos, ferramentas e campos. Armadilhas:

- `enabledTools` omitido habilita todas; array vazio desliga todas no conector de
  mensagens especiais.
- "Mensagens especiais": cada ferramenta só aparece em filas que suportam o formato
  (`queueTypes`); mídia e URL começam restritas a listas cadastradas.
- "Atendimento em curso" (`chat-attendance`): `pipelineIds` vazio desliga as
  ferramentas de oportunidade; o carrinho exige fila com carrinho sincronizado e o
  funil dela em `pipelineIds`; `allowAutomationTags=1` libera etiquetas que disparam
  automação.
- `register_info_message` grava uma nota interna e não conta como resposta ao cliente.

## Custo e desempenho

- `type` define a qualidade da conversa. `kbmodel` e `productsmodel` (síntese das
  consultas) costumam rodar bem num modelo mais barato: é a economia mais fácil.
- `reasoningeffort` alto encarece todas as respostas, não só as difíceis.
- `extendedcontext=1` encarece cada turno; use só quando o assistente lê volumes
  grandes.
- `turnmaxsteps` (5 a 40; 0 = 15): aumente só para pedidos longos.
- `enablefiller` com `fillermodel` rápido melhora a percepção de espera.
- Explique ao usuário o efeito de custo antes de trocar modelo ou esforço.

## Acompanhamento automático (`turnfollowups`)

Lista de `{delay (s), text, businesshours}` (até 10). Uma espera maior ou igual a
`turnfollowupwindow × 3600` nunca dispara e ainda cancela os pendentes; com a
validade padrão de 23 h, mantenha a maior espera bem abaixo de 82 800 s. Em canais
oficiais do WhatsApp nada sai fora da janela de 24 h.

## Modo voz

Comece por `assistants_list_realtime_models` (só aparece com telefonia habilitada).
`realtimemodel` usa índices próprios, diferentes de `type`. Trocar o modelo de voz
exige reescolher `voice`, escolhida pela ficha (gênero, estilo), não pelo nome.
`maxrealtimeduration` controla o custo por chamada.

## Testar no chat virtual

1. `virtualchat_list_assistants` e, se o teste depende de configuração de fila
   (catálogo, carrinho, OCR), `virtualchat_list_base_queues`.
2. Avise o usuário: o teste é real; funções, webhooks, CRM e contatos disparam.
3. `virtualchat_open assistantId [queueId] [contactId] [opportunityIds]`.
4. `virtualchat_send_message` com mensagens que cubram: caso feliz, pergunta fora da
   base, pedido de humano, dado faltando, tentativa de tirar o assistente do papel.
5. Leia as linhas `[TESTE]` (direction 10): mostram ferramentas executadas,
   transferências e encerramentos. Com `turnTimedOut=true`, use
   `virtualchat_read_messages` para o restante.
6. `virtualchat_close` ao terminar, sempre. Há limite de chats simultâneos: antes
   de abrir, `virtualchat_list_open` mostra os que ficaram abertos (feche os seus).
   `virtualchat_get_state` diz se o assistente ainda está no turno.
   Transcripts antigos: `virtualchat_list_history` e `virtualchat_get_history`.
7. Relate o que funcionou, o que falhou e o ajuste proposto.

## Melhorar com o uso real

- `assistants_list_chats` e `chats_get_content`: leia atendimentos recentes.
- `assistants_list_unanswered` (e `assistants_get_unanswered` para um registro):
  perguntas sem resposta, agrupadas por tema. Ver a
  receita "Fechar lacunas de conhecimento" em `receitas.md`.
