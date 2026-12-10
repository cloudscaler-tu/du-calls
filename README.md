# du-calls

DU calls pipeline: a public practice repo for the CloudScaler team. DU is a made-up client. Synthetic data only.

    python3 -m venv .venv
    .venv/bin/pip install -e ".[dev]"
    .venv/bin/pytest

## Branches
- `main`: production. Changes arrive only through a pull request from a release branch.
- `release/<yyyy-mm-dd>-<name>`: what goes to test next. Ticket pull requests merge here.
- `feature/<KEY>-<n>-<name>`, `bugfix/...`, `hotfix/...`: one per ticket.

Commit messages start with the ticket key: `DU-405: Add call scope check`.
New features and interfaces get a design plan in `specs/` (see `specs/README.md`).
