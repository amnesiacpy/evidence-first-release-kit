# Evidence-First Release Kit

**Local-first quality gates for public-safe research releases.**  
Version 0.1.0 · MIT License · [@amnesiacpy](https://github.com/amnesiacpy)

This small, dependency-free toolkit distills the QC patterns used across the
[AEGIS‑7](https://github.com/amnesiacpy/ta1-aegis7-paper-lab),
[Egress Integrity Lab](https://github.com/amnesiacpy/egress-integrity-lab), and
earlier evidence-first repositories into reusable local tooling.

> Nothing is posted, committed, deleted or uploaded by this tool. It reads
> local files and prints findings. Secret **values are never printed**.

## Features

- **Redaction scan:** flags literal Windows user-profile paths, non-noreply email
  addresses, common GitHub/AWS token forms, private-key headers, and optional
  operator-supplied private literals.
- **Evidence schema check:** validates JSON Lines records for schema name,
  required fields, UTC timestamp shape, and non-empty rows. It can validate
  examples for any project by configuring the schema string.
- **Release gate CLI:** checks required files, forbidden paths, redaction,
  private literals, and evidence examples; returns non-zero on any failure.
- **Zero dependencies:** Python 3.10+ standard library only.

## Install and run

```bash
git clone https://github.com/amnesiacpy/evidence-first-release-kit.git
cd evidence-first-release-kit
python -m unittest discover -s tests -v

# Validate the included placeholder-only example.
python -m evidence_release_kit --root . --config examples/gate.example.json
```

For your own repo, copy `examples/gate.example.json`, set `required_files`,
`forbidden_paths`, `evidence_examples`, `schema`, then:

```bash
python -m evidence_release_kit --root C:\path\to\repo --config gate.private.json
```

Optional private literals: create a newline-delimited file **outside Git**
(one literal per line; `#` comments ignored) and pass
`--private-patterns`. Never commit that file. Findings show only `path:line rule`,
not the matched text.

## Detector and evidence contract

Redaction detectors are intentionally conservative backstops, not proof of
anonymity. Manual review remains required; generic detectors can miss personal
context and can flag benign text. Email allowlisting is configurable. Skipped
directories include `.git`, `secrets`, `evidence`, virtualenvs and caches.

Evidence validation checks shape, not truth. A passing evidence file means rows
are well-formed, not that claims are honest or runtime execution occurred.
See [`docs/EVIDENCE-CONTRACT.md`](docs/EVIDENCE-CONTRACT.md) and
[`SECURITY.md`](SECURITY.md).

## Origin

The patterns were generalized from our own MIT/public-safe repositories. This
is a new clean implementation, not a copy of any third-party paid product.
No telemetry, network calls or code execution are performed by the gate.

## License

MIT. See [LICENSE](LICENSE).
