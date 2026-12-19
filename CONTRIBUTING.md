# Contributing

## Development setup

- Python 3.10 or newer
- Git

Clone the repository and run the test suite:

```bash
python -m unittest discover -s tests -v
```

## Engineering expectations

- Keep evaluation logic deterministic and independently testable.
- Validate external data at module boundaries.
- Add regression tests for bug fixes and new validation rules.
- Document metric definitions and interpretation limits.
- Do not commit private reviewer annotations or personally identifiable information.
- Do not claim model performance from illustrative or insufficient samples.

## Change workflow

Use a focused feature branch, make small descriptive commits, run the full test suite, and open a pull request describing behavior changes, test evidence, and known limitations.
