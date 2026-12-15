# Fedya Workspace

Personal development workspace for Fedya.

## Quick start

This repository is configured for GitHub Codespaces and local VS Code development.

### Run locally

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m app.main
```

### Codespaces

Open **Code → Codespaces → Create codespace on main**. The Dev Container installs the Python dependencies automatically.

## Project layout

- `app/` — application code
- `tests/` — automated tests
- `.devcontainer/` — development container configuration
- `.github/workflows/` — CI checks

## Safety

Never commit API keys, passwords, tokens, private keys, or personal data. Use GitHub Actions secrets for CI credentials.

## Environments

The repository is prepared for `development` and `production` GitHub Actions environments. Create those under **Settings → Environments** when needed; this connector cannot create repository environments or Codespaces directly.
