# Exemplo: o assistente não sabe responder sobre trocas

Dados fictícios.

> **Você:** /ztalk:lacunas Ana

**Agente (com a skill):**

A assistente Ana (id 4) tem 9 temas sem resposta. Os três mais frequentes:

| Tema | Ocorrências |
|---|---|
| Prazo para trocar produto com defeito | 23 |
| Troca de tamanho em compra de site | 14 |
| Se o frete da troca é cobrado | 11 |

Li alguns atendimentos de cada tema (sem copiar dados de clientes). Os clientes
querem saber prazo, como iniciar e quem paga o frete. A base que a Ana consulta
("Políticas", id 2) não tem nada sobre trocas.

Preciso da política real da empresa para escrever as respostas. Me diga:

1. Qual é o prazo para troca por defeito e por tamanho?
2. Como o cliente inicia a troca?
3. O frete da troca é grátis?

Com isso eu crio os FAQs na base "Políticas", confiro a indexação, testo com as
perguntas originais e limpo os registros resolvidos.
