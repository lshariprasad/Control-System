# Contributing

Thanks for helping improve these Control Systems laboratory examples.

## Before submitting

- Keep each experiment in its existing directory unless a separate migration is discussed.
- Preserve original experiment files; retire old material with a supersession note rather than removing it.
- State the Scilab version and any CACSD/Xcos dependency used for a change.
- Include input assumptions and reproducible steps for numerical outputs.
- Do not describe an experiment as validated unless it has been executed and checked.
- Never commit credentials, personal data or machine-specific absolute paths.

## Validation

Run the repository checks from the repository root:

```bash
python -m unittest discover -s tests -v
python scripts/check_repository.py
```

These checks validate repository structure and local Markdown links. They do not run Scilab or certify numerical results.
