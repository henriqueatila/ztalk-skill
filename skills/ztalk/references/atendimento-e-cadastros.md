# Filas, usuários, horários e cadastros do atendimento

## Filas

- `queues_list` antes de criar. O `type` é IMUTÁVEL depois da criação: confirme o
  canal com o usuário.
- Tipos principais: 0 telefonia, 22 telefonia com URA, 26 WebChat V2, 27 Telegram,
  23/25 WhatsApp não oficial, 10/21 WhatsApp Cloud API, 12 Instagram, 2 Facebook,
  28 TikTok Business, 29 OLX, 30 Mercado Livre, 31 TikTok Shop. A descrição de
  `queues_create` tem a lista completa e os tipos aposentados (3, 4, 5, 6, 7, 11),
  que são recusados.
- Canais 28 a 31: só texto, e Mercado Livre e TikTok Business não iniciam conversa.
- A fila nasce desabilitada (`enabled=0`). A conexão OAuth de alguns canais só é
  feita pelo painel; avise o usuário.
- Há cota por canal: "Limite contratado excedido" não se resolve tentando de novo.
- Listas que substituem tudo: `productgroups`, `syncedcartforms`, `slas` (em
  `advanced`). Leia `queues_get` antes.
- Metas de SLA: `enabled` ausente significa desligada; envie `true`.
- `ivrid` associa a URA/automação que recebe os atendimentos da fila.
- Recursos sensíveis: `tgcheckqueue` (risco de banimento do Telegram; só com pedido
  explícito), mensagens de continuidade (`aiagentfiller*`, a IA fala pelo
  atendente), agrupamento de mensagens (`msgbatch*`, muda o comportamento de
  gatilhos de mensagens enviadas). Explique o efeito antes de ligar.
- `queues_delete` desativa a fila; antes, veja usuários, campanhas e agendas que a usam.

## Usuários

- `users_list` antes de criar (o `username` é único, até 32 caracteres).
- `type` é IMUTÁVEL: 0 administrador, 1 supervisor, 2 agente. Não use 3 e 4.
- A senha vai em texto plano e é armazenada com hash. Peça ao usuário ou sugira uma
  forte, e não a repita depois.
- `queues` só para agentes; `supQueues` para supervisores.
- Elevação administrativa e credenciais só pelo painel; a ferramenta descarta esses
  campos.
- Cota separada para agentes e para administradores/supervisores.
- `users_update` para filas, limites e módulos (o tipo não muda); `users_deactivate`
  em vez de excluir.

## Horários de atendimento

- `businesshours_*` cria tabelas; `businesshours_special_dates_*` cuida de datas
  especiais da tabela; `businesshours_holidays_*` é o catálogo global de feriados
  (mudar ali afeta todas as tabelas).
- `businesshours_check` confere se uma tabela está aberta agora: use para validar.
- A tabela não tem fuso: é lida no relógio do servidor.

## Contatos

- Buscar: `contacts_list`; detalhes: `contacts_get`.
- Criar sem duplicar: `contacts_import` com `keyColumn` (number, instagram, id) e
  `dupAction` (0 ignorar, 1 atualizar, 2 sempre criar). `contacts_create` não
  verifica duplicidade.
- Mesclar: `contacts_merge`. Com `disposition="delete"` as origens são apagadas (exige
  confirmação); `rename` mantém as origens renomeadas.
- Campos extras: `contact_extra_fields_*`.
- Identificadores de WebChat V2 do contato: `contacts_webchat_ids_list` e
  `contacts_webchat_ids_remove` (remover desliga o visitante daquele histórico).
- `contacts_clear_all` apaga a base inteira; ver `seguranca-e-riscos.md`.

## Etiquetas

Duas famílias diferentes: `tags_*` (catálogo de etiquetas de contatos, oportunidades,
FAQs) e `chat_tags_*` (etiquetas de atendimento, que podem disparar automações).
Confira qual o usuário quer antes de criar.

## Tickets e tarefas

- Tickets: `tickets_*`, com classificações (`ticket_classifications_*`) e motivos
  (`ticket_reasons_*`). Status muda por `tickets_update_status`.
- Tarefas: `tasks_*`.

## Formulários personalizados

`forms_*` define formulários de campos extras. Para aparecerem no carrinho, o
formulário precisa estar associado ao funil (`pipelines_update forms`) e listado em
`syncedcartforms` da fila.

## Grupos de WhatsApp e Telegram

Exigem `wagroupsenabled=1` na fila (tipos 23, 25 e 27). `queue_groups_list` lista,
`queue_groups_set_assistant` liga um assistente ao grupo e
`queue_groups_send_message` envia de verdade (confirme o texto antes).

## Atendimentos

`chats_list` com filtros e `chats_get_content` para ler conversas. Útil para
auditoria e para melhorar assistentes. Não exponha dados pessoais no relatório.
