# Qualidade e segurança

[English](#quality-and-security)

Use este guia para escolher entre escrever testes automatizados e revisar alterações com foco em regressões e segurança defensiva. As duas skills ficam na categoria de engenharia.

| Skill | Quando usar | O que fornecer |
| --- | --- | --- |
| [`to-test`](../engineering/to-test/SKILL.md) | Planejar, implementar ou verificar testes de regressão, contratos, autenticação, autorização e integridade dos dados. | Comportamento esperado, cenários críticos, escopo e comando de execução da suíte. Use dados sintéticos e um ambiente de teste autorizado. |
| [`to-review`](../engineering/to-review/SKILL.md) | Revisar um diff em busca de regressões, falhas de contrato e riscos envolvendo permissões, entradas não confiáveis ou exposição de dados. | Objetivo da mudança, diff e revisões base e alvo quando disponíveis. Peça achados priorizados com localização e evidência. |

> Leia `skills/engineering/to-test/SKILL.md` a partir da raiz do checkout e teste se a API permite acesso ao proprietário do recurso e recusa acesso a outro usuário. Use dados sintéticos e registre quais cenários passaram.

[Guia de to-test](../engineering/to-test/README.md) · [Voltar ao catálogo](../../README.md#catálogo-de-skills)

# Quality and security

[Português brasileiro](#qualidade-e-segurança)

Use this guide to choose between writing automated tests and reviewing changes for regressions and defensive security risks. Both skills live in the engineering category.

| Skill | When to use it | What to provide |
| --- | --- | --- |
| [`to-test`](../engineering/to-test/SKILL.md) | Plan, implement, or verify tests for regressions, contracts, authentication, authorization, and data integrity. | Expected behavior, critical scenarios, scope, and the command to run the suite. Use synthetic data and an authorized test environment. |
| [`to-review`](../engineering/to-review/SKILL.md) | Review a diff for regressions, contract violations, and risks involving permissions, untrusted input, or data exposure. | The purpose of the change, the diff, and the base and target revisions when available. Ask for prioritized findings with locations and evidence. |

> Read `skills/engineering/to-test/SKILL.md` from the checkout root and test that the API allows the resource owner to access it and denies access to another user. Use synthetic data and record which scenarios passed.

[to-test guide](../engineering/to-test/README.md#to-test-in-english) · [Back to the catalog](../../README.md#skill-catalog)
