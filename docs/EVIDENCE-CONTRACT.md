# Evidence Contract

The kit validates JSON Lines shape. Projects may define their own event and
data fields; the following core fields are required:

| Field | Rule |
|---|---|
| `schema` | Must exactly equal the schema configured in the gate file |
| `timestamp` | ISO-8601 UTC ending in `Z`, with optional fractional seconds |
| `runId` | Present and non-empty string |
| `outcome` | Present and non-empty string |

Rows must be JSON objects, one per line. Blank lines ignored. Invalid JSON is a
violation. Empty files are rejected.

## Claim discipline

- A passing shape check is not evidence that a test ran.
- A redaction scan with zero generic findings is not proof of anonymity.
- Emulator/mock passes must not be described as live tests.
- Use explicit tags such as `[PASS]`, `[NOT RUN]`, `[SKIP]`, `[UNVERIFIED]`.
- Keep private evidence, raw logs, private literal files, and real identifiers out of Git.
