import re
from ..models import EnvRef

COMPOSE_LIST = re.compile(r"^\s*-\s*([A-Za-z_][A-Za-z0-9_]*)\s*(?:=\s*(.*))?\s*$")
COMPOSE_MAP = re.compile(r"^\s{4,}([A-Za-z_][A-Za-z0-9_]*)\s*:\s*(.*)\s*$")


def parse(path: str, text: str) -> list[EnvRef]:
    if not any(token in path.lower() for token in ("compose", "docker-compose")):
        return []
    refs = []
    in_env = False
    for lineno, line in enumerate(text.splitlines(), start=1):
        stripped = line.strip()
        if stripped == "environment:":
            in_env = True
            continue
        if in_env and stripped and not line.startswith(" " * 4):
            in_env = False
        if not in_env or not stripped or stripped.startswith("#"):
            continue
        match = COMPOSE_LIST.match(line) or COMPOSE_MAP.match(line)
        if match:
            default = match.group(2).strip() if match.group(2) and match.group(2).strip() else None
            if default and default.startswith("$"):
                default = None
            refs.append(EnvRef(match.group(1), path, lineno, default is None, default))
    return refs
