from pathlib import Path
from .models import ScanResult
from .langs import compose_lang, docker_lang, js_lang, python_lang, shell_lang

PARSERS = (python_lang, js_lang, shell_lang, docker_lang, compose_lang)
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", "dist", "build"}


def scan_path(root: str) -> ScanResult:
    base = Path(root)
    result = ScanResult()
    if not base.exists():
        raise FileNotFoundError(str(base))
    files = [base] if base.is_file() else sorted(p for p in base.rglob("*") if p.is_file())
    for path in files:
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        rel = str(path.relative_to(base)) if base.is_dir() else path.name
        for parser in PARSERS:
            for ref in parser.parse(str(path), text):
                ref.source = rel
                result.refs.append(ref)
    return result
