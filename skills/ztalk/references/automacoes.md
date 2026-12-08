# URAs e automações

Fluxos são lidos e escritos como texto numa linguagem própria (DSL), não em JSON.
Tipos: 1 = URA (conduz um atendimento), 2 = Automação (paralela, acionada por
gatilhos, webhooks, eventos ou agendas), 3 = URA telefônica.

## Descoberta, nesta ordem e uma vez por sessão

1. `automations_get_element_specs items:["dsl"]`: a gramática inteira. Peça uma vez
   por sessão e siga-a; não escreva DSL de memória.
2. `automations_get_elements_catalog type:<1|2|3>`: quais elementos existem para o
   tipo de fluxo.
3. `automations_get_element_specs items:[<elementos que vai usar>]`: campos, padrões,
   quais campos são saídas e como os ramos se escrevem. Use `omitInterfaces` para
   não receber de novo interfaces já lidas.
4. `automations_get_variables categories:[...]`: antes de escrever qualquer `{{...}}`.
   Variáveis de sistema são somente leitura; use nomes próprios para seus dados.
5. `automations_get_system_data types:[...]`: IDs reais de filas, usuários, funis,
   etiquetas, templates, assistentes. Nunca invente um ID.

## Criar um fluxo

1. Desenhe o fluxo em palavras com o usuário: gatilho, passos, ramos, saídas de erro
   e de tempo esgotado.
2. Escreva o texto e rode `automations_validate_elements` (sem `id`). Confira o
   `canonical` devolvido: ele mostra a topologia que o servidor entendeu.
3. `automations_create`. Inclua `start -> <rótulo>`: fluxo sem elemento inicial é
   aceito, mas não executa (agendas e capturas acusam isso em `readiness`).
4. `automations_get` para confirmar o resultado.
5. Ligue o fluxo ao que o dispara (fila `ivrid`, gatilho, captura, agenda, função
   de assistente). Ver `gatilhos-e-integracoes.md`.

## Editar sem reescrever

- **Um campo de um elemento:** `automations_upsert_element` com `source`
  (`rotulo: tipo campo=valor`). O que não for escrito continua como está.
- **Um trecho dentro de um texto grande** (jscode, mensagem longa): `edits` com
  `{elementId, field, old, new}`. O trecho precisa aparecer uma vez só (ou informe
  `count`). Campo mascarado não aceita substituição.
- **Uma aresta:** `automations_connect_element`.
- **Ramos de menu/condição:** num elemento existente, `case <id> campo=valor` atualiza
  só aquele ramo, `case` com id novo acrescenta e `!case <id>` remove. Por segurança,
  valide com `automations_validate_elements` informando `id` e confira no `canonical`
  que os outros ramos continuam lá antes de gravar.
- **Várias mudanças juntas:** `automations_batch` aplica tudo num único snapshot e numa
  única versão; um erro aborta o lote inteiro. `delete` exige `confirm`.
- **Ler só um trecho:** `automations_get_element` (um elemento),
  `automations_get` com `elements:[rótulos]`, ou `automations_find_elements` para
  procurar.
- **Remover um elemento:** `automations_delete_element`, que confere a integridade
  das arestas; prefira-o a reescrever o fluxo.
- **Fluxo inteiro:** `automations_update` só quando a reestruturação é grande. O texto
  enviado é o fluxo completo: elemento ausente é removido e aresta não escrita fica
  desligada.

Sempre passe `baseRevision` (da última leitura) nas gravações. Um 409 significa que
o fluxo mudou: releia e refaça a edição sobre a versão nova.

## Regras da linguagem que mais causam erro

- Campo omitido em elemento novo recebe o padrão do tipo; em elemento existente,
  mantém o valor. `!campo` apaga.
- Não informe posição: o servidor posiciona.
- Para repetir um trecho, use o elemento `loop` (com teto de voltas), não uma aresta
  de volta para trás. Ciclo fora de laço dispara o alerta de laço.
- Condição com `&&`/`||`: ramo `expression` do `varCondition`.
- `jscode`: elemento novo usa o executor 2 (moderno). Mantenha `runtime=1` quando ele
  aparecer num fluxo existente; apagá-lo troca o executor. Leia a spec do `jscode`
  antes de escrever código.
- `"***"` e `<omitido:N>` devolvidos sem alteração preservam o valor gravado.
- `raw {json}` é um elemento não representável: deixe como está.
- Abrir atendimento em OUTRA fila (`openChat` com `queueId`) não associa o fluxo ao
  atendimento aberto: os elementos seguintes continuam no contexto original.

## Versões

Cada gravação guarda uma versão (as 10 mais recentes).

- `automations_list_revisions` mostra o histórico.
- `automations_get_revision` lê uma versão anterior em texto.
- `automations_diff_revisions` compara duas versões, ou uma versão com o atual.
- `automations_restore_revision` volta ao que era (gera uma versão nova; o estado
  atual continua no histórico).

Antes de uma edição grande, anote a revisão atual e diga ao usuário que dá para
voltar.

## Depurar

1. `automations_set_debug enabled:true` (vale 48 h, não é retroativo).
2. Reproduza o cenário logo em seguida: a instância guarda no máximo 1000 execuções
   no total, somando todas as automações.
3. `automations_list_debug_executions` e `automations_get_debug_execution`, começando
   com `includeVars=false`. Cada passo traz resultado (1 ok, 2 erro, 3 alerta),
   destino seguido e, com variáveis, o delta de cada passo.
4. Corrija, reproduza de novo e compare.
5. Desligue o debug ao terminar se o usuário não quiser mantê-lo.

Sinais na saída: `detail.budget` indica teto por turno estourado; `repeat` alto fora
de laço indica ciclo; `detail.recursion` indica recursão de "Executar automação";
`detail.alert` com "somente leitura" indica gravação em variável de sistema.

## Alerta e suspensão por laço

`automations_list` traz `inloop`: 1 é alerta (algum turno estourou um teto), 2 é
suspensão pelo disjuntor (a automação não executa). Depois de corrigir a causa,
limpe com `automations_set_metadata advanced:{inloop:0}` e avise o usuário.

## Fluxos bloqueados

`locked=1` aparece na lista, mas as demais ferramentas recusam. Não tente
contornar; informe o usuário.

## Checklist antes de dizer "pronto"

- Validação sem erros e `canonical` conferido.
- Elemento inicial definido e saídas de erro e de tempo esgotado tratadas.
- Fluxo ligado ao disparo correto e esse disparo com `readiness` ok.
- Teste executado (chat de teste, `run_now` com aval, ou depuração de um caso real),
  ou o motivo de não ter testado.
