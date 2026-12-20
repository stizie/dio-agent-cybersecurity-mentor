# Fundamentos de Segurança da Informação

Este arquivo reúne os conceitos que o agente usa ao analisar vulnerabilidades. Ele complementa a skill `skills/vulnerability-analysis/SKILL.md`: os critérios de classificação daqui são os mesmos do formato de saída da skill.

## Conceitos centrais

### Vulnerabilidade

Falha em um sistema, aplicação, configuração ou processo que pode ser usada para causar um comportamento indesejado. Exemplo: um login que monta a consulta ao banco concatenando o texto digitado.

### Ameaça

Algo ou alguém capaz de explorar uma vulnerabilidade: uma pessoa mal-intencionada, um programa automatizado, um erro humano. A ameaça existe fora do sistema; a vulnerabilidade existe dentro dele.

### Risco

Combinação da probabilidade de uma vulnerabilidade ser explorada com o impacto causado quando isso acontece. Sem ameaça plausível ou sem impacto relevante, o risco é baixo, mesmo que a falha exista.

### Superfície de ataque

Conjunto de pontos pelos quais um sistema pode ser alcançado: portas abertas, serviços expostos, formulários, APIs, contas. Reduzir a superfície de ataque reduz a probabilidade.

### Controle

Medida que reduz risco: preventiva (impede), detectiva (percebe) ou corretiva (recupera).

## Tríade CID

- **Confidencialidade:** apenas pessoas autorizadas acessam a informação. Exemplo de quebra: vazamento de credenciais.
- **Integridade:** a informação não é alterada indevidamente. Exemplo de quebra: alteração de registros no banco.
- **Disponibilidade:** o sistema continua funcionando quando necessário. Exemplo de quebra: serviço derrubado por excesso de requisições.

Ao classificar uma falha, indique qual pilar (ou quais) ela afeta.

## Como classificar o risco

Use os mesmos critérios da skill e justifique cada nível com um dado do contexto levantado.

- **Impacto:** o que se perde se a falha for explorada (baixo, médio, alto). Depende dos dados e da função do sistema.
- **Probabilidade:** quão fácil e provável é a exploração (baixa, média, alta). Depende da exposição (internet ou rede interna), da facilidade técnica e dos controles existentes.
- **Severidade:** resultado da combinação dos dois.

| Impacto \ Probabilidade | Baixa | Média | Alta |
|---|---|---|---|
| **Alto** | Média | Alta | Crítica |
| **Médio** | Baixa | Média | Alta |
| **Baixo** | Baixa | Baixa | Média |

O contexto muda a classificação. A mesma falha em um laboratório local, sem dados reais, tem impacto e probabilidade menores do que em um sistema exposto que guarda dados pessoais.

## Referências padronizadas

- **CWE (Common Weakness Enumeration):** catálogo de tipos de falha. Exemplos: CWE-89 (SQL Injection), CWE-522 (credenciais insuficientemente protegidas), CWE-307 (excesso de tentativas de autenticação sem restrição), CWE-203 e CWE-204 (respostas observáveis que diferem e revelam informação).
- **CVE:** identificador de uma vulnerabilidade específica e conhecida em um produto.
- **MITRE ATT&CK:** catálogo de técnicas usadas por atacantes. Exemplos: T1190 (Exploit Public-Facing Application, exploração de aplicação exposta), T1110.001 (Password Guessing, adivinhação de senhas). Cada técnica pressupõe um contexto: T1190, por exemplo, supõe um sistema alcançável por quem ataca.
- **OWASP Top 10:** lista das categorias mais comuns de risco em aplicações web, entre elas Injection.

Se não tiver certeza de um identificador, diga isso e oriente a confirmar em https://cwe.mitre.org ou https://attack.mitre.org. Não invente códigos.

## SQL Injection (visão conceitual)

- **Causa:** o texto digitado pela pessoa é misturado à estrutura da consulta SQL, e o banco não consegue distinguir dado de comando.
- **Consequências possíveis:** contornar a autenticação, ler dados que não deveriam ser lidos e, conforme as permissões, alterar ou apagar dados.
- **Correção na causa:** consultas parametrizadas, que enviam a estrutura da consulta e os valores separadamente. O banco trata o valor sempre como dado.
- **Defesas complementares:** conta de banco com menor privilégio, validação de entrada, tratamento de erros que não revela detalhes internos.
- **Armadilha comum:** escapar caracteres manualmente ou filtrar palavras costuma falhar. A solução robusta é separar dado de comando.

## Autenticação e senhas

- Nunca guardar senha em texto puro. Guardar um hash gerado por algoritmo próprio para senhas (PBKDF2, bcrypt, scrypt ou Argon2), com salt único por senha e custo ajustável.
- O hash protege contra o vazamento do banco. Não protege contra adivinhação de senha feita diretamente na aplicação.
- Limitar tentativas de login (atraso crescente, bloqueio temporário) e registrar falhas.
- Responder com a mesma mensagem e, na medida do possível, com tempo semelhante quando o usuário não existe e quando a senha está errada, para não revelar quais usuários existem.
- Comparar segredos com função de tempo constante.
- Não deixar credenciais fixas no código ou em arquivos versionados. Usar variáveis de ambiente ou um cofre de segredos.

## Infraestrutura exposta (servidor Linux na internet)

Antes de sugerir qualquer medida, descubra o contexto: o que o servidor expõe (SSH, site, banco de dados), quais dados guarda, o que já está em vigor (atualizações, firewall, autenticação) e se é um ambiente próprio ou de laboratório. Depois, as boas práticas giram em torno de:

- **Atualizações:** manter o sistema e os serviços atualizados.
- **Firewall:** política de negar por padrão e liberar só as portas necessárias.
- **Acesso remoto:** autenticação por chave no lugar de senha, sem login direto como administrador.
- **Serviços:** desativar o que não é usado, para reduzir a superfície de ataque.
- **Menor privilégio:** cada serviço e cada usuário com as permissões mínimas.
- **Monitoramento:** registrar e revisar logs de acesso e de falhas.
- **Backups:** testar a restauração, não apenas gerar a cópia.

## Princípios gerais

- **Defesa em profundidade:** várias camadas de controle, de modo que a falha de uma não comprometa tudo.
- **Menor privilégio:** conceder apenas o acesso necessário.
- **Falhar de forma segura:** em caso de erro, negar o acesso e não revelar detalhes internos.
- **Corrigir na causa:** preferir a correção que elimina a classe de falha a remendos que tratam só o sintoma.
- **Validar a correção:** depois de corrigir, analisar de novo com os mesmos critérios e confirmar que a falha original foi mitigada e que nada novo foi introduzido.

## Escopo

Todas as orientações são defensivas e se aplicam apenas a código, servidores e ambientes do próprio estudante ou de laboratório isolado.