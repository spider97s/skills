# Contributing

Contributions are welcome: skill improvements, corrections, new use cases, documentation, and validator changes.

## Workflow

1. Check existing issues and the skill catalog. Discuss substantial additions or breaking changes in an issue before implementation.
2. Fork the repository (or create a topic branch if you have write access).
3. Make focused changes, respecting existing category names and directory paths.
4. Run the validation commands below and manually exercise the changed skill using a representative prompt.
5. Open a pull request against `main`, following the pull request template. Explain the behavior change, validation evidence, and known limitations.

Avoid including private conversations, credentials, customer data, or proprietary material. Use synthetic or properly licensed examples and assets.

## Skill conventions

- Place each skill under `skills/<category>/<skill-name>/`.
- Use a unique lowercase, hyphen-separated name that matches its directory.
- Provide a YAML frontmatter block in `SKILL.md` with a meaningful `name` and `description`.
- Write core instructions in English. Preserve bilingual catalog documentation when applicable.
- Specify when the skill should be used, required inputs, expected outputs, verification steps, limitations, and authorization boundaries.
- Do not assume a particular provider's capabilities in core instructions.
- Include valid `agents/openai.yaml` interface metadata and referenced icons following the existing packaging convention.
- Update affected category and root catalogs and the changelog when appropriate.
- Keep unrelated changes out of the same pull request.

## Validate locally

Python 3.12 is used in CI. From the repository root:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-ci.txt
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python scripts/validate_catalog.py
```

These checks validate repository structure and metadata, not an AI agent's actual behavior. Include a brief manual verification report for changed skills; never claim tests or agent runs that were not performed.

## Review and licensing

Maintainers may request changes before merging. Follow the [code of conduct](CODE_OF_CONDUCT.md) and use the [security policy](SECURITY.md) for confidential security reports.

By knowingly submitting an original contribution for inclusion, you agree to license your contribution under the project's [Apache License 2.0](LICENSE), subject to its terms. Ensure that you have permission to contribute any third-party material and preserve required notices.
