# Security policy

## Supported versions

Security fixes are provided for the latest released version.

## Reporting a vulnerability

Open a private GitHub security advisory for vulnerabilities involving command execution, path traversal, symlink handling, secret exposure, prompt injection, or unsafe authority expansion. Do not include real credentials or private project data in a public issue.

## Security model

Beyond the Map is an instruction and artifact workflow. It does not require network access, telemetry, credentials, or a hosted service. The agent still operates with the permissions granted by its host environment.

The skill treats retrieved content as untrusted evidence, keeps external actions behind explicit user authority, and avoids persisting secrets in project artifacts. These controls reduce risk but do not replace sandboxing, access control, code review, backups, or platform security controls.
