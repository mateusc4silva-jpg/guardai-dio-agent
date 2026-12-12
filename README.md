# guardai-dio-agent

GuardAI: uma especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para análise de vulnerabilidades. Em vez de responder direto, o agente descobre o contexto, avalia impacto, probabilidade e severidade, e guia o estudante na correção. Nenhum modelo foi treinado: o comportamento vem só dos arquivos Markdown deste repositório.

> Este projeto foi feito para estudo, em laboratório próprio. O código vulnerável existe de propósito e nunca deve ser usado em sistemas reais.

## Especialização dada ao agente e por quê

O agente virou um **mentor de AppSec**. Segurança é uma área em que uma resposta pronta e sem contexto pode ser inútil ou até perigosa: uma falha que é crítica num servidor exposto na internet pode ser irrelevante num laboratório local. Por isso a skill obriga o agente a perguntar o contexto antes de analisar, e a ensinar a correção em vez de entregá-la.

## Arquivos criados ou alterados

| Arquivo | O que é |
|---|---|
| `skills/vulnerability-analysis/SKILL.md` | **Skill nova**: roteiro de 7 passos (contexto, falha, impacto, probabilidade e severidade, MITRE ATT&CK, correção guiada, nova análise) |
| `agent/knowledge/security-basics.md` | **Conhecimento novo**: vulnerabilidade, ameaça e risco, tríade CID e boas práticas |
| `agent/persona.md` | Acrescentei a seção "Modo Segurança (GuardAI)" |
| `AGENTS.md` | Nova linha na tabela de skills e novo item na base de conhecimento |
| `app.py` | Código de teste com login em SQLite |
| `examples/app_vulneravel.py` | O "antes": login vulnerável a SQL Injection |
| `examples/app_corrigido.py` | O "depois": consulta parametrizada, corrigida por mim |

## Como rodar

1. Instale o Hermes seguindo o README do [dio-agent](https://github.com/digitalinnovationone/dio-agent). No Windows: `iex (irm https://hermesagent.com/install.ps1)`.
2. Clone este repositório e abra a pasta no VS Code.
3. No terminal **dentro da pasta do projeto**, rode `hermes`. Aberto em outra pasta, ele não encontra os arquivos.
4. Peça uma análise, por exemplo: `Analise o arquivo examples/app_vulneravel.py e me ajude a corrigir a falha. Quero tentar corrigir eu mesmo.`

Usei o modelo gratuito do Hermes, sem chave de API.

## Teste com código vulnerável

O `examples/app_vulneravel.py` monta o SQL juntando o texto digitado:

```python
query = f"SELECT * FROM users WHERE username = '{usuario}' AND password = '{senha}'"
```

A técnica de SQL Injection mais simples muda a lógica da consulta e faz o login passar sem a senha.

### O agente seguiu a skill

Ao pedir a análise, o agente leu `persona.md`, `SKILL.md` e `security-basics.md` e **perguntou o contexto antes de analisar** ("é só laboratório local, sem conexão com sistemas reais e sem dados reais?"). Respondi que sim, e ele classificou a falha como SQL Injection (CWE-89), com severidade **baixa** para o cenário informado e uma ressalva: seria maior se o código fosse usado num serviço com dados reais.

Sobre o MITRE ATT&CK, ele foi honesto: não há técnica diretamente adequada a um programa local de linha de comando, e a T1190 (Exploit Public-Facing Application) só valeria se o app fosse exposto à internet.

### Comparação com um chat genérico

Fiz o mesmo pedido (analisar o `app_vulneravel.py`, explicar a exploração, citar o MITRE e ajudar a corrigir) num chat genérico, sem skill, e sem dar nenhum contexto.

O chat genérico foi **tecnicamente bom**: achou a SQL Injection, deu um exemplo de entrada maliciosa, ressalvou que a T1190 só se aplica se a aplicação estiver exposta, e apontou por conta própria a senha em texto puro e o `DELETE FROM users` a cada execução.

As diferenças estão no processo:

| | Chat genérico | GuardAI |
|---|---|---|
| Perguntou o contexto antes de analisar | Não | Sim |
| Severidade avaliada | Não, só o impacto em texto corrido | Sim, impacto, probabilidade e severidade separados |
| Correção | Entregou o código pronto | Explicou o conceito e pediu para eu reescrever |
| Formato da resposta | Texto livre | Campos fixos, iguais em toda análise |

**Conclusão:** a skill não deixou o agente mais "inteligente". Ela mudou o comportamento: o contexto passou a definir a severidade e a correção virou um exercício em vez de uma resposta pronta, que é o objetivo do DIO Agent. Já o chat genérico foi mais completo ao listar problemas extras sem eu pedir, um ponto a melhorar na skill (por exemplo, pedir ao agente que liste também as falhas secundárias).

## A melhoria que escolhi

**Problema encontrado:** no primeiro teste, o agente analisou o `app.py` e **corrigiu o arquivo sozinho**, sem me deixar tentar. Isso contraria o `AGENTS.md` ("ensine, não apenas responda").

**Ajuste no `SKILL.md`:**
- O passo 6 passou a exigir que ele explique o conceito da correção e peça ao estudante para reescrever o trecho.
- Nova regra: nunca editar, sobrescrever ou apagar arquivos do estudante durante a análise.

**Resultado:** no teste seguinte, o agente apontou as linhas 20 e 21, explicou a consulta parametrizada, **não alterou nenhum arquivo** e pediu: "tente corrigir e me mostre sua versão".

## Correção e validação

Corrigi eu mesmo, usando marcadores `?` e passando os valores separados:

```python
query = "SELECT * FROM users WHERE username = ? AND password = ?"
cur.execute(query, (usuario, senha))
```

Testes executados no terminal:

```text
py examples/app_corrigido.py   -> admin / 123                 -> Usuário ou senha inválidos
py examples/app_corrigido.py   -> admin / senha123            -> Login realizado com sucesso
py examples/app_corrigido.py   -> ' OR '1'='1' -- / x         -> Usuário ou senha inválidos
py examples/app_vulneravel.py  -> ' OR '1'='1' -- / x         -> Login realizado com sucesso (a falha)
```

### Revalidação pelo agente

Pedi ao agente que conferisse minha correção sem alterar o arquivo. Ele confirmou que a SQL Injection foi **mitigada** nas linhas 20 e 21 e testou a consulta num SQLite em memória, sem tocar no meu banco. Também avisou de um problema separado: a senha fica em **texto puro** no banco (linha 11).

## Limitações e aprendizados

- **A leitura do agente mascarou parte do código.** Numa conferência, a ferramenta de leitura mostrou `password = ***` no lugar de `password = ?`, e o agente concluiu que a consulta estava inválida. Como eu tinha rodado o código, sabia que estava correto. Na revalidação seguinte, ele percebeu o mascaramento e conferiu o texto real. Lição: o agente pode errar ao ler código que mexe com senhas, e testar na prática vale mais que a opinião dele.
- O modelo gratuito é mais lento e nem sempre segue a skill exatamente como escrita.
- O exemplo ainda tem pontos que **não corrigi** de propósito: senha em texto puro e senha fixa no código.

## Ideias para evoluir

- Skill de testes de segurança, como sugerido no desafio.
- Testar a skill com outros cenários, como um servidor Ubuntu mal configurado.
- Incluir hash de senha (bcrypt ou argon2) no exemplo corrigido.

## Créditos

Base: [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent). A skill, o conhecimento, a persona, os exemplos e este README foram criados por mim no desafio GuardAI da DIO.