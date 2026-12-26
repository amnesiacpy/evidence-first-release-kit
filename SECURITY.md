# Security Policy

Report vulnerabilities privately at:
<https://github.com/amnesiacpy/evidence-first-release-kit/security/advisories/new>

Do not attach real private literals, tokens, private evidence files, raw logs,
or workstation details. Provide a synthetic reproduction.

## Limits

- Redaction regexes are defense-in-depth, not exhaustive DLP.
- The tool never prints matched values, but command lines, shell history,
  config paths, exit behavior, or future modifications could reveal metadata.
- Private pattern files and evidence are sensitive. Store outside the target
  repository and never commit them.
- Evidence validation confirms structure, not truth or runtime coverage.
- The gate is read-only; it does not replace tests, code review, legal review,
  dependency review, or manual public-safety review.
