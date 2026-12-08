# Campanhas de WhatsApp e pesquisas

## Campanhas (disparo por template do WhatsApp Cloud API)

Fluxo seguro:

1. Confirme o objetivo, o público e o template com o usuário. A categoria da campanha
   (`type` 1 marketing, 2 utilidades) deve combinar com a categoria do template.
2. Descubra IDs: templates (`automations_get_system_data types:["templates"]`), fila de
   envio WhatsApp Cloud API (`queues_list`).
3. Monte `importData`: uma linha por destinatário, `[número com DDI/DDD, extdata,
   (URL de mídia se o template tem cabeçalho de mídia), ...variáveis do corpo]`.
   Confira se o número de variáveis bate com o template.
4. `campaigns_create` com `sendpolicy=0` (padrão): a campanha nasce pendente e nada é
   enviado. Considere `hourlylimit` para não afogar a fila, `notbefore` para agendar
   e `actionwhenopen` para clientes com atendimento aberto.
5. Leia a resposta: quantas linhas foram aceitas e quantas descartadas.
6. `campaigns_get` e `campaigns_get_messages` para revisar com o usuário.
7. Só então peça a confirmação e chame `campaigns_approve confirm=true`.
8. Acompanhe com `campaigns_get_stats`.

Antes da aprovação, `campaigns_update` ajusta apenas metadados; para mudar a
audiência ou o template, exclua a pendente (`campaigns_delete`, com confirmação) e
crie outra. Depois de aprovada, excluir não recolhe o que já saiu.

Pense criticamente: base sem opt-in, horário ruim, template de marketing para aviso
de serviço, falta de limite por hora e destino pós-envio (`desttype`) sem automação
pronta são problemas que valem um alerta antes do disparo.

`sendpolicy` 1 (lote de teste) ou 2 (tudo) dispara já na criação e exige
`confirm`. Prefira sempre 0 e aprovar depois.

Os dados de `importData` são pessoais: não os repita no chat além do necessário para
a revisão (por exemplo, totais e uma amostra mascarada).

## Pesquisas

Ciclo: rascunho → publicada → fechada → arquivada.

1. `survey_forms_create` (rascunho).
2. Perguntas: `survey_forms_questions_create`; opções das perguntas de escolha
   (tipos 2, 3, 4): `survey_forms_options_create`; condições de exibição:
   `survey_forms_conditions_create`. Reordenar com `*_reorder`.
3. Revise com `survey_forms_get` junto com o usuário.
4. `survey_forms_publish confirm=true`: irreversível. Título, perguntas, opções e
   condições ficam travados.
5. Links: `survey_forms_links_create`; revogar com `survey_forms_links_revoke`.
6. Resultados: `survey_forms_summary`.
7. Encerrar a coleta: `survey_forms_close`; tirar das listas: `survey_forms_archive`.

No rascunho, perguntas, opções e condições se editam e excluem pelas ferramentas
`*_update` e `*_delete` de cada uma; excluir uma pergunta que é alvo de condição
quebra a publicação, então revise as condições antes.

Para mudar uma pesquisa publicada, use `survey_forms_duplicate` e edite a cópia.

Automações podem gerar link, registrar e editar respostas (elementos de pesquisa) e
reagir à resposta (categoria de variáveis `survey`). Ver `automacoes.md`.
