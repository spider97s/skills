# Security policy

## Supported versions

Security fixes are considered for the latest release and the current `main` branch. Older releases may not receive backports. Upgrade when a fix is available.

## Reporting a vulnerability

If you discover a potential vulnerability in this repository, including unsafe skill instructions, secret exposure, dependency risks, or insecure workflows, do not post exploit details, credentials, or affected private data in a public issue.

Use GitHub's private vulnerability reporting feature on the repository's Security page when enabled:

[Report a vulnerability privately](https://github.com/spider97s/skills/security/advisories/new)

Include the affected skill or file, revision, conditions required, reproducible steps using synthetic data, potential impact, and a suggested mitigation if available. Redact secrets and personal information.

If private reporting is unavailable, create an issue requesting a private contact method without disclosing technical vulnerability details.

The maintainer will review reports on a best-effort basis, assess impact, coordinate remediation, and communicate disclosure when appropriate. No response-time guarantee is implied.

## Safe use

Skills are agent instructions, not a security sandbox. Restrict agent permissions, review consequential actions, validate outputs independently, and keep sensitive credentials out of prompts and repository history. Test only systems you own or are authorized to assess.
