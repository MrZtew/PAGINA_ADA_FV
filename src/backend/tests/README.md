# Tests

- Cross-app contract tests against public interfaces (HTTP, MQTT payloads) live here.
- Unit tests live inside each app as `tests/`.
- Fixtures use synthetic data only: never real telemetry, credentials or personal data.
- Cover retries, duplicates, out-of-order timestamps, invalid payloads and boundaries: a happy path alone is not evidence.
