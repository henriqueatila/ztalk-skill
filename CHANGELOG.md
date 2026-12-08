# Changelog

Formato baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/) e versionamento [SemVer](https://semver.org/lang/pt-BR/).

## [2.0.4] - 2026-12-08

### Adicionado

- Conduta para áreas sem guia (telefonia, relatórios ou outras que a instância ofereça): avisar o usuário, ler a descrição das ferramentas e pedir aprovação antes de gravar.
- Seção "Limitações" no README explicando o que ainda não tem guia e como contribuir.

## [2.0.3] - 2026-12-08

### Alterado

- Regra de aprovação clara: o agente espera o "ok" em planos com várias etapas ou que alteram algo que já atende clientes, e confirmação explícita em ações com efeito real ou destrutivas.
- Sem o MCP conectado, o agente explica ali mesmo como conectar, em vez de mandar ler o README.
- Removida uma instrução repetida.

## [2.0.2] - 2026-12-08

### Alterado

- Exemplos de pedidos no imperativo da norma culta ("monte", "descubra", "crie") e revisão de termos informais no README, nos exemplos e nos cenários.

## [2.0.1] - 2026-12-08

### Alterado

- README reescrito em português mais claro, com o logo do ZTalk e a descrição de cada comando.
- Guia de CRM e catálogo cobre os anexos do carrinho e a simulação de entrada e saída do catálogo no chat de teste.

## [2.0.0] - 2026-12-08

### Adicionado

- Skill `ztalk` com ciclo guiado: entender, ler o estado, pensar criticamente, propor plano, executar guardando o estado anterior, verificar e relatar com "como desfazer".
- Níveis de risco, confirmação da instância (produção ou homologação) e confirmação explícita para ações com efeito real ou destrutivas.
- Economia de tokens e desempenho: leituras e gravações mínimas, esquemas carregados só quando necessários, guias abertos sob demanda.
- Guias por área: segurança, automações, gatilhos e integrações, assistentes de IA, conhecimento e arquivos, CRM e catálogo, atendimento e cadastros, campanhas e pesquisas.
- Roteiros completos: atendimento com IA do zero, auditoria, lacunas de conhecimento, depuração, campanha segura, cópia de fluxos.
- Atalhos do Claude Code: `/ztalk:auditoria`, `/ztalk:atendimento-ia`, `/ztalk:lacunas`, `/ztalk:depurar`.
- Pacotes para Claude Code (plugin), Claude.ai (zip), Codex e formato aberto de skills (`npx skills add`).
- CI com validação da skill, testes, varredura de dados pessoais e segredos, e release automático por tag.
- Cenários antes e depois em `tests/scenarios/` e conversas de exemplo em `examples/`.
