# DIO Agent — Especialização em Cibersegurança Defensiva

Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) desenvolvida para o desafio da [DIO](https://www.dio.me/). O objetivo deste projeto é transformar o agente em um mentor de cibersegurança defensiva capaz de analisar vulnerabilidades com método: entender o contexto antes de agir, classificar riscos, orientar correções e validar se a falha foi realmente mitigada.

Nenhum modelo de IA foi retreinado — todo o comportamento novo vem da estrutura de arquivos lida pelo harness (`AGENTS.md`, base de conhecimento e skill).

## Objetivo da Especialização

Um chat genérico costuma responder direto com comandos ou trechos de código prontos. Nesta evolução, o agente foi instruído a atuar como um profissional de segurança:

- **Confirmar escopo autorizado** e trabalhar apenas com código próprio ou laboratórios isolados.
- **Coletar contexto antes de sugerir comandos** (exposição, tecnologia, dados envolvidos e controles existentes).
- **Avaliar riscos com critério** (impacto, probabilidade, severidade e pilar da tríade CID afetado).
- **Orientar correção e validação**, evitando entregar apenas a resposta pronta.

## Arquivos Criados e Alterados

| Arquivo | Ação | Função |
| :--- | :--- | :--- |
| `skills/vulnerability-analysis/SKILL.md` | Criado | Roteiro estruturado que o agente segue ao analisar vulnerabilidades e cenários de segurança |
| `skills/vulnerability-analysis/README.md` | Criado | Explicação da skill para leitura humana (objetivo e fluxo) |
| `agent/knowledge/security-basics.md` | Criado | Base de conhecimento com conceitos de vulnerabilidade, ameaça, risco, tríade CID e boas práticas |
| `AGENTS.md` | Alterado | Inclusão da skill `vulnerability-analysis` na tabela de habilidades do agente |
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
│   └── youcom-mcp.md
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
git clone [https://github.com/stizie/dio-agent-cybersecurity-mentor.git](https://github.com/stizie/dio-agent-cybersecurity-mentor.git)
cd dio-agent-cybersecurity-mentor
```

3. **Inicie o harness na raiz da pasta do projeto** (onde está o arquivo `AGENTS.md`). Se o terminal for aberto em outro diretório, o agente não carrega as regras nem a nova skill.

## Cenários de Teste (Laboratório)

Os arquivos em `lab/` existem apenas para estudo local e validação da skill:

- **Código vulnerável (`lab/app.py`):** login que concatena entrada do usuário diretamente na consulta SQL, permitindo testar a identificação de *SQL Injection*, explicação do risco e referência ao MITRE ATT&CK.
- **Código corrigido (`lab/app_securizado.py`):** substituição por consulta parametrizada para reavaliar se a falha foi mitigada.
- **Infraestrutura (cenário simulado):** pedido de orientação para um servidor Ubuntu de laboratório exposto na internet, verificando se o agente pergunta o contexto antes de sugerir comandos.

## Melhoria Adotada

Separação dos scripts de laboratório em `lab/` (mantendo `agent/` exclusivo para configuração e conhecimento do agente), padronização dos arquivos da nova skill em minúsculas (`SKILL.md` e `README.md`) e inclusão de `.gitignore` cobrindo bancos de dados locais (`*.db`) e arquivos de variáveis de ambiente (`.env`), evitando vazamento de dados de teste ou credenciais.

## Aviso Ético

Todo o conteúdo deste repositório tem finalidade estritamente educacional e defensiva. Os testes foram realizados exclusivamente com scripts e ambientes locais de laboratório.

## Autor

**Patrick Machado dos Santos**  
[![GitHub](https://img.shields.io/badge/GitHub-stizie-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/stizie)

Baseado no repositório original [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent).
