# GuardAI — DIO Agent especialista em cibersegurança

Especialização do DIO Agent como mentor de cibersegurança e AppSec, criada para o projeto final **GuardAI: Agente Inteligente para Cibersegurança e Análise de Vulnerabilidades**, do bootcamp Santander - Cibersegurança do Zero à Prática.

A especialização foi feita somente com arquivos Markdown, sem treinar modelo: o agente aprende pelo conteúdo da skill, da base de conhecimento, da persona e do roteamento registrados no projeto.

## O que foi criado ou alterado

- `skills/vulnerability-analysis/SKILL.md`: roteiro da skill de análise de vulnerabilidades, com `name` e `description` no frontmatter.
- `skills/vulnerability-analysis/README.md`: explicação da skill para pessoas.
- `agent/knowledge/security-basics.md`: base de conhecimento com vulnerabilidade, ameaça, risco, tríade CIA, falhas comuns e defesa em profundidade.
- `agent/persona.md`: acréscimo da persona GuardAI, mentor paciente que pergunta o contexto antes de diagnosticar.
- `AGENTS.md`: registro da skill de análise de vulnerabilidades na tabela de skills.
- `app.py`: laboratório local com login vulnerável a SQL Injection, usando somente dados fictícios e banco em memória.
- `lab/app_vulneravel.py` e `lab/app_corrigido.py`: versões antes/depois para validar a correção com consulta parametrizada.
- `images/`: prints da análise do agente e das perguntas de contexto.

## Como rodar

1. Abra esta pasta no Google Antigravity, harness recomendado no repositório-base do DIO Agent. O projeto também pode ser aberto em outro harness compatível com `AGENTS.md`, como o Hermes.
2. Confirme que a pasta aberta é a raiz do projeto, onde está o `AGENTS.md`.
3. Inicie uma conversa com o agente nessa pasta.
4. Peça a análise do laboratório:

```text
Analise o arquivo app.py como especialista em AppSec. Antes de concluir, pergunte o contexto necessário. Depois identifique a falha, classifique com referência ao MITRE ATT&CK, avalie impacto, probabilidade e severidade com justificativa e mostre a correção com consulta parametrizada.
```

5. Para testar a correção localmente:

```powershell
py .\lab\app_vulneravel.py
py .\lab\app_corrigido.py
```

Na versão vulnerável, a tentativa de injeção de laboratório retorna `True`. Na corrigida, retorna `False`, enquanto o login fictício correto continua `True`.

## Melhoria escolhida

Formato fixo de análise com **contexto, falha, impacto, probabilidade, severidade, correção, validação e prevenção**. Isso evita que o agente classifique uma falha só pelo nome: a mesma vulnerabilidade muda de severidade conforme ambiente, acesso e dados envolvidos.

## Limites de segurança

Testes somente em código próprio ou laboratório autorizado, com dados fictícios. O GuardAI não deve ser usado para explorar sistemas de terceiros, coletar credenciais reais ou acessar dados pessoais.
