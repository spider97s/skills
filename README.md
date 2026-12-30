# Skill catalog

A curated collection of reusable agent skills for everyday software engineering, architecture, testing, security, documentation, productivity, and multi-agent orchestration.

The core instructions are written in English and are designed to be independent of the underlying AI provider. They can be used by agents that can read Markdown instructions and access the relevant working context. Provider-specific discovery, tool availability, and permissions may vary.

[Português brasileiro](#catálogo-de-skills) · [Getting started](#getting-started) · [Contributing](CONTRIBUTING.md) · [License](LICENSE)

## Getting started

Clone this repository, make the checkout available to your agent, and ask it to read the selected `SKILL.md`. Specify the project, task, constraints, and expected outcome.

```sh
git clone https://github.com/spider97s/skills.git
cd skills
```

Example:

> Read `skills/engineering/to-doc/SKILL.md` in this checkout and update the project README. Verify all documented commands against the implementation.

The repository includes a relative symlink at `.agents/skills/to-doc`. An agent that supports this discovery directory may load `to-doc` by name. To check that the link works on a Unix-like system:

```sh
test -r .agents/skills/to-doc/SKILL.md
```

For other skills, use their direct paths or install the entire skill directory in the location supported by your agent. Consult that agent's documentation before configuring automatic discovery. No agent account, API key, or runtime is bundled.

## Categories

### Architecture

| Skill | Purpose |
| --- | --- |
| [delegate](skills/architecture/delegate/SKILL.md) | Decompose work and assign independently verifiable tasks. |
| [design](skills/architecture/design/SKILL.md) | Design systems, APIs, components, and architecture. |
| [orchestrate](skills/architecture/orchestrate/SKILL.md) | Coordinate multi-agent execution, reviews, and integration. |
| [plan](skills/architecture/plan/SKILL.md) | Produce scoped, dependency-aware engineering plans. |
| [spec](skills/architecture/spec/SKILL.md) | Specify requirements and testable acceptance criteria. |

### Engineering

| Skill | Purpose |
| --- | --- |
| [to-debug](skills/engineering/to-debug/SKILL.md) | Diagnose failures and verify root-cause fixes. |
| [to-doc](skills/engineering/to-doc/SKILL.md) | Create and maintain evidence-based technical documentation. |
| [to-docker](skills/engineering/to-docker/SKILL.md) | Containerize systems and optimize images and builds. |
| [to-implement](skills/engineering/to-implement/SKILL.md) | Implement changes with test-driven development. |
| [to-refactor](skills/engineering/to-refactor/SKILL.md) | Improve code structure without changing behavior. |
| [to-review](skills/engineering/to-review/SKILL.md) | Review changes for correctness, regression, and quality. |
| [to-test](skills/engineering/to-test/SKILL.md) | Design, implement, and run meaningful automated tests. |

### Productivity

| Skill | Purpose |
| --- | --- |
| [teach](skills/productivity/teach/SKILL.md) | Guide learning through adaptive sessions and practice. |
| [to-notion](skills/productivity/to-notion/SKILL.md) | Organize work and learning in Notion. |

### Quality and security

| Skill | Purpose |
| --- | --- |
| [qa](skills/quality%20%26%20security/qa/SKILL.md) | Independently validate acceptance criteria and release readiness. |
| [secure](skills/quality%20%26%20security/secure/SKILL.md) | Assess defensive security and verify remediations. |

## Skill structure

```text
skills/
└── category/
    └── skill-name/
        ├── SKILL.md
        ├── agents/
        │   └── openai.yaml
        └── assets/
            └── icon.svg
```

- `SKILL.md`: reusable instructions and discovery metadata.
- `agents/openai.yaml`: optional provider-specific interface metadata for compatible clients; required by this repository's packaging convention.
- `assets/`: supporting resources, including icons.

Skills do not grant permissions or guarantee outcomes by themselves. Review consequential actions, test generated changes, and never provide unnecessary credentials or private data.

## Contributing

Read the [contribution guidelines](CONTRIBUTING.md), [code of conduct](CODE_OF_CONDUCT.md), and [security policy](SECURITY.md). See the [changelog](CHANGELOG.md) for changes.

This project is distributed under the [Apache License 2.0](LICENSE).

---

# Catálogo de skills

Coleção de instruções reutilizáveis para agentes de engenharia de software, arquitetura, testes, segurança, documentação, produtividade e orquestração multiagente.

[English](#skill-catalog) · [Como começar](#como-começar) · [Categorias](#categorias)

## Como começar

Disponibilize o checkout ao agente, escolha uma skill no catálogo e peça que ele leia o respectivo `SKILL.md`. Informe o projeto, o objetivo e as restrições.

> Leia `skills/engineering/to-doc/SKILL.md` deste checkout e atualize o README do projeto, validando os comandos na implementação.

O checkout inclui um link simbólico relativo em `.agents/skills/to-doc`, útil para agentes que reconhecem esse diretório. Para as demais skills, use seus caminhos diretos ou siga as instruções de instalação do agente.

## Categorias

- [Arquitetura](skills/architecture/README.md)
- [Engenharia](skills/engineering/README.md)
- [Produtividade](skills/productivity/README.md)
- [Qualidade e segurança](skills/quality%20%26%20security/README.md)

As instruções centrais são agnósticas ao provedor, mas o acesso a ferramentas e a descoberta de skills dependem do agente utilizado.

Consulte [como contribuir](CONTRIBUTING.md), o [código de conduta](CODE_OF_CONDUCT.md), a [política de segurança](SECURITY.md) e a [licença](LICENSE).
