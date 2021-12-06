import re
from ..models import EnvRef

SH_ENV = re.compile(r"[$](?:\{([A-Za-z_][A-Za-z0-9_]*)(?::?[-=]([^}]*))?\}|([A-Za-z_][A-Za-z0-9_]*))")
BUILTINS = {"HOME", "PATH", "PWD", "OLDPWD", "USER", "SHELL", "IFS", "RANDOM", "UID", "EUID"}


def parse(path: str, text: str) -> list[EnvRef]:
    refs = []
    for lineno, line in enumerate(text.splitlines(), start=1):
        if line.lstrip().startswith("#"):
            continue
        for match in SH_ENV.finditer(line):
            name = match.group(1) or match.group(3)
            default = match.group(2)
            if name in BUILTINS:
                continue
            refs.append(EnvRef(name, path, lineno, default is None, default))
    return refs
