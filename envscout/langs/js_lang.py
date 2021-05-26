import re
from ..models import EnvRef

JS_ENV = re.compile(
    r"(?:process\.env\.|import\.meta\.env\.)([A-Za-z_][A-Za-z0-9_]*)|process\.env\[\s*['\"]([A-Za-z_][A-Za-z0-9_]*)['\"]\s*\]"
)
JS_DEFAULT = re.compile(r"\|\|\s*['\"]([^'\"]*)['\"]")


def parse(path: str, text: str) -> list[EnvRef]:
    refs = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        for match in JS_ENV.finditer(line):
            name = match.group(1) or match.group(2)
            default_match = JS_DEFAULT.search(line[match.end():])
            default = default_match.group(1) if default_match else None
            refs.append(EnvRef(name, path, lineno, default is None, default))
    return refs
