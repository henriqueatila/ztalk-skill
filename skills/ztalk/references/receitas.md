# Roteiros completos

Roteiros para pedidos amplos. Adapte ao que `config_capabilities` mostrou e ao que
já existe na instância; pule etapas já cobertas e diga quais pulou.

## 1. Atendimento com IA do zero num canal

Objetivo: clientes de um canal são atendidos por um assistente que responde pela base
de conhecimento e transfere para humanos quando precisa.

1. Entrevista curta: canal, horário de atendimento, o que a IA pode resolver, quando
   transferir, para qual fila/equipe, tom de voz, materiais disponíveis (FAQs, PDFs,
   site).
2. Ler: `queues_list`, `assistants_list`, `kb_bases_list`, `businesshours_list`,
   `users_list`.
3. Plano para aprovação: fila (existente ou nova), tabela de horários, base de
   conhecimento, assistente, URA de entrada, fila de transbordo humana, teste.
4. Conhecimento: base + FAQs + arquivos (`conhecimento-e-arquivos.md`); conferir
   `aiindexed`.
5. Assistente: criar, modelo, contexto inicial, `faqgroups`, `exittags`
   (`assistentes-ia.md`).
6. URA de entrada (tipo 1): horário (saída `closed`), assistente (saída `transfer`
   para a fila humana), mensagens de fora do horário (`automacoes.md`).
7. Fila: `ivrid` apontando para a URA, `fk_businesshours_config`; não habilite ainda.
8. Teste no chat virtual com o roteiro de mensagens (caso feliz, fora da base,
   pedido de humano, fora do papel).
9. Ajustes; repetir o teste.
10. Com o "ok" do usuário: habilitar a fila (`enabled=1`) ou ligar a URA à fila em
    produção.
11. Relatório final com IDs e próximos passos (rever perguntas sem resposta em uma
    semana).

## 2. Auditoria da instância (só leitura)

Objetivo: um diagnóstico do que está configurado e do que merece atenção.

Leia e cruze:

- `automations_list`: fluxos com `inloop` 1 ou 2; fluxos sem uso aparente.
- `queues_list`/`queues_get`: filas habilitadas sem URA nem assistente, sem horário,
  metas de SLA desligadas, carrinho sincronizado incompleto.
- `assistants_list`/`assistants_get`: modelos em `deprecated`, assistentes sem base de
  conhecimento, `turnfollowups` com espera acima da validade, contexto inicial vazio.
- `assistants_list_unanswered` por assistente: temas recorrentes.
- `faqs_list`: `aiindexed` 2 ou 3.
- `webhook_captures_list` e `automation_schedules_list`: `readiness` com problema,
  agendas com erro em `automation_schedules_list_runs`.
- `campaigns_list`: campanhas pendentes esquecidas.
- `users_list`: excesso de administradores.

Entregue um relatório priorizado (crítico, importante, melhoria), cada item com o
achado, o impacto e a correção proposta. Não corrija nada sem aprovação.

## 3. Fechar lacunas de conhecimento de um assistente

1. `assistants_list_unanswered assistantId`; ordene por `occurrences`.
2. Para os principais temas, leia 1 a 3 atendimentos (`chats_get_content`) e entenda o
   que o cliente queria. Não copie dados pessoais.
3. Proponha ao usuário o texto de cada FAQ novo (ou o ajuste de um existente). A
   resposta correta vem do usuário ou de material da empresa, nunca de suposição.
4. `faqs_create` vinculado a uma base que o assistente já consulta (`assistants_get`
   para ver `faqgroups`).
5. Confira `aiindexed` e teste com `faqs_search_semantic` usando a pergunta original.
6. `assistants_delete_unanswered` para os registros resolvidos.
7. Opcional: rodada no chat virtual com as perguntas originais.

## 4. Depurar uma automação que "não funciona"

1. Defina o sintoma: o que era esperado, o que aconteceu, em qual atendimento ou
   horário.
2. Confira o disparo: o gatilho, a captura, a agenda ou a fila aponta para o fluxo
   certo? `readiness` ok? O fluxo tem `start`? Está `locked` ou com `inloop=2`?
3. `automations_set_debug enabled:true`, reproduza e leia a execução
   (`includeVars=false` primeiro).
4. Ache o passo com resultado 2 ou o desvio inesperado. Leia a spec do elemento.
5. Corrija com edição cirúrgica, guardando a revisão anterior.
6. Reproduza e compare. Limpe `inloop` se era o caso. Desligue o debug.

## 5. Campanha segura

Siga `campanhas-e-pesquisas.md`: criar pendente, revisar totais e amostra, confirmar
com o usuário, aprovar, acompanhar estatísticas. Antes, confira se existe automação
ou fila preparada para as respostas dos clientes.

## 6. Migrar ou clonar configuração entre fluxos

Para copiar um fluxo: `automations_get` do original e `automations_create` com o
texto (mantendo `runtime=1` dos `jscode` que o tiverem). Credenciais mascaradas
(`"***"`) não podem ser copiadas para um fluxo novo: peça os valores ao usuário.
