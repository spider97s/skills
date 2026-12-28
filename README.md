# Catálogo de skills

[English](#skill-catalog) · [Como começar](#como-começar) · [Categorias](#categorias)

Instruções reutilizáveis para agentes de engenharia, organização do trabalho e aprendizagem.

## Como começar

Com o checkout disponível ao agente, escolha uma skill e peça que ele leia o `SKILL.md` a partir da raiz deste repositório. Informe o projeto ou material e o escopo da tarefa.

> Leia `skills/engineering/to-doc/SKILL.md` deste checkout e atualize o README do projeto, conferindo os comandos descritos na implementação.

O checkout já inclui um link local para [`to-doc`](skills/engineering/to-doc/SKILL.md) em `.agents/skills/to-doc`. Se o agente carregar skills desse diretório, você pode acionar `$to-doc` pelo nome. Para conferir o acesso ao arquivo, rode na raiz do repositório.

```sh
test -r .agents/skills/to-doc/SKILL.md
```

O comando termina com código 0 quando o arquivo está legível. Para as demais skills, use os caminhos do catálogo.

## Categorias

- [Engenharia](skills/engineering/README.md) — Documentação, revisão, diagnóstico, implementação, refatoração e testes.
- [Produtividade](skills/productivity/README.md) — Aprendizagem guiada e organização no Notion.
- [Qualidade e segurança](skills/quality%20%26%20security/README.md#qualidade-e-segurança) — Testes automatizados e revisão defensiva com `to-test` e `to-review`.
- [Arquitetura](skills/architecture/README.md) — Documentação de fluxos e refatoração com preservação de comportamento.

Cada skill distribuída contém suas instruções, um manifesto de interface e um ícone.

# Skill catalog

[Português brasileiro](#catálogo-de-skills) · [Getting started](#getting-started) · [Categories](#categories)

Reusable instructions for agents working on engineering, organization, and learning.

## Getting started

With the checkout available to the agent, choose a skill and ask the agent to read its `SKILL.md` from this repository’s root. Specify the project or material and the task scope.

> Read `skills/engineering/to-doc/SKILL.md` in this checkout and update the project README, checking the documented commands against the implementation.

The checkout includes a local link to [`to-doc`](skills/engineering/to-doc/SKILL.md) at `.agents/skills/to-doc`. If your agent loads skills from that directory, you can invoke `$to-doc` by name. To check file access, run from the repository root.

```sh
test -r .agents/skills/to-doc/SKILL.md
```

The command exits with status 0 when the file is readable. For the other skills, use the paths in the catalog.

## Categories

- [Engineering](skills/engineering/README.md#engineering-skills) — Documentation, review, debugging, implementation, refactoring, and testing.
- [Productivity](skills/productivity/README.md#productivity-skills) — Guided learning and organization in Notion.
- [Quality and security](skills/quality%20%26%20security/README.md#quality-and-security) — Automated testing and defensive review with `to-test` and `to-review`.
- [Architecture](skills/architecture/README.md#architecture) — Workflow documentation and behavior-preserving refactoring.

Each distributed skill includes instructions, an interface manifest, and an icon.
