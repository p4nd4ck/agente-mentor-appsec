# Práticas DevSecOps

## No desenvolvimento

- revisar requisitos de segurança antes de codificar;
- usar consultas parametrizadas e codificação de saída;
- evitar segredos no repositório;
- escrever testes para correções de segurança.

## Na integração contínua

- executar testes automatizados;
- verificar dependências vulneráveis;
- analisar código estaticamente;
- bloquear segredos detectados;
- gerar artefatos reproduzíveis.

## Na operação

- centralizar logs sem registrar senhas ou tokens;
- monitorar erros de autenticação e padrões anormais;
- manter plano de resposta a incidentes;
- testar backup e restauração;
- revisar acessos periodicamente.

## Registro do projeto

Execução registrada em 09/12/2026:

- Testes executados: laboratório local de SQL Injection e 4 testes automatizados com `unittest`, todos aprovados.
- Ferramentas utilizadas: Windows PowerShell e Python 3.15.3.
- Achados: a consulta montada por concatenação retornou todos os registros fictícios diante da entrada de teste.
- Correções: a consulta parametrizada bloqueou a entrada maliciosa e manteve a busca legítima funcionando.
- Pendências: nenhuma para o laboratório; novos temas podem ser adicionados em estudos futuros.
