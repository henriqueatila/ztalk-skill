# Exemplo: campanha sem disparo acidental

Dados fictícios.

> **Você:** Dispare o aviso de manutenção para esta lista de 1.200 clientes amanhã às 9h.

**Agente (com a skill):**

Antes de criar, conferi três coisas:

- O template "aviso_manutencao" é de **utilidade**; vou criar a campanha como
  utilidade para combinar com ele.
- A fila "WhatsApp Suporte" é WhatsApp Cloud API e está habilitada.
- Não há automação para tratar as respostas dos clientes. Elas vão cair na fila
  normal. Se quiser, monto uma resposta automática antes.

Plano:

1. Criar a campanha **pendente** (nada é enviado), agendada para amanhã às 09:00, com
   no máximo 300 envios por hora.
2. Te mostrar quantos números foram aceitos e uma amostra mascarada.
3. Só depois do seu "pode disparar", aprovar o envio.

Posso criar a campanha pendente?

> **Você:** Pode criar.

**Agente:** Campanha 87 criada e pendente. 1.187 números aceitos e 13 descartados
(sem telefone válido). Revise a amostra abaixo. Para liberar, confirme: **aprovar a
campanha 87, 1.187 mensagens a partir de amanhã às 09:00; mensagens enviadas não
podem ser recolhidas.**
