# Registro de execução

- Data: 09/12/2026
- Tema: SQL Injection e consultas parametrizadas
- Ambiente: Windows PowerShell, Python 3.15.3
- Laboratório: banco SQLite em memória, somente com dados fictícios

## Laboratório

Comando executado:

```powershell
py examples/sql_injection/lab.py
```

Resultado observado:

```text
Laboratório local com dados fictícios
Entrada de teste: ' OR '1'='1
Consulta vulnerável retornou: 3 registro(s)
Consulta parametrizada retornou: 0 registro(s)
Busca legítima parametrizada retornou: 1 registro(s)
```

## Testes automatizados

Comando executado:

```powershell
py -m unittest discover -s tests -v
```

Resultado observado: 4 testes executados e aprovados (`OK`).

## Aprendizado

A concatenação da entrada do usuário na consulta permitiu alterar a lógica do SQL e expor todos os registros fictícios. A consulta parametrizada tratou a entrada como dado, bloqueou a injeção e preservou a busca legítima.

## Próximo estudo

Aplicar o mesmo raciocínio de separação entre código e dados em outros contextos, como validação de entrada, codificação de saída e autorização no servidor.
