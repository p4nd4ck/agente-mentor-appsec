# Agente Mentor AppSec

Projeto educacional de um agente mentor para estudar segurança de aplicações, revisar código com foco defensivo e praticar a correção de vulnerabilidades em laboratório local.

> **Status:** laboratório e testes executados em 09/12/2026. Veja o registro em [`evidencias/registro-execucao.md`](evidencias/registro-execucao.md).

## O que o projeto oferece

- instruções para um agente mentor de AppSec;
- skill de análise de vulnerabilidades;
- base de conhecimento introdutória;
- modelos de prompts para estudo e revisão;
- laboratório local de SQL Injection com SQLite em memória;
- comparação entre consulta vulnerável e consulta parametrizada;
- testes automatizados com `unittest`.

## Como usar o agente

Abra esta pasta em uma ferramenta de agente compatível com arquivos de instruções do projeto. O arquivo [`AGENTS.md`](AGENTS.md) define o papel do mentor, seus limites e o fluxo de análise.

Exemplos de pedidos:

- “Explique SQL Injection para um iniciante e depois me faça uma pergunta de revisão.”
- “Revise este trecho de código e aponte riscos de autenticação.”
- “Monte um plano de estudos de AppSec para quatro semanas.”
- “Analise esta vulnerabilidade: impacto, causa, correção e teste de validação.”

## Executar o laboratório

Requer Python 3.10 ou superior, sem dependências externas:

```bash
python3 examples/sql_injection/lab.py
```

O laboratório usa somente um banco SQLite em memória e dados fictícios.

## Executar os testes

```bash
python3 -m unittest discover -s tests -v
```

## Resultado validado

Na execução registrada em 09/12/2026, no Windows com Python 3.15.3:

- a consulta vulnerável retornou 3 registros para a entrada de teste;
- a consulta parametrizada retornou 0 registros para a entrada maliciosa;
- a busca legítima parametrizada retornou 1 registro;
- os 4 testes automatizados foram aprovados.

## Estrutura

```text
.
├── AGENTS.md
├── docs/
│   ├── 01-como-usar.md
│   ├── 02-modelos-de-prompt.md
│   └── 03-devsecops.md
├── evidencias/
│   ├── README.md
│   ├── modelo-registro.md
│   └── registro-execucao.md
├── examples/
│   └── sql_injection/
│       ├── __init__.py
│       └── lab.py
├── knowledge/
│   └── fundamentos-appsec.md
├── skills/
│   └── analise-vulnerabilidades/
│       └── SKILL.md
├── tests/
│   └── test_sql_injection.py
├── SECURITY.md
└── README.md
```

## Autor

Vitor Emanuel de Souza

## Licença

MIT. Veja [`LICENSE`](LICENSE).
