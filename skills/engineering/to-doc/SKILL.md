---
name: to-doc
description: Create, review, and update README.md files and technical documentation for software projects based on their source code. Use for requests such as "document this project," "improve the README," "update the docs for this PR," or "write an installation, API, architecture, testing, or CI/CD guide."
---

# Document a software project

Write for someone opening the project for the first time. Use the requested language, preserve the existing document's language when updating it, and default to Brazilian Portuguese for new documents. Preserve identifiers, commands, and error messages in their original form.

## Define the scope

- Identify the audience, the task they need to complete, and the relevant module. In multi-package projects, distinguish commands run from the root from those run within a package.
- For review-only requests, report inconsistencies with the file, evidence, and suggested correction. For creation or updates, edit the documents directly when access is available. If given only excerpts, deliver ready-to-use Markdown based on what can be confirmed. If all source material is missing, ask for the project or essential files.
- Read local instructions, existing documents, and pending changes. Preserve the user's work, inbound links, notices, and useful sections. Update only the requested scope. For generated documentation, locate and edit the appropriate source.
- For specific changes, trace the diff to affected examples, parameters, and guides. Avoid unrelated reformatting.

## Verify behavior

Cross-check each instruction against the current implementation. Use the files available in the project.

| Information | Where to verify |
| --- | --- |
| Prerequisites and installation | Manifests, version constraints, lockfiles, wrappers, and build scripts |
| Execution and configuration | Entry point, environment example, defaults, profiles, Compose, migrations |
| API | Route registration, prefixes, controllers, validation, permissions, error handling, and tests |
| Testing and delivery | Local commands, fixtures, test services, workflow triggers and steps |

Distinguish minimum versions from tested versions, published ports from internal ports, and artifact publication from deployment. If sources disagree, verify which configuration applies to the described scenario. Report unresolved conflicts to the user. Do not claim a license, coverage, support, execution results, or planned features without evidence.

## Write for the reader

For a README, start with the name, the problem solved, and a concrete usage example. Prioritize the shortest path to a first observable result. Adapt the sequence to the project and omit empty sections.

1. State the prerequisites for the recommended option and the starting directory. Separate alternatives such as local and Docker execution.
2. Show environment preparation, dependencies, services, data initialization, and execution in order, as needed. Use fenced blocks with language identifiers and no shell prompts. Identify commands that require a separate terminal.
3. Show how to verify success through output, a screen, a request, or an import. For a library, include a minimal example. For a CLI, explain arguments and results.
4. Describe how to run tests in isolation. Include how to stop services while preserving data when relevant.
5. Link existing guides using relative paths. Add separate guides only when justified by the scope. Avoid duplicating extensive reference material in the README.

For technical documentation, choose the format that fits the request.

- **API** — Organize by workflow. Include the method, full path, authentication, parameters, body, response, and confirmed errors. Use consistent examples across steps and explain how to obtain IDs and tokens. Link to the generated specification when available.
- **Architecture** — Follow a real operation through components, cite relevant paths, and explain responsibilities and persistent effects. Use Mermaid if branches or interactions benefit from a diagram.
- **Configuration** — List the name, purpose, whether it is required, and safe defaults by environment. Use fictional values and variable references. Never copy secrets, personal data, or content from private environment files.
- **Testing and CI/CD** — Explain what each command checks, required services, triggers, and resulting outputs. Separate automated steps from manual actions.
- **Troubleshooting** — Connect an observed symptom to a diagnostic check and a safe correction. Avoid recommending volume deletion as routine maintenance.

## Validate and deliver

Review the getting-started path as someone starting from a clean installation. Check relative paths, anchors, names, order, example syntax, and consistency across documents. Review commands before running safe, available local checks. Avoid modifying real data, publishing artifacts, or performing destructive operations to validate documentation.

Review the final diff. Remove generic instructions, template placeholders, and unsupported claims. Deliver the documents and summarize what changed, which checks were performed, and what remains untested. Distinguish verification by inspection from successful execution.
