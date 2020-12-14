import re
from ..models import EnvRef

PY_ENV = re.compile(
    r"(?:os\.environ(?:\.get)?|os\.getenv)\s*(?:\[|\(|\.get\()\s*['\"]([A-Za-z_][A-Za-z0-9_]*)['\"](?:\s*,\s*['\"]([^'\"]*)['\"])?"
)


def parse(path: str, text: str) -> list[EnvRef]:
    refs = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        for match in PY_ENV.finditer(line):
            refs.append(EnvRef(match.group(1), path, lineno, match.group(2) is None, match.group(2)))
    return refs
