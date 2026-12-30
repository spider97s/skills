# Skills de engenharia

[English](#engineering-skills)

Use estas skills para documentar projetos, revisar código, investigar falhas, implementar mudanças, refatorar, conteinerizar e trabalhar com testes automatizados.

## Como usar

Com o checkout disponível na sessão, escolha uma skill no catálogo e peça ao agente que leia o `SKILL.md` correspondente. Os caminhos nos exemplos partem da raiz deste repositório. Indique também o projeto e o escopo da tarefa.

> Leia `skills/engineering/to-review/SKILL.md` deste checkout e revise o diff local com foco em regressões. Para cada achado, indique onde ocorre e em que cenário se manifesta.

## Catálogo

### Documentação técnica

- [`to-doc`](to-doc/SKILL.md) — Cria, revisa e atualiza READMEs e guias técnicos. Confere instruções de instalação, execução e configuração nos arquivos do projeto e valida caminhos e exemplos. Indique o documento e se deseja edição ou revisão.

### Revisão de código

- [`to-review`](to-review/SKILL.md) — Avalia correção, regressões, contratos e qualidade dos testes. Apresenta achados priorizados com localização, evidência e sugestões de correção. Indique o objetivo da mudança e o diff, commit, pull request ou módulo a revisar. Para comparações, informe a base e a revisão alvo, se disponíveis.

### Conteinerização

- [`to-docker`](to-docker/SKILL.md) — Cria, revisa e otimiza Dockerfiles, imagens, builds e Docker Compose com validação de execução. Informe a aplicação, arquitetura alvo e restrições.

### Diagnóstico, implementação e testes

- [`to-debug`](to-debug/SKILL.md) — Reproduz falhas, investiga a causa raiz e verifica a correção quando autorizada. Informe o comportamento esperado e observado, o ambiente, os passos de reprodução e as evidências disponíveis.
- [`to-implement`](to-implement/SKILL.md) — Implementa funcionalidades, correções e mudanças técnicas com desenvolvimento orientado por testes (TDD), seguindo as convenções e os contratos do projeto. Forneça os requisitos, os critérios de aceitação e as restrições.
- [`to-refactor`](to-refactor/SKILL.md) — Melhora a estrutura em etapas verificáveis, preservando o comportamento observável e os contratos públicos. Indique o trecho de código, o problema estrutural e o comportamento a preservar.
- [`to-test`](to-test/SKILL.md) — Planeja, implementa, revisa e executa testes automatizados. Busca pelo menos 97% de cobertura de linhas ou instruções e 97% de cobertura de ramificações, medidas separadamente no código em escopo quando a ferramenta oferecer suporte. Também busca automatizar, executar e aprovar pelo menos 97% dos cenários aplicáveis identificados, com cobertura de todos os cenários críticos. Indique o comportamento a testar e o escopo da suíte. [Guia da skill](to-test/README.md)

[Voltar ao README do repositório](../../README.md)

# Engineering skills

[Português brasileiro](#skills-de-engenharia)

Use these skills to document projects, review code, investigate failures, implement changes, refactor, containerize, and work with automated tests.

## How to use

With the checkout available in the session, choose a skill from the catalog and ask the agent to read its `SKILL.md`. The paths in the examples start at this repository’s root. Also specify the project and task scope.

> Read `skills/engineering/to-review/SKILL.md` in this checkout and review the local diff for regressions. For each finding, identify where it occurs and under what conditions it appears.

## Catalog

### Technical documentation

- [`to-doc`](to-doc/SKILL.md) — Creates, reviews, and updates READMEs and technical guides. Checks installation, execution, and configuration instructions against project files and validates paths and examples. Specify the document and whether you want an edit or a review.

### Code review

- [`to-review`](to-review/SKILL.md) — Evaluates correctness, regressions, contracts, and test quality. Reports prioritized findings with locations, evidence, and suggested fixes. Specify the purpose of the change and the diff, commit, pull request, or module to review. For comparisons, provide the base and target revisions if available.

### Containerization

- [`to-docker`](to-docker/SKILL.md) — Creates, reviews, and optimizes Dockerfiles, images, builds, and Docker Compose with runtime validation. Specify the application, target architecture, and constraints.

### Debugging, implementation, and testing

- [`to-debug`](to-debug/SKILL.md) — Reproduces failures, investigates root causes, and verifies fixes when authorized. Provide the expected and observed behavior, environment, reproduction steps, and available evidence.
- [`to-implement`](to-implement/SKILL.md) — Implements features, fixes, and technical changes using test-driven development (TDD) while following the project’s conventions and contracts. Provide requirements, acceptance criteria, and constraints.
- [`to-refactor`](to-refactor/SKILL.md) — Improves structure in verifiable steps while preserving observable behavior and public contracts. Identify the code, the structural problem, and the behavior to preserve.
- [`to-test`](to-test/SKILL.md) — Plans, implements, reviews, and runs automated tests. Targets at least 97% line or statement coverage and 97% branch coverage, measured separately for in-scope code where tooling supports them. It also targets at least 97% of identified applicable scenarios automated, executed, and passing, with coverage of all critical scenarios. Specify the behavior to test and the scope of the suite. [Skill guide](to-test/README.md#to-test-in-english)

[Back to the repository README](../../README.md#skill-catalog)
