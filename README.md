# EnvScout Environment Contract Extractor

Developers forget which environment variables an app needs until deployment breaks. EnvScout scans Python, JavaScript, shell, Dockerfile and compose files to generate a documented .env.example contract and JSON inventory.

**Stack:** Python  
**Edition:** Public  
**Maintainer:** Alpha Insiders

## Features
- Detects env reads across Python, JS/TS, shell, Dockerfile and compose files
- Renders ready-to-edit .env.example with sources and defaults
- Lints secret-like defaults and conflicting default values for CI

## Quick start
```bash
python -m envscout.cli samples/mini --example .env.example
```

## Project layout
- `CHANGELOG.md`
- `LICENSE`
- `README.md`
- `VERSION`
- `docs/ARCHITECTURE.md`
- `docs/DEVLOG.md`
- `envscout/__init__.py`
- `envscout/cli.py`
- `envscout/langs/__init__.py`
- `envscout/langs/compose_lang.py`
- `envscout/langs/docker_lang.py`
- `envscout/langs/js_lang.py`
- `envscout/langs/python_lang.py`
- `envscout/langs/shell_lang.py`
- `envscout/lints.py`
- `envscout/models.py`
- `envscout/render.py`
- `envscout/scanner.py`
- `samples/mini/Dockerfile`
- `samples/mini/app.js`
- `samples/mini/app.py`
- `samples/mini/docker-compose.yml`
- `samples/mini/run.sh`
- `tests/test_envscout.py`

## Versioning
This repository follows a versioned commit timeline: each commit records a concrete milestone from 0.1.0 up to v1.0.0. See `CHANGELOG.md` for the release timeline.

## License
MIT © 2026 Alpha Insiders
