# CRM, catálogo de produtos e carrinho

## Funis e etapas

1. `pipelines_list` e `pipelines_get`: veja se o funil já existe.
2. `pipelines_create`, depois `pipeline_stages_create` para cada etapa, na ordem.
   `pipeline_stages_list` e `pipeline_stages_update` conferem e ajustam (por
   exemplo, `cancreate`, que decide se a etapa aceita oportunidade nova).
3. Etapas podem ter automações de entrada e saída: é onde se pendura o que acontece
   quando uma oportunidade muda de etapa (por exemplo, o fechamento de pedido do
   carrinho sincronizado).
4. Formulários personalizados se associam ao funil em `pipelines_update` (campo
   `forms`).

Antes de excluir funil ou etapa, procure quem os usa: filas com carrinho
sincronizado, conector "Atendimento em curso" de assistentes (`pipelineIds`),
automações (`automations_find_elements`).

## Oportunidades

- `opportunities_create` exige `title`, `fkPipeline` e `fkStage`; a etapa precisa
  pertencer ao funil e aceitar criação (`cancreate`).
- `value`, `recurrentvalue` e `freight` são em reais (1500.50), não em centavos.
- Editar campos: `opportunities_update` (mesma regra de reais); excluir:
  `opportunities_delete`, com confirmação.
- Mudança de etapa: `opportunities_change_stage` (dispara as automações de saída e
  de entrada das etapas).
- `opportunities_list` é por funil; para relatórios, filtre e resuma sem expor dados
  pessoais.

## Produtos

- `products_list`, `products_get`, `products_search_semantic` para consultar;
  `products_create` e `products_update` para cadastros avulsos. Produto criado por
  importação é externo: campos vindos do arquivo só mudam por nova importação.
- Campos adicionais do cadastro: `product_extra_fields_*` (a `key` é usada em
  importações como coluna `extra_<key>`).
- Grupos de produtos (`product_groups_*`) formam o catálogo que filas e assistentes
  enxergam. `product_groups_set_products` define os produtos do grupo.
- Tabelas de preço: `price_tables_*`; colunas `price_<code>` na importação.
- Depois de mudanças grandes, `products_reindex` atualiza a busca dos assistentes.

## Importar catálogo em massa

1. Suba o arquivo com `files_create_upload_url` (CSV `text/csv`, TSV
   `text/tab-separated-values`, XML `application/xml`) e envie via curl. Para arquivos
   acima de 25 MB, peça `maxBytes` maior na emissão. Teto efetivo: 50 MB.
2. `products_import fileId groupId [source google|meta] [format]`.
3. Acompanhe com `products_import_status` até terminar; leia os avisos do job.
   `products_import_cancel` interrompe a importação em andamento.

Regras:

- Uma importação por vez na instância inteira (inclui painel e feeds agendados).
- O vínculo é o código interno (coluna `id`): existente atualiza, novo cria.
- Coluna ausente preserva; célula vazia limpa alguns campos.
- `missingAction`: 0 não mexe (padrão), 1 marca indisponível, 2 EXCLUI os ausentes
  (exige `confirm`). Com arquivo parcial, 2 apaga o resto do grupo.
- Credenciais em URLs de imagem seguem o formato da descrição da ferramenta e não
  são gravadas.

## Carrinho sincronizado

O carrinho do cliente vira uma oportunidade de CRM sincronizada ao vivo. Pré-requisitos,
todos na fila (`queues_update`):

1. Funil (`syncedcartpipeline`) e duas etapas diferentes do mesmo funil:
   `syncedcartstage` (carrinho aberto) e `syncedcartorderstage` (pedido fechado).
2. Catálogo ligado: `catalogenabled=1` em WebChat V2 (type 26) ou
   `localcatalogenabled=1` nas demais filas compatíveis.
3. Pelo menos um grupo em `productgroups` (a lista substitui a atual: leia antes).
4. `syncedcartenabled=1`.

Sem catálogo ou sem grupo, a configuração grava, mas o cliente não vê carrinho.
Desligar ou trocar funil/etapas com atendimentos em curso deixa carrinhos sem
sincronizar: prefira fora do horário de atendimento.

Depois de ligar: o gatilho de mensagens tipo 7 deixa de disparar nessa fila; use a
automação de entrada da etapa de pedido. Para o assistente operar o carrinho, o
conector "Atendimento em curso" precisa do funil em `pipelineIds`.

Teste: `virtualchat_open` com o `queueId` da fila; `virtualchat_cart_ops`,
`virtualchat_get_cart` e `virtualchat_cart_convert` simulam o cliente.
`virtualchat_cart_attach` anexa um arquivo como cliente (por exemplo, a foto de uma
receita) e só funciona se a fila deixar o cliente anexar; `virtualchat_cart_detach`
remove apenas o que o próprio cliente anexou. Para testar o follow-up de carrinho no
modo "saiu do catálogo", use `virtualchat_catalog_presence` com `present=true` e
depois `present=false`: a saída dispara a mensagem do assistente depois da espera
configurada, e uma nova entrada cancela a saída pendente.
