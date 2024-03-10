# EnvScout Environment Contract Extractor

> Developers forget which environment variables an app needs until deployment breaks. EnvScout scans Python, JavaScript, shell, Dockerfile and compose files to generate a documented .env.example contract and JSON inventory.

**Stack:** Python

**Status:** v0.12.0 development checkpoint (2024-03-10)

## Recent checkpoints
- v0.7.0 (2021-12-06): add shell parameter expansion scanner with default capture
- v0.8.0 (2021-12-14): document add Dockerfile ENV and ARG instruction scanner implementation notes in DEVLOG
- v0.9.0 (2022-04-20): add Dockerfile ENV and ARG instruction scanner
- v0.10.0 (2022-04-22): record add compose environment block parser for list and map forms implementation notes in DEVLOG
- v0.11.0 (2024-03-01): add compose environment block parser for list and map forms
- v0.12.0 (2024-03-10): document add secret-default and conflicting-default lint checks implementation notes in DEVLOG

## Next milestone
- v0.13.0: add secret-default and conflicting-default lint checks
