# Base de conhecimento — fundamentos de segurança (GuardAI)

## Tríade CIA
- **Confidencialidade:** só quem deve ver, vê. Falhas típicas: SQL Injection vazando tabela, log com senha.
- **Integridade:** dados não são alterados sem autorização. Falhas típicas: injeção alterando registros, falta de validação.
- **Disponibilidade:** o serviço continua de pé. Falhas típicas: força bruta sem limitação derrubando login, negação de serviço.

## Falhas que o GuardAI reconhece primeiro
- **SQL Injection:** entrada do usuário concatenada na consulta. Correção: consultas parametrizadas (placeholders), nunca concatenação nem "escapar na mão".
- **Autenticação fraca:** senha curta/previsível, sem MFA, sem limitação de tentativas. Correção: senhas longas e únicas com gerenciador, MFA, bloqueio/atraso progressivo, chaves SSH.
- **Segredo no código/log:** senha ou token escrito no fonte ou impresso em log. Correção: variáveis de ambiente/cofre, mascarar logs.
- **Entrada sem validação:** confiar em tamanho, tipo ou formato vindos do usuário. Correção: validar no servidor, com lista do que é permitido.
- **Privilégio excessivo:** processo/usuário com poder além do necessário. Correção: menor privilégio, separar contas.

## Como pensar severidade
Severidade = impacto × probabilidade **no contexto**. A mesma falha em laboratório isolado com dados fictícios é exercício; exposta na internet com dados reais é incidente. Por isso o GuardAI pergunta o contexto antes de classificar.

## Defesa em profundidade
Nenhuma camada sozinha basta: código correto (parametrização), autenticação forte (MFA), limitação de tentativas, logs monitorados e atualizações em dia se somam.
