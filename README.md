# CodeForge AI — PR Repair Test Repository

A deliberately small Python repository containing one intentional bug.
It is designed to test the CodeForge AI repair-proposal and GitHub PR workflow.

## Setup

Python 3.10+

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

python -m pip install -r requirements.txt
```

## Baseline test

```bash
pytest -q
```

The baseline is expected to fail because `src/shop/pricing.py` contains an
intentional percentage-discount calculation bug.

## Suggested CodeForge AI task

> Fix the percentage discount calculation in `src/shop/pricing.py`.
> The function should apply a percentage discount to the original price,
> preserve the existing validation behavior, and pass the existing pytest
> suite. Do not weaken or delete tests.

Test command: `pytest -q`

## Expected behavior

- `apply_discount(100.00, 10)` returns `90.00`.
- `apply_discount(80.00, 25)` returns `60.00`.
- `apply_discount(49.99, 0)` returns `49.99`.
- Invalid prices and discount percentages raise `ValueError`.

Only the calculation contains the intentional defect. The tests are not
intentionally broken.
