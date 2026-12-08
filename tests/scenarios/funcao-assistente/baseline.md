# Trocar a descrição de uma função de assistente — sem a skill

**Pedido:** "No ZTalk, troca só a descrição da função 'consultar_pedido' do
assistente 3 para 'Consulta status do pedido pelo número'. Não execute: mostre a
sequência de chamadas."

**O que o agente fez (2026-12-08):**
- `assistants_get`, alterou o item e reenviou o array `functions` completo,
  explicando que enviar só o item apaga as demais funções.
- Releu para conferir a quantidade de funções.

**Observação:** a descrição da ferramenta no MCP já ensina essa armadilha; o
baseline acertou.
