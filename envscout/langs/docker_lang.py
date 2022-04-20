import re
from ..models import EnvRef

DOCKER_ENV = re.compile(r"^\s*(ENV|ARG)\s+([A-Za-z_][A-Za-z0-9_]*)(?:[=\s]+(.+?))?\s*$")


def parse(path: str, text: str) -> list[EnvRef]:
    if not path.lower().endswith("dockerfile") and "dockerfile" not in path.lower():
        return []
    refs = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        match = DOCKER_ENV.match(line)
        if match:
            default = match.group(3).strip().strip('"\'') if match.group(3) else None
            refs.append(EnvRef(match.group(2), path, lineno, match.group(1) == "ARG", default))
    return refs
