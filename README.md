# EnvScout Environment Contract Extractor

> Developers forget which environment variables an app needs until deployment breaks. EnvScout scans Python, JavaScript, shell, Dockerfile and compose files to generate a documented .env.example contract and JSON inventory.

**Stack:** Python

**Status:** v0.10.0 development checkpoint (2022-04-22)

## Recent checkpoints
- v0.5.0 (2021-05-26): add JavaScript process.env and import.meta.env parser
- v0.6.0 (2021-06-02): prepare add shell parameter expansion scanner with default capture implementation notes in DEVLOG
- v0.7.0 (2021-12-06): add shell parameter expansion scanner with default capture
- v0.8.0 (2021-12-14): document add Dockerfile ENV and ARG instruction scanner implementation notes in DEVLOG
- v0.9.0 (2022-04-20): add Dockerfile ENV and ARG instruction scanner
- v0.10.0 (2022-04-22): record add compose environment block parser for list and map forms implementation notes in DEVLOG

## Next milestone
- v0.11.0: add compose environment block parser for list and map forms
