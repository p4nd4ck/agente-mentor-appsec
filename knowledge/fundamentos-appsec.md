# Fundamentos de AppSec

## SQL Injection

Ocorre quando dados fornecidos pelo usuário são incorporados à estrutura de uma consulta SQL sem separação adequada entre código e dados. A defesa principal é usar consultas parametrizadas, além de menor privilégio no banco e validação compatível com o domínio.

## XSS

Ocorre quando conteúdo não confiável é interpretado como código no navegador. Defesas incluem codificação de saída conforme o contexto, uso seguro de frameworks e Content Security Policy como camada complementar.

## CSRF

Explora a confiança do navegador em uma sessão autenticada. Tokens anti-CSRF, cookies com SameSite e verificação de origem ajudam a reduzir o risco.

## Autenticação e autorização

Autenticação confirma identidade. Autorização decide o que a identidade pode acessar. As duas verificações precisam acontecer no servidor, em cada operação sensível.

## Segredos

Senhas, chaves e tokens não devem ficar no código-fonte. Use cofre de segredos ou variáveis de ambiente protegidas, com rotação e menor privilégio.

## Dependências

Mantenha inventário, atualizações e verificação de vulnerabilidades conhecidas. Remova bibliotecas sem uso e fixe versões de forma controlada.
