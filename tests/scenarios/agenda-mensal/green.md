# Agenda mensal — com a skill

**Mesmo pedido.**

**O que o agente fez (2026-12-08):**
- Leu a automação e a fila; descobriu que a fila 3 não existe e pediu outra.
- Usou a prévia com `monthdays: [-1]`.
- Propôs criar a agenda **pausada** (`enabled: 0`), conferir `readiness` e `nextrun`, e
  só ligar com o "ok" do usuário; ofereceu um `run_now` de teste avisando que tem
  efeito real.
- **Senso crítico:** percebeu que o fluxo depende de variáveis de um lead que não
  existem numa execução agendada (ela roda sobre um chat fictício) e pediu
  confirmação antes de seguir.

**Ganho sobre o baseline:** postura de risco (nada ativado sem aprovação) e uma falha
lógica do pedido detectada antes de gravar.
