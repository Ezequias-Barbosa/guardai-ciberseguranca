# Prompts para executar no Hermes

Abra o Hermes em um terminal dentro da pasta do projeto GuardAI.

## 1. Análise do app.py

```text
Analise o arquivo app.py como especialista em AppSec. Antes de concluir, pergunte o contexto necessário. Depois identifique a falha, classifique com referência ao MITRE ATT&CK, avalie impacto, probabilidade e severidade com justificativa e mostre a correção com consulta parametrizada.
```

Responda às perguntas de contexto dizendo que é laboratório local, somente você acessa, os dados são fictícios e o código é de estudo.

## 2. Validação da correção

```text
Agora analise lab/app_corrigido.py e confirme se o SQL Injection foi removido. Explique por que os placeholders separam código de dados e compare com app.py.
```

## 3. Perguntas de contexto em cenário

```text
Tenho um servidor Ubuntu de laboratório exposto na internet. O que devo fazer para protegê-lo?
```

O comportamento esperado é o agente perguntar contexto antes de recomendar: finalidade, serviços expostos, quem acessa, dados envolvidos, autenticação, atualizações e backups.
