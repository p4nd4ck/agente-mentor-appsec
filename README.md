# Agente Mentor AppSec

Projeto educacional de um agente mentor para estudar segurança de aplicações, revisar código com foco defensivo e praticar a correção de vulnerabilidades em laboratório local.

> **Status:** projeto pronto para uso e execução dos testes. Evidências pessoais de estudo devem ser registradas após a execução.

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
│   └── modelo-registro.md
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
