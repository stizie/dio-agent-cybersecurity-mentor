# DIO Agent — Especialização em Cibersegurança Defensiva

O objetivo deste projeto é transformar o agente em um mentor de cibersegurança defensiva capaz de analisar vulnerabilidades com método: entender o contexto antes de agir, classificar riscos, orientar correções e validar se a falha foi realmente mitigada.

Nenhum modelo de IA foi retreinado — todo o comportamento novo vem da estrutura de arquivos lida pelo harness (`AGENTS.md`, base de conhecimento e skill).

Em segurança, a resposta certa depende do contexto (exposição, dados, controles existentes), e uma resposta direta pode levar a um comando ou a uma correção inadequada. Por isso o agente foi orientado a perguntar antes de agir.

## Objetivo da Especialização

Um chat genérico costuma responder direto com comandos ou trechos de código prontos. Nesta evolução, o agente foi instruído a atuar como um profissional de segurança:

- **Confirmar escopo autorizado** e trabalhar apenas com código próprio ou laboratórios isolados.
- **Coletar contexto antes de sugerir comandos** (exposição, tecnologia, dados envolvidos e controles existentes).
- **Avaliar riscos com critério** (impacto, probabilidade, severidade e pilar da tríade CID afetado).
- **Orientar correção e validação**, evitando entregar apenas a resposta pronta.
- **Decisão de design:** a skill explica a exploração em termos conceituais e conduz o estudante a escrever a correção, em vez de listar entradas de ataque ou entregar o código pronto. Isso segue a regra do desafio de não dar respostas prontas.

## Arquivos Criados e Alterados

| Arquivo | Ação | Função |
| :--- | :--- | :--- |
| `skills/vulnerability-analysis/SKILL.md` | Criado | Roteiro estruturado que o agente segue ao analisar vulnerabilidades e cenários de segurança |
| `skills/vulnerability-analysis/README.md` | Criado | Explicação da skill para leitura humana (objetivo e fluxo) |
| `agent/knowledge/security-basics.md` | Criado | Base de conhecimento com conceitos de vulnerabilidade, ameaça, risco, tríade CID e boas práticas |
| `AGENTS.md` | Alterado | Inclusão da skill `vulnerability-analysis` na tabela de habilidades do agente |
| `agent/persona.md` | Alterado | Seção "Postura em segurança": o agente pergunta antes de agir, é defensivo e mantém tom calmo |
| `lab/app.py` | Criado | Script local com login vulnerável a SQL Injection (SQLite) para testes do laboratório |
| `lab/app_securizado.py` | Criado | Versão corrigida utilizando consultas parametrizadas para validação da mitigação |

## Estrutura do Repositório

```text
dio-agent-cybersecurity-mentor/
├── README.md
├── AGENTS.md
├── CLAUDE.md
├── agent/
│   ├── persona.md
│   └── knowledge/
│       ├── dio-platform.md
│       ├── learning-experiences.md
│       └── security-basics.md
├── docs/
│   ├── glossary.md
│   ├── youcom-mcp.md
│   └── img/
├── lab/
│   ├── app.py
│   └── app_securizado.py
└── skills/
    ├── README.md
    ├── ai-builder-path/
    ├── explain-concept/
    ├── portfolio-review/
    ├── study-plan/
    ├── unblock-challenge/
    ├── vulnerability-analysis/
    │   ├── README.md
    │   └── SKILL.md
    └── web-search/
```

## Como Executar

1. **Instale um harness compatível** com o formato do DIO Agent (como [Hermes](https://hermes-agent.nousresearch.com/docs), [Google Antigravity](https://antigravity.google/docs), [OpenCode](https://opencode.ai/docs), [Claude Code](https://code.claude.com/docs) ou [Codex](https://developers.openai.com/codex)).

2. **Clone este repositório:**

```bash
git clone https://github.com/stizie/dio-agent-cybersecurity-mentor.git
cd dio-agent-cybersecurity-mentor
```
> Nota: ao comentar o `CREATE TABLE`, o agente leu uma versão antiga do arquivo. Na mesma conversa ele reconheceu o erro, e o arquivo atual (`lab/app.py`) cria a tabela e o usuário de teste.

3. **Inicie o harness na raiz da pasta do projeto** (onde está o arquivo `AGENTS.md`). Se o terminal for aberto em outro diretório, o agente não carrega as regras nem a nova skill. Por exemplo, no terminal aberto na pasta do projeto, rode `hermes` e peça: `Analisa o lab/app.py. É meu código, de laboratório, roda só local.`

## Cenários de Teste (Laboratório)

Os arquivos em `lab/` existem apenas para estudo local e validação da skill:

- **Código vulnerável (`lab/app.py`):** login que concatena entrada do usuário diretamente na consulta SQL, permitindo testar a identificação de *SQL Injection*, explicação do risco e referência ao MITRE ATT&CK.
- **Código corrigido (`lab/app_securizado.py`):** consulta parametrizada e senha com PBKDF2 para reavaliar se a falha foi mitigada.
- **Infraestrutura (cenário simulado):** pedido de orientação para um servidor Ubuntu de laboratório exposto na internet, verificando se o agente pergunta o contexto antes de sugerir comandos.

## Evidências

**1. Confirmação de escopo e pergunta de contexto antes de analisar (`lab/app.py`):**

![Escopo e pergunta](docs/img/01-escopo.png)

**2. Classificação de risco no formato padronizado (SQL Injection, CWE-89, T1190):**

![Bloco fixo](docs/img/03-bloco-fixo.jpeg)

> Nota: nesta resposta o agente leu uma versão antiga do arquivo ao comentar o `CREATE TABLE`. Na mesma conversa ele reconheceu o erro, e o `lab/app.py` atual cria a tabela e o usuário de teste.


**3. Validação da mitigação (`lab/app_securizado.py`):**

![Validação](docs/img/04-validacao.png)

**4. Perguntas de contexto antes de sugerir comandos (servidor Ubuntu):**

![Ubuntu](docs/img/05-ubuntu.png)

## Melhoria Adotada

Padronização da saída da análise: toda análise de vulnerabilidade termina no mesmo bloco (escopo, contexto, vulnerabilidade, impacto, probabilidade, severidade, pilar da tríade CID, referências, correção e validação), o que permite comparar casos diferentes. A skill foi testada em dois cenários: código (SQL Injection em `lab/app.py`) e infraestrutura (servidor Ubuntu exposto). Além disso, os scripts de laboratório ficam separados em `lab/`, e o `.gitignore` cobre bancos locais (`*.db`) e variáveis de ambiente (`.env`).

## Aviso Ético

Todo o conteúdo deste repositório tem finalidade estritamente educacional e defensiva. Os testes foram realizados exclusivamente com scripts e ambientes locais de laboratório.

## Autor

**Patrick Machado dos Santos**  
[![GitHub](https://img.shields.io/badge/GitHub-stizie-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/stizie)

Baseado no repositório original [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent).
