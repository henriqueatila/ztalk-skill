<p align="center">
  <img src="assets/ztalk-logo.svg" alt="ZTalk" width="160">
</p>

<h1 align="center">Skill ZTalk</h1>

<p align="center">
  Configure e opere o ZTalk conversando com o seu agente de IA.
</p>

<p align="center">
  <a href="https://github.com/henriqueatila/ztalk-skill/actions/workflows/ci.yml"><img src="https://github.com/henriqueatila/ztalk-skill/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://github.com/henriqueatila/ztalk-skill/releases/latest"><img src="https://img.shields.io/github/v/release/henriqueatila/ztalk-skill" alt="Release"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/licen%C3%A7a-MIT-blue" alt="Licença MIT"></a>
  <a href="#codex-cursor-copilot-gemini-e-outros-agentes"><img src="https://img.shields.io/badge/npx%20skills%20add-henriqueatila%2Fztalk--skill-black" alt="npx skills add henriqueatila/ztalk-skill"></a>
</p>

---

Com a skill instalada, você pede em português o que precisa ("monte um atendimento
com IA no nosso WhatsApp", "descubra por que a URA de vendas parou") e o agente faz o
trabalho no ZTalk pelo MCP. Ele cuida de filas, URAs, automações, assistentes de IA,
FAQs, CRM, catálogo de produtos, campanhas, contatos, usuários, gatilhos, horários,
pesquisas e integrações.

Antes de mexer em qualquer coisa, o agente lê como a instância está configurada,
avisa o que falta ou pode dar errado e mostra o plano. Ele só executa depois da sua
aprovação, guarda o estado anterior para poder desfazer e testa o resultado no fim.

O agente nunca dispara campanha, ativa agendamento, apaga contatos ou publica pesquisa
sem a sua confirmação. Dados de clientes que ele lê nos atendimentos não aparecem
nas respostas.

> **Aviso:** esta skill é da comunidade e não tem vínculo oficial com o ZTalk.
> "ZTalk" e "omni" são marcas dos seus donos. A skill altera uma instância real, então
> use com cuidado.

## Pré-requisito: MCP do ZTalk conectado

A skill depende do servidor MCP do ZTalk (nome técnico **omni**). Peça ao
administrador da sua instância o endereço do MCP e a credencial de acesso e conecte o
servidor ao seu agente:

- **Claude Code:**
  `claude mcp add --transport http ztalk <URL_DO_MCP> --header "Authorization: Bearer <TOKEN>"`
  (troque o cabeçalho se a sua instância usar outro formato de autenticação).
- **Claude.ai e Claude Desktop:** Configurações › Conectores › Adicionar conector
  personalizado, com a URL do MCP.
- **Outros agentes:** siga a documentação de MCP do agente.

O nome que você dá ao servidor não importa, porque a skill procura as ferramentas
pelo nome-base (`whoami`, `queues_list` etc.).

## Instalação

### Claude Code, Claude Desktop e claude.ai

Instale como plugin. Numa sessão do Claude Code, rode:

```text
/plugin marketplace add henriqueatila/ztalk-skill
/plugin install ztalk@ztalk-skills
```

Para atualizar depois, use `claude plugin update ztalk@ztalk-skills`.

No **Claude Desktop** e no **claude.ai**, vá em Personalizar › Plugins › Adicionar ›
Adicionar marketplace e informe `henriqueatila/ztalk-skill`. Se a sua conta não
tiver plugins, baixe o `ztalk.zip` da
[última release](https://github.com/henriqueatila/ztalk-skill/releases/latest) e
envie o arquivo em Configurações › Capacidades › Skills.

### Codex, Cursor, Copilot, Gemini e outros agentes

Use a [CLI de skills](https://skills.sh), que precisa do Node.js 18 ou mais novo:

```bash
npx skills add henriqueatila/ztalk-skill
```

A CLI detecta os agentes instalados e pergunta onde colocar a skill. Se preferir
escolher o agente, use a opção `-a`:

| Agente | Comando |
|---|---|
| Codex | `npx skills add henriqueatila/ztalk-skill -a codex` |
| Cursor | `npx skills add henriqueatila/ztalk-skill -a cursor` |
| GitHub Copilot | `npx skills add henriqueatila/ztalk-skill -a github-copilot` |
| Gemini CLI | `npx skills add henriqueatila/ztalk-skill -a gemini-cli` |
| OpenCode | `npx skills add henriqueatila/ztalk-skill -a opencode` |
| Windsurf | `npx skills add henriqueatila/ztalk-skill -a windsurf` |
| Cline | `npx skills add henriqueatila/ztalk-skill -a cline` |
| Kiro | `npx skills add henriqueatila/ztalk-skill -a kiro-cli` |
| Todos de uma vez | `npx skills add henriqueatila/ztalk-skill -a '*'` |

- Com `-g`, a skill fica disponível em todos os seus projetos, e não só no atual.
- Para atualizar, rode `npx skills update ztalk`. Para remover, `npx skills remove ztalk`.
- Também dá para instalar à mão: copie a pasta `skills/ztalk` para a pasta de skills
  do agente. Muitos agentes leem `~/.agents/skills/`.

Se o seu agente não ativa skills sozinho, cole o bloco abaixo no `AGENTS.md` do
projeto.

<details>
<summary><b>Bloco para o AGENTS.md</b></summary>

```markdown
## ZTalk
Para qualquer pedido que consulte, crie, altere, teste, depure ou remova configuração
do ZTalk (omni), como filas, URAs, automações, assistentes de IA, FAQs, CRM, produtos,
campanhas, contatos, usuários, gatilhos, agendamentos e integrações, leia e siga a
skill `ztalk` (SKILL.md) antes de chamar as ferramentas do MCP. Ações com efeito real,
como disparos, agendamentos, exclusões e publicações, só depois da confirmação
explícita do usuário.
```

</details>

## Comandos

Você não precisa de comando nenhum: basta pedir em linguagem natural e a skill entra
sozinha. Os comandos abaixo são atalhos do Claude Code para as tarefas mais comuns.
Em outros agentes, peça a mesma coisa com as suas palavras.

| Comando | O que faz |
|---|---|
| `/ztalk:auditoria` | Revisa a instância inteira sem alterar nada. Procura automações em loop, filas ligadas sem URA nem assistente, assistentes com modelo descontinuado ou sem base de conhecimento, FAQs que a IA não indexou, agendamentos com erro, campanhas pendentes esquecidas e excesso de administradores. Entrega um relatório com prioridade (crítico, importante, melhoria), o impacto de cada problema e a correção sugerida. |
| `/ztalk:atendimento-ia` | Monta do zero um atendimento com assistente de IA num canal. Faz algumas perguntas (canal, horário, o que a IA resolve, quando passar para um humano), cria a base de conhecimento, o assistente, a URA de entrada e a fila. Testa no chat de teste com perguntas comuns, perguntas fora da base e pedidos de atendente, e só coloca em produção com o seu "ok". |
| `/ztalk:lacunas` | Ensina um assistente a responder o que ele hoje não sabe. Lista as perguntas sem resposta mais frequentes, lê alguns atendimentos para entender o que o cliente queria e pede a você a resposta certa. Com ela, cria os FAQs na base que o assistente consulta, testa com as perguntas originais e limpa os registros resolvidos. |
| `/ztalk:depurar` | Descobre por que uma URA ou automação não funciona. Confere o que deveria disparar o fluxo, liga a depuração, lê a execução passo a passo e mostra onde ela falhou. Só propõe a correção depois de provar a causa, e confere com um novo teste. |

Exemplos: `/ztalk:lacunas Ana`, `/ztalk:depurar a URA de vendas parou ontem às 18h`,
`/ztalk:auditoria só assistentes de IA`.

## Outros pedidos

- "Crie a campanha de aviso de manutenção para esta lista, mas ainda não dispare."
- "Agende a automação de cobrança toda segunda às 9h, menos em feriados."
- "Copie o fluxo de boas-vindas da fila de vendas para a fila de suporte."
- "Importe este catálogo de produtos sem apagar os que já existem."

Há conversas completas, com dados fictícios, em [`examples/`](examples/).

## O que exige a sua confirmação

Aprovar campanhas, ativar agendamentos, abrir chat de teste (ele aciona integrações
reais), enviar mensagens a grupos, excluir ou mesclar contatos, excluir automações,
funis, produtos ou filas, publicar pesquisas, importar catálogo apagando produtos e
ligar recursos que podem fazer o WhatsApp bloquear o número.

## Limitações

O MCP do ZTalk oferece ferramentas diferentes conforme os recursos ligados em cada
instância. A skill foi escrita e testada numa instância com 30 áreas e 268
ferramentas, todas cobertas pelos guias.

**Telefonia e relatórios** aparecem na descrição do próprio MCP, mas não estavam
ligados na instância usada nos testes, então ainda não têm guia. A skill funciona
nessas áreas mesmo assim: ela segue a descrição de cada ferramenta, avisa que não
tem orientação específica e pede aprovação antes de qualquer gravação. O que falta
são as dicas de armadilhas e de ordem de trabalho dessas duas áreas.

Se a sua instância tem telefonia, relatórios ou outra área que os guias não citam,
abra uma issue com a lista de ferramentas que o `config_capabilities` mostra (sem
dados de clientes). Com isso dá para escrever o guia que falta.

## Como a skill foi testada

- **Com e sem a skill:** o mesmo pedido foi feito a agentes novos, com e sem a skill,
  numa instância real e só com leitura. Com a skill, o agente criou um agendamento
  desligado em vez de já ligado e percebeu um erro de lógica no pedido antes de
  gravar. Os registros estão em [`tests/scenarios/`](tests/scenarios/).
- **CI a cada push:** confere a estrutura da skill, os links, o tamanho dos arquivos,
  se a versão é a mesma em todos os manifestos, os casos de avaliação e se há dados
  pessoais ou segredos no repositório. A skill também passa no `claude plugin validate`.
- **Consumo de tokens:** o arquivo principal tem cerca de 2,6 mil tokens. Os guias de
  cada área só são lidos quando a tarefa pede. A skill também orienta o agente a
  evitar o que mais gasta numa sessão, que são as respostas e os esquemas grandes do
  próprio MCP.

## Estrutura

A skill fica em [`skills/ztalk/`](skills/ztalk/). O agente lê primeiro o
[`SKILL.md`](skills/ztalk/SKILL.md), com a forma de trabalho, os níveis de risco e as
armadilhas, e abre os guias de [`references/`](skills/ztalk/references/) só quando a
tarefa pede:

| Guia | Assunto |
|---|---|
| [`seguranca-e-riscos.md`](skills/ztalk/references/seguranca-e-riscos.md) | Confirmações por ferramenta, LGPD e segredos |
| [`automacoes.md`](skills/ztalk/references/automacoes.md) | URAs e automações: linguagem de fluxos, edição, versões e depuração |
| [`gatilhos-e-integracoes.md`](skills/ztalk/references/gatilhos-e-integracoes.md) | Gatilhos, capturas de webhook, agendamentos, extensões e webapps |
| [`assistentes-ia.md`](skills/ztalk/references/assistentes-ia.md) | Assistentes de IA, modelos, custo, voz e chat de teste |
| [`conhecimento-e-arquivos.md`](skills/ztalk/references/conhecimento-e-arquivos.md) | FAQs, bases de conhecimento e envio de arquivos |
| [`crm-e-catalogo.md`](skills/ztalk/references/crm-e-catalogo.md) | Funis, oportunidades, produtos, preços e carrinho |
| [`atendimento-e-cadastros.md`](skills/ztalk/references/atendimento-e-cadastros.md) | Filas, usuários, horários, contatos, etiquetas, tickets, tarefas e formulários |
| [`campanhas-e-pesquisas.md`](skills/ztalk/references/campanhas-e-pesquisas.md) | Campanhas de WhatsApp e pesquisas |
| [`receitas.md`](skills/ztalk/references/receitas.md) | Roteiros completos: atendimento com IA, auditoria, lacunas, depuração |

Outras pastas do repositório:

| Pasta | Conteúdo |
|---|---|
| [`commands/`](commands/) | Atalhos do Claude Code (`/ztalk:...`) |
| [`examples/`](examples/) | Conversas de exemplo com dados fictícios |
| [`evals/`](evals/) | Casos de avaliação |
| [`tests/scenarios/`](tests/scenarios/) | Registros com e sem a skill |
| [`scripts/`](scripts/) | Validador, testes e empacotamento |

## Contribuindo

Abra uma issue contando o que você pediu, o que a skill fez e o que você esperava.
Não inclua dados de clientes, tokens nem prints com informações pessoais. O passo a
passo para publicar uma versão está em [`RELEASING.md`](RELEASING.md).

## Licença

MIT. Veja [`LICENSE`](LICENSE).
