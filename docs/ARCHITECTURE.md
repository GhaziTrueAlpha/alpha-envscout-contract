# EnvScout Architecture

EnvScout keeps each language parser in its own module under `envscout/langs/`. Every parser returns a list of `EnvRef` records, and `scanner.scan_path` normalizes relative source paths before rendering.

## Extension points
- Add a new parser by implementing `parse(path, text) -> list[EnvRef]`.
- Register it in `PARSERS` inside `envscout/scanner.py`.
- Add lint rules in `envscout/lints.py` so both text and JSON reports include them.
