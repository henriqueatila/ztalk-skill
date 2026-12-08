<p align="center">
  <img src="assets/banner.svg" alt="ztalk-skill" width="100%">
</p>

<p align="center">
  <b>Configure e opere o ZTalk conversando com seu agente de IA.</b><br>
  Filas, URAs, automações, assistentes de IA, CRM, catálogo, campanhas e integrações,<br>
  com plano, confirmação e verificação em cada passo.
</p>

<p align="center">
  <a href="https://github.com/henriqueatila/ztalk-skill/actions/workflows/ci.yml"><img src="https://github.com/henriqueatila/ztalk-skill/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://github.com/henriqueatila/ztalk-skill/releases/latest"><img src="https://img.shields.io/github/v/release/henriqueatila/ztalk-skill" alt="Release"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/licen%C3%A7a-MIT-blue" alt="Licença MIT"></a>
  <a href="https://skills.sh/henriqueatila/ztalk-skill"><img src="https://skills.sh/b/henriqueatila/ztalk-skill" alt="skills.sh"></a>
</p>

---

Peça ao seu agente "monta um atendimento com IA no nosso WhatsApp" e, com a skill
instalada, ele trabalha como um implantador experiente:

- lê o que já existe na instância antes de criar qualquer coisa;
- aponta dependências que faltam, riscos e custo de IA, e sugere caminhos melhores;
- mostra o plano e para pelo seu "ok" onde importa;
- executa por etapas, guarda o estado anterior para poder desfazer;
- testa e confere o resultado antes de dizer que está pronto.

Ele nunca dispara campanha, arma agendamento, apaga contatos ou publica pesquisa sem
a sua confirmação explícita, e não expõe dados de clientes lidos em atendimentos.

> **Aviso:** skill da comunidade, **sem vínculo oficial** com o ZTalk. "ZTalk" e
> "omni" são marcas de seus respectivos donos. A skill opera uma instância real: use
> com responsabilidade.

## Pré-requisito: MCP do ZTalk conectado

A skill trabalha em cima do servidor MCP do ZTalk (nome técnico **omni**). Peça ao
administrador da sua instância o endereço do MCP e a credencial, e conecte no agente:

- **Claude Code:**
  `claude mcp add --transport http ztalk <URL_DO_MCP> --header "Authorization: Bearer <TOKEN>"`
  (ajuste o cabeçalho ao que sua instância usa).
- **Claude.ai / Claude Desktop:** Configurações → Conectores → Adicionar conector
  personalizado, com a URL do MCP.
- **Outros agentes:** siga a documentação de MCP do agente.

O nome que você der ao servidor não importa: a skill acha as ferramentas pelo
nome-base (`whoami`, `queues_list`...).

## Instalação

### Claude Code, Claude Desktop e claude.ai

Instale como plugin. Numa sessão do Claude Code:

```text
/plugin marketplace add henriqueatila/ztalk-skill
/plugin install ztalk@ztalk-skills
```

- Atualize depois com `claude plugin update ztalk@ztalk-skills`.
- O plugin traz atalhos: `/ztalk:auditoria`, `/ztalk:atendimento-ia`, `/ztalk:lacunas`
  e `/ztalk:depurar`.

No **Claude Desktop** ou no **claude.ai**: Personalizar › Plugins › Adicionar ›
Adicionar marketplace, e informe `henriqueatila/ztalk-skill`. Se a sua conta não
tiver plugins, baixe o `ztalk.zip` da
[última release](https://github.com/henriqueatila/ztalk-skill/releases/latest) e envie
em Configurações › Capacidades › Skills.

### Codex, Cursor, Copilot, Gemini e outros agentes

Instale com a [CLI de skills](https://skills.sh) (precisa do Node.js 18+):

```bash
npx skills add henriqueatila/ztalk-skill
```

Ela detecta seus agentes e pergunta onde instalar. Para escolher o agente:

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

- Acrescente `-g` para instalar para o seu usuário, em todos os projetos.
- Atualize com `npx skills update ztalk`; remova com `npx skills remove ztalk`.
- Instalação manual: copie `skills/ztalk` para a pasta de skills do agente (muitos
  leem `~/.agents/skills/`).

Se o seu agente não ativa skills sozinho, cole isto no `AGENTS.md` do projeto:

<details>
<summary><b>Roteamento para AGENTS.md</b></summary>

```markdown
## ZTalk
Para qualquer pedido que consulte, crie, altere, teste, depure ou remova
configuração do ZTalk (omni) — filas, URAs, automações, assistentes de IA, FAQs,
CRM, produtos, campanhas, contatos, usuários, gatilhos, agendas, integrações —
leia e siga a skill `ztalk` (SKILL.md) antes de chamar as ferramentas do MCP.
Ações com efeito real (disparos, agendas, exclusões, publicações) só depois da
confirmação explícita do usuário.
```

</details>

## Como usar

Peça em linguagem natural:

- "Quero montar um atendimento com IA no nosso WhatsApp de vendas."
- "Faz uma auditoria da nossa instância e me diz o que está errado."
- "A assistente Ana não sabe responder sobre troca. Resolve isso."
- "Minha automação de boas-vindas parou ontem. Investiga."
- "Cria a campanha de aviso de manutenção para esta lista, mas não dispara ainda."
- "Agenda a automação de cobrança toda segunda às 9h, menos em feriados."

Veja conversas completas em [`examples/`](examples/).

## O que a skill nunca faz sem confirmação

Aprovar campanhas, armar agendamentos, abrir chat de teste (ele dispara integrações
reais), enviar mensagens a grupos, excluir ou mesclar contatos, excluir automações,
funis, produtos ou filas, publicar pesquisas, importar catálogo excluindo produtos e
ligar recursos com risco de banimento de canal.

## Como ela foi testada

- **Antes e depois:** o mesmo pedido feito a agentes novos sem e com a skill, numa
  instância real e só com leitura. Com a skill, o agente criou a agenda pausada em
  vez de armada e detectou uma falha lógica do pedido antes de gravar. Registros em
  [`tests/scenarios/`](tests/scenarios/).
- **CI a cada push:** estrutura da skill, links, limites de tamanho, versões iguais
  em todos os manifestos, casos de avaliação e varredura de dados pessoais e
  segredos. Validada também com `claude plugin validate`.
- **Economia de tokens:** a skill carrega um núcleo de cerca de 2,6 mil tokens e abre
  os guias por área só quando a tarefa pede. Ela também orienta o agente a evitar o
  maior custo de uma sessão, que são as respostas e os esquemas do próprio MCP.

## Estrutura

```text
skills/ztalk/
├── SKILL.md                    # Núcleo: ciclo de trabalho, riscos, economia, roteamento
└── references/                 # Guias por área, carregados sob demanda
    ├── seguranca-e-riscos.md
    ├── automacoes.md
    ├── gatilhos-e-integracoes.md
    ├── assistentes-ia.md
    ├── conhecimento-e-arquivos.md
    ├── crm-e-catalogo.md
    ├── atendimento-e-cadastros.md
    ├── campanhas-e-pesquisas.md
    └── receitas.md
commands/                       # Atalhos do Claude Code (/ztalk:...)
examples/                       # Conversas de exemplo (dados fictícios)
evals/                          # Casos de comportamento e de acionamento
tests/scenarios/                # Registros antes e depois
scripts/                        # Validador, testes e empacotamento
```

## Contribuindo

Abra uma issue com o pedido, o que a skill fez e o que você esperava. Não inclua
dados de clientes, tokens nem prints com informações pessoais. Para publicar uma
versão, veja [`RELEASING.md`](RELEASING.md).

## Licença

MIT. Veja [`LICENSE`](LICENSE).
